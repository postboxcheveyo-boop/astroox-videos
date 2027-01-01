# astroox Content-Fabrik – Arbeitsanleitung für die Agenten

Sprache: Deutsch (Schweizer Schreibweise, «ss» statt «ß»). Marke: astroox. Maskottchen: Oxi.

**STRATEGIE ab 7.2.2027 (vom Nutzer am 22.12.2026 freigegeben): `factory/docs/STRATEGIE.md` ganz lesen.** Sie gilt für alle neuen Videos ab diesem Sendetag und geht älteren Hinweisen in dieser Anleitung vor (keine neuen 7-Fakten-Videos, 5 Shorts pro Woche, neue Bereiche, Faktencheck). Für die 3D-UMSTELLUNG bis 6.2. gilt weiterhin der Abschnitt dort. **Ab sofort bei jeder Abgabe:** `quellen` in job.post (siehe STRATEGIE.md).

## Was du lesen musst (seit 22.12.2026: nur den Teil für dein Video, das spart viel Nutzung)
Diese Datei ist der Kern und gilt immer. Dazu **nur** die Zeile, die zu deinem Auftrag passt, jede Datei einmal am Anfang, nicht nochmals zwischendurch:

| Auftrag | zusätzlich lesen |
|---|---|
| neues 3D-Short | `docs/STRATEGIE.md`, `docs/VIRALITAET.md`, `docs/MONETARISIERUNG.md`, `docs/OXI.md`, `docs/LERNEN.md`, `series3d/scenes/README.md` |
| Umbau eines alten Shorts (`art` «umbau») | `anleitung/UMBAU.md`, `docs/OXI.md`, `docs/LERNEN.md`, `series3d/scenes/README.md` |
| «Überarbeiten» eines 3D-Shorts | die Notiz, die Szene, `series3d/scenes/README.md` (Teil «Ablauf») |
| «Überarbeiten» eines alten 2D-Shorts | `anleitung/ALT_2D.md`, `docs/LERNEN_ALT2D.md` |
| langes Video | `anleitung/LANG3D.md` (neuer 3D-Look), `anleitung/LANG.md`, `docs/LERNEN_LANG.md`, `docs/MONETARISIERUNG.md`, `docs/OXI.md`, `docs/VIRALITAET.md` |
| nur einplanen nach der Freigabe | nichts weiter (lange Videos: `anleitung/LANG.md`, letzter Abschnitt) |

**Sparsam arbeiten, ohne Abstriche am Video:** Dateien suchen statt ganz lesen (`grep`, `suche.py`). Andere Szenen-Dateien nie ganz lesen (je 30–50 KB), nur die eine Funktion, die du brauchst. Bilder auf einem Bogen ansehen statt einzeln (`fertig.py --bilder`). Beim Rendern nicht nachsehen, sondern `fertig.py` warten lassen. Gespart wird nie bei: Faktencheck, unabhängiger Prüfer, unabhängige Bildprüfung, eigene neue Bildideen, Korrekturrunden.

## Harte Regeln
0. **Keine KI-Bilder und keine KI-Videoclips** (creative_generate_image, creative_generate_video und ähnliche) für Videos oder Thumbnails erzeugen, solange der Nutzer das nicht ausdrücklich freigegeben hat (Entscheid 17.12.2026: «Schritt 2» frühestens Mitte Januar und nur mit seiner Einwilligung). Erlaubt sind Stimme, die Sound-Bibliothek in factory/assets und selbst gezeichnete Grafiken.
1. Bereits geplante oder erstellte Videos (Studio-Sammlung «videos», alle Dateien im Repo-Hauptordner) **niemals** ändern, verschieben oder löschen. Einzige Ausnahme: die vom Nutzer bestätigte 3D-Umstellung (Abschnitt «3D-UMSTELLUNG»); auch dort entsteht immer eine neue Datei `<name>-3d.mp4`, die alte bleibt.
2. Keine API-Schlüssel oder Passwörter speichern, ausgeben oder in Webfelder eingeben.
3. Nichts wird gepostet, bevor der Nutzer das fertige Video im Studio freigegeben hat (stage «geplant»).
4. Pro Lauf höchstens **ein** Video bis «freigabe» bringen (Credits und Rechenzeit). Bis die 3D-Umstellung fertig ist, haben die Shorts in jedem Lauf Vorrang; lange Videos pausieren.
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
3. Arbeitsordner der Shorts: `/home/claude/fx/series` (= factory/series). Lies zuerst, was in der Tabelle «Was du lesen musst» zu deinem Auftrag steht.

## Ablauf eines Shorts in 3D (Standard für ALLE neuen Shorts seit 22.12.2026)
**Der Nutzer will jedes neue Short genau so wie `Pluto 3D neu` (scenes/pluto3d.py): gleich dicht, gleich flüssig, gleicher Look.** Der alte 2D-Weg («Look 2.0», `vid_<name>.py`, render_new.py) ist nur noch für das Überarbeiten alter Jobs da, die schon so gebaut wurden.

**Mehrere Agenten gleichzeitig (seit 22.12.2026, Wunsch des Nutzers):** Drei Produktions-Agenten (1, 2, 3) und manchmal Claude im Chat arbeiten parallel, jeder in seiner eigenen Umgebung an einem **anderen** Video. So wird Doppelarbeit verhindert:
- **Reservieren:** Job lesen, dann `busy` = ISO-Zeit jetzt und `agent` = dein Name per db_write mit ifVersion schreiben. Schlägt das wegen der Version fehl, hat ein anderer Agent ihn genommen: neu lesen, den nächsten Job nehmen. Erst nach erfolgreicher Reservierung anfangen.
- `busy` mindestens alle 30 Min. erneuern. Einen Job mit `busy` jünger als 60 Min. nie anfassen. Ist `busy` älter und die Station noch nicht «freigabe», ist der Lauf abgebrochen: übernehmen und mit dem weitermachen, was im Repo liegt. Am Ende `busy` auf "" setzen.
- **Repo:** nur eigene Dateien ändern (Szene, Skript, Aufnahmen, Thumbnail, neue Requisiten). Gemeinsame Dateien (`stage3d.py`, `bausteine.py`, `props3d.py`, `lines.py`, `ablaeufe.py`, `LERNEN.md`) nur ergänzen, nie umbauen. Klein und oft committen: `git pull --rebase`, dann push, bei Ablehnung wiederholen. Konflikt in einer Liste: **beide** Seiten behalten. Nie force-push.
- **Nutzungslimit:** Ein Lauf kann jederzeit am Limit abbrechen. Darum nach jeder Station committen und pushen (Text, Modelle, Regie-Entwurf), und beim Übernehmen eines abgebrochenen Jobs immer mit dem weitermachen, was im Repo liegt.
- Neue Requisiten: vorher `git pull`, vielleicht hat ein anderer Agent sie gerade gebaut. Eindeutige Namen verwenden.

**VORRAT-PHASE bis 3.1.2027 (Wunsch des Nutzers, 22.12.2026):** Solange die doppelte Nutzung läuft (bis 4.1.2027, 01:00), bauen **alle drei** Produktions-Agenten weiter, auch wenn die 3D-Umstellung fertig ist. Reihenfolge immer: (1) Überarbeiten-Wünsche, (2) offene Jobs mit `ersatzFuer`, (3) freigegebene Shorts-Ideen (Status «ok», noch kein Job mit gleicher id) für Sendetage ab 8.2.2027 nach STRATEGIE.md.
- **Welche Idee?** Der Vorrat soll zum Mix 3 Weltall / 1 extreme Erde / 1 wahre Geschichte passen: Zähle die Shorts-Jobs ohne `ersatzFuer`, die noch nicht gepostet sind, nach `bereich` und nimm den Bereich, dem am meisten fehlt, darin die Idee mit dem höchsten Score. Fehlt `bereich` in einer Idee, gilt Weltall. «Körper», «KI & Zukunft» und «Leben» erst ab Sendetag April 2027 (siehe unten, ab dem 41. Vorrat-Short).
- **Bündeln (Wunsch des Nutzers, 22.12.2026):** Verwandte Kulissen nacheinander bauen, weil die 3D-Teile dann schon da sind. Beim Anlegen des Jobs das Feld `kulisse` setzen (ein Wort: Mond, Mars, Eis, Höhle, Tiefsee, Wüste, Vulkan, Kapsel, Labor, Stadt …). Haben im gewählten Bereich mehrere Ideen fast den gleichen Score (höchstens 0,5 Unterschied), nimm die, deren Kulisse in den letzten Tagen schon gebaut wurde (`kulisse` in den Jobs, `git pull`, dann `python3 series3d/suche.py <Wörter>`). Der Mix und ein deutlich besserer Score gehen immer vor. Gleiche Kulisse heisst nicht gleiches Bild: Die 3 neuen Bildideen pro Video bleiben Pflicht. Beim **Einplanen** kommen zwei Videos mit gleicher `kulisse` nie in dieselbe Woche.
- **Job anlegen und reservieren in einem Schritt:** db_write op «set» auf `jobs/<idee-id>` **ohne** ifVersion mit title, format, bereich, stage «skript», status, busy (jetzt), agent (dein Name), approved false, note "", error "", log. Wird das abgelehnt, hat ein anderer Agent die Idee schon: die nächste nehmen.
- **Fakten:** Viele Ideen vom 22.12. sind noch ungeprüft. Der Faktencheck aus STRATEGIE.md kommt vor den Aufnahmen. Stimmt der Kern der Geschichte nicht, job.error mit Grund setzen und die nächste Idee nehmen, nie zurechtbiegen.
- **Obergrenze:** keine (Entscheid des Nutzers, 22.12.2026 18:05: die doppelte Nutzung so gut wie möglich ausnützen). Aufhören nur, wenn keine passende freigegebene Idee mehr da ist. Die ersten 40 Vorrat-Shorts (8.2. bis Ende März) nach dem Mix 3/1/1. Ab dem 41. gilt der April-Mix aus STRATEGIE.md (pro 20 Shorts etwa 9 Weltall, 4 Erde, 3 Geschichten, 3 Körper, 1 Weitere); dann dürfen auch «Körper» und «KI & Zukunft» gebaut werden. Fehlt ein Bereich ganz, den nächsten nehmen statt aufzuhören.
- Der Ideen-Agent läuft bis 3.1.2027 zweimal täglich (11:43 und 17:43), danach wieder einmal (11:43).
- Lange Videos und das Einplanen nach der Freigabe macht weiterhin nur Produktions-Agent 1.
- Ab 4.1.2027 bauen Agent 2 und 3 nur noch offene Jobs mit `ersatzFuer` und Überarbeitungen.

**Qualitäts-Massstab (Wunsch des Nutzers, 22.12.2026):** «So wie die Videos jetzt sind, müssen sie bleiben, sie sind sehr gut.» Vergleich für jedes neue Short sind `pluto3d` und `filzstift` (vom Nutzer freigegeben). Nie Qualität für Tempo opfern: Fehlt ein Bild oder eine Figur, wird es nie weggelassen oder durch Text ersetzt, sondern aus vorhandenen Teilen gebaut oder (im Rahmen von «Höchstens 12 neue 3D-Teile») neu modelliert. Vor der Abgabe den eigenen Kontaktbogen neben den von `filzstift.mp4` legen: gleich dicht, gleich viele eigene Bildideen, nichts Leeres. Ist das neue Video schwächer, weiterarbeiten. Lager benutzen heisst nicht, immer dieselben Bilder zu zeigen: pro Video mindestens 3 Bildideen, die es so noch in keinem Video gab.

**3D-UMSTELLUNG (vom Nutzer am 22.12.2026 ausdrücklich bestätigt):** Ab 26.12.2026 erscheint **ein Short pro Tag um 18:00, nur noch im 3D-Look**. Den 12:00-Platz gibt es ab dann nicht mehr. Der Plan bis 5.2.2027 steht in `factory/posting_plan.json`; zu jedem Tag mit Feld `ersatz` gehört ein Job im Studio (`ersatzFuer` = Sendetag, `plannedDate` gleich). Zwei Arten:
- `art` «neu» (oder kein Feld `art`): neue Geschichte aus der Idee mit gleicher id, ganze Kette (Skript, Prüfer, Stimme, 3D).
- `art` «umbau»: ein vorhandenes Video (`quelle`) wird in 3D neu gebaut, siehe «Umbau» unten.

*Welches als Nächstes?* Immer der nicht reservierte Job mit dem **frühesten** `ersatzFuer`, der noch nicht auf «freigabe», «geplant» oder «gepostet» steht. Ziel: mindestens 3 Tage vor dem Sendetag auf «freigabe». Schaffst du einen Job sicher nicht mehr bis 17:00 am Vortag, überspringe ihn (status sagt es) und nimm den nächsten. Erst wenn alle Jobs mit `ersatzFuer` fertig sind, kommen freigegebene Ideen ohne Job dran (Sendetage ab 8.2.2027, nach STRATEGIE.md).

*Umbau:* **`anleitung/UMBAU.md`** (Name, Text, Aufnahmen, Bild; auch der Sonderfall 6.2.2027 `3d-sowjetbuerger`).

*Bei der Abgabe (beide Arten)* zusätzlich in den Job schreiben: `post` = {file: "<name>.mp4", ytTitle: "<Titel> #shorts" (höchstens 100 Zeichen), caption: "<Caption mit #fy #fürdich>", quellen: [2–4 https-Links]}. Beim Umbau Titel und Caption aus posting_plan.json übernehmen und nur korrigieren, was nicht mehr stimmt. Ohne `post` kann das Video nicht gesendet werden.
*Nach der Freigabe* (stage «geplant», approved true) ist nichts einzuplanen und kein neues Dokument anzulegen: nur job.status = «Eingeplant für <Datum> um 18:00» setzen und im bestehenden `videos`-Dokument dieses Datums (Feld `ersatzJob` = Job-id) title auf den neuen Titel, file auf die neue Datei und `ersetzt` auf den alten Dateinamen setzen. Das Senden übernehmen die Sende-Tasks.
*Sicherheitsnetz:* Ist ein Video am Vortag um 18:00 nicht freigegeben, läuft das alte Video. Alte Dateien nie löschen oder überschreiben.

**Höchstens 12 neue 3D-Teile pro Short (vom Nutzer beschlossen am 23.12.2026, spart Nutzung):** Bisher waren es im Schnitt 27. So geht es ohne schwächere Bilder:
- **Vor dem Modellieren eine Teileliste machen:** alle Dinge, die das Skript zeigt, links; rechts der Fund aus `suche.py` (auch verwandte Wörter probieren). «Passt» heisst: Der Zuschauer erkennt es sofort. Bilder der Funde auf EINEM Bogen ansehen (`suche.py --bild a b c …`).
- **Vorhandenes zuerst, auch abgewandelt:** andere Grösse, Drehung, Ausschnitt, Farblicht, mehrere Teile zusammen, Gesicht mit `P.eyes`, Bausteine und Planeten aus Code. Das zählt nicht als neu.
- **Neu modelliert wird nur, was die Geschichte trägt** (Hauptding, Pointe, der wichtigste Beweis), höchstens 12 Teile. Mehrere Zustände oder Bewegungen desselben Dings und fehlende Bewegungen vorhandener Figuren zählen als ein Teil. Nebendinge, die im Lager fehlen, durch eine andere Bildidee mit vorhandenen Teilen ersetzen.
- **Damit sich die Videos nicht gleichen:** Die 3 neuen Bildideen pro Video bleiben Pflicht. `suche.py` zeigt, wo ein Teil schon vorkam: Das grosse Hauptbild (Einstieg, Pointe, Thumbnail) nie aus einem Video der letzten 7 Sendetage wiederholen.
- Reichen 12 wirklich nicht, ohne dass das Bild schwächer wird: bis 15, Grund in einem Satz in `aufwand.hakt`. Schon begonnene Jobs mit mehr Teilen normal fertig bauen, nichts wegwerfen.

**Folgen, Liken, Kommentieren (vom Nutzer beschlossen am 25.12.2026, Variante A):** Gilt für Videos, die ab jetzt gebaut werden. Fertige und freigegebene Videos nie dafür ändern.
- **Shorts, Test mit jedem zweiten Video:** Sendetag mit **geradem Tagesdatum** = mit Schild, ungerades = ohne. Vorrat ohne Sendetag: umgekehrt wie beim zuletzt gebauten Vorrat-Video. Im Job immer das Feld `schild` setzen (true oder false), sonst lässt sich der Test nicht auswerten. Sonst nichts am Video wegen des Tests ändern.
- **Das Schild:** `P.folge_schild(x, y, t0)` (bausteine.py), genau einmal, rund 2,2 s, bei 60–70 % der Länge, während die Geschichte weiterläuft; nie während einer Pointe, bei Todesfällen oder über Wichtigem. Direkt neben Oxi, Tafel nicht hinter seinem Kopf (rund 330 Punkte daneben), Oxi zeigt darauf oder hält den Stiel. **Nur Bild:** kein gesprochener Satz, keine Untertitel, kein eigener Ton ausser einem leisen Plopp. Text nicht ändern, kein «Like», kein «Kommentiere» (Instagram wertet solche Aufrufe ab).
- **Kommentare:** nur als echte Frage zum Thema im Beschreibungstext (`post.caption`), wie bisher.
- **Nie:** zwei Bitten auf einmal, «Like, wenn …», Belohnungen, Bitten in den ersten 15 Sekunden.
- **Lange Videos** (nur YouTube): siehe `anleitung/LANG.md`, «Bitte um Like und Abo».

1. **Umgebung:** `bash factory/setup.sh && bash factory/setup3d.sh` → «factory ready» und «3D ready». Danach `series3d/scenes/README.md` ganz lesen und die zwei Bilder `katalog_ablaeufe.jpg` und `katalog_bausteine.jpg` in `series3d/scenes/` ansehen. Alles andere im Lager (über 650 Teile) findest du mit `python3 series3d/suche.py <wort> …`, das Bild dazu mit `suche.py --bild <teil> …`. **Zuerst nehmen, was da ist.**
2. **Skript:** Zuerst in `docs/VIRALITAET.md` den Abschnitt «Spannungsaufbau» lesen (`grep -A 14 "## Spannungsaufbau" factory/docs/VIRALITAET.md`): Einsatz bis Sekunde 8, neuer Haken bei Sekunde 30–40, früh gezeigtes Ding als Lösung am Schluss. Pflicht für neue Skripte. Dann wie unten (Zeilen, Prüfer, Score ≥ 8.0), aber 61–80 s lang: 13–17 Sätze, davon 3–4 Oxi-Zwischenrufe. Kurze Sätze, in jedem Satz etwas, das man zeigen kann. Szenen: `hook`, dann 5–7 Szenen. Der Text kommt in eine eigene Datei `series/lines.d/<name>.py` (nicht unten an lines.py anhängen). Kein `end` mit Kommentarfrage; der letzte Satz ist die Pointe und passt zum Anfang. Bei Geschichten kein Fakten-Zähler (`counter=None` in `direct`).
3. **Stimme:** wie unten (vo_split.py, word_times.py, Aufnahmen sofort sichern). Statt mkdur.py: `python3 series3d/mk3d.py <name>` → zeigt Länge (Pflicht 61–80 s) und alle Wortzeiten.
4. **Regie:** `python3 series3d/new3d.py <name>` legt `scenes/<name>.py` als lauffähiges Gerüst an: Szenen in Abschnitte geteilt, die von selbst hinein- und hinausfahren, Wortzeiten, Oxi-Grundregie, Ton. Benutze im Skript die **Szenen-Schlüssel des Formats**, dann ist der Ablauf schon vorbereitet: «Extremtest» `hook, da, stufe1–stufe4, wende, ende` (laufende Anzeige, Umgebung wird schlimmer), «Unglaublich, aber wahr» `hook, ort, spur1, spur2, loesung, ende` (Ort und Jahr, falsche Spuren, Enthüllung). Das Gerüst gibt nur die Reihenfolge; Bilder, Farben, Gags und Pointen sind in jedem Video eigen, und passt die Geschichte nicht hinein, eigene Schlüssel nehmen. Dann die Szenen mit Bausteinen und Requisiten füllen: 2–4 Bildideen pro Szene, alle 1–2,5 s etwas Neues. Fehlt etwas im Lager: in `blender/lager/` modellieren (höchstens 12 neue Teile, Regel oben) (Anleitung im README), rendern, mit pack_library.py ablegen und mit committen (das Lager wächst mit jedem Video). `<name>` ist auch ein Python-Name: nur a–z, 0–9 und «-»; die Datei heisst mit «_».
   **Musik abwechseln (Wunsch des Nutzers, 25.12.2026, nur neue Shorts):** «suspense» gibt es dreimal (`suspense`, `suspense_2`, `suspense_3`), «playful» und «mysterious» je zweimal (`_2`). Vor der Regie in den Jobs nachsehen, welches Stück (Feld `musik`; fehlt es, gilt das Stück ohne Nummer) an den 3 Sendetagen davor und danach läuft, und ein anderes nehmen; geht das nicht auf, mindestens nie dasselbe wie am Tag davor oder danach. Ohne Sendetag (Vorrat) den Vorschlag von `new3d.py` lassen, er wechselt der Reihe nach. Passt eine andere Stimmung ebenso gut (`upbeat`, `epic`, `warm`), gern diese. Fertige und freigegebene Videos behalten ihre Musik, auch beim Überarbeiten.
   **3D-Höhepunkt mit Three.js (Entscheid des Nutzers, 1.1.2027, nur neue Shorts, deren Regie noch nicht begonnen ist):** 1–2 Stellen pro Video, zusammen höchstens rund 10 s, als echte 3D-Kamerafahrt, am liebsten der Hook oder ein Sturz/Flug/Ortswechsel. Anleitung: `three/README.md` (nur lesen, wenn du die Szene baust), Vorlage `three/szenen/beispiel_gewicht.js`. Render **vor** Schritt 6: über die Render-Station auf dem Laptop des Nutzers, wenn sie offen ist, sonst `python3 series3d/three3d.py <name>` in der Cloud (Ablauf in `three/README.md`). Passt keine Stelle oder gelingt sie nach zwei Korrekturrunden nicht: weglassen und im Job-Log sagen, das Video bleibt dann wie bisher. Geplante, fertige und freigegebene Videos sowie «Umbau» nie umstellen.
5. **Vorschau:** Oxi-Testposen (`--oxi --only`) und mindestens 2 Bilder pro Szene **ansehen**, auf einem Bogen: `python3 fertig.py <name> --bilder 1,4,7,…` (12 pro Bogen). Nichts verdeckt, nichts leer, Oxi schaut zum Wichtigen, Text lesbar. Eine Stelle, die unklar ist, gross ansehen (`stage3d.py --preview`). Korrigieren, bis es so gut ist wie Pluto. Danach `python3 ablaeufe.py ton <name>` (Geräusche aus dem Bild; eigene Akzente in `dazu`).
6. **Rendern:** Vorher Regie, Skript und Aufnahmen committen und pushen. `python3 fertig.py <name> --oxi` (rund 40 Min.), dann `python3 fertig.py <name>` (rund 10 Min.), beide mit timeout 600000. Der Befehl wartet selbst; steht am Ende «LAEUFT NOCH», denselben Befehl nochmals aufrufen, sonst nichts tun. Den Lauf nie beenden, solange etwas läuft, und nie zwei Render oder Blender-Läufe gleichzeitig. **Nach einer Korrektur derselbe Befehl:** Er erkennt die geänderten Szenen und rendert nur sie neu, der Bogen `/tmp/<name>_neu.jpg` zeigt nur diese.
7. **Qualität:** `fertig.py` ruft am Schluss check3d.py auf; es muss «ALLES OK» melden (jeden gemeldeten Punkt ansehen und beheben), dann den Kontaktbogen und 6 grosse Standbilder ansehen. Ein separater Sub-Agent bekommt nur Kontaktbogen, Standbilder und Skript und nennt die 3 schwächsten Stellen; diese verbessern (Oxi-Bilder sind zwischengespeichert, neu gerendert werden nur die geänderten Szenen).
8. **Abgabe:** wie unten Punkt 6 (`<name>-3d.mp4` als `<name>.mp4`), dazu `scenes/<name>.py`, neue Requisiten und ein Lerneintrag.

## Skript, Stimme, Abgabe (gilt für alle Shorts)
1. **Skript-Agent**: aus Idee (+ note) 6–9 Zeilen, 30–45 s. Eintrag in `series/lines.py`:
   `VIDEOS["<name>"] = [(szenen_key, gesprochen, angezeigt), ...]`, Oxi-Zwischenrufe mit viertem Element `"oxi"` (docs/OXI.md); erste Szene `hook`, letzte `end` (Pointe, keine Frage an die Zuschauer). **Schluss kurz (seit 17.12.2026):** Die Kommentarfrage höchstens 8 Wörter, danach kein weiterer Satz. Gesprochen: Zahlen als Wörter, schwierige Namen phonetisch; angezeigt: Ziffern.
2. **Prüfer-Agent**: starte einen *separaten Sub-Agenten* (Agent-Tool), der nur das Skript, den Favoriten-Titel, die Thumbnail-Idee und VIRALITAET.md sieht. Er gibt Scores, Gesamt-Score, 3 Änderungen, Faktencheck. Überarbeiten, bis Score ≥ 8.0 (max. 3 Runden). Unter 8 nach 3 Runden: job.error setzen und Idee dem Nutzer melden.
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
4. **Video:** 3D wie oben. Alte 2D-Jobs («Look 2.0»): `anleitung/ALT_2D.md`.
5. **Qualitäts-Agent**: 6 Standbilder aus dem fertigen Video (`ffmpeg -ss T -i ... -frames:v 1`) ansehen: Text lesbar, nichts verdeckt, Oxi sichtbar, keine leeren Szenen. Lautheit -14 LUFS. Das Ende prüfen: höchstens ~1,5 s nach dem letzten Wort, kein abgeschnittener Ton. Fakten nochmals gegen Quellen.
6. **Abgabe**: `cp series/<name>/<name>.mp4 ../<name>.mp4` (Repo-Hauptordner), Thumbnail-PNG ebenfalls, Skript als `factory/scripts/<name>.md`. Danach `python3 factory/yt_thumbs/machen.py <name>` (im Repo-Hauptordner; `<name>` = Name der Videodatei ohne .mp4) → `factory/yt_thumbs/<name>.jpg`, das der Posting-Agent bei YouTube als Thumbnail hochlädt (seit 25.12.2026). Commit + push. job: `musik` = Name des Musikstücks aus der Regie, videoUrl = `https://raw.githubusercontent.com/postboxcheveyo-boop/astroox-videos/main/<name>.mp4`, scriptUrl = GitHub-Link zur .md, stage «freigabe», status «Bereit zur Ansicht».
   **Aufwand messen (Wunsch des Nutzers, 22.12.2026):** Bei jeder Abgabe eines Shorts im Job das Feld `aufwand` setzen, ehrlich und ohne extra Aufwand: {start, ende (ISO), szeneKB (Grösse von scenes/<name>.py), neueTeile (selbst modellierte 3D-Teile, Ziel höchstens 12), renderKomplett, renderNurSzenen (Anzahl Läufe), pruefrundenBild, neueAnleitung (true, wenn mit `ablaeufe.py` und `fertig.py` gebaut), hakt (ein Satz, was an den neuen Werkzeugen nicht gut lief, sonst "")}.
7. Lerneintrag: 1–3 Zeilen, nur was wirklich neu ist (keine Wiederholung bekannter Regeln, keine Statistik): Shorts in `factory/docs/LERNEN.md`, lange Videos in `docs/LERNEN_LANG.md`. Neue Lager-Teile mit einer Zeile in `series3d/scenes/LAGER.md`. Mit committen.

## Nach der Freigabe eines Shorts (stage «geplant»)
Seit 26.12.2026 gibt es **einen Sendeplatz pro Tag: 18:00**. (Der 12:00-Platz läuft am 25.12.2026 aus; dort nichts mehr einplanen.)
0. Hat der Job `ersatzFuer`, gilt «3D-UMSTELLUNG» oben, nicht diese Liste.
1. Sonst: der nächste freie 18:00-Platz nach dem letzten belegten, frühestens **8.2.2027** (Montag). Shorts nur **Mo, Di, Do, Fr, Sa** (5 pro Woche), Mittwoch und Sonntag auslassen. Mix pro Woche: 3 Weltall, 1 extreme Erde, 1 wahre Geschichte; der nächste Platz bekommt den Bereich, der in dieser Woche noch fehlt. Nie zwei Videos mit gleicher `kulisse` in derselben Woche.
2. Dokument `videos/<datum>_<name>` anlegen (kind «neu», time «18:00», ig/tt/yt false), job.plannedDate und job.plannedTime setzen, Caption + Hashtags in `factory/scripts/<name>.md` ergänzen.
3. Wer postet: bis 5.2.2027 der Task «Weltall-Videos täglich posten», danach der Posting-Agent (Instagram, YouTube über Windsor). TikTok geht über den Buffer-Agenten.

## Ablauf eines langen Videos (8–10 Min., nur YouTube)
Gilt für Jobs mit format «Langes Video», macht nur Produktions-Agent 1. **Ganze Anleitung samt «Nach der Freigabe eines langen Videos»: `anleitung/LANG.md`.**
