# Lernnotizen astroox: alte 2D-Shorts (16.–21.12.2026)
Die Regeln, die auch für 3D gelten, stehen kurz in LERNEN.md. Hier die vollen Einträge.

## Fabrik-Short 1: erde-stoppt (16.12.2026)
- 9 Szenen mit normalen Pausen ergaben 57 s → `python mkdur.py <name> --tight` (kurze Pausen) plus `atempo=1.05` für Helmut brachte 45 s. Skripte auf rund 85 Wörter planen.
- Untertitel mit mehr als 2 Zeilen verdecken die Grafik: lange Sätze am Doppelpunkt in zwei Zeilen teilen. Schnittpunkte aus den Wortzeiten von ElevenLabs sind genauer als die Pausensuche.
- Prüfer fand Bildfehler, die im Text nicht sichtbar sind (Flugzeug hat denselben Schwung wie du): geplante Bilder immer mitgeben. Oxis Irrtum («Pinguine am Südpol») mit Korrektur durch Helmut gibt eine gute Pointe.

## 16.12.2026 – erstes Fabrik-Video (Erde stoppt)
- Nutzer: Wisch-Geräusch bei jedem Szenenwechsel zu laut → audio.py SCENE_WHOOSH 0.45 → 0.16. Gilt für alle neuen und umgestellten Videos.
- Aufnahmen und Wortzeiten werden jetzt in factory/takes/<name>/ gesichert, damit Überarbeitungen ohne neue Credits gehen.

## 16.12.2026 – Umstellung Helmut + Oxi
- Oxi-Platzfinder hält dunkle Bildmitten (z. B. Inneres eines Schwarzen Lochs) für «frei»: bei Bildern mit Ring/Loch in der Mitte Oxi immer seitlich setzen und Standbilder prüfen.
- Kurze Story-Shorts (< 45 s Sprache) nicht nur mit Pausen auf 60 s strecken, sondern 2–3 Erzählsätze ergänzen (`_add()` in lines.py). Oxi-Satz danach auf den neuen Inhalt abstimmen.
- Oxi-Sätze kurz und klar halten: hohe Stimme verschluckt Wörter wie «Helm zu».
- Fehlende Cache-Dateien (ring_m87.png, bhmap) baut die Pipeline jetzt selbst.

## Fabrik-Short 2: ohne-raumanzug (16.12.2026)
- Neu: `python words_el.py <name> helmut.mp3 --oxi oxi.mp3 --tempo 1.1` (nach word_times.py) übernimmt die exakten Wortzeiten von ElevenLabs. Untertitel und Grafik-Einsätze sitzen damit genauer als mit der Schätzung.
- 158 Wörter ergeben mit `--tight` 75 s. Hook mit der Nahaufnahme beginnen (blubbernde Zunge), erst danach die ganze Figur zeigen.
- Prüfer: «90 Sekunden = tödlich» war falsch, es ist das Rettungsfenster aus Tierversuchen. Bei Überlebenszeiten immer «kannst» und «rund» sagen. Doppeltes Volumen heisst nur 41 % dicker.

## Fabrik-Short 3: sandwich-schmuggel (17.12.2026)
- Der Lauf vom 16.12. brach am Nutzungslimit ab, nichts war gesichert. Text und Aufnahmen liessen sich ohne neue Credits aus ElevenLabs zurückholen. Seither: direkt nach der Aufnahme committen und pushen.
- Sätze mit 4 Untertitelzeilen am Satzende in zwei Zeilen teilen; mit den Wortzeiten geht das auch nach der Aufnahme.
- Startende Raketen klein halten und den Aufstieg begrenzen, sonst fliegen sie in die Überschrift.

## Fabrik-Short 4: mikrowellen-signal (17.12.2026)
- Prüfer: Die Auflösung (Küche) stand schon im zweiten Satz. Im Hook nur das Rätsel und einen Hinweis geben, die Lösung erst nach der Hälfte; auch Thumbnail und YouTube-Titel nichts verraten lassen.
- 166 Helmut-Wörter plus 3 Oxi-Sätze ergaben 91 s. Für rund 75 s höchstens 140 Helmut-Wörter planen.
- Helmut-Takes über 60 s liefern keine Wortzeiten: `creative_transcribe_audio` mit dem Sprach-Knoten als connect_from (0 Credits) gibt sie zurück. Sätze danach in lines.py am Satzende teilen, so bleiben die Untertitel bei 2–3 Zeilen.
- Donner unter dem ersten Wort einer Szene verdeckt es («Gewitter»): Effekte leiser oder vor den Satz setzen.
- setup.sh im Hintergrund starten (über 2 Min.) und mit vollem Pfad aufrufen, sonst zeigen die Links in /home/claude/fx ins Leere.

- 2026-12-17 (Entscheid Nutzer): Neue Shorts enden kurz (Schlusskarte ~1,2 s statt 3–3,6 s, Loop zum ersten Bild). Grund: Venus-Short verlor in den letzten 7 s die meisten Zuschauer. Test an den nächsten 2–3 neuen Shorts; der Analyse-Agent vergleicht die Bindung am Schluss. Fertige und geplante Videos bleiben unverändert.

## Fabrik-Short 5: skylab-strafzettel (18.12.2026)
- Ein Short in einem Lauf (Skript bis Abgabe rund 1 1/2 Std., 619 Credits). 157 Helmut-Wörter ergaben 85 s; Scribe-Wortzeiten des Takes trafen alle 157 Wörter.
- Loop: Der Hook zeigt ab dem ersten Bild schon Station und Strafzettel, das Ende dasselbe Bild. So passt der Übergang ohne Zusatzaufwand.
- Thumbnail-Skript liegt jetzt mit im Repo (series/thumb_skylab_strafzettel.py), als Vorlage für die nächsten.

## Fabrik-Short 6: kaeltester-ort (18.12.2026)
- 151 Helmut-Wörter ergaben 75 s (543 Credits); Scribe-Wortzeiten trafen alle 151 Wörter. In vid_*.py Wortmarken immer als angezeigte Ziffern schreiben («272», «5», «4»), nicht als gesprochene Zahlwörter, sonst StopIteration.
- Untertitel mit 3 Zeilen reichen bis etwa y 1180: Pillen und Beschriftungen höchstens bis y 1100 setzen.
- Prüfer-Tipp: Bei Laborrekorden den Ort konkret nennen (Fallturm Bremen statt «Labor»), das gibt ein Bild und ist genauer.

## Fabrik-Short 7: erde-mit-ringen (19.12.2026)
- 157 Helmut-Wörter ergaben 75 s (555 Credits); Scribe-Wortzeiten trafen alle 157 Wörter. Ein Short in einem Morgenlauf (rund 1 1/2 Std.).
- Prüfer Runde 1 nur 7.4: Die echte Wendung (Ring vor 466 Mio. Jahren) als Hook nach vorne ziehen und erst später auflösen hob auf 8.4. Achtung bei Grössen: 282'000 km ist der Durchmesser der Saturnringe, nicht ihre «Breite»; Krater lagen am *damaligen* Äquator.
- Eiskappen auf earthp-Sprites nicht mit chord() zeichnen (Sprite hat Glührand, Mitte und Radius stimmen nicht), sondern per Pixelmaske auf die Planetenscheibe (alpha 255).

## Fabrik-Short 8: schnellstes-objekt (19.12.2026)
- 172 Helmut-Wörter ergaben 78 s (583 Credits); Scribe-Wortzeiten trafen alle 172 Wörter. Prüfer Runde 1: 8.7.
- In vid_*.py Wortmarken mit Komma («6,1», «3,5») gehen nicht (Komma wird entfernt → StopIteration): das Wort danach nehmen («Millionen», «Minuten»).
- Angezeigten Text in lines.py immer zusammen mit dem gesprochenen ändern; nach einer Änderung vo_split.py neu laufen lassen (meta.json stammt daraus, keine Credits).
- Weltkarten-Ausschnitt aus long/mond-weg/erde_2048.jpg (nur lesen) gibt Shorts eine echte Karte (atlantic() in vid_schnellstes_objekt.py).

## Fabrik-Short 9: sowjetbuerger (19.12.2026)
- 163 Helmut-Wörter ergaben 88 s (622 Credits); Scribe-Wortzeiten trafen alle 163 Wörter. Prüfer Runde 1 nur 7.9: Bei Geschichten die zeitliche Reihenfolge der Ursachen prüfen (Entscheid zu bleiben fiel im Juli 1991, *vor* dem Zerfall) und keine Oxi-Zeile, die einem Fakt widerspricht («Ferien ohne Rückflug» vs. angedockte Kapsel).
- Karte mit Republiken: USSR-Umriss als Polygon, per nächstem Saatpunkt in 15 Teile geteilt (vid_sowjetbuerger.py, pieces()); flache Farben mit etwas Textur-Helligkeit wirken ruhiger als die eingefärbte Satellitentextur.
- Oxi nie in die Mitte unter eine Grafik setzen: 3- bis 4-zeilige Untertitel reichen bis y ~1020 und Oxi verdeckt dann Text. Rechts (x ≥ 930) oder links (x ≤ 130) bleiben.

## Fabrik-Short 10: titan-fliegen (20.12.2026)
- 162 Helmut-Wörter ergaben 80 s (573 Credits); Scribe-Wortzeiten trafen alle 162 Wörter. Prüfer Runde 1 7.9 (zu lang, «Sauerstoffmaske» zu knapp, Seen nur «Methan»), Runde 2 8.6 mit «Zwei Tricks» als Neugier-Lücke.
- «km/h» angezeigt vs. «Kilometer pro Stunde» gesprochen: vo_split meldet 20 % CER und words_el behält nur Schätzzeiten für diese Zeilen. Aufnahme ist korrekt; Wortmarken dort aber ungenau, also Animationen in solchen Zeilen grosszügig takten (oder «km/h» auch anzeigen als «Kilometer pro Stunde»).
- ImageDraw auf einem RGBA-Bild ersetzt Pixel statt zu mischen (halbtransparente Flächen werden hart): Thumbnails auf RGB zeichnen, nur draw_on wandelt selbst um.
- Flügel für Oxi in post() hinter draw_on zeichnen (wings() in vid_titan_fliegen.py), wiederverwendbar.

## Fabrik-Short 11: tunnel-erde (20.12.2026)
- 160 Helmut-Wörter ergaben 71 s (542 Credits); Scribe-Wortzeiten trafen alle 160 Wörter. Prüfer Runde 1: 8.1. Bei Was-wäre-wenn mit Orten die Antipode nachrechnen: Von der Schweiz aus landet man im Pazifik (Meeresgrund) – Spanien → Neuseeland ist das bekannte Land-zu-Land-Paar.
- Zahlen mit Einheit lieber ausgeschrieben anzeigen («28'000 Kilometer pro Stunde» statt «km/h»): Fehlerquote blieb überall unter 8 %, Wortmarken stimmen.
- Bei Schnittbildern (Erdquerschnitt) Beschriftungen seitlich neben den Pin setzen (pin() in vid_tunnel_erde.py), sonst kollidieren sie oben mit der Unterzeile (y 495) und unten mit den Untertiteln. Bei 4–5-zeiligen Untertiteln Grafik höher setzen (Mitte y ~815, Radius 240).

## Fabrik-Short 12: wasserspeicher (20.12.2026)
- 154 Helmut-Wörter ergaben 75 s (550 Credits); Scribe-Wortzeiten trafen alle 154 Wörter. Prüfer Runde 1 7.9 (schwacher Einstieg «Im All schwebt», «12 Mrd. Lichtjahre weit weg» ist falsch → Lichtlaufzeit sagen), Runde 2 8.3.
- Buchstabierte Namen («A P M null acht …») misst Whisper als 70 % CER, weil es nach dem Doppelpunkt abbricht. Gegenprobe: nur das Teilstück transkribieren (asr.transcribe) → «APM 08279», also in Ordnung.
- Wolken-Sprites aus Rauschen brauchen eine Randabblendung (alpha × Kantenfenster), sonst sieht man bei grosser Skalierung ein Rechteck (cloud() in vid_wasserspeicher.py).
- Thumbnail auf RGB zeichnen: soft_glow auf RGBA ergab eine harte weisse Scheibe.

## Fabrik-Short 13: mars-einheiten (21.12.2026, erstes Look-2.0-Video)
- 171 Helmut-Wörter ergaben 90 s mit `--tight` (667 Credits); Scribe-Wortzeiten trafen alle 171 Wörter. Ohne --tight wären es 106 s: Für 75 s bei Geschichten höchstens ~145 Helmut-Wörter planen (Jahreszahlen ausgeschrieben zählen viele Wörter).
- Prüfer Runde 1 7.7 (Fakten 6): Pointe «ein Wort hätte sie gerettet» war falsch, es fehlte eine Umrechnung (× 4,45); «Zoll» aus dem Ideen-Titel kam im Fall gar nicht vor. Ideen-Titel vor dem Skript gegen die Quelle prüfen.
- Look 2.0 rendert rund 2 Bilder/s (90 s ≈ 22 Min.) – im Hintergrund starten und Thumbnail/Texte in der Zeit erledigen. Sonde nach hinten verschwinden lassen: zuerst Sonde, dann den Planeten darüber zeichnen.

## Fabrik-Short 14: mond-golf (21.12.2026)
- 164 Helmut-Wörter ergaben 86 s mit `--tight` (618 Credits); Scribe-Wortzeiten (connect_from = Sprach-Node im selben Flow, 0 Credits) trafen alle 170 Wörter. Prüfer Runde 1 7.7: Der Widerspruch («angeblich meilenweit») muss in den ersten Satz, nicht in den zweiten; Vergleiche fair wählen (Eisen 6 gegen Eisen 6, nicht gegen den Driver-Durchschnitt). Runde 2 8.8.
- Der Prüfer zweifelte belegte Details an (Krater, Orbit-Fotos): Bei Rückfragen die Quellenzitate mitschicken statt den Text abzuschwächen.
- Eigene Figur golfer() (einhändiger Schwung, Schwungwinkel als Parameter) und ground() mit geseedeten Kratern in vid_mond_golf.py, wiederverwendbar für Mond-Geschichten.
