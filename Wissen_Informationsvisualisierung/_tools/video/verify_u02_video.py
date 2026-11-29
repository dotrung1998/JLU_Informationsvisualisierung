#!/usr/bin/env python3
"""Prüft das fertige U02-Video gegen die gebauten Folien und den Zeitplan.

Gemessen: Dauer, Größe, Streams, Loudness/True Peak, Pegel je Folie, Stille an den
Foliengrenzen und ein Bildvergleich (Frame aus dem Video gegen die gerenderte Folie).

Aufruf:
  _build/venv/bin/python Wissen_Informationsvisualisierung/_tools/video/verify_u02_video.py \
      [--video Prüfungsvorleistung/U02_Video/...mp4]
"""
from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
from pathlib import Path

import numpy as np
from PIL import Image

ROOT = Path(__file__).resolve().parents[3]
BUILD = ROOT / "_build" / "u02"
FRAMES = BUILD / "frames"
DELIVER = ROOT / "Prüfungsvorleistung" / "U02_Video"
FFMPEG = "ffmpeg"
FFPROBE = "ffprobe"

MIN_S, MAX_S = 180.0, 360.0
MAX_MB = 25.0
MIN_RMS = -40.0
MAX_MAE = 6.0


def probe(video: Path) -> dict:
    out = subprocess.run(
        [FFPROBE, "-v", "error", "-show_entries",
         "format=duration,size,bit_rate:stream=codec_type,codec_name,width,height,r_frame_rate,channels,sample_rate",
         "-of", "json", str(video)], check=True, capture_output=True, text=True).stdout
    return json.loads(out)


def frame_at(video: Path, t: float, out: Path) -> None:
    subprocess.run([FFMPEG, "-y", "-loglevel", "error", "-ss", f"{t:.3f}", "-i", str(video),
                    "-frames:v", "1", str(out)], check=True)


def audio_rms(video: Path, start: float, dur: float) -> float:
    r = subprocess.run([FFMPEG, "-hide_banner", "-ss", f"{start:.3f}", "-t", f"{dur:.3f}",
                        "-i", str(video), "-af", "volumedetect", "-f", "null", "-"],
                       capture_output=True, text=True).stderr
    m = re.search(r"mean_volume: (-?[\d.]+) dB", r)
    return float(m.group(1)) if m else float("-inf")


def loudness(video: Path) -> dict:
    r = subprocess.run([FFMPEG, "-hide_banner", "-i", str(video), "-af",
                        "loudnorm=print_format=json", "-f", "null", "-"],
                       capture_output=True, text=True).stderr
    block = r[r.rfind("{"):r.rfind("}") + 1]
    data = json.loads(block)
    return {"integrated": float(data["input_i"]), "true_peak": float(data["input_tp"]),
            "lra": float(data["input_lra"])}


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--video", type=Path,
                    default=DELIVER / "Do_Trung_vorleistung.mp4")
    ap.add_argument("--manifest", default="segments-qwen.json")
    args = ap.parse_args()
    video = args.video
    manifest = json.loads((BUILD / args.manifest).read_text(encoding="utf-8"))

    info = probe(video)
    dur = float(info["format"]["duration"])
    size_mb = int(info["format"]["size"]) / (1024 * 1024)
    v = next(s for s in info["streams"] if s["codec_type"] == "video")
    a = next(s for s in info["streams"] if s["codec_type"] == "audio")
    fps = eval(v["r_frame_rate"]) if "/" in v["r_frame_rate"] else float(v["r_frame_rate"])

    print(f"Datei      : {video.name}")
    print(f"Dauer      : {dur:.2f} s = {dur/60:.2f} min")
    print(f"Größe      : {size_mb:.2f} MB")
    print(f"Video      : {v['codec_name']} {v['width']}x{v['height']} @ {fps:g} fps")
    print(f"Audio      : {a['codec_name']} {a['sample_rate']} Hz {a['channels']} ch")

    l = loudness(video)
    print(f"Loudness   : {l['integrated']:.1f} LUFS, True Peak {l['true_peak']:.1f} dBTP, LRA {l['lra']:.1f} LU")

    print("\nFolie  Zeitfenster        Rede (s)  Pegel dBFS  Bild-MAE  Urteil")
    ok = True
    tmp = BUILD / "verify"
    tmp.mkdir(exist_ok=True)
    for s in manifest:
        mid = (s["start_s"] + s["ende_s"]) / 2
        shot = tmp / f"shot-{s['folie']:02d}.png"
        frame_at(video, mid, shot)
        ref = Image.open(FRAMES / f"frame-{s['folie']}.png").convert("RGB").resize((960, 540))
        got = Image.open(shot).convert("RGB").resize((960, 540))
        mae = float(np.mean(np.abs(np.asarray(ref, dtype=np.int16) - np.asarray(got, dtype=np.int16))))
        rms = audio_rms(video, s["start_s"], s["segment_s"])
        good = mae <= MAX_MAE and rms >= MIN_RMS and rms <= -6.0
        ok &= good
        print(f"  {s['folie']}   {s['start_s']:6.1f}–{s['ende_s']:6.1f}   "
              f"{s['sprache_s']:7.1f}   {rms:9.1f}   {mae:7.2f}   {'ok' if good else 'FEHLER'}")

    # Grenzen: 0,25 s vor jeder Foliengrenze muss Stille liegen
    print("\nGrenzen (250 ms vor jedem Folienwechsel):")
    for s in manifest[1:]:
        t = s["start_s"]
        rms = audio_rms(video, max(0.0, t - 0.25), 0.25)
        good = rms <= -30.0
        ok &= good
        print(f"  Wechsel bei {t:6.1f} s: {rms:7.1f} dBFS  {'still' if good else 'SPRECHER ZU FRÜH'}")

    checks = [
        (MIN_S <= dur <= MAX_S, f"Dauer {dur:.1f} s in 180–360 s"),
        (size_mb <= MAX_MB, f"Größe {size_mb:.2f} MB ≤ 25 MB"),
        (v["codec_name"] == "h264" and a["codec_name"] == "aac", "H.264 + AAC"),
        (v["width"] == 1920 and v["height"] == 1080, "1920×1080"),
        (-19.0 <= l["integrated"] <= -13.0, f"Loudness {l['integrated']:.1f} LUFS ≈ −16"),
        (l["true_peak"] <= -0.9, f"True Peak {l['true_peak']:.1f} dBTP (kein Clipping)"),
    ]
    print("\nPrüfungen:")
    for good, label in checks:
        ok &= good
        print(f"  [{'x' if good else ' '}] {label}")

    print("\nERGEBNIS:", "bestanden" if ok else "FEHLER — siehe oben")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
