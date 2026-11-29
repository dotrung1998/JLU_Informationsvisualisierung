---
titel: Entscheidungen
stand: 2026-11-23
---

# Entscheidungen

Nur ergänzen, nie rückwirkend umschreiben. Jede Zeile: Datum, Entscheidung, Grund,
verworfene Alternative.

## 2026-11-22 — Gedächtnis liegt im Projektordner, eigener Vault

**Entscheidung.** Der Kursordner `Vorlesung_mit_Übung_07-BDS-15__07-MDS-06__07-MDA-11_Informationsvisualisierung`
bekommt einen eigenen Obsidian-Vault `Wissen/` mit derselben Ordnung wie das
Schwesterprojekt `../Projektplanung`: `00 Start`, `10 Kurs`, `20 Vorlesungen`, `30 Gruppe`,
`40 Portfolio`, `50 Plan`, `90 Anhänge`, `_tools`. Die Quellen bleiben unverändert daneben
liegen.

**Grund.** Die Unterlagen kommen wöchentlich dazu (Folien, Übungsblätter, eigene Abgaben).
Ein zweiter Ort würde doppelt gepflegt und liefe auseinander. Die gleiche Ordnung macht die
beiden Kurse parallel lesbar: gleiche Dateinamen, gleiche Board-Konventionen, gleiche
Werkzeuge.

**Verworfen.** Eigene Struktur nur für diesen Kurs (zwei Gedächtnisformen, keine
Wiederverwendung der Skripte); Notion oder eine Tabelle als führender Ort (kein Bezug zu den
Dateien, zwei Stände).

## 2026-11-22 — Automatik und Werkzeuge aus dem Schwesterprojekt übernommen

**Entscheidung.** `ingest.py`, `board_sync.py`, `daily.sh`, `daily_guard.sh`,
`discord_notify.py` und `author_guard.py` sind Kopien der Skripte aus
`../Projektplanung`, angepasst nur an die Quellordner dieses Kurses. Der Ablauf bleibt:
einlesen → Abdeckung prüfen → Board und Fristenblock fortschreiben → Discord-Bericht.

**Grund.** Der Ablauf ist erprobt (dort seit dem 21.11. im Einsatz) und kursunabhängig: er
schreibt nur automatisch erzeugte Notizen, Anhänge und Statusblöcke. Eine Neuentwicklung
würde dieselben Fehler noch einmal machen.

**Verworfen.** Ein gemeinsames Repository für beide Kurse (die Abgaben und Fristen sind
getrennt, die Repositories bleiben getrennt); die Skripte nur zu verlinken (die Ordner
liegen in verschiedenen Repositories, ein Link würde beim Klonen brechen).

## 2026-11-22 — Kursmaterial nach `00_Materialien/`, Abgabeordner bleiben am Platz

**Entscheidung.** Die fünf PDFs und die Download-Liste liegen ab jetzt in
`00_Materialien/`. Die Ordner `Visual 3. Semester/`, `Prüfungsvorleistung/` und
`e-Portfolio/` bleiben unverändert am Projektort und werden als Abgabeordner eingelesen.

**Grund.** `00_Materialien/` ist im Schwesterprojekt der Ort für Kursmaterial; dort sucht
`ingest.py` zuerst. Die Abgabeordner haben ihre Namen aus dem Lernportal und werden von Hand
befüllt — sie umzubenennen würde die Ablage der Lehrenden und die eigene Gewohnheit
auseinanderbringen.

**Verworfen.** Alles in `00_Materialien/` verschieben (die Abgabeordner wären dann keine
Abgaben mehr); alles am Ort lassen (dann läge Kursmaterial neben eigenen Abgaben, und der
Ingest müsste raten, was was ist).

## 2026-11-22 — Nur belegte Termine im Fristenblock

**Entscheidung.** `_tools/fristen.json` enthält nur Termine, die in einem Dokument stehen:
Portfolio und Programmcode bis **31.03.2027**, Blockseminar **09./10.04.2027** (Handout
S. 1). Die Einstiegsseite (bis 25.10.2026) steht in der menschlichen Checkliste in
[[Status]] und in der Abgaben-Tabelle, nicht im automatischen Fristenblock. Termine für
Übungsabgaben, Präsentation und Gruppeneinteilung fehlen ganz, statt geschätzt zu werden.

**Grund.** Ein AUTO-Block, der jeden Tag „überfällig seit 28 Tagen“ für eine längst
abgegebene Seite zeigt, verliert seine Warnfunktion. Für die Übungen nennt kein Dokument ein
Datum: das Übungsblatt sagt nur „Abgabe alle 2 Wochen“, das Handout „Bearbeitungszeit
2 Wochen“. Eine erfundene Frist wäre schlimmer als eine Lücke.

**Verworfen.** Alle Termine schätzen (Rhythmus „alle 2 Wochen“ ab Vorlesungsbeginn);
Einstiegsseite im AUTO-Block lassen (Dauerwarnung ohne Bedeutung).

## 2026-11-22 — GitHub Actions ist der Scheduler, kein launchd-Job

**Entscheidung.** Der geplante Tageslauf läuft ausschließlich auf GitHub Actions
(`.github/workflows/tageslauf.yml`, 08:00 Europe/Berlin). Der LaunchAgent liegt nur als
Datei `_tools/com.infovis.daily.plist` bei und wird **nicht** installiert.

**Grund.** Wie im Schwesterprojekt: zwei Scheduler am selben Tag erzeugen zwei
Discord-Berichte und konkurrierende Commits. Actions läuft auch, wenn der Mac aus ist.

**Verworfen.** launchd zusätzlich installieren (doppelte Berichte); nur lokal laufen
(kein Bericht bei geschlossenem Rechner).

## 2026-11-22 — Discord: eigener Webhook mit Rückfall auf den vorhandenen

**Entscheidung.** `discord_notify.py` liest zuerst `$DISCORD_WEBHOOK`, dann
`~/.config/informationsvisualisierung/discord-webhook`, zuletzt den vorhandenen Webhook
unter `~/.config/projektplanung/discord-webhook`. Im Repository liegt nur das Secret
`DISCORD_WEBHOOK`.

**Grund.** Der vorhandene Webhook funktioniert sofort; ein eigener Kanal für diesen Kurs
kann später ohne Codeänderung nachgezogen werden. Der Webhook selbst bleibt außerhalb des
Vaults und außerhalb des Repos.

**Verworfen.** Den Webhook in eine Datei im Projekt schreiben (Geheimnis im Repository);
einen neuen Kanal erzwingen, bevor einer existiert (der Bericht würde ausfallen).

## 2026-11-22 — Material wird wörtlich kopiert, Inhalt nicht geglättet

**Entscheidung.** `ingest.py` legt von jeder Quelle eine `(Quelle)`-Notiz mit dem
extrahierten Text an und kopiert die Datei nach `90 Anhänge/`. Handschriftliche Notizen
enthalten nur Einordnung, keine Korrektur der Quelle. Widersprüche zwischen Dokumenten
werden als Widerspruch notiert, nicht aufgelöst.

**Grund.** Die Prüfungsordnung und die Lehrenden sind die Quelle, nicht dieser Vault. Die
Regel „keine Zahl ohne Beleg“ verlangt, dass beide Fassungen sichtbar bleiben.

**Verworfen.** Widersprüche stillschweigend zu einer Fassung zusammenziehen (Belegstelle
wäre nicht mehr nachvollziehbar); Quellen nur verlinken (die Dateien würden beim Aufräumen
des Download-Ordners verloren gehen).

## 2026-11-22 — Vault-Ordner heißt `Wissen_Informationsvisualisierung/`

**Entscheidung.** Der Obsidian-Vault liegt ab jetzt in
`Wissen_Informationsvisualisierung/` statt in `Wissen/`. Alle Pfade im Repository wurden
mitgezogen: `AGENTS.md`, `.gitignore`, die Git-Hooks in `.githooks/`, die Workflows in
`.github/workflows/`, `README.md` im Vault sowie die Aufruf- und Hinweistexte in
`ingest.py`, `board_sync.py`, `author_guard.py`, `discord_notify.py` und
`com.infovis.daily.plist`. Die Skripte selbst bleiben ortsunabhängig, weil sie ihren
Wurzelordner aus `Path(__file__)` ableiten. Der ältere Eintrag oben bleibt wörtlich stehen;
sein Pfad `Wissen/` gilt nicht mehr.

**Grund.** Vorgabe der bearbeitenden Person in der Sitzung vom 22.11.2026: der Ordnername
soll den Kurs tragen, damit der Vault beim Arbeiten neben anderen Vaults eindeutig
zuzuordnen ist.

**Verworfen.** Den alten Ordnernamen behalten und nur in den Notizen umbenennen (die
Dateipfade würden auseinanderlaufen); eine zweite Kopie oder einen Symlink anlegen (zwei
Stände, die gepflegt werden müssten).

## 2026-11-23 — Commit-Sperre prüft Trailer und Bot-/Werkzeugnamen

**Entscheidung.** `author_guard.py` ist die einzige Quelle der Regeln und prüft jede
Commit-Nachricht auf Co-Authored-By- und verwandte Trailer-Zeilen (`generated with/by`,
`assisted by`, `AI-assisted`, `made with`, `powered by`), auf Bot- und Werkzeugnamen
(`codebuff`, `buffy`, `claude`, `anthropic`, `chatgpt`, `openai`, `copilot`, `codex`,
`aider`), auf `[bot]`, auf `noreply@anthropic.com` bzw. `noreply@openai.com` und auf das
Roboter-Emoji. Der Hook `.githooks/commit-msg` ruft das Skript mit `--message-file` und
`--config` auf und bricht den Commit bei einem Treffer mit Exit-Code 1 ab; derselbe Aufruf
prüft die Commits im Workflow `author-guard.yml`.

**Grund.** Die Regel „keine Bot- oder Werkzeug-Attribution in Commits“ aus `AGENTS.md` war
bisher nur eine Absprache. Der Hook macht sie lokal durchsetzbar, der Workflow deckt
Commits ab, die am Hook vorbei entstehen. Das einzelne Wort „Bot“ bleibt erlaubt, weil
`discord_notify.py` einen Discord-Bot anspricht und Commit-Texte dazu sonst fälschlich
scheitern würden.

**Verworfen.** Die Regeln zusätzlich im Hook duplizieren (zwei Listen, die auseinanderlaufen);
nur den Workflow prüfen (der Commit wäre schon geschrieben); jedes Vorkommen von „bot“
sperren (false positives beim Discord-Bot).

## 2026-11-23 — Einstiegsseite gilt als abgegeben, PDF mit `tectonic` gesetzt

**Entscheidung.** Die Einstiegsseite gilt als am 25.10.2026 über Stud.IP eingereicht. Beleg
ist die Angabe der einreichenden Person in der Sitzung vom 23.11.2026; eine Quittung aus
Stud.IP liegt nicht im Projekt. Aus `Do_Trung_8229831_Einstiegsseite.tex` wurde mit
`tectonic` eine PDF erzeugt und neben der Quelle abgelegt
(`Visual 3. Semester/Do_Trung_8229831_Einstiegsseite.pdf`).

**Grund.** Die Frage „abgegeben oder nicht“ stand seit dem 22.11. als offene Entscheidung
und blockierte die Planung der Pflichtseite 2. Die Person hat sie beantwortet; ohne diese
Festlegung beginnt jede Sitzung mit derselben Rückfrage. Die PDF war die letzte fehlende
Datei zu einer bereits abgegebenen Seite und wird für das 1:1-Übernehmen ins Portfolio
gebraucht. `tectonic` ist lokal installiert und kompiliert die Datei mit beiden Fotos ohne
Nacharbeit. Geprüft: eine Seite A4, beide Fotos eingebettet, kein Platzhalter, Wortzahlzeile
„119/120“.

**Verworfen.** Auf die Stud.IP-Quittung warten und die Seite weiter als unbestätigt führen
(blockiert die Planung ohne Erkenntnisgewinn); die PDF über texpage.com setzen (kein lokaler
Beleg, zusätzlicher Arbeitsschritt); die `.tex` vor dem Setzen noch glätten (verletzt die
Vorgabe „unverändert 1:1“).

## 2026-11-23 — Literales „ß“ in `.tex` durch `\ss{}` ersetzen

**Entscheidung.** In eigenen `.tex`-Dateien wird kein literales „ß“ mehr geschrieben,
sondern `\ss{}`. Die Regel steht in [[Schreibregeln für .tex-Abgaben]].

**Grund.** `tectonic` (XeTeX mit `inputenc` und `T1`) setzt das Zeichen in jedem Schnitt als
zwei Großbuchstaben „SS“: „größer“ wurde zu „größSer“. Ein Minimalbeispiel mit demselben
Präambel wie die Abgaben zeigt den Fehler für aufrechten, kursiven, fetten und kleinen Satz
und zeigt gleichzeitig, dass `\ss{}` richtig gesetzt wird. Die Schreibregeln empfehlen
`tectonic` namentlich, deshalb ist das kein Einzelfall, sondern betrifft jede künftige Datei.

**Verworfen.** Auf pdfLaTeX (texpage.com) für die Arbeitsfassungen umstellen (kein lokaler
Lauf, jeder Zwischenstand wäre ein Upload); `fontspec` mit einer Systemschrift laden (die
Schreibregeln schließen `fontspec` in der Abgabedatei aus, und die Vorschau soll dieselbe
Kette nutzen wie die Abgabe); das ß umschreiben („groesser“ wäre eine falsche Schreibweise
im abgegebenen Text).

## 2026-11-23 — U02 als Übungsaufgabe vorbereitet, Variante A

**Entscheidung.** Für die Prüfungsvorleistung wird **U02 „Eine Übertreibung messen und
beheben“** in **Variante A** vorbereitet (Werte 50 und 60, Basis 40, Piktogrammfaktor 1,2).
Der Entwurf liegt als `U02_Lie_Factor_Entwurf.tex` und `.pdf` in `Prüfungsvorleistung/`
([[U02 Lie Factor]]). Nichts ist abgegeben, die Wahl ist noch bestätigbar.

**Grund.** Die Aufgabe braucht nur zwei Wertepaare und eine korrigierte Fassung, deckt aber
alle drei Bewertungskriterien des Übungsblatts in einem Zug ab: Die abgeschnittene Basis und
die Flächenskalierung sind zwei verschiedene Fehlerbilder, der Lie Factor beziffert beide,
und Fassung C zeigt die Korrektur. Die Zahlen sind mit dem Übungsblatt belegt, die
Begründung stützt sich auf Kapitel 2 der Vorlesung.

**Verworfen.** U05 „Treffer sichtbar machen“ (näher an der eigenen Bibliotheksskizze, aber
mehr Zeichenarbeit und eine Präattentiv-Diskussion ohne belastbaren Messwert); U09
(Fehlerbalken, mehr Rechnung bei gleicher Vortragszeit); eine Aufgabe aus Kapitel 1 ohne
Bezug zu den Kriterien aus Kapitel 2 und 3.

## 2026-11-23 — Variante A bleibt, KI-Offenlegung erweitert

**Entscheidung.** U02 bleibt bei **Variante A** (50 und 60, Basis 40, Piktogrammfaktor 1,2),
kein Wechsel auf B. Die Fußnote des Entwurfs nennt seit demselben Tag drei Arbeitsschritte
als KI-gestützt: Rechnung, Formulierung der Begründung und LaTeX-/TikZ-Code; die
Verantwortung für die Richtigkeit bleibt bei der einreichenden Person.

**Grund.** Die Person hat Variante A bestätigt. Die alte Fußnote deckte nur den Satz ab,
obwohl Rechnung und Begründung ebenfalls mit dem Assistenten entstanden sind. Das Handout
verlangt die Kennzeichnung der Arbeitsschritte, nicht nur des Codes.

**Verworfen.** Wechsel auf Variante B (Lie Factor 8,00 statt 5,00, aber eine neue Zeichnung
und kein zusätzlicher Erkenntnisgewinn für den Vortrag); die Fußnote im alten Wortlaut
lassen (unvollständige Offenlegung).

## 2026-11-24 — Discord-Bericht trägt die Aufgaben selbst, Kopiervorlage in einem Block

**Entscheidung.** `discord_notify.py` sendet zwei Nachrichten je Lauf.

1. **Bericht.** Kopf mit Zählern (Karten erledigt/offen/in Arbeit, Fristen bis sieben Tage,
   Quellen) und Warnungen (überfällig, Quelle ohne Abdeckung, Ordner ohne Frist); alle
   Fristen aus `fristen.json` mit Datum, Abstand und Zuständigkeit; jede offene Board-Karte
   aus `To Do` und `Doing` mit Kennung, Titel, Tag, Frist, Belegstand, Kurzbeschreibung und
   Zielnotiz; die Abschnitte „Nächste Aktion“ und „Zu klären“ aus [[Status]]; die offenen
   Punkte aus [[Offene Entscheidungen]] mit dem, was sie blockieren; der Quellenstand des
   letzten Laufs.
2. **Kopiervorlage.** Alle Aufgaben als `- [ ]`-Zeilen — Fristen, offene Karten, nächste
   Schritte, offene Fragen, Abgabeordner — in **genau einem** Code-Block. Ein Klick auf das
   Kopiersymbol kopiert den vollständigen Text.

**Grund.** Vorgabe der bearbeitenden Person in der Sitzung vom 24.11.2026: der Bericht soll
so ausführlich sein, dass die Arbeit allein aus Discord erledigt werden kann, und alles
Kopierbare soll in einem Block stehen. Discord begrenzt `content` plus Embeds gemeinsam auf
6000 Zeichen; Bericht (3927) und Kopiervorlage (4032) passen deshalb nur als zwei Nachrichten
vollständig hinein. Die Kopiervorlage bliebe in einer Nachricht bei rund 4000 Zeichen
abgeschnitten. Alle Angaben stammen unverändert aus `fristen.json`, [[Board]], [[Status]],
[[Offene Entscheidungen]] und `abdeckung.json`; fehlt eine Angabe, bleibt die Lücke stehen.

**Verworfen.** Eine einzige Nachricht (die Kopiervorlage würde am Zeichenlimit abgeschnitten,
zuletzt fiel der Abschnitt „Belege/Ordner“ weg); mehrere kleine Code-Blöcke je Abschnitt
(mehrere Kopierknöpfe statt einem); die Kopiervorlage auf eine Kurzfassung kürzen (dann
fehlen in Discord genau die Angaben, die die Nachricht ersetzt).

**Nebenfolge.** Die Datei weicht damit bewusst von der Kopie im Schwesterprojekt ab
(Entscheidung vom 22.11.2026: Werkzeuge gleich halten). Der Bericht dort bleibt unverändert,
bis er dort ebenfalls gebraucht wird.

## 2026-11-24 — Lernserver als eine HTML-Datei in `00 Start/`

**Entscheidung.** Der Stoff liegt zusätzlich als interaktive Lernfassung in
`Wissen_Informationsvisualisierung/00 Start/lernserver.html`: 17 Kanäle in der Form eines
Discord-Servers, 108 Nachrichten, Suche über alle Kanäle (Strg K), Merkliste, Lernstand,
20-Fragen-Quiz, Lie-Factor-Rechner, Filter-Explorer für Räume K–P, Farb- und
Histogramm-Demo. Inhalte aus Gesamtfolien (18.11.2026), Übungsblatt (15.11.2026), Handout
und Arbeitsfassung Kapitel 5 (19.11.2026); jede inhaltliche Nachricht nennt ihre Quelle.
Widersprüche (3–6 gegen 5–10 Minuten, Kapitel 5 Interaktion gegen Graphen) bleiben
markiert. Eine einzelne Datei ohne externe Bibliotheken, ohne Build und ohne Server.

**Grund.** Der Stoff liegt über 320 Folien und 17 Übungsseiten verstreut; zum Nachschlagen
vor dem U02-Vortrag und für den Gruppenteil braucht es eine durchsuchbare Fassung mit
Quellenangabe. Eine einzelne HTML-Datei läuft offline im Browser und bleibt neben
`dashboard.html`, das weiterhin nur Fristen, Checkliste und Wortzähler führt.

**Verworfen.** `dashboard.html` erweitern (mischt Fristen-Cockpit und Stoff, macht beide
unübersichtlich); nur Markdown-Notizen im Vault (keine Suche, keine Interaktion); Wiki oder
Notion (zweiter Ort neben dem Vault, kein Bezug zu den Dateien).

## 2026-11-24 — Lernserver: Spoiler per Tastatur, Bibliotheksvergleich ergänzt

**Entscheidung.** `lernserver.html` öffnet Spoiler zusätzlich mit Enter und Leertaste
(eigener `keydown`-Handler). Die Bibliotheksnachricht in Kapitel 2 nennt den Unterschied
zwischen Mittwoch (96) und Freitag (62) um 16:00 ausdrücklich: 34 Plätze, gültig für diesen
Zeitpunkt.

**Grund.** Die Prüfung des Blobs aus `origin/main` zeigte zwei Lücken: Der Spoiler war mit
`tabindex="0"` fokussierbar, ließ sich aber nur per Klick öffnen; die Kapitel-2-Notiz nennt
den 34-Plätze-Vergleich, die Nachricht zeigte nur die Tabelle. Beides ist ohne neue Quelle
behebbar (96 − 62 = 34).

**Verworfen.** Spoiler als `<button>` umbauen (größerer Eingriff in Textfluss und Layout);
den 34-Plätze-Satz weglassen (dann fehlt der im Quellenstand notierte Vergleich).
## 2026-11-25 — `sync_pull.sh` statt Pull in `daily.sh`

**Entscheidung.** Ein eigenes Skript `Wissen_Informationsvisualisierung/_tools/sync_pull.sh`
bringt den Arbeitsstand am Sitzungsbeginn auf `main`: `git fetch origin main`, danach
`git merge --ff-only FETCH_HEAD`. Es committet, pusht und stasht nichts. Ein unsauberes
Arbeitsverzeichnis bricht mit Exit 2 ab, eigene Commits daneben mit Exit 4. `--no-fetch`
vergleicht gegen einen bereits geholten Stand (Cloud-Workspace: Fetch über die
Git-Integration). `daily.sh` bleibt unverändert.

**Grund.** Der Cloud-Workspace arbeitet in einem eigenen Klon und sieht einen Push auf
`main` erst nach einem Fetch; ohne den Schritt wird auf einem alten Stand gelesen und
geschrieben. Der Vergleich läuft über `FETCH_HEAD`, weil dieses Repository beim Fetch kein
`origin/main`-Ref schreibt (geprüft am 25.11.2026: `git fetch origin main` lässt `origin/main`
fehlen und schreibt nur `FETCH_HEAD`).

**Verworfen.** Den Pull in `daily.sh` einbauen (der Lauf startet in GitHub Actions auf einem
losen HEAD aus `actions/checkout`; ein Merge dort bricht den Tageslauf ab, auf dem Mac würde
er ohne Zutun der Person mergen); `git pull` ohne `--ff-only` (könnte einen eigenen Stand
zusammenführen, statt ihn zu melden); automatisches Stashen (versteckt unfertige Arbeit).

## 2026-11-25 — Lernserver: jede Nachricht als drei wischbare Seiten

**Entscheidung.** Jede der 108 Nachrichten in `lernserver.html` ist jetzt ein horizontal
wischbares Blatt mit drei Seiten: Seite 1 der unveränderte deutsche Text, Seite 2 eine
schematische Zeichnung mit vietnamesischen Beschriftungen, Seite 3 eine vietnamesische
Übersetzung. Die Übersetzungen liegen als JSON-Block `#viData` in derselben Datei; die
Zeichnung entsteht aus den Stichpunkten der jeweiligen Übersetzung (Motive: Ablauf, Balken,
Farbskala, Netz, Baum, Zeitachse, Filter, Dokument). Bedienung: Tabs 1–3, Wischen,
Pfeiltasten. Weiterhin eine Datei, keine Bibliothek, kein Build.

**Grund.** Die Person lernt den Stoff auf Deutsch, braucht zum Verstehen aber die
vietnamesische Fassung und eine Zeichnung. Die Reihenfolge ist bewusst: erst der Originaltext
mit Quellenangabe, dann die bildliche Zusammenfassung, dann die Übersetzung.

**Grenze.** Die Übersetzungen sind gerafft (sinngemäß vollständig, Zahlen und Quellen
unverändert), keine wörtliche Satz-für-Satz-Übertragung; das steht auch auf jeder Seite 3.
Die Zeichnungen sind Schemata aus den Stichpunkten, keine neu gezeichneten Kursfolien.

**Verworfen.** 108 handgezeichnete Einzelbilder (nicht belegbar, nicht wartbar); eine zweite
HTML-Datei je Sprache (bricht die Ein-Datei-Regel); automatische Übersetzung im Browser
(kein Netz, keine Bibliothek).

## 2026-11-25 — Lernserver: Zeichnung je Nachricht, Lesehäkchen zurücksetzbar

**Entscheidung.** Seite 2 wird nicht mehr aus einem festen Motiv je Kanal gebaut. Der
Zeichner liest die deutsche Nachricht selbst — Tabelle, Formel/Code, geordnete Liste,
Datumsangaben, Prozentwerte sowie Farb-, Graphen-, Baum- und Filterbegriffe — und wählt
daraus das Motiv. Die Beschriftungen kommen aus derselben Stelle der vietnamesischen
Übersetzung: Tabellen zeigen die echten Werte, Formeln den Originaltext, die Zeitachse die
echten Daten, Karten die Stichpunkte der Nachricht. Das grüne Lesehäkchen im Kanalbaum ist
jetzt ein Knopf und macht das Kapitel per Klick wieder ungelesen.

**Grund.** Vorher lief die Motivwahl nach dem Auslagern des deutschen Blattes und fand keinen
Inhalt mehr; deshalb bekamen alle Nachrichten eines Kanals dasselbe Bild. Die Person braucht
aber je Nachricht die passende Skizze, nicht elfmal dieselbe.

**Grenze.** Schemata, keine neu gezeichneten Kursfolien; Zahlen und Quellen nur aus der
Nachricht. Wo weder Tabelle noch Formel, Liste oder Datum vorliegen, bleibt eine Karte mit
den Stichpunkten.

**Verworfen.** Ein festes Motiv je Kanal (führt zur Wiederholung); handgezeichnete 108
Einzelbilder (nicht wartbar); automatische Übersetzung im Browser (kein Netz).

## 2026-11-25 — Lernserver: Seite 2 auf dem Telefon lesbar

**Entscheidung.** Die Zeichnung auf Seite 2 ist jetzt ein responsives HTML-Raster statt eines
SVG mit fester 700-px-Breite. Karten, Schritte, Tabellen, Formeln, Zeitachse, Farbskala,
Netz, Baum, Filter, Vergleich und Balken nutzen die Schriftgröße der Seite (13,5–15 px). Auf
schmalen Geräten stapeln die Karten einspaltig, Tabellen werden zu Zeilenkarten mit
Beschriftung, Zeitachse und Filter stehen untereinander. Die doppelte Stichpunktliste unter
dem Bild entfällt bei Motiven, die die Punkte schon im Bild zeigen; sie bleibt nur bei
Tabelle und Formel.

**Grund.** Auf einem iPhone wurde die 700-px-Zeichnung auf etwa 260–320 px verkleinert;
14-px-Beschriftungen erschienen dann mit 5–7 px. Die Person konnte die Zeichnung nicht lesen,
obwohl der Inhalt stimmte.

**Grenze.** Weiterhin Schemata aus dem Inhalt der Nachricht, keine neu gezeichneten
Kursfolien; Zahlen und Quellen nur aus der Nachricht. Die Farbrampen der Farbskala sind
illustrativ, die Beschriftungen kommen aus der Nachricht.

**Verworfen.** SVG-Schrift künstlich vergrößern (Beschriftungen brechen aus den Kästen),
eine zweite mobile SVG-Variante (doppelte Pflege), Zoom-Zwang auf dem Telefon.


## 2026-11-25 — Lernserver: eigener Graph je Nachricht statt Textkarte

**Entscheidung.** Seite 2 zeigt für jede der 108 Nachrichten einen eigenen Graphen. Eine
kleine SVG-Engine im selben HTML zeichnet 21 Motivtypen: Balken (auch logarithmisch und mit
abgeschnittener Achse), Rangliste, gruppierte Balken, Linie, Scatter, Heatmap/Matrix,
Netzwerk, Baum, Treemap, Ablauf, Zeitachse, Donut, Kästchenraster, Histogramm, Boxplot,
Fehlerbalken, Parallelkoordinaten, Farbmuster, Fortschritt und Minard-Band. Die Daten kommen
aus der jeweiligen Nachricht (K–P, Bibliothekszeiten, U02, U08–U12, Portfolio-Grenzen,
Fristen); begriffliche Nachrichten bekommen ein Netz, einen Baum oder einen Ablauf ohne
erfundene Zahlen. Jede Nachricht hat einen eigenen Graphentitel; 108 von 108 sind belegt.
Die alte Stichpunktkarte ist nur noch ein eingeklappter Hinweis unter dem Graphen, damit der
Graph die Aussage trägt und Text zweitrangig bleibt.

**Grund.** Die Person hat die bisherige Seite 2 als Textkarten wahrgenommen; verlangt war ein
Graph pro Nachricht, der zeigt, was der Stoff ausdrücken will.

**Grenze.** Schemata aus dem Inhalt, keine neu gezeichneten Kursfolien. Wo die Nachricht keine
Zahlen nennt, behauptet der Graph keine; er ordnet Begriffe. Geprüft bei 390 px: 108 Graphen,
kein Textüberlauf, kein horizontaler Überlauf, Wischen und Tabs funktionieren.

**Verworfen.** 108 handgezeichnete Einzelbilder (nicht wartbar); ein Diagramm je Kanal
(Wiederholung); externe Chart-Bibliothek (Seite soll ohne Netz und ohne CDN laufen).

## 2026-11-25 — Lernserver: Kanalbaum auf dem Telefon wieder schließbar

**Entscheidung.** In der schmalen Ansicht hat der Kanalbaum jetzt drei Wege zum Schließen:
ein X im Kopf, ein dunkler Hintergrund über dem Chat und die Escape-Taste. Der Burger trägt
`aria-expanded`; ein Kanalwechsel schließt den Baum ebenfalls.

**Grund.** Bisher ließ sich das eingeschobene Panel auf dem Telefon nur durch Neuladen oder
Kanalwechsel schließen; es blieb über dem Chat liegen.

**Grenze.** Nur unter 900 px sichtbar; auf dem Desktop bleibt der Baum fest eingebaut.

**Verworfen.** Zweiter Burger im Chat (doppelte Bedeutung); Schließen nur per Wischgeste
(nicht auffindbar).

## 2026-11-25 — gh-pages wird aus main automatisch fortgeschrieben

**Entscheidung.** `.github/workflows/gh-pages-lernserver.yml` reagiert auf Änderungen an
`lernserver.html` auf `main` und auf manuellen Start. Der Lauf kopiert die Datei als
`index.html` in die Wurzel von `gh-pages`, committet nur bei Unterschied und pusht. Autor ist
Trung Do, die Nachricht ist deutsch und ohne Bot-Trailer.

**Grund.** Die öffentliche GitHub-Pages-Fassung soll nicht veralten, wenn die Quelldatei auf
`main` weitergebaut wird.

**Grenze.** Der Workflow ersetzt keine Prüfung der Seite; er veröffentlicht nur die Datei.
Der erste Lauf nach dieser Sitzung ist zugleich der Test des Workflows.

**Verworfen.** Zweig `gh-pages` von Hand pflegen (veraltet); Pages aus `main/docs` bauen
(langer Pfad); Force-Push (unnötig und riskant).

## 2026-11-25 — Lernserver: U09-Rechenweg offengelegt und Changelog eingeführt

**Entscheidung.** Die U09-Nachricht (`#msg-u09`) trägt auf Seite 1 und 3 einen Rechenweg in
vier Schritten — `SE = s/√n`, Freiheitsgrade und t-Wert, `KI = x̄ ± t · SE`, Intervallgrenzen —
und eine Begründung, warum beide Balken gleich hoch sitzen. Die Bildunterschrift des
Fehlerbalken-Graphen nennt dieselben Grenzen. `#lernfortschritt` hat einen Block „Changelog“;
jeder Eintrag hat den Knopf „hin“, der wie die Merkliste den Kanal öffnet, zur Nachricht
scrollt und sie kurz hervorhebt. Ziele sind feste Anker (`#msg-u09`, `#msg-quiz`,
`#msg-seiten`), nicht Nachrichtenindizes.

**Grund.** Aus der Tabelle allein war die Herkunft der Zahlen nicht ablesbar; die Frage
„warum sieht der Graph so aus“ blieb offen. Der Changelog macht Änderungen am Lernserver
auffindbar, ohne die Nachrichtentexte mit Versionshinweisen zu belasten.

**Grenze.** Der Changelog ist eine kurze, von Hand gepflegte Liste; er ersetzt kein
Änderungsprotokoll und wird nicht aus den Commits erzeugt. Die Anker müssen beim Umbau der
Kanäle mitgezogen werden.

**Verworfen.** Änderungshinweise direkt in die betroffenen Nachrichten schreiben (veraltet
schnell, stört den Lesefluss); Changelog aus `git log` erzeugen (Commit-Texte sind keine
Leserfassung); eigener Kanal `#changelog` (ein weiterer Kanal für drei Zeilen).

## 2026-11-25 — Changelog wird eigener Kanal unter Werkzeuge

**Entscheidung.** Der Changelog ist kein Block in `#lernfortschritt` mehr, sondern ein eigener
Kanal `#changelog` in der Gruppe Werkzeuge (`data-slug="changelog"`) mit derselben
Eintragsliste und denselben „hin“-Knöpfen. Die Kanalzahl im Willkommenskanal ist von 17 auf 18
fortgeschrieben, samt der beiden vietnamesischen Graphen, die Kanäle zählen (Balken und
Treemap); die Werkzeugliste in „Bedienung“ nennt `#changelog`.

**Grund.** Werkzeuge gehören in die Werkzeugliste. `#lernfortschritt` bleibt damit auf Stand,
Merkliste und Zurücksetzen beschränkt; der Changelog ist ein Nachschlageort, kein Fortschritt.

**Grenze.** Ein Kanal mehr in der Werkzeuggruppe; die Einträge bleiben handgepflegt und die
Anker (`#msg-u09`, `#msg-quiz`, `#msg-seiten`) müssen beim Umbau mitgezogen werden.

**Verworfen.** Block in `#lernfortschritt` (Fassung vom selben Tag, jetzt ersetzt); eigener
Kanal in der Prüfungsgruppe (falscher Ort); Einträge aus `git log` erzeugen (keine
Leserfassung).

## 2026-11-25 — Freebuff-Vorschau über ein versioniertes Build-Skript

**Entscheidung.** Der Bau der Freebuff-Vorschau ist ein Skript im Repository:
`Wissen_Informationsvisualisierung/_tools/freebuff-preview/build.sh` patcht die Seite, bündelt
`dist/worker.js` und prüft das Ergebnis; `build_page.py`, `worker.js`, `deploy.json` und
`package*.json` liegen versioniert daneben, die Ausgabe bleibt in `_build/freebuff-preview/`.
Das Ausliefern (`sites_deploy`, Umgebung `preview`) bleibt ein Sites-Aufruf, den das Skript
am Ende ausgibt.

**Grund.** Die Vorschau blieb am 25.11. zweimal auf dem alten Stand, weil die Baukette nur
unter dem ignorierten `_build/` lag und von Hand nachgezogen werden musste. Mit versionierten
Quellen und einem Aufruf ist der Build reproduzierbar (`npm ci` aus dem Lockfile) und nicht
mehr an eine Sitzung gebunden.

**Grenze.** Das Skript deployt nicht selbst — die Sites-Schnittstelle ist kein Shell-Befehl —,
und es ersetzt den gh-pages-Workflow nicht. Ein unveränderter Quellstand erspart nur den
Build, nicht die Prüfung, ob das letzte Deploy geklappt hat.

**Verworfen.** Baukette weiter in `_build/` lassen und in `Status.md` beschreiben (genau das
war die Fehlerquelle); Build in GitHub Actions (kein Weg zu den Sites-Zugangsdaten); Deploy
per Wrangler CLI (die Vorschau ist eine Sites-Deployment mit verwalteten Bindings, kein
eigener Cloudflare-Account).

## 2026-11-25 — Clutter-Beispiele als einseitiger Ergänzungskanal

**Entscheidung.** Die sechs Techniken der Clutter-Reduktion aus Kapitel 4 bekommen einen
eigenen Ergänzungskanal `#04-clutter-beispiele` mit sechs schematischen Vorher/Nachher-Bildern
(SVG, ohne externe Assets). Die Artikel tragen `data-nopager`; `buildPagers()` lässt sie
deshalb einseitig. Die sechs Punkte im Kapitelkanal verweisen auf das jeweilige Beispiel und,
wo vorhanden, auf die ausführlichere Stelle (parallele Koordinaten, Daten-Transformation,
Rank-by-Feature, Filter in Kapitel 5). Der bestehende Kanal `#changelog` bekommt einen
Eintrag; `CHANGELOG.md` hält die Langfassung.

**Grund.** Die Folie nennt die Techniken nur als Stichworte; der Lernserver erklärt sie nicht
später. Ohne Beispiel bleibt „Magic Lens“ oder „konstante Informationsdichte“ eine Vokabel.
Die drei Seiten je Nachricht sind für Text, Graphen und Übersetzung gebaut — bei einer
Galerie würden Seite 2 und 3 den Inhalt duplizieren. Ein einseitiger Kanal hält die sechs
Bilder zusammen und lässt die 108 bestehenden Nachrichten unangetastet. Eine kurze
vietnamesische Zusammenfassung am Ende des Kanals reicht für die Orientierung; die
Bildunterschriften bleiben deutsch, weil die Begriffe so im Portfolio stehen.

**Grenze.** Der Galeriekanal hat keinen Pager und keine sechs Einzelübersetzungen; die
Bilder sind schematisch und als solche gekennzeichnet, keine Messdaten. `data-nopager` ist
eine Ausnahme, kein neues Muster für alle Nachrichten.

**Verworfen.** Sechs Nachrichten mit je drei Seiten (Seite 2 würde einen generischen Graphen
zeigen, Seite 3 eine Übersetzung ohne eigenen Nutzen); die Bilder in die bestehende
Kapitelnachricht einfügen (sprengt die Nachricht und vermischt Begriff und Anschauung);
externe Bilddateien oder generierte Fotos (keine Belegstelle, größere Abhängigkeit, weniger
präzise).

## 2026-11-26 — Clutter-Beispiele: Unterkanal, zwei Seiten, Rückweg

**Entscheidung.** `#04-clutter-beispiele` bleibt ein eigener Kanal, steht aber im Kanalbaum
eingerückt unter `#04-multivariate-daten` (Klasse `chan sub`, `data-chapter="none"`). Jede
der sechs Beispielnachrichten hat zwei wischbare Seiten — Deutsch und Tiếng Việt; die
Vorher/Nachher-Grafik bleibt auf Seite 1, die automatisch erzeugte Seite 2 entfällt
(`data-de-vi` statt `data-nopager`). Über dem Kanal und am Ende steht ein Rückweg
`← zurück zu #04-multivariate-daten`. Die abschließende Ghi-chú-Nachricht bleibt einseitig.

**Grund.** Der Kanal ist eine Ergänzung zu Kapitel 4, keine zehnte Vorlesung; auf derselben
Ebene wie die Kapitel las er sich wie ein eigener Stoffblock. Er war außerdem der einzige
Kanal ohne vietnamesische Seite und ohne Weg zurück ins Kapitel. Zwei statt drei Seiten,
weil die handgezeichnete Vorher/Nachher-Grafik schon auf Seite 1 steht und eine erzeugte
Seite 2 sie nur duplizieren würde.

**Grenze.** Seite 3 ist eine Zusammenfassung der Bildunterschriften, keine neue Quelle; die
Bilder bleiben schematisch. `data-chapter="none"` ist Absicht: der Unterkanal soll den
Lesefortschritt von Kapitel 4 nicht doppelt setzen und die Zählung bei neun Kapiteln lassen.

**Verworfen.** Drei Seiten je Nachricht wie in allen anderen Kanälen (Seite 2 hätte die
vorhandene Grafik verdoppelt); den Kanal ganz in Kapitel 4 aufgehen lassen (die Galerie
würde die Kapitelnachricht sprengen); `data-chapter="4"` am Unterkanal (hätte ihn als
Kapitel gezählt und das grüne Lesehäkchen doppelt gesetzt).

## 2026-11-26 — Ghi chú am Kanalende ebenfalls zweisprachig

**Entscheidung.** Die schließende Nachricht in `#04-clutter-beispiele` ist nicht mehr
einseitig: Sie hat Seite 1 auf Deutsch (Einordnung der sechs Techniken, Verweis auf parallele
Koordinaten und `#05-interaktion`, Rückweg) und Seite 3 als vietnamesische Fassung
(`data-de-vi`). Die Legende in `#willkommen-&-regeln` nennt die Ausnahme des Kanals jetzt
explizit: zwei statt drei Seiten.

**Grund.** Nach dem Einbau der zwei Seiten war die Ghi-chú-Nachricht die einzige Nachricht des
Kanals ohne Sprachumschaltung und las sich wie ein Rest aus der einseitigen Fassung. Seite 1
war außerdem nur vietnamesisch; ein deutscher Text passt zur Regel, dass die Fachinhalte
deutsch bleiben und Vietnamesisch die Übersetzung ist.

**Grenze.** Die Fazit-Seite fasst nur zusammen, was in den sechs Beispielen schon steht; sie
fügt keine Quelle hinzu. Der Kanal bleibt bei zwei statt drei Seiten.

**Verworfen.** Die Nachricht einseitig und vietnamesisch lassen (bricht die Sprachumschaltung
im Kanal); ihr eine erzeugte Seite 2 geben (ohne eigenen Inhalt, weil kein Bild vorhanden ist).

## 2026-11-26 — Unterseiten je Kapitel, Bildtafeln, Wisch-Geste

**Entscheidung.** Unterseiten sind eigene `section.channel` mit `data-parent`; die Klasse
`chan sub` wird nicht mehr von Hand im Kanalbaum gepflegt, sondern von `buildSubChannels()`
aus den Sektionen erzeugt. Ein Kapitel kann beliebig viele Unterseiten tragen (k04 führt
`04-clutter-beispiele` und `04-diagrammtypen`). Sechs Unterseiten kommen dazu:
`03-gestalt-farben`, `04-diagrammtypen`, `05-filterzustaende`, `06-graph-layouts`,
`07-baum-layouts`, `08-zeit-diagramme` — je eine schematische Bildtafel plus Merkpunkt-
Nachricht, mit zwei Seiten (Deutsch · Tiếng Việt). Der Pager hört zusätzlich auf
horizontales `wheel`: ein Wisch auf Trackpad oder Magic Mouse blättert eine Seite weiter,
ohne gehaltene Maustaste; vertikales Scrollen wird nicht abgefangen.

**Grund.** Die Mission ist Anschauung und Bedienbarkeit: Die Kapitel nennen viele Typen
(Gestaltgesetze, Farbskalen, Diagrammtypen, Filterzustände, Layouts, Zeitbilder), die im
Text erklärt, aber nicht gezeigt werden. Die Unterseiten halten diese Bilder beim Kapitel,
statt die Kapitelnachrichten zu sprengen. Die eingerückte Form macht sichtbar, dass es
Zusatzmaterial ist, nicht ein zehnter Stoffblock. Der Wheel-Weg ist die natürliche Geste
auf dem Trackpad und mit der Magic Mouse; der bisherige Pointer-Drag verlangte Halten und
Ziehen.

**Grenze.** Alle Bilder sind schematisch und als solche beschriftet; sie fügen keine
Messdaten und keine neuen Quellen hinzu. Die Unterseiten tragen `data-chapter="none"` und
zählen nicht in den Lesefortschritt. Zwei statt drei Seiten, weil die Bildtafel schon auf
Seite 1 steht. Der Wisch greift nur bei horizontalem Überwiegen (`|deltaX| > 1,2·|deltaY|`)
und mit 420 ms Sperre, damit ein langer Wisch nicht mehrere Seiten überspringt.

**Verworfen.** Die Unterseiten-Knöpfe im HTML duplizieren (zwei Pflegen für einen Eintrag);
alle Typen in die Kapitelnachrichten einfügen (sprengt sie und mischt Begriff und
Anschauung); `wheel` auf `document` abfangen (würde vertikales Scrollen und die
Browser-Geste stören); echte Fotos oder externe Bilddateien (keine Belegstelle, größere
Abhängigkeit, weniger präzise).

### 2026-11-26 — Wisch über einer breiten Grafik scrollt zuerst

**Entscheidung.** `scrollableX()` sucht im Pager den nächsten horizontal scrollbaren
Vorfahren mit `overflow-x: auto` oder `scroll`. Solange dieser nicht am Rand steht, bleibt
das Wheel-Ereignis unangetastet und die Grafik scrollt nativ; erst am Rand wird
`preventDefault()` gesetzt und die Seite geblättert. Der Akkumulator fällt nach 160 ms ohne
Wheel-Ereignis auf 0 zurück; die 420-ms-Sperre nach einem Seitenwechsel bleibt.

**Grund.** Auf dem Trackpad ist die horizontale Geste dieselbe für „Grafik ansehen“ und
„Nachricht blättern“. Ohne Vorrang gewinnt der Pager und die Grafik ist nicht erreichbar.
Die Pause verhindert, dass zwei getrennte Wische kurz hintereinander als ein langer Wisch
gezählt werden.

**Grenze.** Der Vorrang gilt nur bei horizontalem Überwiegen und nur für Container mit
`overflow-x: auto|scroll`; vertikales Scrollen und die Browser-Geste bleiben unberührt.
Am Rand blättert ein weiterer Wisch sofort — das ist gewollt.

**Verworfen.** Immer blättern und die Grafik nur per Ziehen scrollen (verlangt Halten);
die Grafik erst bei vollem Scrollweg freigeben (dann blättert ein Wisch am Rand nie, weil
der Rand nie ganz erreicht wird); den Zähler nie zurücksetzen (zwei kurze Wische zählen als
einer).

## 2026-11-26 — Profilfilter, Hover-Vorschau, Vorwärts-Links

**Entscheidung.** Die Mitgliederliste besteht aus `button.member` mit `data-filter`; ein Klick
setzt einen globalen Autorenfilter, der alle `section.channel` auf die Nachrichten dieses
Profils reduziert (`filtered-out`), den Zustand im Balken `#filterBar` nennt und Kanäle ohne
Treffer mit `no-match` abdunkelt. Der Filter wird nicht gespeichert. Links mit `data-target`
und `data-anchor` — Rückwege der Unterseiten und die von `buildSubLinks()` erzeugten
Unterseiten-Chips — öffnen beim Überfahren nach 220 ms eine Vorschau: geklont wird die
deutsche Seite (`.page-de`) der Zielnachricht, der Anker wird markiert, IDs werden entfernt.
Die Chips entstehen aus `section.channel[data-parent]`, nicht aus zusätzlichem Markup.

**Grund.** Die Mitgliederliste sah bisher wie eine Liste aus, tat aber nichts; ein Klick auf
ein Profil ist die naheliegende Erwartung. Wer in einer Unterseite steckt, will oft nur kurz
nachsehen, was im Kapitel steht — der Kanalwechsel mit Scrollen ist dafür zu teuer. Die
Vorschau zeigt genau die verlinkte Stelle, nicht die ganze Nachricht. Die Chips machen den
Weg Kapitel → Unterseite sichtbar, der bisher nur in einzelnen Nachrichten als Textlink
existierte; zusammen mit den Rückwegen ist der Weg symmetrisch.

**Grenze.** Der Filter wirkt nur auf direkte `article.msg` einer Sektion, nicht auf
verschachtelte Threads; er wird nicht gespeichert und überlebt keinen Neuladen. Die Vorschau bleibt beim Scrollen im Popover offen; nur Scrollen außerhalb schließt sie.
Sie zeigt immer die deutsche Seite, auch wenn die Nachricht auf Tiếng Việt steht; sie ist eine
Leshilfe, kein Ersatz für den Kanal. Auf schmalen Bildschirmen ist die Mitgliederliste
ausgeblendet (`max-width: 1180px`), der Filter ist dort nicht erreichbar. Die zwei neuen
Unterseiten folgen dem Muster der sechs bestehenden: schematische Grafik, keine neuen
Messdaten.

**Verworfen.** Den Filter über eine eigene Ansicht oder einen Suchparameter lösen (mehr
Zustand, kein Gewinn); Nachrichten mit `data-author` in jeder Zeile auszeichnen (der Autor
steht schon im Kopf, eine zweite Quelle würde nur auseinanderlaufen); die Vorschau als
modalen Dialog (blockiert und lässt sich nicht neben dem Link lesen); die Vorwärts-Links von
Hand in jedes Kapitel schreiben (doppelte Pflege, sobald eine Unterseite dazukommt).

## 2026-11-26 — Filter bleibt erhalten, Vorschau und Sprung folgen der Lesesprache

**Entscheidung.** Der Profilfilter ist nicht mehr an die Mitgliederliste gebunden. Die
Filterleiste bleibt immer sichtbar und trägt ein Auswahlfeld mit denselben fünf Profilen;
unter 1180 px, wo die Mitgliederliste verschwindet, ist das die einzige, aber vollständige
Zufahrt. Auswahlfeld und Mitgliederliste schreiben denselben Zustand. Der Filter liegt als
`filter` im bestehenden `localStorage`-Objekt und zusätzlich in der Query
(`?profil=Lernbot`); `openChannel` schreibt die Query beim Kanalwechsel mit, direkte URLs
mit `?profil=…` und `#unterseite` stellen Filter und Ziel wieder her. Kanäle ohne Treffer
bleiben sichtbar und anklickbar, die Notiz nennt den Filter; „Filter aufheben“ bleibt
sichtbar. Die Vorschau klont nicht mehr fest `.page-de`, sondern die Seite des aktiven
Pagers (`.page-de` oder `.page-vi`); jede VI-Seite trägt `data-missing`, und bei fehlender
Fassung erscheint ein sichtbarer Hinweis, statt still Deutsch zu zeigen. `jumpTo` öffnet
das Ziel in der Sprache des auslösenden Links: Deutsch scrollt auf den exakten Anker,
Tiếng Việt auf die übersetzte Zielnachricht. Das Scrollen läuft nach dem Pager- und
Höhenwechsel in zwei Frames.

**Grund.** Der Filter war auf schmalen Geräten und nach einem Reload nicht erreichbar; wer
eine Unterseite direkt öffnete, verlor ihn. Die Vorschau war auf Deutsch festgelegt und
damit beim Lesen der vietnamesischen Fassung irreführend. Ein Filter, der beim nächsten
Kanalwechsel verschwindet, ist kein Filter; ein „Deutsch“-Popover neben einer VI-Seite ist
ein stiller Sprachwechsel.

**Grenze.** Der Filter wirkt auf direkte `article.msg`, nicht auf verschachtelte Threads.
Die Vorschau ist ab 900 px und nur bei echtem Hover aktiv; auf schmalen oder touch-only
Ansichten öffnet ein Tipp direkt das Ziel, weil die Karte dort den Link überdecken würde.
Im Vietnamesischen gibt es keine eigenen Abschnitts-IDs: der Link landet auf der
übersetzten Nachricht, im Deutschen auf dem exakten Anker. Fehlt eine VI-Fassung, zeigt die
Vorschau Deutsch mit Hinweis und der Sprung öffnet Deutsch mit Toast.

**Verworfen.** Den Filter nur im Speicher halten (Direktlinks verlieren ihn); ihn nur in der
Query halten (Reload ohne Query verliert ihn); die Mitgliederliste unter 1180 px einblenden
(nimmt dem Chat die Breite); die Vorschau fest auf Deutsch lassen (falsche Sprache); die
Vorschau unter 900 px als Vollflächen-Overlay lassen (blockiert den Chip, im Test bei 390 px
reproduziert); bei VI auf den deutschen Anker springen (Sprachwechsel statt Übersetzung).

## 2026-11-27 — Abgabedatum der Einstiegsseite auf 24.10.2026 korrigiert

**Entscheidung.** Die Einstiegsseite wurde nach Angabe der einreichenden Person am
**24.10.2026** über Stud.IP eingereicht, nicht am 25.10.2026. Das Datum aus dem Eintrag vom
23.11.2026 wird damit korrigiert; die dortige Formulierung bleibt als damaliger Stand
stehen. Die Frist des Handouts (bis 25.10.2026) bleibt unverändert. Eine Quittung aus
Stud.IP liegt weiterhin nicht im Projekt.

**Grund.** Die Person hat das Datum in der Sitzung vom 27.11.2026 berichtigt. Für die
Erinnerungen und das Dashboard ist der tatsächliche Upload-Tag maßgeblich, nicht der Tag,
an dem die PDF lokal neu gesetzt wurde (23.11.2026). Die Seite ist damit vor der Frist
abgegeben und keine offene oder überfällige Abgabe.

**Verworfen.** Das alte Datum 25.10.2026 stehen lassen (widerspricht der aktuellen Angabe);
den Eintrag vom 23.11.2026 rückwirkend ändern (der Vault soll den damaligen Stand und die
Korrektur getrennt zeigen); die Abgabe aus der Erinnerung löschen (der Nachweis und die
PDF-Historie bleiben wichtig).


## 2026-11-28 — U02-Vortrag als Foliensatz und Video im Stil der Vorlesung

**Entscheidung.** Die Prüfungsvorleistung U02 (Variante A) wird als aufgezeichnetes Video
eingereicht. Dafür liegen ein Foliensatz mit neun Folien (`U02_Vorleistung.pptx`, 16:9,
JLU-Blau `#0069B3`, Uni-Zeile oben rechts, Fußzeile mit Seitenzahl wie in den
Vorlesungsfolien) und ein Sprechtext je Folie (`_tools/video/U02_Sprechtext.md`) vor. Das
Video ist auf **5:05** angelegt (Rahmen 3–6 Minuten; die Folien nennen 5–10, der Widerspruch
bleibt stehen). Erzeugt wird beides mit `_tools/video/build_u02_slides.py` und
`_tools/video/render_u02_video.py`.

**Grund.** Das Übungsblatt verlangt MP4 bis 25 MB und drei Kriterien; ein Foliensatz im Stil
der Vorlesung zeigt Rechnung und die drei Fassungen, ohne den Vortrag zu überladen. 5:05
liegt in beiden genannten Rahmen (3–6 und 5–10 Minuten), deshalb diese Länge.

**Verworfen.** Nur der LaTeX-Entwurf als Bild (keine Führung durch die drei Kriterien); ein
zusätzlicher Vortrag über Variante B (verlängert über 6 Minuten); eine fremde Sprechstimme
ohne Klon (die Person will die eigene Stimme).

## 2026-11-28 — Stimme: XTTS v2 lokal, Ersatzstimme nur als gekennzeichnete Probe

**Entscheidung.** Für die Sprecherstimme wird **XTTS v2** (Coqui TTS, Open Source,
Zero-Shot-Klon aus 20–40 s Referenz) lokal auf der CPU eingesetzt; die Aufnahme der Person
gehört nach `Prüfungsvorleistung/U02_Video/stimme/stimme.m4a`. Solange sie fehlt, entsteht
eine **gekennzeichnete Probe** `PROBE_Ersatzstimme.mp4` mit der macOS-Stimme Anna — nicht
die Abgabedatei.

**Grund.** XTTS v2 ist der verbreitetste frei nutzbare Klon für Deutsch und läuft ohne Konto,
Schlüssel und Kosten. Die Abgabedatei `Do_Trung_vorleistung.mp4` entsteht erst aus der
eigenen Aufnahme.

**Verworfen.** Cloud-TTS (Konto, Kosten, Stimme nicht die eigene); die Probe als Abgabe
umbenennen (dann wäre die Stimme nicht die der Person).

## 2026-11-28 — Neuronale Stimme: Piper `thorsten-high` ersetzt die Systemstimme

**Entscheidung.** Die macOS-Stimme `say` (Anna) ist aus dem U02-Video entfernt. Gesprochen
wird jetzt von **Piper** (Open Source, lokal, ohne Konto) mit dem Modell
`de_DE-thorsten-high` (22,05 kHz). Datei:
`Prüfungsvorleistung/U02_Video/U02_Vorleistung_neuronale-Stimme_Piper-thorsten-high.mp4`,
5:05 lang, 9,86 MB, 1920×1080, H.264 + AAC, −16,2 LUFS.

**Vergleich (gemessen, `_tools/video/eval_piper_voices.py`, gleicher Probetext mit 110 Wörtern):**

| Stimme | Abtastrate | Stufe | WER (Whisper) | Rolloff 95 % | Tempo |
|---|---|---|---|---|---|
| `thorsten-high` | 22,05 kHz | high | 17,4 % | 580 Hz | 153 W/min |
| `eva_k-x_low` | 16 kHz | x_low | 15,7 % | 1633 Hz | 129 W/min |
| `kerstin-medium` | 22,05 kHz | medium | 18,2 % | 2970 Hz | 139 W/min |

**Grund.** `thorsten-high` ist die einzige „high"-Stufe und die einzige Stimme mit 22,05 kHz
und Studio-Datensatz; die Wortfehlerraten liegen 1,7 Punkte auseinander und damit im Rauschen
einer Transkription über 110 Wörter (Lange Komposita wie „Toleranz" werden bei allen drei
verhört). `eva_k` ist mit 16 kHz schmalbandiger, `kerstin` hat die höchste Fehlerrate. Zahlen
werden von allen drei korrekt gelesen („50 und 60 Einheiten", „5,00", „0,95 bis 1,05").
Die Wahl stützt sich auf Messwerte, nicht auf eine Hörprobe — gehört hat die Stimme niemand.

**Verworfen.** `eva_k-x_low` (16 kHz), `kerstin-medium` (höchste WER), macOS `say`
(robotisch), das Piper-Video als „eigene Stimme" ausgeben (es ist eine Kunststimme und im
Dateinamen so benannt).

## 2026-11-29 — Video mit geklonter Stimme: 5:54, Tempo bleibt bei 1,15

**Entscheidung.** `Do_Trung_vorleistung.mp4` ist gebaut: `stimme/stimme.m4a` (30 s) als
Referenz, XTTS v2 lokal, neun Folien wie im Piper-Video. Gemessen (`verify_u02_video.py`):
354,31 s (5:54), 11,13 MB, 1920×1080, H.264 + AAC 48 kHz mono, −16,1 LUFS, True Peak
−1,3 dBTP, Pegel je Folie −16,0 bis −17,6 dBFS, Bildabweichung 0,11–0,41 von 255, an jeder
Foliengrenze −91 dBFS Stille.

**Grund für 5:54 statt 5:05.** XTTS spricht den Text in 400,9 s (6:41); `atempo` ist auf 1,15
begrenzt, damit die Stimme nicht gehetzt klingt. 5:54 liegt in 3–6 Minuten und ebenso in
5–10 Minuten, also in beiden Fassungen der Vorgabe.

**Verworfen.** `atempo` auf 1,31 erhöhen (Ziel 5:05, aber hörbar schnell und mit Artefakten);
den Sprechtext kürzen (hätte Deck und Skript geändert, obwohl beide geprüft sind); die
Piper-Fassung als Abgabe ausgeben (Kunststimme, nicht die eigene).

## 2026-11-29 — ffmpeg 9.1 hängt bei 24 kHz → 48 kHz: afconvert und feste Verstärkung

**Befund.** Der Klon-Lauf blieb 26 Minuten bei 48 Byte Ausgabedatei stehen (eine CPU bei
99 %). Nachgestellt: ein 5-Sekunden-Schnitt mit `-ar 48000` auf dem 24-kHz-Ton von XTTS
bleibt bei 0,61 s Medienzeit hängen und wird immer langsamer; ohne Resampling sowie mit
`loudnorm` oder `ebur128` allein läuft derselbe Schnitt in 0,05 s. Es ist das genaue
2:1-Resampling in ffmpeg 9.1, nicht der Encoder und nicht `loudnorm`.

**Entscheidung.** `render_u02_video.py` zieht den Ton als PCM, resampelt mit `afconvert`
(macOS) auf 48 kHz, misst die Lautheit mit `loudnorm=print_format=json` und setzt den Pegel
mit einer festen Verstärkung auf −16 LUFS plus `alimiter` bei −1,5 dBFS; das Video wird nur
kopiert (`-c:v copy`), ein `-ar` steht nicht mehr im ffmpeg-Aufruf. Der Ton-Pass dauert damit
drei Sekunden statt „hängt“.

**Verworfen.** AAC bei 24 kHz belassen (zulässig, aber beide Fassungen sollen gleich klingen);
`-ar 48000` mit anderen Resampler-Optionen umgehen (nicht reproduzierbar, der Fehler sitzt im
2:1-Pfad).

## 2026-11-29 — Sprechstimme ohne Stückwerk: absatzweise, Pausen gekappt

**Befund.** Die erste XTTS-Fassung (5:54) hatte 61 Pausen ≥ 0,5 s mit zusammen 36,1 s; die
Stimme klang, als wäre sie aus Einzelsätzen zusammengesetzt. Ursache: `split_sentences=True`
synthetisierte jeden Satz separat. Zusätzlich ließ XTTS in Absätzen über 253 Zeichen Text weg
(Folie 2: der letzte Satz fehlte), und in Folie 2 stand eine 4,9-s-Lücke mitten im Absatz.

**Entscheidung.** `render_u02_video.py` liest je Absatz in einem Zug (`split_sentences=False`),
teilt Absätze über 240 Zeichen an Satzgrenzen (32 Stücke für 9 Folien), befreit jedes Stück an
den Rändern von Stille, verbindet mit 0,16 s (im Absatz) bzw. 0,22 s (zwischen Absätzen) und
kürzt Pausen über 0,9 s auf 0,35 s. Der Ton wird aus den gepolsterten WAVs gebaut — nicht aus
den neun MP4s, das verschob ihn um bis zu eine Sekunde gegen das Bild.

**Ergebnis (gemessen).** `Do_Trung_vorleistung.mp4`: 304,8 s (5:05), 10,24 MB, −16,1 LUFS,
True Peak −1,4 dBTP, 12 Pausen ≥ 0,5 s mit 9,1 s (vorher 61 mit 36,1 s), an jeder Foliengrenze
−91 dBFS Stille; Whisper 10,7 % Wortfehler über 629 Wörter, keine fehlende Passage mehr.

**Verworfen.** Satzweise Synthese (Ursache des Stückwerks); Absätze über 253 Zeichen am Stück
lassen (XTTS lässt dort Text weg); Pausen ganz entfernen (klingt atemlos).

## 2026-11-29 — ffmpeg 9.1: auch der native AAC-Encoder hängt; aac_at übernimmt

**Befund.** Nach dem Resampling-Problem blieb ffmpeg erneut bei 48 Byte stehen — diesmal schon
beim reinen Kodieren: fünf Sekunden Stille nach AAC (`-c:a aac`) hängen bei 99 % CPU, bei jeder
Abtastrate und Kanalzahl; `aac_at` (AudioToolbox) kodiert dieselbe Datei in unter einer Sekunde.

**Entscheidung.** Alle Ton-Ausgaben im Skript laufen über `AAC = "aac_at"`. Video und Ton werden
getrennt gebaut: Video per `-c:v copy` aus den Segmenten, Ton aus den gepolsterten WAVs, danach
ein einziger Mux-Lauf mit `-shortest`.

**Verworfen.** Den nativen Encoder mit anderen Optionen probieren (hängt reproduzierbar auch bei
Stille); AAC bei 24 kHz belassen (die Abgabe soll 48 kHz haben).

## 2026-11-29 — Redefluss verdichtet: Pausen über 0,34 s auf 0,26 s

**Befund.** Nach dem absatzweisen Lesen blieben 10 Pausen ≥ 0,35 s mit 10,0 s **im Redetext**
(0,50–0,90 s) und 0,16/0,22 s an den Stücknähten. Für das Ohr war das weiter hörbar als
„ghép giọng“ (zusammengesetzte Stimme).

**Entscheidung.** Die Stücke werden an den Rändern auf 0,03/0,06 s beschnitten und mit 0,10 s
(im Absatz) bzw. 0,14 s (zwischen Absätzen) verbunden; `cap_pauses` kürzt alles über 0,34 s
auf 0,26 s. Die absichtlichen Pausen an den Foliengrenzen entstehen erst danach beim Polstern
der Segmente und bleiben unangetastet.

**Ergebnis (gemessen).** `Do_Trung_vorleistung.mp4`: 304,85 s (5:05), 10,24 MB, −16,1 LUFS,
True Peak −1,4 dBTP, Pegel je Folie −15,7 bis −16,9 dBFS, an jeder Foliengrenze −91 dBFS.
Stille-Ereignisse ≥ 0,35 s: acht Foliengrenzen (0,63–0,67 s), Vorlauf 0,61 s, Nachlauf 1,41 s —
**keine** im Redetext (vorher 10 mit 10,0 s). Whisper: 9,2 % Wortfehler über 629 Wörter.

**Verworfen.** Pausen ganz entfernen (klingt atemlos und schneidet Satzenden an).

## 2026-11-29 — Harte Nähte: Ein-/Ausblenden und 60 ms Crossfade

**Befund.** Die Nähte waren nicht durch die Pausenlänge hörbar, sondern durch den harten
Einsatz: alle 32 Stücke endeten mit Stille (−91 dBFS), begannen aber ohne Ausblendung bei
−14 bis −35 dBFS in den ersten 30 ms. Ein Stück über 436 Zeichen zeigt zugleich die Grenze des
Modells: der letzte Satz fehlte (WER 30 %), längere Stücke sind also kein Ausweg.

**Entscheidung.** `TRIM_SILENCE` beschneidet die Ränder und blendet ein/aus (30 ms vorn,
40 ms hinten); `join_wavs` legt an jede Naht 60 ms `acrossfade` (Pause bleibt 0,12 s im Absatz,
0,16 s zwischen Absätzen, weil die Überlappung vorher aufgeschlagen wird).

**Ergebnis (gemessen).** `Do_Trung_vorleistung.mp4`: 304,9 s (5:05), 10,24 MB, −16,2 LUFS,
True Peak −1,4 dBTP, Pegel je Folie −15,7 bis −16,9 dBFS, an jeder Foliengrenze −91 dBFS;
im Redetext keine Pause ≥ 0,35 s; Whisper 9,9 % Wortfehler über 629 Wörter, keine fehlende
Passage. Der Pegelhub an den Innen-Nähten sinkt über 5 ms von median 21,7 auf 18,3 dB.

**Verworfen.** Stücke über 400 Zeichen (XTTS lässt Text weg); Absätze zu ganzen Folien
zusammenfassen (Überschreitung der 400-Token-Grenze).

## 2026-11-29 — Nähte: Satzgrenzen, absichtliche Pausen, Pegel- und Nennpegelabgleich

**Befund.** Die Nähte lagen zwar an Satzgrenzen, aber die Pausen waren mit 0,12 s zu kurz, um als
Satzende zu zählen; die Stücke unterschieden sich im Sprachpegel um 3,1 dB und im Nennpegel um bis
zu 102,5 dB (digitale Null gegen Atem im Stück). Ein längerer Crossfade ändert daran nichts, weil
er nur die Amplitude an der Kante glättet.

**Entscheidung.** `speech_plan()` teilt nur an Satzgrenzen (Sätze bleiben ganz, längster 125
Zeichen) und gruppiert bis 240 Zeichen; alle Stücke werden auf den Median-Sprachpegel gezogen
(±4 dB) und mit einer Pause von 0,36 s (0,42 s am Absatzende) verbunden. Unter der ganzen Spur
liegt ein Grundrauschen von −60 dB, damit Pausen nicht auf digitale Null fallen. `cap_pauses`
läuft je Stück statt über die verbundene Folie, damit die absichtlichen Pausen erhalten bleiben.

**Ergebnis (gemessen).** 23 Nähte, alle an einer Satzgrenze; Pausen 0,35–0,43 s (Median 0,41;
vorher 0,13–0,24 s). Sprachpegel-Streuung 3,1 → 0,26 dB; Nennpegel in den Pausen −77,0 bis
−75,6 dBFS (Streuung 1,5 dB statt 102,5 dB). Pegelanstieg über 5 ms 29,0 → 27,5 dB (Median).
Video: 306,5 s, 10,39 MB, −16,2 LUFS, TP −1,3 dBTP, `verify_u02_video.py` bestanden, Whisper
10,8 % über 629 Wörter, keine fehlende Passage.

**Verworfen.** Priming (vorigen Satzteil mitsprechen, Überhang per Whisper-Zeitstempel
abschneiden): |ΔF0| an der Naht 1,48 → 3,19 Halbtöne, also schlechter. Piper als Abgabe
(79 Pausen ≥ 0,28 s, Nennpegel-Streuung 92,2 dB, digitale Null an jeder Pause, Pegelanstieg
13,9 dB) — bleibt Alternative, die Abgabe behält die eigene Stimme.

## 2026-11-29 — Grafiken der U02 geprüft und korrigiert

**Befund.** In der PPTX (und damit im Video) saßen die Balken der Fassung A nicht auf der
Grundlinie: `ylim` begann bei 39,2 (Folie 2/7) bzw. 39,0 (Folie 7), die Balken aber bei 40 — sie
schwebten 0,8–1,0 Einheiten über der Achse. Im Vergleichspanel der Folie 7 hatte Fassung B keine
Wertzahlen, auf Folie 2 schnitt der Bildrand die Zahlen 50/60 halb ab, und eine Beschriftung der
Wertachse fehlte ganz.

**Entscheidung.** `set_ylim(40, …)` für alle A-Achsen (Grundlinie = 40, Balken sitzen auf),
`set_ylabel("Einheiten")` für A und C, Wertzahlen als `annotate` mit Punkt-Offset unter der Achse
statt fester Datenkoordinaten, Zahlen 50/60 auch im Piktogramm der Folie 7, `bottom=0.16` im
Zweipanel-Bild gegen den Beschnitt. Der PDF-Entwurf war bereits stimmig (Achsen 40–60 bzw. 0–60,
Zahlen 10/20, Flächen 1,00/1,44, 20/100/44 %, Lie Factor 5,00/2,20/1,00) und blieb unverändert.

**Ergebnis.** PPTX und MP4 neu gebaut, Ton aus denselben Spuren (keine neue Sprachsynthese):
306,5 s, 10,39 MB, `verify_u02_video.py` bestanden, −16,2 LUFS, TP −1,3 dBTP.

## 2026-11-29 — PDF-Entwurf an die korrigierte PPTX angeglichen

**Anlass.** Die PPTX hatte nach der Grafikprüfung eine beschriftete Wertachse und eine A-Achse,
die bei 60 endet; der TikZ-Entwurf zeigte weiter 40–64 und keine Achsenbeschriftung.

**Entscheidung.** In `U02_Lie_Factor_Entwurf.tex` endet die A-Achse bei 60 (`\draw (0,40) -- (0,60);`),
und Fassung A und C tragen ein um 90° gedrehtes Label `Einheiten` links der Tickzahlen
(A bei y=50, C bei y=34). Sonst unverändert; Satz und Zahlen bleiben gleich.

**Gebaut.** Mit `tectonic` (kein TeX-Install im PATH, keine Zwischendateien im Ordner):
`U02_Lie_Factor_Entwurf.pdf`, 46,6 KiB, eine Seite. Gerendert geprüft: Achsen 40–60 bzw. 0–68,
Label auf beiden Seiten, keine Überlappung.

## 2026-11-29 — A-Achse in PPTX auf 60 gesetzt, Video ohne neue Sprachsynthese neu gebaut

**Anlass.** PPTX zeichnete die A-Achse bis 62,5 (Vergleichspanels bis 62), der PDF-Entwurf endet bei 60.

**Entscheidung.** PDF-Wert ist maßgeblich: `fig_a` `ylim(40, 62.5)` → `(40, 60)`, ebenso die A-Panels in
`fig_ab` und `fig_abc` (`(40, 62)` → `(40, 60)`). Die Beschriftung „Achse 40 – 60" sitzt jetzt über der
Achse (`va="bottom"`, `clip_on=False`), `top` von 0,95 auf 0,88, sonst unverändert.

**Ton unangetastet.** `raw01…raw09.wav` vor/nach dem Lauf per MD5 verglichen: identisch; Tempo-Faktor
1,150, Lautheit −16,2 LUFS / TP −1,3 dBTP wie zuvor. Neu gerendert wurden nur Folienbilder und Video
(`/tmp/remux.py`, `cap=False`, `floor_db=FLOOR_DB`).

**Ergebnis.** `Do_Trung_vorleistung.mp4`: 306,5 s, 10,39 MB, `verify_u02_video.py` → bestanden;
Folien 3 und 7 als Bild geprüft: Achse 40–60, Label „Einheiten", Balkenspitze auf Achsenende.

## 2026-11-29 — Test Qwen3-TTS lokal (Variante B), eine Folie als Vergleich

**Anlass.** Die geklonte XTTS-Stimme klingt weniger flüssig als das trainierte Piper-Modell
`thorsten-high`; geprüft werden sollte ein neueres Klon-Modell, bevor der Ton der Abgabe
ausgetauscht wird.

**Aufbau.** `mlx-audio 0.6.8` in eigenem venv (`_build/qwen2`, Python 3.12, Apple M4, MLX),
Modell `mlx-community/Qwen3-TTS-12Hz-1.7B-Base` (8bit und bf16, Apache-2.0), Klon aus 8,3 s
von `stimme/stimme.m4a` (11,6–19,9 s, Satz 2 der Aufnahme) mit **exaktem** Transcript; der
Whisper-Text der Aufnahme taugt nicht als `ref_text` („Eichheiten“, „Leihfaktor“).

**Messung, Sprechtext Folie 3 (71 Wörter), Lautheit auf −20 dBFS RMS angeglichen:**

| Variante | Dauer | vorher RMS | Peak | Rolloff 95 % | WER (Whisper small) |
|---|---|---|---|---|---|
| XTTS v2 (Abgabe jetzt) | 29,81 s, 8 Stücke | −15,9 dB | 0,0 dB | 779 Hz | 11,3 % |
| Qwen3-TTS 1.7B 8bit | 29,68 s, **1 Stück** | −34,1 dB | −16,1 dB | 687 Hz | **8,5 %** |
| Qwen3-TTS 1.7B bf16 | 26,80 s, **1 Stück** | −34,4 dB | −16,9 dB | 650 Hz | **8,5 %** |

**Befund.** Qwen liest die Folie in einem Zug (0 statt 8 Stücke → 0 statt 7 Nähte), mit
weniger Wortfehlern; bf16 spricht von sich aus ~10 % schneller als XTTS, das drückt den
nötigen `atempo`-Faktor. Nachteil in den Zahlen: weniger Höhen (650–687 statt 779 Hz) und
deutlich leiserer Ausgang (wird ohnehin normalisiert). Beide Modelle verhören „ein Fünftel
größer“ (XTTS: „1,5 größt“, Qwen: „fünfter Größe“) — der Satz ist ein Kandidat für eine
klarere Formulierung.

**Hörvergleich.** `_build/u02/ab-slide3.wav` (89 s): 1) XTTS, 2) Qwen 8bit, 3) Qwen bf16,
je gleiche Lautheit und 0,9 s Pause. Gehört hat die Datei niemand — die Entscheidung, ob
getauscht wird, steht noch aus.

## 2026-11-29 — Qwen3-TTS bf16 für alle neun Folien, 19-s-Referenz, eigene Hörprobe

**Anlass.** Die eine Testfolie überzeugte bei den Nahtstellen (0 statt 7), die Referenz war
aber nur 8,3 s lang. Gewünscht: längerer Klon (≈20 s) und ein vollständiges Video zum Hören,
ohne die Abgabe zu ersetzen.

**Aufbau.** `--engine qwen` in `render_u02_video.py`: Modell
`mlx-community/Qwen3-TTS-12Hz-1.7B-Base-bf16`, Referenz 1,15–20,00 s aus `stimme.m4a`
(Satz 1–2, **18,9 s**) mit dem Transcript aus `Aufnahme-Anleitung.md`; **eine** Generierung je
Folie, danach nur Pegel auf den Median der neun Folien, `cap=False`, Grundrauschen −60 dB.

**Ergebnis.** `Do_Trung_vorleistung_qwen-bf16-ref20.mp4`: 304,33 s (5:04), 10,28 MB,
−16,5 LUFS, TP −1,4 dBTP, Pegel je Folie −16,5…−15,3 dBFS, Bildabweichung 0,11–0,41, an
alle acht Foliengrenzen −53 dBFS; `verify_u02_video.py` → **bestanden**. Sprache 298,9 s,
Tempo-Faktor **0,998** (kein `atempo` nötig). Folie 3: 28,95 s statt 29,81 s (XTTS).

**Was die längere Referenz nicht brachte.** WER auf Folie 3 bleibt bei 11,3 % (mit 8,3 s:
8,5 %), Rolloff 95 % fällt auf 612 Hz (8,3 s: 650 Hz) — ruhiger und näher an XTTS' Tempo,
aber nicht fehlerärmer und etwas dunkler. Der letzte Satz („richtig sind 20 Prozent“) ist
vorhanden; Whisper hört „Wichtig sind“. „Ein Fünftel größer“ bleibt der Fehler aller drei
Engines (XTTS „1,5 größt“, Qwen „fünfter Größe“).

**Abgabe unverändert.** `Do_Trung_vorleistung.mp4` vor/nach dem Lauf per MD5 verglichen:
identisch (`3a07e9520ad2eb973b8003929e741ad3`, 10 894 720 Byte). Die Hörprobe liegt als
`Do_Trung_vorleistung_Qwen3-TTS-bf16_Hoerprobe.mp4` daneben.

## 2026-11-29 — Fassung B auf gemeinsame Grundlinie, Wertlabels zentriert

**Anlass.** Rückmeldung zu den Folien: das B-Piktogramm wirke „lửng lơ“ (schwebend), und die
Zahlen unter den Balken stünden versetzt.

**Änderung.** In `fig_ab` und `fig_abc` bekommt das B-Panel `anchor="S"`, `ylim(0, 1.3)` und
eine gezeichnete Grundlinie; sein Titel wird per `_title_over` auf die Höhe der A/C-Titel
gehoben (die equal-aspect-Box ist vertikal kürzer, ihr Titel saß sonst tiefer). Die Wertlabels
unter den Balken standen auf `0,86/1,86` statt auf den Balkenmitten `0,55/1,55`; die
`gelesen/richtig`-Zeilen wurden auf die Balkenmitte statt auf die Achsenboxmitte gesetzt.
`fig_b` (Folie 4) bekam ebenfalls eine Grundlinie.

**Messung an den gerenderten Frames.** Folie 2: Label 1148 px vs. Balkenmitte 1148 px,
Label 1274,5 vs. 1274. Folie 7: A-Captions 382/384,5 vs. Balkenmitte 384,8; C-Captions
1565/1567,5 vs. 1567,5. Titel A/B/C auf einer Höhe; B-Grundlinie auf Höhe der A-Achse.
PPTX neu gebaut (173 KiB, 9 Folien), Frames und beide Videos daraus gerendert.

## 2026-11-29 — Dritte Stimme: Chatterbox Multilingual V3 (Repo VoiceStudio)

**Anlass.** Neun „free repos“ aus einem Reel; zu prüfen war, welches für die Stimme taugt.

**Auswahl.** Nur die VoiceStudio-Projekte sind TTS: `msrbuilds/voice-studio` bündelt
Chatterbox Multilingual V3, OmniVoice, VibeVoice, Kokoro, Qwen3-TTS; `debpalash/VoiceStudio`
ist eine macOS-App mit OmniVoice. OpenWhispr ist STT (Whisper/Parakeet), Open Generative AI
macht Bild/Video, die übrigen sechs (OpenSEO, AppFlowy, OpenProject, Cal.diy, Chatwoot, Cap)
haben keine Sprachsynthese.

**Aufbau.** `msrbuilds/voice-studio` nach `_build/voice-studio` geklont, dessen Engine
`chatterbox-tts 0.1.7` (ResembleAI/chatterbox, MIT, 23 Sprachen inkl. Deutsch, ~500 MB) in
`_build/chatterbox` installiert. Zwei Fallstricke: das PyPI-Paket `perth` ist nicht das
benötigte `resemble-perth`, und dessen `pkg_resources`-Import braucht `setuptools<81`.

**Messung Folie 3, dieselbe 19-s-Referenz.** 22,64 s, RTF **5,43** (CPU), Rolloff 648 Hz,
WER 12,7 %, Peak −12,1 dBFS; Transkript vollständig, aber „Balken“ wird hörbar zu „Balkon“.
Deutlich schneller als XTTS (29,81 s) und Qwen (28,95 s).

**Ergebnis.** `_build/u02/ab-slide3-3engines.wav` (84,1 s): 1 XTTS, 2 Qwen bf16, 3 Chatterbox.
Brauchbar als dritte Option, aber schneller und mit Aussprachefehler; keine Abgabe.

## 2026-11-29 — Qwen3-TTS ist die Abgabe; XTTS und Piper sind gelöscht

**Entscheidung.** Die Vorleistung U02 wird ausschließlich mit **Qwen3-TTS 1.7B bf16**
(`mlx-community/Qwen3-TTS-12Hz-1.7B-Base-bf16`, MLX, Apache-2.0) gesprochen;
`Prüfungsvorleistung/U02_Video/Do_Trung_vorleistung.mp4` ist die Abgabe. Gelöscht sind die
Piper-Fassung, alle XTTS-MP4s, die Qwen-Hörprobe, `_build/tts` (1,4 GB), `_build/piper`
(371 MB), das alte Audio samt Nähten und Segmentplänen sowie `voice-eval` und die alten
Prüfbilder.

**Grund.** Die Person will eine Fassung statt einer Auswahl, und zwar die Qwen-Fassung. Sie
klingt näher an der Aufnahme und braucht keine Nahtreparatur: jeder Absatz ist ein eigener
Durchlauf, die Übergänge liegen zwischen Absätzen. Für weitere Aufgaben bleiben `_build/qwen2`
(619 MB, mlx-audio 0.6.8) und `_build/venv` (Folien, Prüfung) stehen, dazu
`_build/u02/audio/qwen/raw01–09.wav` und `segments-qwen.json`; das Modell selbst liegt im
HuggingFace-Cache.

**Verworfene Alternativen.** XTTS v2 als Abgabe behalten (satzweise Synthese, 23 Nähte,
0,35–0,43 s Pausen) — ältere Stimme und von der Person abgelehnt. Piper `thorsten-high` als
Kunststimme — keine geklonte Stimme. Die Qwen-Hörprobe als zweite Datei neben der Abgabe —
zwei Fassungen stiften nur Verwechslung.

**Messwerte der neuen Fassung.** 308,6 s, 10,38 MB, H.264 1920×1080, AAC 48 kHz,
−16,5 LUFS, TP −1,4 dBTP, Pegel je Folie −16,3 bis −15,7 dBFS, Foliengrenzen −55,0 bis
−53,5 dBFS, Bildabweichung 0,11–0,41; `verify_u02_video.py` bestanden.

## 2026-11-29 — Folie 5 ruhiger, „Lie Factor“ englisch, Folie 6 mittig, Doppelpunkt statt Bindestrich

**Entscheidung.** (1) Folie 5 wird in acht Absätze gesprochen (je 0,40 s Pause) und
zusätzlich auf 0,94 Tempo gestreckt. (2) „Lie Factor“ steht überall als **„Lei Fekter“** im
TTS-Text, damit es englisch klingt — mit derselben Stimme, ohne Fremdclip. (3) Die
Beschriftungen 50/60 unter den Balken von Fassung C sitzen auf der Spaltenmitte (0,55/1,55
statt 0,86/1,86). (4) In den Folien ersetzt ein Doppelpunkt den Gedankenstrich, das folgende
Wort wird groß geschrieben.

**Grund.** Folie 5 lief mit 2,87 Wörtern/s hörbar schneller als die übrigen Folien; jetzt
2,39 Wörter/s (62,8 s für 150 Wörter), dieselbe Rate wie Folie 7. „Lie Factor“ ist ein
englischer Fachbegriff; die deutsche Aussprache („Lieffaktor“) klang falsch. Die Zahlen
50/60 standen rechts neben der Spalte statt darunter. Der Gedankenstrich wirkte in den
Folien wie ein Bindestrich; der Doppelpunkt trennt sauber und ist als Satzzeichen eindeutig.

**Verworfene Alternativen.** Ein englischer Referenzclip für „Lie Factor“ (die Stimme
wechselt, Naht mitten im Satz) und die deutsche Aussprache (falsch). Bei Folie 5 nur größere
Pausen (die Absätze selbst blieben schnell). Bei Folie 6 die Achse verschieben (die Balken
sitzen bereits richtig auf 0).

**Beleg.** `segments-qwen.json`; `verify_u02_video.py` (308,6 s, bestanden); Whisper medium:
„50“, „0,95 und 1,05“, „Lie-Factor“; `_build/u02/frames/frame-5.png`, `frame-6.png`,
`frame-7.png`.

## 2026-11-29 — Erklärung zur Prüfungsvorleistung als Ablehnung

**Entscheidung.** Eingereicht wird `Prüfungsvorleistung/Do_Trung_ablehnung.pdf` (Quelle
`Do_Trung_ablehnung.tex`, 29.11.2026 mit `tectonic` gesetzt, eine Seite A4). Darin wird die
Präsentation der Prüfungsvorleistung in der Veranstaltung mit Livestream und ohne
Aufzeichnung **abgelehnt**. Der Dateiname folgt der Vorgabe
`Nachname_Vorname_ablehnung.pdf` (Übungsblatt S. 1).

**Grund.** Die Person hat am 29.11.2026 die Ablehnung verlangt. Die Erklärung betrifft nur
die Form der Übertragung; sie sagt nichts über die Abgabe der Lösung aus (U02, Variante A).

**Verworfene Alternative.** Eine `Do_Trung_zustimmung.pdf` mit Zustimmung zu Livestream und
ohne Aufzeichnung — von der Person nicht gewollt. Keine zweite Fassung daneben, weil
hochgeladene Dateien in Stud.IP nicht gelöscht werden können und eine Neufassung `_VXX` vor
der Endung bräuchte (Übungsblatt S. 1).

**Beleg.** `Prüfungsvorleistung/Do_Trung_ablehnung.pdf`; offen bleibt nur die
handschriftliche Unterschrift.

## 2026-11-29 — Übergänge ohne Kreuzblende, „44 Prozent“ ausgeschrieben

**Entscheidung.** Zwischen zwei Absätzen steht nur noch die kurze Pause (0,26 s); der
natürliche Ausklang jedes Absatzes (0,20 s) bleibt stehen, und die Teile werden ohne
Kreuzblende aneinandergehängt. Auf Folie 5 heißt es „… 0,44, also vierundvierzig Prozent.“,
und der Satz lautet „Die relative grafische Änderung ist 0,44“ statt mit Doppelpunkt.

**Grund.** Die Kreuzblende überlappte 40 ms, lag aber vollständig im 70 ms Vorlauf, den
`TRIM_SILENCE` stehen lässt — sie hat keinen Laut angeschnitten. Geändert haben sich Pause
und Ausklang: Statt einer 0,40-s-Pause, die zu einem großen Teil aus digitaler Stille
bestand, bleiben jetzt 0,20 s des natürlichen Ausklangs stehen, dazu 0,26 s Pause. Die
Absatzgrenzen liegen bei 0,39–0,49 s, der Median der natürlichen Pausen innerhalb eines
Absatzes bei 0,41 s (18 Pausen zwischen 0,30 und 0,90 s auf Folie 5). „44“ wurde als Zahl
verschluckt; ausgeschrieben und mit „ist“ statt Doppelpunkt ist die Zahl vollständig:
Whisper (medium) hört „0,44, also 44 Prozent“ — eine erste Neugenerierung sagte „45“, die
wurde verworfen und der Absatz mit einer geprüften Aufnahme ersetzt.

**Verworfene Alternativen.** Kreuzblende mit längerer Überlappung (erst über 70 ms würde
sie den ersten Laut anschneiden). Pause ganz weglassen (Absätze kleben). Nur die Pause
verlängern (die Pause war nicht zu kurz, sondern zu leer).

**Messwerte.** 308,9 s, 10,39 MB, H.264 1920×1080 @ 30 fps, AAC 48 kHz mono, −16,6 LUFS,
TP −1,4 dBTP, Pegel je Folie −16,4 bis −15,7 dBFS, Foliengrenzen −55,6 bis −54,0 dBFS,
Bildabweichung 0,11–0,41; `verify_u02_video.py` bestanden. Folie 5: 63,8 s für 151 Wörter
(2,37 Wörter/s). Beim ersten Lauf fehlten im Filtergraph die Semikolons (ffmpeg Exit 234);
das ist behoben, `--reuse` baut das Video aus vorhandenen Absatz-Audios neu.
