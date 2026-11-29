#!/usr/bin/env python3
"""Setzt aus PPTX, Sprechtext und Stimmaufnahme das MP4 der Prüfungsvorleistung U02 zusammen.

Einzige Stimme: Qwen3-TTS 1.7B (MLX, lokal, Zero-Shot-Klon aus `stimme/stimme.m4a`).

  _build/qwen2/bin/python .../render_u02_video.py --ref stimme.m4a

Jeder Absatz wird in einem Zug gesprochen und mit einer festen Pause verbunden; innerhalb
eines Absatzes gibt es keine Schnittstelle. Ergebnis:
`Prüfungsvorleistung/U02_Video/Do_Trung_vorleistung.mp4`.
"""
from __future__ import annotations

import argparse
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
HERE = Path(__file__).resolve().parent
BUILD = ROOT / "_build" / "u02"
FRAMES = BUILD / "frames"
AUDIO = BUILD / "audio"
DELIVER = ROOT / "Prüfungsvorleistung" / "U02_Video"
PPTX = BUILD / "U02_Vorleistung.pptx"
SCRIPT_MD = HERE / "U02_Sprechtext.md"
FFMPEG = shutil.which("ffmpeg") or "/opt/homebrew/bin/ffmpeg"
SOFFICE = "/Applications/LibreOffice.app/Contents/MacOS/soffice"
QWEN_MODEL = "mlx-community/Qwen3-TTS-12Hz-1.7B-Base-bf16"
# Referenz für Qwen3-TTS: Satz 1 und 2 der Aufnahme (1,15–20,00 s, 18,9 s). Der Text muss
# exakt dem Gesprochenen entsprechen — sonst klont das Modell eine falsche Sprechmelodie.
REF_TEXT = ("Guten Tag. Ich stelle Ihnen die Übungsaufgabe U02 vor: Eine Übertreibung messen und "
            "beheben, Variante A. Die Daten sind zwei Messwerte: 50 und 60 Einheiten. "
            "Bezug ist immer der erste Wert.")
# Qwen spricht englische Wörter mit der deutschen Referenz deutsch aus („Lie Factor“ →
# „Lieffaktor“). Die phonetische Schreibweise im deutschen Satz ergibt „Lei Fekter“; Whisper
# erkennt das auf Englisch als „Life Factor“, auf Deutsch als „Life Factor“.
PRONOUNCE = {"Lie Factor": "Lei Fekter"}
# Folie 5 ist die Zahlenrechnung; sie wirkte beim Hören gehetzt. 6 % langsamer (atempo),
# zusätzlich zu den kürzeren Absätzen im Sprechtext.
SLOW = {5: 0.94}

TARGET = 305.0     # Sekunden Gesamtlänge (5:05), innerhalb 3–6 Minuten
# Der native AAC-Encoder von ffmpeg 9.1 bleibt auf diesem Mac bei jedem Eingang hängen
# (getestet bis 5 s Stille); aac_at (AudioToolbox) läuft sofort.
AAC = "aac_at"
FPS = 30
GAP = 0.45         # Pause zwischen zwei Folien
LEAD = 0.60        # Vorlauf auf Folie 1
TAIL = 1.20        # Nachlauf am Ende

# Stille an den Rändern entfernen, aber mit kurzem Ein-/Ausblenden: ein hartes Einsetzen
# mitten im Sprachsignal ist als Klick hörbar.
TRIM_SILENCE = (
    "silenceremove=start_periods=1:start_threshold=-48dB:start_silence=0.07,"
    "afade=t=in:st=0:d=0.02,"
    "areverse,silenceremove=start_periods=1:start_threshold=-48dB:start_silence=0.20,"
    "afade=t=in:st=0:d=0.03,areverse"
)
PARA_PAUSE = 0.26   # hörbare Pause zwischen zwei Absätzen; der Ausklang der Teile bleibt stehen
FLOOR_DB = -60.0    # Grundrauschen der Pausen; digitale Null klingt nach Schnitt


def run(cmd: list[str], **kw) -> subprocess.CompletedProcess:
    return subprocess.run(cmd, check=True, capture_output=True, text=True, **kw)


def resample_wav(src: Path, dst: Path, rate: int = 48000) -> None:
    """Resampelt mit afconvert. ffmpeg 9.1 hängt bei genauem 2:1 (24 kHz → 48 kHz)."""
    afconvert = shutil.which("afconvert")
    if afconvert:
        run([afconvert, "-f", "WAVE", "-d", f"LEI16@{rate}", str(src), str(dst)])
    else:
        run([FFMPEG, "-y", "-i", str(src), "-ar", str(rate), str(dst)])


def loudness(path: Path) -> dict:
    err = run([FFMPEG, "-hide_banner", "-i", str(path), "-af", "loudnorm=print_format=json",
               "-f", "null", "-"]).stderr
    block = err[err.rfind("{"):err.rfind("}") + 1]
    data = json.loads(block)
    return {"integrated": float(data["input_i"]), "true_peak": float(data["input_tp"])}


# --------------------------------------------------------------------------- script
def parse_script(path: Path) -> list[dict]:
    text = path.read_text(encoding="utf-8")
    parts = re.split(r"^## Folie\s+(\d+)\s*[—-]\s*(.+)$", text, flags=re.M)
    slides = []
    for i in range(1, len(parts), 3):
        body = parts[i + 2]
        paras = []
        for block in re.split(r"\n\s*\n", body):
            block = " ".join(line.strip() for line in block.strip().splitlines())
            if block and not block.startswith("Ziel"):
                paras.append(block)
        slides.append({"nr": int(parts[i]), "titel": parts[i + 1].strip(), "paras": paras,
                       "text": " ".join(paras)})
    if not slides:
        sys.exit("Sprechtext: keine '## Folie N — Titel'-Abschnitte gefunden.")
    return slides


def speakable(text: str) -> str:
    for word, spoken in PRONOUNCE.items():
        text = text.replace(word, spoken)
    return text


# --------------------------------------------------------------------------- frames
def render_frames() -> None:
    FRAMES.mkdir(parents=True, exist_ok=True)
    for old in FRAMES.glob("*.png"):
        old.unlink()
    run([SOFFICE, "--headless", "--convert-to", "pdf", "--outdir", str(BUILD), str(PPTX)])
    pdf = BUILD / "U02_Vorleistung.pdf"
    run(["pdftoppm", "-r", "144", "-png", "-f", "1", "-l", "99", str(pdf), str(FRAMES / "frame")])
    for f in sorted(FRAMES.glob("*.png")):
        print("  frame", f.name)


def audio_duration(path: Path) -> float:
    out = run([FFMPEG, "-i", str(path), "-f", "null", "-"]).stderr
    m = re.search(r"time=(\d+):(\d+):(\d+\.\d+)", out)
    if not m:
        raise RuntimeError(f"Dauer nicht lesbar: {path}")
    return int(m.group(1)) * 3600 + int(m.group(2)) * 60 + float(m.group(3))


# --------------------------------------------------------------------------- tts
def pcm(path: Path):
    import numpy as np
    raw = subprocess.run([FFMPEG, "-hide_banner", "-nostdin", "-i", str(path), "-ac", "1",
                          "-ar", "24000", "-f", "s16le", "-"], capture_output=True, check=True).stdout
    return np.frombuffer(raw, dtype=np.int16).astype(np.float32) / 32768


def speech_level(path: Path) -> float:
    """RMS der aktiven 20-ms-Fenster in dBFS — der Pegel, den man als „laut“ hört."""
    import numpy as np
    x = pcm(path)
    w = 480
    if len(x) < w:
        return -99.0
    frames = x[: len(x) // w * w].reshape(-1, w)
    db = 20 * np.log10(np.maximum(np.sqrt((frames ** 2).mean(1)), 1e-6))
    act = db[db > -45]
    return float(20 * np.log10(np.sqrt(np.mean(10 ** (act / 10))))) if len(act) else -99.0


def join_wavs(parts: list[Path], out: Path, pauses: list[float]) -> None:
    if len(parts) == 1:
        run([FFMPEG, "-y", "-i", str(parts[0]), "-ar", "24000", "-ac", "1", str(out)])
        return
    cmd = [FFMPEG, "-y"]
    for p in parts:
        cmd += ["-i", str(p)]
    # Die Teile behalten ihren natürlichen Ausklang; dazwischen liegt nur die kurze Pause.
    # Kein Crossfade: eine Überlappung schneidet den ersten Laut des nächsten Absatzes an.
    graph = "".join(f"[{i}:a]apad=pad_dur={pauses[i]:.3f}[a{i}];" for i in range(len(parts)))
    graph += "".join(f"[a{i}]" for i in range(len(parts)))
    graph += f"concat=n={len(parts)}:v=0:a=1[out]"
    cmd += ["-filter_complex", graph, "-map", "[out]", "-ar", "24000", "-ac", "1", str(out)]
    run(cmd)


def synth_qwen(slides, ref: Path, model_name: str, ref_text: str) -> list[Path]:
    """Qwen3-TTS Base: ein Durchlauf je Absatz, danach eine kurze Pause.

    Absätze statt Folien: die Pausen machen den Vortrag ruhiger (besonders die Zahlenliste
    auf Folie 5), und an Absatzgrenzen entstehen keine Schnitte mitten im Satz. Die
    Aussprache-Regel aus `PRONOUNCE` wird vor jeder Generierung angewendet.
    """
    import time

    import numpy as np
    import soundfile as sf
    from mlx_audio.tts.utils import load_model

    print(f"  Qwen3-TTS: {model_name} (Referenz {audio_duration(ref):.1f} s)")
    t0 = time.time()
    model = load_model(model_name)
    print(f"  Modell geladen in {time.time() - t0:.1f} s")
    out_dir = AUDIO / "qwen"
    parts_dir = out_dir / "parts"
    parts_dir.mkdir(parents=True, exist_ok=True)
    for old in parts_dir.glob("*.wav"):
        old.unlink()
    made: list[Path] = []
    for i, slide in enumerate(slides, start=1):
        out = out_dir / f"raw{i:02d}.wav"
        pieces: list[Path] = []
        for j, para in enumerate(slide["paras"], start=1):
            text = speakable(para)
            t1 = time.time()
            res = list(model.generate(text=text, ref_audio=str(ref),
                                      ref_text=ref_text, lang_code="German"))
            dt = time.time() - t1
            sr = getattr(res[0], "sample_rate", 24000)
            audio = np.concatenate([np.asarray(r.audio).reshape(-1) for r in res]).astype(np.float32)
            raw = parts_dir / f"f{i:02d}-p{j:02d}-gen.wav"
            part = parts_dir / f"f{i:02d}-p{j:02d}.wav"
            sf.write(raw, audio, sr)
            run([FFMPEG, "-y", "-i", str(raw), "-af", TRIM_SILENCE,
                 "-ar", "24000", "-ac", "1", str(part)])
            raw.unlink(missing_ok=True)
            pieces.append(part)
            print(f"    Absatz {j}: {audio_duration(part):5.1f} s "
                  f"(RTF {dt / max(0.01, len(audio) / sr):.2f})")

        levels = [speech_level(f) for f in pieces]
        target = float(np.median([x for x in levels if x > -90]))
        for f in pieces:
            g = max(-4.0, min(4.0, target - speech_level(f)))
            if abs(g) < 0.15:
                continue
            lvl = f.with_name(f.stem + "-lvl.wav")
            run([FFMPEG, "-y", "-i", str(f), "-af", f"volume={g:.2f}dB",
                 "-ar", "24000", "-ac", "1", str(lvl)])
            shutil.move(str(lvl), str(f))

        pauses = [PARA_PAUSE] * (len(pieces) - 1) + [0.0]
        join_wavs(pieces, out, pauses)
        made.append(out)
        print(f"  {out.name}: {audio_duration(out):5.1f} s ({len(pieces)} Absätze)")

    levels = [speech_level(f) for f in made]
    target = float(np.median([x for x in levels if x > -90]))
    for f in made:
        g = max(-4.0, min(4.0, target - speech_level(f)))
        if abs(g) < 0.15:
            continue
        lvl = f.with_name(f.stem + "-lvl.wav")
        run([FFMPEG, "-y", "-i", str(f), "-af", f"volume={g:.2f}dB",
             "-ar", "24000", "-ac", "1", str(lvl)])
        shutil.move(str(lvl), str(f))
    return made


def tempo(amount: float) -> str:
    import math
    amounts = [amount]
    while amounts[-1] > 2.0:
        amounts.append(amounts[-1] / 2)
    return " ".join(f"atempo={a:.4f}" for a in amounts)


# --------------------------------------------------------------------------- build
def build_video(slides, wavs, frames, out_name: str | None = None) -> Path:
    AUDIO.mkdir(parents=True, exist_ok=True)
    tight = []
    for i, w in enumerate(wavs, start=1):
        t = AUDIO / f"t{i:02d}.wav"
        shutil.copyfile(w, t)
        tight.append(t)
    wavs = tight
    durs = [audio_duration(w) for w in wavs]
    total_speech = sum(durs)
    print(f"  Sprache: {total_speech:.1f} s auf {len(slides)} Folien")

    # Auf Zieldauer bringen (Tonhöhe bleibt): atempo > 1 spricht schneller
    pauses = LEAD + TAIL + GAP * (len(slides) - 1)
    factor = total_speech / max(1.0, (TARGET - pauses))
    factor = max(0.85, min(1.15, factor))
    print(f"  Tempo-Faktor {factor:.3f} (Grenzen 0,85–1,15; Ziel {TARGET:.0f} s)")

    segments = []
    audio_segments = []
    manifest = []
    cursor = 0.0
    for idx, (slide, wav, dur) in enumerate(zip(slides, wavs, durs), start=1):
        stretched = AUDIO / f"s{idx:02d}.wav"
        own = factor * SLOW.get(idx, 1.0)
        af = tempo(own) if abs(own - 1.0) > 0.005 else "anull"
        run([FFMPEG, "-y", "-i", str(wav), "-filter:a", af, "-ar", "24000", "-ac", "1", str(stretched)])
        speech = audio_duration(stretched)
        pre = LEAD if idx == 1 else 0.0
        post = TAIL if idx == len(slides) else GAP
        # exakt auf ein 30-fps-Raster legen, damit Bild und Ton je Folie deckungsgleich sind
        seg_len = round((speech + pre + post) * FPS) / FPS
        seg_audio = AUDIO / f"s{idx:02d}_pad.wav"
        run([FFMPEG, "-y", "-i", str(stretched), "-af",
             f"adelay={int(pre*1000)}:all=1,apad=whole_dur={seg_len:.4f},atrim=0:{seg_len:.4f}",
             "-ar", "24000", "-ac", "1", str(seg_audio)])
        seg = AUDIO / f"seg{idx:02d}.mp4"
        run([FFMPEG, "-y", "-loop", "1", "-i", str(frames[idx - 1]),
             "-i", str(seg_audio), "-t", f"{seg_len:.4f}",
             "-c:v", "libx264", "-preset", "faster", "-crf", "20",
             "-pix_fmt", "yuv420p", "-r", str(FPS), "-c:a", AAC, "-b:a", "192k",
             "-movflags", "+faststart", str(seg)])
        segments.append(seg)
        audio_segments.append(seg_audio)
        vol = run([FFMPEG, "-hide_banner", "-i", str(stretched), "-af", "volumedetect", "-f", "null", "-"]).stderr
        m = re.search(r"mean_volume: (-?[\d.]+) dB", vol)
        manifest.append({
            "folie": idx,
            "titel": slide["titel"],
            "sprache_s": round(speech, 2),
            "segment_s": round(seg_len, 3),
            "start_s": round(cursor, 3),
            "ende_s": round(cursor + seg_len, 3),
            "rms_dbfs": float(m.group(1)) if m else None,
        })
        cursor += seg_len

    (BUILD / "segments-qwen.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2),
                                              encoding="utf-8")
    if abs(cursor - TARGET) > 5.0:
        print(f"  Hinweis: {cursor:.0f} s statt {TARGET:.0f} s — Tempo bleibt im natürlichen Bereich.")

    final = Path(out_name).expanduser() if out_name and "/" in out_name \
        else DELIVER / (out_name or "Do_Trung_vorleistung.mp4")
    # 1) Segmente ohne Neukodieren verbinden (schnell und exakt), 2) nur den Ton normalisieren.
    # Ein einzelner concat+loudnorm-Graph kodiert auf einer CPU-Kern und braucht ein Vielfaches.
    lst = AUDIO / "concat-qwen.txt"
    lst.write_text("".join(f"file '{s.resolve()}'\n" for s in segments), encoding="utf-8")
    merged = AUDIO / "merged-qwen.mp4"
    run([FFMPEG, "-y", "-f", "concat", "-safe", "0", "-i", str(lst), "-map", "0:v",
         "-c", "copy", str(merged)])

    # Ton direkt aus den gepolsterten WAVs, nicht aus den neun MP4s: das Dekodieren der
    # AAC-Segmente schob den Ton um bis zu eine Sekunde gegen das Bild.
    wav_lst = AUDIO / "concat-qwen-wav.txt"
    wav_lst.write_text("".join(f"file '{p.resolve()}'\n" for p in audio_segments), encoding="utf-8")
    pcm_file = AUDIO / "merged-qwen.wav"
    run([FFMPEG, "-y", "-f", "concat", "-safe", "0", "-i", str(wav_lst), "-c", "copy", str(pcm_file)])

    # Ton getrennt: PCM → 48 kHz → ein AAC-Pass. Bewusst kein "-ar" im ffmpeg-Aufruf:
    # ffmpeg 9.1 läuft bei 24 kHz → 48 kHz in eine Endlosschleife, afconvert resampelt.
    pcm48 = AUDIO / "merged-qwen-48k.wav"
    resample_wav(pcm_file, pcm48)
    l = loudness(pcm48)
    gain = -16.0 - l["integrated"]
    print(f"  Ton: {l['integrated']:.1f} LUFS, TP {l['true_peak']:+.1f} dBTP → Verstärkung {gain:+.1f} dB")
    # Ein leises Grundrauschen unter der ganzen Spur: sonst fallen die Pausen auf digitale
    # Null (−91 dBFS), während im Stück Atem und Modellrauschen liegen — der Sprung ist hörbar.
    dur = audio_duration(pcm48)
    fc = (f"[2:a]volume={FLOOR_DB:.1f}dB[nz];"
          f"[1:a][nz]amix=inputs=2:duration=first:normalize=0,"
          f"volume={gain:.2f}dB,alimiter=limit=0.841:level=false[a]")
    run([FFMPEG, "-y", "-i", str(merged), "-i", str(pcm48),
         "-f", "lavfi", "-i", f"anoisesrc=colour=pink:r=48000:amplitude=1:seed=7:d={dur:.3f}",
         "-filter_complex", fc, "-map", "0:v", "-map", "[a]",
         "-c:v", "copy", "-c:a", AAC, "-b:a", "192k", "-movflags", "+faststart",
         "-shortest", str(final)])
    return final


def probe(path: Path) -> dict:
    out = run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(path)]).stdout.strip()
    secs = float(out)
    size = path.stat().st_size / (1024 * 1024)
    return {"seconds": round(secs, 1), "size_mb": round(size, 1)}


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--qwen-model", default=QWEN_MODEL, help="MLX-Modell für Qwen3-TTS")
    ap.add_argument("--ref", type=Path, help="Stimmaufnahme (wav/m4a, 10–40 s, eine Person)")
    ap.add_argument("--skip-frames", action="store_true")
    ap.add_argument("--out-name", help="anderer Dateiname (Testläufe nicht als Abgabe)")
    ap.add_argument("--reuse", action="store_true",
                    help="vorhandene Absatz-Audios verwenden, nur das Video neu bauen")
    args = ap.parse_args()

    slides = parse_script(SCRIPT_MD)
    words = sum(len(s["text"].split()) for s in slides)
    print(f"Sprechtext: {len(slides)} Folien, {words} Wörter")

    if not args.skip_frames:
        print("Folien rendern …")
        render_frames()
    frames = sorted(FRAMES.glob("frame-*.png"))
    if len(frames) < len(slides):
        sys.exit(f"Nur {len(frames)} Folienbilder für {len(slides)} Sprechtext-Abschnitte.")

    AUDIO.mkdir(parents=True, exist_ok=True)
    ref = (args.ref or (DELIVER / "stimme" / "stimme.m4a")).expanduser()
    if not ref.exists():
        sys.exit(f"Stimmaufnahme fehlt: {ref}")
    refwav = AUDIO / "qwen-ref20.wav"
    run([FFMPEG, "-y", "-i", str(ref), "-ss", "1.15", "-to", "20.00",
         "-ac", "1", "-ar", "24000", str(refwav)])
    print(f"Stimmprobe: {ref} → {audio_duration(refwav):.1f} s (Satz 1–2)")
    if args.reuse:
        wavs = [AUDIO / "qwen" / f"raw{i:02d}.wav" for i in range(1, len(slides) + 1)]
        missing = [w.name for w in wavs if not w.exists()]
        if missing:
            sys.exit(f"Absatz-Audio fehlt: {', '.join(missing)}")
        print(f"Absatz-Audios wiederverwenden: {len(wavs)} Folien")
    else:
        wavs = synth_qwen(slides, refwav, args.qwen_model, REF_TEXT)

    print("Video bauen …")
    final = build_video(slides, wavs, frames, args.out_name)
    info = probe(final)
    print(f"\nFERTIG: {final}\n  {info['seconds']} s ({info['seconds']/60:.2f} min), {info['size_mb']} MB")
    if info["size_mb"] > 25:
        print("  WARNUNG: über 25 MB — Bitrate senken.")
    (BUILD / "video-info.json").write_text(json.dumps({**info, "engine": "qwen"}, indent=2))


if __name__ == "__main__":
    main()
