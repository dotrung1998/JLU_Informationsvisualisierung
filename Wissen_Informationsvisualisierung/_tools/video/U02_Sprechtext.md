# Sprechtext — U02, Variante A

**Ziel: 5:05.** Der Sprechtext wird von `render_u02_video.py` gelesen; jede `## Folie N`-
Überschrift ist eine Folie, jede Leerzeile ein Absatz. Jeder Absatz wird von Qwen3-TTS in
einem Zug gesprochen und mit einer **kurzen Pause (0,26 s)** verbunden; der natürliche
Ausklang jedes Absatzes bleibt dabei stehen; der frühere Crossfade ist entfernt (seine 40 ms
lagen im 70-ms-Vorlauf und haben keinen Laut angeschnitten). Innerhalb eines
Absatzes gibt es keine Schnittstelle. Die Absätze sind deshalb kurz gehalten, besonders auf
Folie 5 (Rechnung). Die Zahl „44“ steht dort als „vierundvierzig“, damit sie nicht
verschluckt wird.
Unter der Spur liegt ein Grundrauschen von −60 dB, damit die Pausen nicht auf digitale Null
fallen. Die Gesamtlänge bringt `atempo` auf 305 s, ohne die Tonhöhe zu verändern; Folie 5
läuft zusätzlich 6 % langsamer.

**Aussprache.** „Lie Factor“ steht im Text, wird aber vor der Synthese zu „Lei Fekter“
(`PRONOUNCE` im Skript): mit der deutschen Referenz spricht Qwen das englische Wort sonst als
„Lieffaktor“ aus. Whisper erkennt „Lei Fekter“ auf Englisch als „Life Factor“.

**Stimme.** Qwen3-TTS 1.7B bf16 (`mlx-community/Qwen3-TTS-12Hz-1.7B-Base-bf16`, MLX), Referenz
1,15–20,00 s aus `stimme/stimme.m4a` (Satz 1–2, 18,9 s). Neu bauen:

```bash
_build/qwen2/bin/python \
    Wissen_Informationsvisualisierung/_tools/video/render_u02_video.py \
    --ref Prüfungsvorleistung/U02_Video/stimme/stimme.m4a
```

Ergebnis ist `Prüfungsvorleistung/U02_Video/Do_Trung_vorleistung.mp4`.

## Folie 1 — Titel

Guten Tag. Ich stelle Ihnen die Übungsaufgabe U02 vor: Eine Übertreibung messen und beheben,
Variante A. Die Aufgabe gehört zu Kapitel 2 und behandelt den Lie Factor. Ich zeige zuerst
das Problem, dann die Rechnung und am Ende die korrigierte Grafik.

## Folie 2 — Aufgabe

Die Daten sind zwei Messwerte: 50 und 60 Einheiten. Bezug ist immer der erste Wert, also 50.
Beide Fassungen zeigen dieselben Daten, nur die Darstellung ist anders.

Fassung A sind zwei Balken. Die Achse beginnt bei 40 und nicht bei null.

Fassung B ist ein Piktogramm. Das Symbol für 60 ist in der Breite und in der Höhe um den
Faktor 1,2 größer.

Die Aufgabe hat drei Teile. Erstens: Für A und B berechne ich die relative Datenänderung, die
relative grafische Änderung und den Lie Factor. Zweitens: Ich zeichne eine korrigierte Fassung
C. Drittens: Ich zeige A, B und C nebeneinander und beantworte an jeder Grafik die Frage: Um
wie viel Prozent ist der zweite Wert größer?

## Folie 3 — Fassung A

Schauen Sie auf Fassung A. Die Achse beginnt bei 40. Der Balken für 50 ist deshalb nur zehn
Einheiten hoch. Der Balken für 60 ist zwanzig Einheiten hoch, also doppelt so hoch.

Das Auge vergleicht die Balken und nicht die Zahlen. Deshalb liest man: Der zweite Wert ist
doppelt so groß. In Wirklichkeit ist er nur ein Fünftel größer.

Das ist die Fehlinterpretation: Man liest 100 Prozent, richtig sind 20 Prozent.

## Folie 4 — Fassung B

Fassung B hat dasselbe Problem, nur anders. Das Symbol wächst in zwei Richtungen: in der
Breite und in der Höhe. Das Auge liest aber die Fläche. Wenn beide Seiten um den Faktor 1,2
wachsen, dann wächst die Fläche mit 1,2 zum Quadrat, also mit 1,44. Das sind 44 Prozent.

Auch hier ist der Unterschied größer, als er ist: Man liest 44 Prozent, richtig sind 20 Prozent.

## Folie 5 — Rechnung

Jetzt die Rechnung. Bezug ist immer der erste Wert, also 50.

Die relative Datenänderung: 60 minus 50, geteilt durch 50. Das ergibt 0,2, also 20 Prozent.

Fassung A: Die Balkenhöhen sind 10 und 20. Die relative grafische Änderung: 20 minus 10,
geteilt durch 10. Das sind 100 Prozent.

Fassung B: Die Flächen sind 1,00 und 1,44. Die relative grafische Änderung ist 0,44, also vierundvierzig Prozent.

Der Lie Factor: Er ist die relative grafische Änderung geteilt durch die relative
Datenänderung.

Für A: 100 durch 20 ergibt 5,00. Für B: 44 durch 20 ergibt 2,20.

Tufte setzt die Toleranz zwischen 0,95 und 1,05. Beide Fassungen liegen weit darüber.

A übertreibt den Unterschied um das Fünffache. B um mehr als das Doppelte.

## Folie 6 — Fassung C

Die Korrektur ist Fassung C. Beide Balken beginnen bei null, und die Achse reicht bis 60. Die
Höhe ist jetzt linear zum Wert: 50 und 60. Es gibt nur eine Dimension, und es gibt keine
Flächenskalierung.

An Fassung C liest man direkt ab: Der zweite Wert ist um 20 Prozent größer. Dafür muss man
nicht rechnen, man sieht es an der Achse.

Der Maßstab ist ehrlich: Ein doppelt so hoher Balken bedeutet einen doppelten Wert.

## Folie 7 — A, B, C nebeneinander

Hier sind alle drei Fassungen nebeneinander, mit derselben Leseaufgabe.

Fassung A: gelesen 100 Prozent, richtig 20 Prozent. Fassung B: gelesen 44 Prozent, richtig
20 Prozent. Fassung C: gelesen 20 Prozent, richtig 20 Prozent.

Nur in Fassung C stimmen Lesen und Daten überein. Der Lie Factor ist dort 1,00.

## Folie 8 — Die drei Kriterien

Zum Schluss die drei Kriterien.

Erstens, Problem zeigen: In A beginnt die Achse bei 40, in B wächst die Fläche quadratisch. In
beiden Fällen wirkt 60 fast doppelt so groß wie 50, obwohl es nur ein Fünftel mehr ist.

Zweitens, die Aufgabe vollständig und fachlich korrekt lösen: Alle Werte sind für A und B
berechnet, Fassung C ist gezeichnet, und die Leseaufgabe ist an allen drei Fassungen
beantwortet.

Drittens, die Änderung begründen: Der Lie Factor fällt von 5,00 und 2,20 auf 1,00. Die
Balkenhöhe entspricht dem Wert, und die gesuchte Information ist direkt ablesbar.

## Folie 9 — Fazit

Das Fazit: Eine Grafik kann einen kleinen Unterschied groß aussehen lassen. Der Lie Factor
macht diese Übertreibung messbar. Die Korrektur ist einfach: Achse bei null beginnen und nur
eine Dimension skalieren. Eine Grafik soll die Daten zeigen und nicht verstärken.

Die Quelle ist das Übungsblatt U02, Variante A, und Kapitel 2 der Vorlesung. Vielen Dank für
Ihre Aufmerksamkeit.
