# U02 — Vorleistung: was hier liegt und was du abgibst

| Datei | Was drin ist | Abgabe? |
|---|---|---|
| `U02_Vorleistung.pptx` | Foliensatz, 9 Folien im Stil der Vorlesung (JLU-Blau, Uni-Zeile, Fußzeile mit Seitenzahl). Text und Tabelle sind editierbar. | Quelle, keine Abgabe |
| `Do_Trung_vorleistung.mp4` | **Fertiges Video mit deiner geklonten Stimme** (Qwen3-TTS 1.7B bf16, MLX, aus `stimme/stimme.m4a`). 5:09, 1920×1080, 10,39 MB. | **Ja — die Abgabedatei** |
| `stimme/Aufnahme-Anleitung.md` | Wie du 30–40 s deiner eigenen Stimme aufnimmst. | Anleitung |
| `stimme/stimme.m4a` | **Deine Aufnahme** (30 s). | Eingang für den Klon |

Es gibt nur diese eine Videofassung. Die früheren Fassungen (XTTS v2 und die synthetische
Piper-Stimme) sind am 29.11.2026 gelöscht; die Entscheidung steht in
`Wissen_Informationsvisualisierung/00 Start/Entscheidungen.md`.

## Die Stimme

Qwen3-TTS 1.7B bf16 (`mlx-community/Qwen3-TTS-12Hz-1.7B-Base-bf16`, MLX, Apache-2.0) klont
deine Stimme aus `stimme/stimme.m4a`: Referenz sind die Sätze 1–2 der Aufnahme
(1,15–20,00 s, hier 18,9 s). Jeder **Absatz** wird einzeln gesprochen; dazwischen liegt eine
kurze Pause (0,26 s), der natürliche Ausklang jedes Absatzes bleibt stehen. Es gibt keinen
Kreuzblende-Übergang; die 40 ms Überlappung lagen im 70 ms Vorlauf und haben keinen Laut
angeschnitten. Geändert haben sich die Pause (0,26 s statt 0,40 s) und der stehen bleibende
Ausklang (0,20 s statt 0,08 s).
Die Zahl „44“ steht im Sprechtext als „vierundvierzig“, damit sie nicht verschluckt wird.

„Lie Factor“ ist ein englischer Begriff und wird auch englisch gesprochen; im Sprechtext
steht dafür die deutsche Lautschrift **„Lei Fekter“**, alles andere bleibt deutsch. Whisper
(deutsch) schreibt die Stelle als „Lie-Factor“ mit, nicht als „Lieffaktor“.

## Neu bauen

```bash
_build/qwen2/bin/python Wissen_Informationsvisualisierung/_tools/video/render_u02_video.py \
    --ref Prüfungsvorleistung/U02_Video/stimme/stimme.m4a
```

Das Skript rastert `U02_Vorleistung.pptx` (ohne `--skip-frames`), spricht 28 Absätze, zieht
jeden auf denselben Pegel, legt Grundrauschen darunter und schreibt
`Do_Trung_vorleistung.mp4` — die vorhandene Datei wird dabei ersetzt. Das Modell liegt im
HuggingFace-Cache (`~/.cache/huggingface`), nicht im Repository. Folien und Grafiken baut
`build_u02_slides.py`, die Absätze stehen in `U02_Sprechtext.md`. Mit `--reuse` baut das
Skript nur das Video aus den vorhandenen Absatz-Audios neu.

## Geprüft (Messwerte, 29.11.2026)

`verify_u02_video.py --video … --manifest segments-qwen.json` → **bestanden**:

| Prüfung | Wert |
|---|---|
| Dauer | 308,9 s (5:09), Vorgabe 180–360 s |
| Größe | 10,39 MB, Vorgabe ≤ 25 MB |
| Bild/Ton | H.264 1920×1080 @ 30 fps, AAC 48 kHz mono |
| Loudness | −16,6 LUFS, True Peak −1,4 dBTP, LRA 4,7 LU |
| Pegel je Folie | −16,4 bis −15,7 dBFS (Streuung 0,7 dB) |
| Foliengrenzen | −55,6 bis −54,0 dBFS (still) |
| Bildabweichung | 0,11–0,41 (keine falsche Folie) |

Sprechtempo: 689 Wörter in 321,1 s. Folie 5 (die längste) hat 151 Wörter in 63,8 s =
**2,37 Wörter/s** statt 2,87 vorher — dieselbe Rate wie die übrigen Folien. Die Zahlen
„50“ und „0,95“ auf Folie 5 wurden per Whisper (medium) gegengeprüft, nachdem das kleine
Modell „40“ und „0,05“ gehört hatte.
