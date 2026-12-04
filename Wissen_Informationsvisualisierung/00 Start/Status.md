---
titel: Status
stand: 2026-11-29
---

# Status

## Fristen

| Wann | Was | Erledigt |
|---|---|---|
| bis So 25.10.2026 | Einstiegsseite über Stud.IP abgeben (Handout S. 1) | ☑ — am 24.10.2026 laut Angabe eingereicht, PDF am 23.11.2026 erzeugt, Quittung fehlt |
| alle 2 Wochen | Übungsaufgaben (Kap. 0, Folie „Ablauf“); Termine nicht dokumentiert | ☐ |
| bis „etwa Weihnachten 2026“ bzw. nach Ende der FlexNow-Anmeldefrist | Einteilung in Sechsergruppen durch die Lehrenden (Handout S. 2) | ☐ |
| Mi 31.03.2027 | vollständiges individuelles Portfolio **und Programmcode** (Handout S. 1) | ☐ |
| Fr 09.04.2027 und Sa 10.04.2027 | zweitägiges Blockseminar, Präsentation des Gruppenteils, höchstens fünf Folien (Handout S. 1 und 3) | ☐ |

Die Abstände rechnet der Block darunter bei jedem Lauf neu; die Tabelle hier ist die
menschliche Checkliste. **Nur belegte Daten** stehen in `_tools/fristen.json`; Termine für
Übungsabgaben, Präsentation und Gruppeneinteilung nennt keines der vorliegenden Dokumente
([[Offene Entscheidungen]]).

<!-- AUTO:START -->
**Fristen (automatisch, Stand 2026-12-04)**

| Termin | Was | Abstand | Wer |
|---|---|---|---|
| 2027-03-31 | Vollständiges Portfolio + Programmcode in Stud.IP abgeben | in 117 Tagen | person |
| 2027-04-09 | Blockseminar Tag 1: Präsentation des Gruppenteils | in 126 Tagen | team |
| 2027-04-10 | Blockseminar Tag 2 | in 127 Tagen | team |

Board: 4 von 14 Karten erledigt. Details in [[Board]], Quellenstand in [[Abgaben (auto)]].

**Abgabe mit Dateien, aber ohne bekannte Frist:** Sitzung Prüfungsvorleistung — Frist in `_tools/fristen.json` nachtragen.
<!-- AUTO:END -->

## Nächste Aktion

**Stand 29.11.2026:** Die Einstiegsseite ist erledigt (PDF gesetzt, am 24.10.2026 laut
Angabe eingereicht; die Korrektur steht in [[Entscheidungen]]). Am 29.11. wurde U02 auf
Qwen3-TTS umgestellt und die früheren Fassungen (XTTS v2, Piper, Hörprobe) samt ihren
venvs gelöscht. Die nächsten Schritte sind in dieser Reihenfolge sinnvoll:

1. **U02-Video einreichen.** Foliensatz (9 Folien, JLU-Stil), Sprechtext und die
   Abgabedatei `Do_Trung_vorleistung.mp4` liegen vor: Qwen3-TTS 1.7B bf16 mit der aus
   `stimme/stimme.m4a` geklonten Stimme, 5:09, 10,39 MB, −16,6 LUFS,
   `verify_u02_video.py` bestanden. Es gibt nur diese eine Videofassung. Offen ist nur die
   Abgabe selbst; die Erklärung zur Prüfungsvorleistung liegt seit 29.11.2026 als
   **Ablehnung** vor ([[U02 Lie Factor]], [[Prüfungsvorleistung]]).
2. **Präsentationstermin erfragen.** Termine der Übungsabgaben und des Hörsaalvortrags sind
   in keinem Dokument genannt; per E-Mail an den Dozenten ([[Personen]]).
3. **Die zwei Abgabedateien abgeben.** `Do_Trung_ablehnung.pdf` ist gesetzt (die
   Unterschrift fehlt noch), `Do_Trung_vorleistung.mp4` liegt vor (10,38 MB, erlaubt sind
   höchstens 25 MB); im Vortrag die drei Kriterien abhaken (Problem zeigen, vollständig
   lösen, Änderung begründen).
4. **Kapitel 2 und 3 lesen** (Grundlagen, Lie Factor, Data-Ink, Wahrnehmung, Farbe) — dort
   liegen die Kriterien, mit denen der Gruppenteil später begründet wird
   ([[Kapitel 02 Grundlagen und Konzepte]], [[Kapitel 03 Wahrnehmung]]).

**Zu klären, bevor geplant werden kann:** Termine der Übungsabgaben und der eigenen
Präsentation, Zeitpunkt der Gruppeneinteilung, Kapitelnummerierung 5/6
([[Offene Entscheidungen]]).

## Stand je Person

| Person | Rolle (belegt) | Nächster Schritt | Frist |
|---|---|---|---|
| **Trung Do** | Studierende:r, eigenes Portfolio; Gruppenzuordnung noch offen | U02-Entwurf prüfen und bestätigen, Vortrag bauen, Termin erfragen | 31.03.2027 (Portfolio); Übungstermin offen |
| Prof. Sangam Chatterjee, Ph.D. | Dozent, I. Physikalisches Institut, Raum 432, Sprechstunde nach Vereinbarung | Ansprechpartner für Termine der Übungen und des Hörsaalvortrags ([[Personen]]) | — |

Eine Gruppenzuordnung ist nicht dokumentiert; sie erfolgt laut Handout S. 2 durch die
Lehrenden bis etwa Weihnachten 2026 beziehungsweise nach Ende der Anmeldefrist in FlexNow.

## Was in dieser Woche zählt

1. **Die Aufgabe wählen, nicht alle lesen.** U01–U14 decken Kapitel 1–5 ab; eine Aufgabe zu
   zweit lesen und rechnen bringt mehr als alle fünf Kapitel zu überfliegen.
2. **Einstiegsseite nicht verlieren.** Sie geht 1:1 als Seite 2 ins Portfolio; ohne sie
   fehlt eine Pflichtseite und die Wortzahl 119/120 ist der einzige Beleg für die Fassung.
3. **Wortlimits ernst nehmen.** 120 Wörter für Seite 2, 400 Wörter für die Schlussseite,
   höchstens zehn Seiten insgesamt; Inhalte ab Seite 11 gelten als nicht abgegeben.

## Eigene Abgaben

| Ordner | Was | Datum | Datei | Stand |
|---|---|---|---|---|
| `Visual 3. Semester/` | Einstiegsseite (Seite 2) | 25.10.2026 | `Do_Trung_*_Einstiegsseite.tex`, `.pdf`, zwei Fotos | `.tex` und PDF (eine Seite A4) vorhanden, Abgabe am 24.10.2026 laut Angabe erfolgt |
| `Prüfungsvorleistung/` | Übungsaufgabe U02, Variante A | offen | `U02_Lie_Factor_Entwurf.tex`, `.pdf`; `Do_Trung_ablehnung.tex`, `Do_Trung_ablehnung.pdf`; `U02_Video/U02_Vorleistung.pptx`, `U02_Video/Do_Trung_vorleistung.mp4` | Erklärung zur Prüfungsvorleistung als **Ablehnung** gesetzt (29.11.2026, Unterschrift offen); eine Videofassung fertig (Qwen3-TTS, 5:09, 10,38 MB); Abgabe in Stud.IP fehlt |
| `e-Portfolio/Portfolio/` | Gesamtportfolio | 31.03.2027 | — | leer |
| `e-Portfolio/Programmcode/` | Programmcode | 31.03.2027 | — | leer |

Der Stand wird bei jedem Lauf aus den Ordnern neu berechnet ([[Abgaben (auto)]]).

## Lernserver (Stand 26.11.2026)

`lernserver.html` hat 132 Nachrichten: 109 mit drei Seiten (Deutsch · Graph · Tiếng Việt)
und 23 mit zwei Seiten (Deutsch · Tiếng Việt), zusammen 373 Seiten; alle 132 haben eine
vietnamesische Fassung (`#viData`/`#viDataMore`). Die 109 Graphseiten zeigen einen Graphen
aus den Werten der Nachricht — Heatmap, Scatter, Parallelkoordinaten, Fehlerbalken, Treemap,
Netz, Baum, Zeitachse, Balken, Histogramm, Boxplot, Farbmuster oder Ablauf. Die frühere
Stichpunktkarte ist nur noch ein eingeklappter Hinweis unter dem Graphen. Auf 390 px wurden
Filterleiste, Wischen und Tabs geprüft; der linke Kanalbaum lässt sich auf dem Telefon
per X, dunklem Hintergrund oder Escape schließen. GitHub Actions hält `gh-pages` aktuell
(`.github/workflows/gh-pages-lernserver.yml`); öffentlich:
https://dotrung1998.github.io/JLU_Informationsvisualisierung/

Am 25.11. kam der Rechenweg zu U09 dazu: `#msg-u09` führt auf Seite 1 und 3 in vier Schritten
vor, wie aus `s = 12` und `n = 16` bzw. `64` die Standardfehler 3,00 und 1,50, die t-Werte
2,131 und 1,998 und daraus die Intervalle [65,61; 78,39] und [69,00; 75,00] entstehen; der
Graph auf Seite 2 nennt dieselben Grenzen in der Bildunterschrift. Der eigene Kanal
`#changelog` (Gruppe Werkzeuge, 27 Kanäle) listet die letzten Änderungen und springt per
„hin“ zur Nachricht (`#msg-u09`, `#msg-quiz`, `#msg-seiten`, `beispiel-reordering`). Der
Ergänzungskanal `#04-clutter-beispiele` hängt seit 26.11.2026 als Unterkanal eingerückt
unter `#04-multivariate-daten` und hat **zwei** statt drei Seiten je Nachricht
(Deutsch · Tiếng Việt): die sechs Vorher/Nachher-Grafiken stehen schon auf Seite 1, eine
erzeugte Zeichnung würde sie doppeln. Die sieben vietnamesischen Fassungen — auch die
Fazit-Nachricht am Ende — stehen in `#viData` unter `k04beispiele`; über und unter dem
Kanal führt ein Rückweg `← zurück zu #04-multivariate-daten`. Die Legende in
`#willkommen-&-regeln` nennt die Ausnahme, die übrigen 109 Nachrichten behalten
ihre drei Seiten.

Seit 26.11.2026 tragen die Kapitel **Unterseiten**: `03-gestalt-farben`, `04-diagrammtypen`,
`05-filterzustaende`, `06-graph-layouts`, `07-baum-layouts`, `08-zeit-diagramme`,
`02-tufte-bilder` und `05-interaktionsvokabular`, jede
mit einer schematischen Bildtafel und einer Merkpunkt-Nachricht; `04-multivariate-daten`
hat zwei Unterseiten. `buildSubChannels()` erzeugt die eingerückten Einträge aus
`data-parent`, damit ein Kapitel beliebig viele tragen kann. Der Pager reagiert auf
horizontalen Wisch (Trackpad, Magic Mouse), ohne dass die Maustaste gehalten werden muss;
über einer breiten Grafik scrollt zuerst die Grafik selbst, geblättert wird erst am Rand,
und der Zähler fällt nach 160 ms Pause zurück; vertikales Scrollen bleibt unberührt. Die
Seite hat damit 27 Kanäle und neun Unterseiten. Seit 26.11.2026 filtert die Profilauswahl in
der immer sichtbaren Filterleiste — auch unter 1180 px, wo die Mitgliederliste ausgeblendet
ist. Ein Klick oder die Auswahl zeigt in allen Kanälen nur die Nachrichten dieses Profils,
der Balken nennt Treffer und Gesamtzahl, „Filter aufheben“ bleibt sichtbar. Der Filter steht
in `localStorage` und in `?profil=…`; Kanal- und Unterseitenwechsel erhalten die Query,
direkte URLs mit Filter und `#unterseite` stellen beides wieder her. Kanäle ohne Treffer
bleiben sichtbar und anklickbar und nennen den aktiven Filter. Links zu einer Unterseite
(Rückweg und die Chips „Unterseiten“ im Kapitel) zeigen beim Überfahren die Zielstelle in
der gerade gelesenen Sprache — Deutsch oder Tiếng Việt; fehlt die VI-Fassung, erscheint ein
Hinweis. Die Vorschau ist ab 900 px und bei echtem Hover aktiv; darunter öffnet ein Tipp
direkt. Ein Klick springt in der aktuellen Sprache zum Ziel, im Deutschen auf den exakten
Anker. Alle 28 Links wurden in beiden Sprachen bei 1280 px und 390 px geprüft. Die neuen
Unterseiten `02-tufte-bilder` und `05-interaktionsvokabular` bringen die Tufte-Werkzeuge und
das Interaktionsvokabular nach Yi et al. 2007 als Bildtafel.

Die Freebuff-Vorschau (https://lernserver-108-tin-3-trang-4wz4jg-preview.freebuff.site,
Konto-Sync über D1) wird **nicht** vom gh-pages-Workflow versorgt. Seit 25.11.2026 baut
`bash Wissen_Informationsvisualisierung/_tools/freebuff-preview/build.sh` in einem Aufruf
`page.html` und `dist/worker.js` unter `_build/freebuff-preview/`, prüft die Marker und nennt
am Ende den Deploy-Aufruf (`sites_deploy`, Umgebung `preview`); die Quellen liegen versioniert
neben dem Skript statt nur im ignorierten `_build/`. Der Deploy selbst bleibt ein Sites-Aufruf:
`/healthz` 200 und `/` 302 zur Anmeldung zeigen nur, dass die Vorschau läuft, nicht welchen
Stand sie zeigt.
