# astroox Content-Fabrik – Arbeitsanleitung für die Agenten

Sprache: Deutsch (Schweizer Schreibweise, «ss» statt «ß»). Marke: astroox. Maskottchen: Oxi.

## Harte Regeln
1. Bereits geplante oder erstellte Videos (Studio-Sammlung «videos», alles bis 3.2.2027, alle Dateien im Repo-Hauptordner) **niemals** ändern, neu rendern, verschieben oder löschen.
2. Keine API-Schlüssel oder Passwörter speichern, ausgeben oder in Webfelder eingeben.
3. Nichts wird gepostet, bevor der Nutzer das fertige Video im Studio freigegeben hat (stage «geplant»).
4. Pro Lauf höchstens **ein** Video bis «freigabe» bringen (Credits und Rechenzeit).
5. Jede Zahl im Skript braucht eine Quelle und wird nachgerechnet.

## Studio (Datenbank)
Artefakt «astroox Studio», slug `c1eb72e6-49ac-4736-95ef-7b926e68fe76`. Tools: db_list, db_get, db_query, db_write (ein bestehendes Dokument nur mit ifVersion aus dem letzten Lesen schreiben).
- `ideas/<id>`: status neu | ok | nein, note (Wunsch des Nutzers), decidedAt
- `jobs/<id>` (gleiche id wie die Idee): title, format, stage, status (ein Satz, was gerade passiert), error, scriptScore, scriptUrl, videoUrl, thumbUrl, plannedDate, note, approved, log (Liste kurzer Einträge)
  - stages: skript → pruefung → stimme → video → qualitaet → freigabe → geplant → gepostet
  - Nutzer klickt «Überarbeiten»: stage wird «video», note sagt, was zu ändern ist. Dann die Aufnahmen aus factory/takes/<name>/ wiederverwenden (keine neuen Credits), nur ändern, was die Notiz verlangt, neu rendern, prüfen, wieder auf «freigabe».
  - Nutzer klickt «Freigeben»: stage wird «geplant», approved true.
- `agents/<id>`: lastRun (ISO), lastStatus ok | fehler | läuft, lastNote
- `videos/<id>`: Posting-Plan (date, title, kind, file, ig, tt, yt). Neue Fabrik-Videos mit kind «neu».
- `stats/<JJJJ-Www>`: week, kpis [{label, value, delta}], best, lesson

## Umgebung einrichten (jeder Lauf)
1. Repo anhängen: Tool `add_repo` mit owner `postboxcheveyo-boop`, repo `astroox-videos`, access `push`; dann so klonen, wie das Tool es sagt, aber schlank:
   `git clone --depth 1 --filter=blob:none --sparse <url> astroox-videos && cd astroox-videos && git sparse-checkout set factory`
2. `bash factory/setup.sh` → muss «factory ready» ausgeben.
3. Arbeitsordner der Shorts: `/home/claude/fx/series` (= factory/series). Lies dort zuerst `../docs/MONETARISIERUNG.md`, `../docs/LERNEN.md`, `../docs/OXI.md`, `../docs/VIRALITAET.md`.

## Ablauf eines Shorts
1. **Skript-Agent**: aus Idee (+ note) 6–9 Zeilen, 30–45 s. Eintrag in `series/lines.py`:
   `VIDEOS["<name>"] = [(szenen_key, gesprochen, angezeigt), ...]`, Oxi-Zwischenrufe mit viertem Element `"oxi"` (docs/OXI.md); erste Szene `hook`, letzte `end` (Frage an Zuschauer). Gesprochen: Zahlen als Wörter, schwierige Namen phonetisch; angezeigt: Ziffern.
2. **Prüfer-Agent**: starte einen *separaten Sub-Agenten* (Agent-Tool), der nur das Skript und VIRALITAET.md sieht. Er gibt Scores, Gesamt-Score, 3 Änderungen, Faktencheck. Überarbeiten, bis Score ≥ 8.0 (max. 3 Runden). Unter 8 nach 3 Runden: job.error setzen und Idee dem Nutzer melden.
3. **Stimmen-Agent**: Helmut erzählt, Oxi ruft dazwischen (siehe docs/OXI.md). ElevenLabs-Connector `creative_generate_speech`, model `eleven_v4`, generations_count 1:
   - Helmut: voice_id `JiW03c2Gt43XNUQAumRP`, Text = alle Helmut-Zeilen, getrennt durch Leerzeilen.
   - Oxi: voice_id `kWMPlWxejKeWQl1yXPc7` (Tibble Tink), Text = alle Oxi-Zeilen, getrennt durch Leerzeilen.
   Vorher `account_get_usage` prüfen: reichen die Credits nicht, stage bleibt «stimme», status «Wartet auf ElevenLabs-Credits», Nutzer informieren. MP3s über die Download-URLs (creative_get_flow_run_status) mit curl laden, dann
   `python vo_split.py <name> helmut.mp3 --oxi oxi.mp3 --tempo 1.1` (Helmut 10 % schneller, so klingt er noch natürlich) → Helmut-Zeilen ≤ 8 % CER, Oxi-Zeilen ≤ 15 %, sonst nur diese Zeilen einzeln neu erzeugen und `i=datei.mp3` anhängen.
   **Wortzeiten mitspeichern:** creative_get_flow_run_status liefert pro Aufnahme `media[].words`. Speichere sie als `<aufnahme>.words.json` neben die MP3 (z. B. helmut.words.json) – vo_split schneidet dann exakt an Wortgrenzen.
   **Aufnahmen sichern:** alle MP3 + .words.json nach `factory/takes/<name>/` kopieren, dazu eine README.txt mit dem genauen vo_split- und mkdur-Befehl, und mit committen. So kann ein Video später ohne neue Credits überarbeitet werden.
   Danach `python word_times.py <name> && python mkdur.py <name>` (7-Fakten-Format: `--fakt`). Jedes Short dauert mindestens 60 Sekunden; reicht der Text nicht, Szenen oder Oxi-Zeilen ergänzen.
4. **Video-Agent**: `series/vid_<name>.py` schreiben (Vorlagen: `vid_test_oxi.py` mit Oxi, `vid_test_oxi2.py` mit sprechendem Oxi, `vid_sonne_820.py`, `vid_venus_tag.py`, Bausteine in kit6.py/kit5.py/sunkit.py). Pro Szene eine Funktion mit klarer Grafik im Bereich y 560–1150; Untertitel liegen bei y 1250–1450. Oxi gemäss OXI.md fast die ganze Zeit im Bild: `def post(V, im, t, i): return oxi(im, V, t, x=..., y=..., s=...)`.
   Vorschau: `python prev.py <name> auto` und die Bilder ansehen (Read). Fehler beheben, dann
   `python audio.py <name> && python render_new.py <name> "<name>" && python mixcheck_new.py <name>` (Ziel ≤ 6 % CER).
5. **Qualitäts-Agent**: 6 Standbilder aus dem fertigen Video (`ffmpeg -ss T -i ... -frames:v 1`) ansehen: Text lesbar, nichts verdeckt, Oxi sichtbar, keine leeren Szenen. Lautheit -14 LUFS. Fakten nochmals gegen Quellen.
6. **Abgabe**: `cp series/<name>/<name>.mp4 ../<name>.mp4` (Repo-Hauptordner), Thumbnail-PNG ebenfalls, Skript als `factory/scripts/<name>.md`. Commit + push. job: videoUrl = `https://raw.githubusercontent.com/postboxcheveyo-boop/astroox-videos/main/<name>.mp4`, scriptUrl = GitHub-Link zur .md, stage «freigabe», status «Bereit zur Ansicht».
7. Lerneintrag: 1–3 Zeilen in `factory/docs/LERNEN.md` (was gut lief, was nicht), mit committen.

## Nach der Freigabe (stage «geplant»)
Nächstes freies Datum nach dem bestehenden Plan (ab 4.2.2027, Studio «videos» prüfen) wählen, Dokument `videos/<datum>_<name>` anlegen (kind «neu», ig/tt/yt false), job.plannedDate setzen, Caption + Hashtags in `factory/scripts/<name>.md` ergänzen. Der Posting-Agent postet es an diesem Tag.

## Lange Videos mit Helmut + Oxi (seit 16.12.2026)
1. Oxi-Sätze in `<proj>/script.py` mit `_oxi(scene, text)` anhängen (immer als letzte Zeile einer Szene, damit die Zeilennummern der Szenen gleich bleiben). Ca. 1 Oxi-Satz pro 45–60 s.
2. `python3 prep_el.py <proj>` teilt den Text in Takes (≤ ~2400 Zeichen) → `<proj>/el/helmut_N.txt`, `oxi.txt`.
3. Jeden Take mit ElevenLabs erzeugen (eleven_v4, Helmut JiW03c2Gt43XNUQAumRP, Oxi kWMPlWxejKeWQl1yXPc7), mit `fetch_takes.py` nach `<proj>/el/` laden.
   Lange Takes (> ~60 s) liefern KEINE Wort-Zeitstempel: dann den Take mit `creative_transcribe_audio` (eleven_scribe_v1, kostet 0 Credits) transkribieren und dessen `words` als `helmut_N.words.json` speichern.
4. `python3 make_vo_el.py <proj>` schneidet an den Wortgrenzen, Tempo 1.1, prüft jede Zeile mit Whisper (Zahlen als Ziffern sind ok).
5. `python3 run.py <proj> timeline`, dann `run.py <proj> render 0 2` und `render 1 2` parallel.
6. `python3 finish_long.py <proj> <mp4> <srt> <youtube-text.md>` → fertiges Video (-14 LUFS), Untertitel, Kapitel im YouTube-Text.
