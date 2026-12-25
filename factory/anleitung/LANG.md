# Lange Videos
Gehört zu FACTORY.md (Harte Regeln, Studio und Umgebung stehen dort).

## Ablauf eines langen Videos (8–10 Min., nur YouTube, seit 17.12.2026)
Gilt für Jobs mit format «Langes Video». `<name>` nur aus a–z, 0–9 und «-»; der Projektordner heisst gleich: `factory/long/<name>/`.

**Grundregeln**
- Höchstens **ein** langes Video gleichzeitig in den Stationen skript bis qualitaet. Kein neues anfangen, wenn schon zwei lange Videos auf «freigabe» oder «geplant» warten.
- Ein langes Video darf über mehrere Läufe gehen, z. B. Lauf 1: Skript, Prüfung, Stimme · Lauf 2: scenes.py und Vorschau · Lauf 3: Render, Ton, Qualität, Abgabe. Nach jeder Station: committen, `git pull --rebase`, pushen, job.stage, job.status und job.log nachführen (im status steht, was als Nächstes kommt).
- **Weitermachen in einem neuen Lauf:** Im Repo liegen script.py, el/ (Aufnahmen), timeline.json, scenes.py, sound.py. Nicht im Repo liegen die geschnittenen Stimmen (vo/*.wav) und die Render-Teile. Darum zuerst `make_vo_el.py` und `run.py <name> timeline` nochmals laufen lassen (2–3 Min., keine Credits).
- Die Ordner sl, sterne, sonne sind fertige Videos: nur lesen, als Vorlage kopieren, nie darin arbeiten.
- Befehle in `/home/claude/fx/long` ausführen (= factory/long). Ist die Umgebung zweifelhaft: `python3 selftest.py --quick` prüft die ganze Kette ohne Credits und ohne Upload.

1. **skript** – Vorlage lesen: `sonne/script.py`. Schreiben: `<name>/script.py` mit CHAPTERS, LINES, PAUSES (Pflicht, notfalls `{}`; Schlüssel = angezeigter Text), `_oxi()` und `shown()`.
   - 7–9 Kapitel (CHAPTERS-Einträge inkl. Einstieg und Fazit, deren Titel `None` ist). Jede Szene 3–8 Zeilen.
   - **Länge: 1'100–1'250 Wörter.** Gemessen: rund 1'200 Wörter ergeben mit Pausen, Kapitelkarten und 19 s Endbild 9:40–9:58. (1'300–1'600 Wörter wären 10:30–13 Min.) Mass ist die Laufzeit: 8–10 Min., nie über 11.
   - Einstieg: in den ersten 30 s die verblüffende Behauptung, was auf dem Spiel steht und eine Frage, die erst am Schluss beantwortet wird. Kein «Hallo» und kein «In diesem Video zeige ich».
   - **Spannungsaufbau (Pflicht seit 25.12.2026):** die drei Punkte aus docs/VIRALITAET.md, Abschnitt «Spannungsaufbau»: Einsatz bis Sekunde 30, neuer Haken an jedem Kapitelwechsel, ein früh gezeigtes Ding wird am Schluss die Lösung.
   - Spannungsbogen: Jedes Kapitel endet mit einer offenen Frage oder einem Versprechen für das nächste. Mindestens ein Alltagsvergleich pro Kapitel.
   - Jede Zahl mit Quelle und Rechnung in `factory/lang/<name>/skript.md`.
   - Oxi: ein Satz pro 45–60 s (10–12 insgesamt), mit `_oxi(scene, text)` immer als letzte Zeile der Szene.
   - Schluss: Die Hauptfrage wird beantwortet (keine Kommentarfrage), dann die Szene `ende` mit Verweis auf ein anderes langes Video, das bei Erscheinen schon online ist.
   - **Ton (seit 17.12.2026):** In `<name>/sound.py` die Musik aus der ElevenLabs-Bibliothek nehmen statt sie zu synthetisieren: `sys.path.insert(0, "/home/claude/fx/assets"); import soundlib as SL`, dann `bed = SL.music_plan([(t0, t1, stimmung), …], TOT)` pro Kapitel (Stimmungen mysterious, upbeat, playful, suspense, epic, warm; nicht zweimal dieselbe direkt hintereinander, ruhige Stellen leiser) und Effekte mit `SL.add(fx_stereo, SL.sfx("impact"), t, g)` (Kategorien in factory/assets/library.json). Ducking unter der Stimme wie in den bisherigen sound.py beibehalten (Musik beim Sprechen ~15 dB unter der Stimme). Synthetische Akzente dürfen ergänzen. Die fertigen Projekte sl, sterne, sonne nie ändern.
   - Phonetik: Zahlen als Wörter, ß im Sprechtext, Sternnamen nach Gehör; angezeigt werden Ziffern, ss und der richtige Name.
2. **pruefung** – separater Sub-Agent, sieht nur Skript, Quellenliste, geplante Bilder und docs/VIRALITAET.md (inkl. Abschnitt «Lange Videos»). Score ≥ 8.0, höchstens 3 Runden, sonst job.error. job.scriptScore setzen.
3. **stimme** – `python3 prep_el.py <name>` schreibt die Takes nach `<name>/el/*.txt` und zeigt die Zeichenzahl.
   - Zuerst `account_get_usage`. Ein langes Video kostet rund 3'500–4'500 Credits. Nur aufnehmen, wenn danach noch mindestens 5'000 für die Shorts übrig sind. Reicht es nicht: stage bleibt «stimme», status «Wartet auf ElevenLabs-Credits (nötig: …, vorhanden: …)», Nutzer informieren.
   - Jeden Take genau einmal erzeugen: `creative_generate_speech`, eleven_v4, generations_count 1, Helmut `JiW03c2Gt43XNUQAumRP`, Oxi `pZAYVvMsEfWO2GZq8aRA` (alle Oxi-Zeilen in einem Take). Ergebnis von `creative_get_flow_run_status` speichern, mit `python3 ../series/fetch_takes.py <ergebnis.json> <name>/el <gen_id>=helmut_1 …` laden.
   - Lange Takes (über ca. 60 s) liefern keine Wortzeiten: `creative_transcribe_audio` (eleven_scribe_v1, 0 Credits) auf den Take, dessen `words` als `<name>/el/helmut_N.words.json` speichern.
   - **Sofort committen und pushen** (die Aufnahmen kosten Geld).
   - `python3 make_vo_el.py <name>` schneidet, Tempo 1.1, prüft mit Whisper. CHECK-Zeilen ansehen; Zahlen als Ziffern sind ok. Wirklich falsche Zeilen einzeln neu erzeugen und als `<name>/el/line_<idx>.mp3` speichern, dann make_vo_el.py wiederholen. Nach Stimme keine Zeilen mehr einfügen oder verschieben.
   - `python3 run.py <name> timeline` → Länge prüfen. Zu kurz oder zu lang: PAUSES anpassen.
4. **video** – `<name>/scenes.py` nach den Vorlagen, pro Szene eine eigene, zum Thema gebaute Grafik (keine kopierten Szenen aus anderen Videos, siehe MONETARISIERUNG.md). `SCENES` mit `__title`, `__card`, `__default`, `ende` und `overlay()`.
   - Wichtiges zwischen y 150 und 820. Oxi-Plätze: `OXI = {"szene": (x, y, grösse, nach_links)}`.
   - Vorschau: `python3 run.py <name> preview t1 t2 …`, mindestens zwei Bilder pro Szene, mit `python3 sheet.py <ausgabe.jpg> <bilder…>` zusammenlegen und **ansehen**. «MISSING WORD CUES» beheben.
   - Render immer im Hintergrund (ein Befehl darf höchstens 10 Min. dauern):
     `nohup python3 render_long.py <name> > <name>/render.log 2>&1 &`, danach alle paar Minuten `tail -3 <name>/render.log`, bis «ALLE TEILE FERTIG». Je 2 Teile laufen parallel; fertige Teile werden beim Neustart übersprungen. Dauer auf 2 Kernen: rund 6–8 Min., mit berechnetem Schwarzen Loch bis 45 Min. Den Lauf nicht beenden, solange der Render läuft.
   - `sound.py` aus einer Vorlage kopieren und anpassen: BASE, PROG und energy (ein Eintrag pro Kapitel), quiet und alle Effekt-Einsätze auf die eigenen Szenen.
   - `thumb.py` schreibt **zwei** deutlich verschiedene Varianten, 1280x720 PNG, höchstens 2 MB: `factory/lang/<name>/thumb_A.png` (Favorit) und `thumb_B.png`. Höchstens 4 Wörter, auf Handygrösse lesbar; ansehen.
   - `factory/lang/<name>/youtube.md` nach `factory/lang/VORLAGE_youtube.md` (Titel, Beschreibung mit «Kapitel:» und «Quellen:», Tags).
   - `python3 finish_long.py <name> /tmp/<name>.mp4 ../lang/<name>/untertitel.srt ../lang/<name>/youtube.md` → Ton, -14 LUFS, Untertitel, Kapitelzeiten (3 Min.).
5. **qualitaet** – 8–10 Standbilder aus dem fertigen Video ansehen (verteilt, inkl. Einstieg, Kapitelkarte, Oxi-Satz, Endbild): lesbar, nichts verdeckt, keine leere Szene. Stichprobe Untertitel gegen Bild. Fakten nochmals gegen die Quellen. Dann `python3 deliver_long.py <name> /tmp/<name>.mp4 --dry-run` (prüft Länge, Lautheit, Kapitel, Titel, Tags, Thumbnails).
6. **Abgabe** – `nohup python3 deliver_long.py <name> /tmp/<name>.mp4 > /tmp/abgabe.log 2>&1 &` (5–8 Min., bis «ABGABE FERTIG» im Log steht), danach `factory/lang/<name>/` und `factory/long/<name>/` committen und pushen. Den Job mit dem Inhalt von `factory/lang/<name>/studio.json` ergänzen (videoUrl, previewUrl, thumbUrl = A, thumbUrlB, scriptUrl, ytTextUrl, ytJsonUrl, srtUrl und die kleinen Bilder thumbDataA/B; wenn das Datenbank-Tool `file_path` kann, die Datei direkt übergeben, sonst dürfen thumbDataA/B fehlen). stage «freigabe», status «Bereit zur Ansicht». Lerneintrag in docs/LERNEN.md.
   - **Überarbeiten** (stage «video» mit note): Aufnahmen wiederverwenden, nur das Gewünschte ändern, neu rendern, nochmals abgeben (deliver_long.py setzt auf dem gleichen Branch fort, die Links ändern sich).

**Wo das Video liegt (Entscheid 17.12.2026):** auf einem eigenen Branch `lang-<name>`, nie auf main. Gründe: Der YouTube-Upload über Windsor nimmt höchstens 100 MB von einer öffentlichen Adresse, und GitHub nimmt höchstens 100 MB pro Datei. deliver_long.py hält die Datei darum unter 90 MB (H.264 1080p, bei Bedarf in zwei Durchgängen). Die raw-Adresse funktioniert bei den Shorts mit Windsor bereits; Git LFS hat ein knappes Gratis-Kontingent, und Release-Dateien laufen über Umleitungen, die nicht erprobt sind. main bleibt klein, weil der Branch beim Klonen mit `--depth 1` nicht mitkommt. videoUrl enthält die Commit-Nummer: Hochgeladen wird genau die Fassung, die der Nutzer freigegeben hat. Die Agenten können Branches nicht löschen (gesperrt); aufräumen kann der Nutzer auf GitHub, aber erst nach dem Upload.

### Nach der Freigabe eines langen Videos
1. Tempo lesen: Studio `agents/lang`, Feld `wochen` (2 = alle 2 Wochen, 1 = jede Woche; der Nutzer stellt es im Studio unter «Produktion» um) und `start`.
2. `python3 factory/long/next_date.py --weeks <wochen> --start <start> <Datum jedes Studio-Videos mit kind lang oder lang-neu …>` → nächster freier Sonntag und `publish_at` (mit Sommerzeit).
3. Dokument `videos/<datum>_<name>` anlegen: date, title, kind «lang-neu», file `<name>.mp4`, jobId, publishAt, videoUrl, ytJsonUrl, srtUrl, thumbUrl (A; hat der Nutzer `thumbChoice` «B» gewählt, dann B), note «nur YouTube», ig true, tt true (dort gibt es nichts zu posten), yt false. job.plannedDate und status setzen.
4. Der Posting-Agent lädt es 5 bis 2 Tage vorher auf YouTube hoch, und zwar in seinem **Morgenlauf um 09:37** (Entscheid 18.12.2026). **Achtung:** Windsor erlaubt 1 YouTube-Upload pro Tag (Gratis-Plan, neu ab 09:00), und jeden Abend um 18:07 lädt der Task «Weltall-Videos täglich posten» den Short für morgen hoch. Am Upload-Tag des langen Videos scheitert dieser Short-Upload deshalb am Tageslimit. Das ist gewollt: Der Buffer-Agent (19:13) prüft jeden Abend, ob der YouTube-Short für morgen wirklich hochgeladen wurde (Windsor get_action_history), und plant ihn sonst über Buffer auf YouTube ein (Titel, Beschreibung und Zeit der alten Shorts bis 3.2.2027 in factory/youtube_shorts_bis_0203.json).
