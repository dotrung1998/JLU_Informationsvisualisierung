# Stimmaufnahme für die Vorleistung — 30 Sekunden

Die Vorlage braucht **eine Aufnahme von deiner Stimme**, 30–40 Sekunden reichen. Daraus
erzeugt `render_u02_video.py` mit **Qwen3-TTS 1.7B** (MLX, Open Source, Zero-Shot-Klon) die
deutsche Sprecherstimme für alle neun Folien.

## Aufnehmen

1. **QuickTime Player** öffnen → *Datei* → *Neue Audioaufnahme* (oder Sprachmemo am iPhone).
2. Ruhiger Raum, Handy/Mikrofon etwa eine Handbreit vom Mund, gleichmäßig sprechen.
3. Die vier Sätze unten **zweimal** lesen. Ruhig, deutlich, normale Sprechgeschwindigkeit —
   so, wie du später im Video klingen willst.
4. Aufnahme speichern als:

```
Prüfungsvorleistung/U02_Video/stimme/stimme.m4a
```

Nur eine Person, kein Rauschen, keine Musik. 20–40 Sekunden sind optimal; mehr als 60
Sekunden wird abgeschnitten.

## Diese vier Sätze vorlesen

> Guten Tag. Ich stelle Ihnen die Übungsaufgabe U02 vor: Eine Übertreibung messen und
> beheben, Variante A.
>
> Die Daten sind zwei Messwerte: 50 und 60 Einheiten. Bezug ist immer der erste Wert.
>
> Fassung A sind zwei Balken, die Achse beginnt bei 40.
>
> Der Lie Factor ist die relative grafische Änderung geteilt durch die relative
> Datenänderung.

## Was danach passiert

```bash
_build/qwen2/bin/python \
    Wissen_Informationsvisualisierung/_tools/video/render_u02_video.py \
    --ref Prüfungsvorleistung/U02_Video/stimme/stimme.m4a
```

Das Modell wird beim ersten Lauf einmalig geladen (MLX, Apple Silicon), danach läuft es
lokal — ohne Konto, ohne API-Schlüssel, ohne Kosten. Ergebnis:
`Prüfungsvorleistung/U02_Video/Do_Trung_vorleistung.mp4`.

Die Aufnahme wird nur gelesen, nie überschrieben. Welche Datei die Abgabe ist, steht in
`Prüfungsvorleistung/U02_Video/README.md`.

---

## Ghi âm giọng (tóm tắt tiếng Việt)

- Mở **QuickTime Player** → *File* → *New Audio Recording* (hoặc ghi âm bằng iPhone).
- Phòng yên tĩnh, micro cách miệng khoảng một gang tay.
- Đọc **4 câu tiếng Đức ở trên hai lần**, giọng bình thường, rõ ràng.
- Lưu thành `Prüfungsvorleistung/U02_Video/stimme/stimme.m4a`.
- Sau đó chạy đúng lệnh ở trên: Qwen3-TTS tạo giọng bạn cho cả 9 slide và ghép thành
  `Do_Trung_vorleistung.mp4`. Bản ghi âm chỉ được đọc, không bị sửa.
