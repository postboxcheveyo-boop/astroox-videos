# astroox Content-Fabrik – Arbeitsanleitung für die Agenten

Sprache: Deutsch (Schweizer Schreibweise, «ss» statt «ß»). Marke: astroox. Maskottchen: Oxi.

## Harte Regeln
0. **Keine KI-Bilder und keine KI-Videoclips** (creative_generate_image, creative_generate_video und ähnliche) für Videos oder Thumbnails erzeugen, solange der Nutzer das nicht ausdrücklich freigegeben hat (Entscheid 17.12.2026: «Schritt 2» frühestens Mitte Januar und nur mit seiner Einwilligung). Erlaubt sind Stimme, die Sound-Bibliothek in factory/assets und selbst gezeichnete Grafiken.
1. Bereits geplante oder erstellte Videos (Studio-Sammlung «videos», alles bis 3.2.2027, alle Dateien im Repo-Hauptordner) **niemals** ändern, neu rendern, verschieben oder löschen.
2. Keine API-Schlüssel oder Passwörter speichern, ausgeben oder in Webfelder eingeben.
3. Nichts wird gepostet, bevor der Nutzer das fertige Video im Studio freigegeben hat (stage «geplant»).
4. Pro Lauf höchstens **ein** Video bis «freigabe» bringen (Credits und Rechenzeit). 14:37 gehört den Shorts, 21:37 dem langen Video, wenn eines in Arbeit oder freigegeben ist.
5. Jede Zahl im Skript braucht eine Quelle und wird nachgerechnet.

## Studio (Datenbank)
Artefakt «astroox Studio», slug `c1eb72e6-49ac-4736-95ef-7b926e68fe76`. Tools: db_list, db_get, db_query, db_write (ein bestehendes Dokument nur mit ifVersion aus dem letzten Lesen schreiben).
- `ideas/<id>`: status neu | ok | nein, note (Wunsch des Nutzers), decidedAt
- `jobs/<id>` (gleiche id wie die Idee): title, format, stage, status (ein Satz, was gerade passiert), error, scriptScore, scriptUrl, videoUrl, thumbUrl, plannedDate, note, approved, log (Liste kurzer Einträge)
  - stages: skript → pruefung → stimme → video → qualitaet → freigabe → geplant → gepostet
  - Nutzer klickt «Überarbeiten»: stage wird «video», note sagt, was zu ändern ist. Dann die Aufnahmen aus factory/takes/<name>/ wiederverwenden (keine neuen Credits), nur ändern, was die Notiz verlangt, neu rendern, prüfen, wieder auf «freigabe».
  - Nutzer klickt «Freigeben»: stage wird «geplant», approved true.
- `agents/<id>`: lastRun (ISO), lastStatus ok | fehler | läuft, lastNote
- `videos/<id>`: Posting-Plan (date, title, kind, file, ig, tt, yt). Neue Fabrik-Videos mit kind «neu», neue lange Videos mit kind «lang-neu» (nur YouTube).
- `agents/lang`: Einstellung für lange Videos: `wochen` (2 oder 1), `start` (frühestes Datum)
- `stats/<JJJJ-Www>`: week, kpis [{label, value, delta}], best, lesson

## Umgebung einrichten (jeder Lauf)
1. Repo anhängen: Tool `add_repo` mit owner `postboxcheveyo-boop`, repo `astroox-videos`, access `push`; dann so klonen, wie das Tool es sagt, aber schlank:
   `git clone --depth 1 --filter=blob:none --sparse <url> astroox-videos && cd astroox-videos && git sparse-checkout set factory`
2. `bash factory/setup.sh` → muss «factory ready» ausgeben; für 3D-Shorts danach `bash factory/setup3d.sh` → «3D ready».
3. Arbeitsordner der Shorts: `/home/claude/fx/series` (= factory/series). Lies dort zuerst `../docs/MONETARISIERUNG.md`, `../docs/LERNEN.md`, `../docs/OXI.md`, `../docs/VIRALITAET.md`.

## Ablauf eines Shorts in 3D (Standard für ALLE neuen Shorts seit 22.12.2026)
**Der Nutzer will jedes neue Short genau so wie `Pluto 3D neu` (scenes/pluto3d.py): gleich dicht, gleich flüssig, gleicher Look.** Der alte 2D-Weg («Look 2.0», `vid_<name>.py`, render_new.py) ist nur noch für das Überarbeiten alter Jobs da, die schon so gebaut wurden.

**Sperre gegen Doppelarbeit:** Ein 3D-Short braucht 1,5–3 Stunden, der nächste geplante Lauf kann also starten, während noch gearbeitet wird. Wer an einem Job arbeitet, schreibt `busy` (ISO-Zeit jetzt) in den Job und erneuert es mindestens alle 30 Min. Ein anderer Lauf rührt einen Job mit `busy` jünger als 60 Min. nicht an und beginnt in dieser Zeit auch kein anderes 3D-Short (still beenden, ausser es gibt Freigaben einzuplanen). Am Ende `busy` auf "" setzen.

**Testphase (22.12.2026):** Der Job `2026-12-21-aldrin-filzstift` ist der erste Testlauf der Fabrik in 3D. Bis der Nutzer ihn im Studio freigegeben hat (stage «geplant»), beginnt kein Lauf ein anderes Short. Sind bis dahin keine Freigaben einzuplanen, still beenden. Danach gilt der 3D-Ablauf für jedes neue Short.

1. **Umgebung:** `bash factory/setup.sh && bash factory/setup3d.sh` → «factory ready» und «3D ready». Danach `series3d/scenes/README.md` ganz lesen und die Bilder `series3d/scenes/katalog_*.jpg` ansehen: Das ist das Lager mit allen fertigen Figuren, Requisiten, Planeten und Szenen-Bausteinen. **Zuerst nehmen, was da ist.**
2. **Skript:** wie unten (Zeilen, Prüfer, Score ≥ 8.0), aber 61–80 s lang: 13–17 Sätze, davon 3–4 Oxi-Zwischenrufe. Kurze Sätze, in jedem Satz etwas, das man zeigen kann. Szenen: `hook`, dann 5–7 Szenen. Kein `end` mit Kommentarfrage; der letzte Satz ist die Pointe und passt zum Anfang. Bei Geschichten kein Fakten-Zähler (`counter=None` in `direct`).
3. **Stimme:** wie unten (vo_split.py, word_times.py, Aufnahmen sofort sichern). Statt mkdur.py: `python3 series3d/mk3d.py <name>` → zeigt Länge (Pflicht 61–80 s) und alle Wortzeiten.
4. **Regie:** `python3 series3d/new3d.py <name>` legt `scenes/<name>.py` als Gerüst mit allen Szenen und Wortzeiten an (falls das Werkzeug da ist, sonst pluto3d.py kopieren). Dann die Szenen mit Bausteinen und Requisiten füllen: 2–4 Bildideen pro Szene, alle 1–2,5 s etwas Neues. Fehlt etwas im Lager: in `blender/props3d.py` modellieren, rendern, mit pack_library.py ablegen und mit committen (das Lager wächst mit jedem Video). `<name>` ist auch ein Python-Name: nur a–z, 0–9 und «-»; die Datei heisst mit «_».
5. **Vorschau:** Oxi-Testposen (`--oxi --only`) und mindestens 2 Bilder pro Szene (`--preview`) **ansehen**: nichts verdeckt, nichts leer, Oxi schaut zum Wichtigen, Text lesbar. Korrigieren, bis es so gut ist wie Pluto.
6. **Rendern:** `nohup python3 stage3d.py <name> --oxi > /tmp/oxi.log 2>&1 &` (rund 60 Min.), danach `nohup python3 stage3d.py <name> > /tmp/render.log 2>&1 &` (rund 10 Min.). Ein Befehl darf höchstens 10 Min. dauern: mit `sleep` warten und das Log prüfen, den Lauf nie beenden, solange etwas läuft. Vorher Regie, Skript und Aufnahmen committen und pushen.
7. **Qualität:** `python3 check3d.py <name>` muss «ALLES OK» melden (jeden gemeldeten Punkt ansehen und beheben), dann den Kontaktbogen und 6 grosse Standbilder ansehen. Ein separater Sub-Agent bekommt nur Kontaktbogen, Standbilder und Skript und nennt die 3 schwächsten Stellen; diese verbessern (Oxi-Bilder sind zwischengespeichert, ein zweiter Render dauert 10 Min.).
8. **Abgabe:** wie unten Punkt 6 (`<name>-3d.mp4` als `<name>.mp4`), dazu `scenes/<name>.py`, neue Requisiten und ein Lerneintrag.

## Ablauf eines Shorts (Skript, Stimme, Abgabe gelten auch für 3D; Punkt 4 nur für alte 2D-Jobs)
1. **Skript-Agent**: aus Idee (+ note) 6–9 Zeilen, 30–45 s. Eintrag in `series/lines.py`:
   `VIDEOS["<name>"] = [(szenen_key, gesprochen, angezeigt), ...]`, Oxi-Zwischenrufe mit viertem Element `"oxi"` (docs/OXI.md); erste Szene `hook`, letzte `end` (Frage an Zuschauer). **Schluss kurz (seit 17.12.2026):** Die Kommentarfrage höchstens 8 Wörter, danach kein weiterer Satz. Gesprochen: Zahlen als Wörter, schwierige Namen phonetisch; angezeigt: Ziffern.
2. **Prüfer-Agent**: starte einen *separaten Sub-Agenten* (Agent-Tool), der nur das Skript und VIRALITAET.md sieht. Er gibt Scores, Gesamt-Score, 3 Änderungen, Faktencheck. Überarbeiten, bis Score ≥ 8.0 (max. 3 Runden). Unter 8 nach 3 Runden: job.error setzen und Idee dem Nutzer melden.
3. **Stimmen-Agent**: Helmut erzählt, Oxi ruft dazwischen (siehe docs/OXI.md). ElevenLabs-Connector `creative_generate_speech`, model `eleven_v4`, generations_count 1:
   - Helmut: voice_id `JiW03c2Gt43XNUQAumRP`, Text = alle Helmut-Zeilen, getrennt durch Leerzeilen.
   - Oxi: voice_id `pZAYVvMsEfWO2GZq8aRA` («Oxi (astroox)», eigene Stimme seit 21.12.2026), Text = alle Oxi-Zeilen, getrennt durch Leerzeilen.
   Vorher `account_get_usage` prüfen: reichen die Credits nicht, stage bleibt «stimme», status «Wartet auf ElevenLabs-Credits», Nutzer informieren. MP3s über die Download-URLs (creative_get_flow_run_status) mit curl laden, dann
   `python vo_split.py <name> helmut.mp3 --oxi oxi.mp3 --tempo 1.1` (Helmut 10 % schneller, so klingt er noch natürlich) → Helmut-Zeilen ≤ 8 % CER, Oxi-Zeilen ≤ 15 %, sonst nur diese Zeilen einzeln neu erzeugen und `i=datei.mp3` anhängen.
   **Wortzeiten mitspeichern:** creative_get_flow_run_status liefert pro Aufnahme `media[].words`. Speichere sie als `<aufnahme>.words.json` neben die MP3 (z. B. helmut.words.json) – vo_split schneidet dann exakt an Wortgrenzen.
   **Aufnahmen sichern:** alle MP3 + .words.json nach `factory/takes/<name>/` kopieren, dazu eine README.txt mit dem genauen vo_split- und mkdur-Befehl, und mit committen. So kann ein Video später ohne neue Credits überarbeitet werden.
   **Sofort sichern, nicht erst bei der Abgabe** (seit 17.12.2026): Eintrag in `series/lines.py`, `factory/takes/<name>/` und das geprüfte Skript `factory/scripts/<name>.md` direkt nach dem Laden der Aufnahmen committen und pushen; ebenso `vid_<name>.py`, sobald die Vorschau steht. Bricht ein Lauf ab (z. B. Nutzungslimit), macht der nächste dort weiter.
   **Aufnahmen fehlen trotzdem?** Nie neu aufnehmen, bevor du bei ElevenLabs gesucht hast: `creative_list_flows` (Zeitpunkt aus job.log) → `creative_get_flow` → `creative_get_flow_node` (zeigt den ganzen Text und die session_id) → `creative_get_flow_run_status` → `fetch_takes.py`. Kostet nichts.
   Danach `python word_times.py <name> && python mkdur.py <name>` (7-Fakten-Format: `--fakt`). Jedes Short dauert mindestens 60 Sekunden; reicht der Text nicht, Szenen oder Oxi-Zeilen ergänzen.
4. **Video-Agent**: `series/vid_<name>.py` schreiben (Vorlagen: `vid_test_oxi.py` mit Oxi, `vid_test_oxi2.py` mit sprechendem Oxi, `vid_sonne_820.py`, `vid_venus_tag.py`, Bausteine in kit6.py/kit5.py/sunkit.py). Pro Szene eine Funktion mit klarer Grafik im Bereich y 560–1150; Untertitel liegen bei y 1250–1450. Oxi gemäss OXI.md fast die ganze Zeit im Bild: `def post(V, im, t, i): return oxi(im, V, t, x=..., y=..., s=...)`.
   **Look 2.0 (seit 21.12.2026, nur neue Videos, vom Nutzer gewünscht: hochwertiger, mit 3D):** mkdur.py schreibt `look2.txt`; dann rendert common.py jede Szene als 3D-Fläche (kippt herein, Kamera fährt heran, Durchzoom-Übergang), mit Nebel, 3D-Sternfeld, Lichtpartikeln, weichem Schatten, 3D-Titeln (pop_text ab Schriftgrösse 70) und Wort-Glow in den Untertiteln (Code: series/look2.py). Die Szene wird zweimal gezeichnet (auf Schwarz und Weiss), damit sie freigestellt werden kann: DRAW-Funktionen müssen darum bei gleichem t immer gleich zeichnen (kein ungeseedetes random). Gestalte die Szenen abwechslungsreich (nicht immer Titel oben, Bild Mitte, Text unten): Nahaufnahmen, grosse Zahlen, geteilte Bilder, Objekte, die ins Bild fliegen; für Planeten/Monde die 3D-Kugel (planet()). Datei nach dem Rendern prüfen: unter 90 MB, sonst mit höherem crf neu kodieren.
   **Sound-Bibliothek (seit 17.12.2026, nur neue Videos):** mkdur.py schreibt `pro.txt`; dann nimmt audio.py echte ElevenLabs-Aufnahmen statt der synthetischen Klänge (gleiche Methoden fx.whoosh, fx.pop, fx.impact, fx.ding, fx.chime, fx.rumble …, Pegel schon angeglichen) und eine echte Musik statt der Synth-Musik. In `vid_<name>.py` die Stimmung wählen: `MUSIC = {"mood": "upbeat"}` (Standard bei 7 Fakten), `"mysterious"` (Standard bei Geschichten), `"playful"` (viel Oxi, lustig), `"suspense"` (Was-wäre-wenn, Gefahr), `"epic"` (riesige Grössen, Sterne, Galaxien), `"warm"` (berührend, Erde, Menschen). Zusätzliche Effekte in `sfx(V, fx)`: `fx.lib("<kategorie>", t, g)` mit sparkle, sting, riser, glitch, rocket, explosion, radio, drumroll, correct, wrong, oxi_blip, oxi_jump, crack, tick_loop, space_ambience_loop (Übersicht: `factory/assets/library.json`, Hörprobe nicht nötig). Sparsam einsetzen: höchstens ein Effekt pro Szenenwechsel plus wenige Akzente, Stimme bleibt immer klar verständlich. Fertige und geplante Videos nie neu mischen.
   **Loop-Ende (seit 17.12.2026):** Nach dem letzten Wort steht die Schlusskarte nur noch ~1,2 s (mkdur.py schreibt end.txt). Das letzte Bild soll optisch ins erste übergehen (gleicher Hintergrund, gleiches Objekt bzw. gleiche Oxi-Position wie in der Szene `hook`), damit das Video beim Wiederholen nahtlos weiterläuft. Gibt mkdur.py eine WARNUNG wegen Leerlauf aus: Text ergänzen statt einen stummen Schluss stehen zu lassen.
   Vorschau: `python prev.py <name> auto` und die Bilder ansehen (Read). Fehler beheben, dann
   `python audio.py <name> && python render_new.py <name> "<name>" && python mixcheck_new.py <name>` (Ziel ≤ 6 % CER).
5. **Qualitäts-Agent**: 6 Standbilder aus dem fertigen Video (`ffmpeg -ss T -i ... -frames:v 1`) ansehen: Text lesbar, nichts verdeckt, Oxi sichtbar, keine leeren Szenen. Lautheit -14 LUFS. Das Ende prüfen: höchstens ~1,5 s nach dem letzten Wort, kein abgeschnittener Ton. Fakten nochmals gegen Quellen.
6. **Abgabe**: `cp series/<name>/<name>.mp4 ../<name>.mp4` (Repo-Hauptordner), Thumbnail-PNG ebenfalls, Skript als `factory/scripts/<name>.md`. Commit + push. job: videoUrl = `https://raw.githubusercontent.com/postboxcheveyo-boop/astroox-videos/main/<name>.mp4`, scriptUrl = GitHub-Link zur .md, stage «freigabe», status «Bereit zur Ansicht».
7. Lerneintrag: 1–3 Zeilen in `factory/docs/LERNEN.md` (was gut lief, was nicht), mit committen.

## Nach der Freigabe eines Shorts (stage «geplant»)
Seit 17.12.2026 gibt es **zwei Sendeplätze pro Tag**: **18:00** (Hauptplatz) und **12:00** (Zusatzplatz). Feld `time` im Studio-Dokument («18:00» oder «12:00»; fehlt es, gilt 18:00).
1. **12:00 mit Vorrat:** Sei X der früheste freie 12:00-Platz ab heute + 3 Tage. Sind alle 18:00-Plätze von X bis mindestens X+5 schon belegt (bestehender Plan oder neue Videos), dann nimm X (12:00).
2. **Sonst 18:00:** den nächsten freien 18:00-Platz nach dem letzten belegten 18:00-Platz (frühestens 4.2.2027).
3. Pro Tag und Platz höchstens ein Video. Tage, an denen ein langes Video (17:00) erscheint, bekommen keinen 12:00-Short.
4. Dokument `videos/<datum>_<name>` anlegen (kind «neu», time, ig/tt/yt false), job.plannedDate (und job.plannedTime) setzen, Caption + Hashtags in `factory/scripts/<name>.md` ergänzen.
5. Wer postet: 18:00-Videos postet der Posting-Agent (Instagram, YouTube über Windsor). 12:00-Videos plant der Buffer-Agent auf allen drei Plattformen ein (Instagram, YouTube Shorts, TikTok), weil Windsor-YouTube nur 1 Upload pro Tag erlaubt. TikTok geht für alle Videos über Buffer.
   **YouTube-24-Stunden-Regel (21.12.2026):** Buffer lässt höchstens 2 YouTube-Videos pro 24 Stunden zu und zählt dabei alle Videos des Kanals (auch Windsor-Uploads und lange Videos). Am Montag nach einem langen Video oder nach einem Buffer-Ersatz-Short schiebt der Buffer-Agent darum nur den YouTube-Teil des 12:00-Shorts auf den nächsten freien Tag (12:00). Instagram und TikTok bleiben pünktlich.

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
   - Spannungsbogen: Jedes Kapitel endet mit einer offenen Frage oder einem Versprechen für das nächste. Mindestens ein Alltagsvergleich pro Kapitel.
   - Jede Zahl mit Quelle und Rechnung in `factory/lang/<name>/skript.md`.
   - Oxi: ein Satz pro 45–60 s (10–12 insgesamt), mit `_oxi(scene, text)` immer als letzte Zeile der Szene.
   - Schluss: Frage für die Kommentare, dann die Szene `ende` mit Verweis auf ein anderes langes Video, das bei Erscheinen schon online ist.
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
