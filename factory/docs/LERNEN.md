# Lernnotizen astroox (lange Videos)

## Video 1: Schwarzes Loch (14.12.2026)
Neu ausprobiert:
- Echt berechnetes Schwarzes Loch (Raytracer in C, Schwarzschild-Metrik): Linseneffekt, Bogen der Scheibenrückseite, Doppler-Helligkeit. Pro Kameraposition eine "Linsenkarte", danach pro Bild nur Texturverschiebung → schnell.
- Filmischer Soundtrack statt Short-Beat: Klangflächen, Hall (Faltung), Swells vor Kapiteln, echte Stille beim Horizont.
- Kapitelkarten + YouTube-Kapitel, dezente Untertitel unten, Endbildschirm-Layout eingebaut.
- Physikalisch korrekte Lichtstrahlen im Diagramm (gleiche Bahngleichung wie der Raytracer).
Gelernt:
- Whisper-Prüfung kappt kurze Sätze (Token-Limit) → hohe Fehlerquote ist oft ein Messfehler, nicht die Stimme. Echte Fehler: "fährst" statt "fällst", "ihr" statt "dir" → umformulieren hilft.
- ß im Sprechtext behalten (Füße, groß), im Untertitel ss.
- Skript mit ~1000 Wörtern ergibt mit Pausen nur ~7:30 → für 8+ Minuten ~1100 Wörter planen.
- Stark gedehnte Figur mit Hautton-Tönung wirkt komisch → Anzug weiss lassen, roter Schein dahinter.
- Bei 2 Kernen: Teile parallel rendern; Szenen mit zwei Schwarzloch-Ansichten sind am langsamsten.
Nächstes Mal besser:
- Echte Aufnahmen (ESA/ESO/NASA, CC-Lizenz) einbinden, wo erlaubt.
- Bessere Stimme prüfen (z. B. eigene Aufnahme oder lizenzierte KI-Stimme) – bei langen Videos fällt die Computerstimme stärker auf.
- 3D-Kamerafahrt durch mehrere Linsenkarten (echte Annäherung statt Zoom).
- Nach 48 h: Bindungskurve ansehen und hier eintragen, wo Zuschauer aussteigen.

## Video 2 (Sterne) – Lektionen
- Zielwort-Cues (S.w) fallen jetzt auf Zeilenstart zurück und werden als MISSING gemeldet, statt abzustürzen. Nach jedem Preview die Liste prüfen.
- Zeilen nachträglich einfügen = VO-Indizes verschieben sich: Remap per gesprochenem Text (vo_old → vo) und meta-Felder (file/raw/shown) neu setzen.
- Sternnamen phonetisch schreiben: «U Ypsilon Skuti», «V Ypsilon Kanis Majoris»; angezeigter Text bleibt korrekt.
- Grössen-Leiter mit log-Zoom (Cam.key/Cam.mix) trägt ein ganzes Video; Labels nie über y=215, sonst kollidieren sie mit Pills.
- Explosionen: kurzer heller Blitz + Nebelring als Rest, sonst bleibt ein beiger Schleier oder ein leeres Bild.
- «Nicht einmal ein Pixel» nachrechnen: Sonnendurchmesser = 2·R_Stern_px/2150.
- 8:00-Grenze: Text nach VO knapp (8:01) → Pausen an Pointen ergänzen gibt Luft (8:07) und wirkt besser.

## Video 3 (Sonne weg) – Lektionen
- Wichtige Grafik nur zwischen y≈150 und y≈820 platzieren: unten liegen die Untertitel (Thermometer, Zähler, Teiche, Pflanzen verschwanden dahinter).
- Nachtszenen nicht fast schwarz lassen: Milchstrassen-Band, hellere Sterne, Horizontleuchten und grössere Stadtlichter machen «Dunkelheit» sichtbar.
- Fakten mit Rechnung prüfen (Planeten-Lichtlaufzeit = Sonne→Planet + Planet→Erde − 8,3 min): Jupiter >1 h, Saturn ≈2,5 h, Neptun ≈8 h, nicht 30 min/1 h/4 h.
- vo_remap.py nach Skriptänderungen benutzen; make_vo_long sammelt Re-Rolls jetzt in meta_0_re.json, statt sie zu überschreiben.
- S.w() vergleicht mit dem angezeigten Text: Zahlen als Ziffer suchen («30», nicht «dreißig»).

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

## 17.12.2026 – Lange Videos automatisiert
- Gemessen: 1'200 Wörter = 9:40–9:58 (Helmut Tempo 1.1, Pausen, Karten, Endbild). Für 8–10 Min. also 1'100–1'250 Wörter planen.
- YouTube-Upload über Windsor: höchstens 100 MB und 1 Upload pro Tag. Das lange Video braucht einen eigenen Upload-Tag.
- Render ohne Schwarzes Loch rund 25 Bilder/s pro Kern, mit berechnetem Schwarzen Loch nur rund 4: solche Szenen gezielt einsetzen.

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

## Fabrik, langes Video 1: mond-weg (17.12.2026)
- Ein ganzer Durchlauf (Skript bis Abgabe) passte in einen Lauf: rund 1 1/2 Stunden, 3'572 Credits, 8:58 bei 1'151 Wörtern.
- Wortzeiten: `scribe_words.py` überträgt die Scribe-Zeiten auf den Sprechtext, damit Zahlen («1,3») die Schnitte nicht verschieben.
- `mond-weg/kit.py` hat wiederverwendbare Bausteine: echte Erdkugel mit Neigung (Natural Earth), Mond mit Phasen, Sternenhimmel. Titel-Pillen auf y 160, sonst stossen sie ans Kapitel-Schild.
- Schluss-Verweis: Termin zuerst prüfen. Das empfohlene Video muss vor diesem online sein (hier: Schwarze Löcher, 3.1.2027).
- Nur einen Teil neu rendern: scenes.py ändern, die übrigen seg_8_*.mp4 mit `touch` auffrischen, dann `render_long.py <name> --only 0`.
- WebFetch auf Adressen, die nicht aus einer Suche stammen, wartet 5 Min. auf eine Freigabe: zuerst WebSearch, dann den Treffer laden.

## Fabrik-Short 5: skylab-strafzettel (18.12.2026)
- Ein Short in einem Lauf (Skript bis Abgabe rund 1 1/2 Std., 619 Credits). 157 Helmut-Wörter ergaben 85 s; Scribe-Wortzeiten des Takes trafen alle 157 Wörter.
- Loop: Der Hook zeigt ab dem ersten Bild schon Station und Strafzettel, das Ende dasselbe Bild. So passt der Übergang ohne Zusatzaufwand.
- Thumbnail-Skript liegt jetzt mit im Repo (series/thumb_skylab_strafzettel.py), als Vorlage für die nächsten.

## Fabrik-Short 6: kaeltester-ort (18.12.2026)
- 151 Helmut-Wörter ergaben 75 s (543 Credits); Scribe-Wortzeiten trafen alle 151 Wörter. In vid_*.py Wortmarken immer als angezeigte Ziffern schreiben («272», «5», «4»), nicht als gesprochene Zahlwörter, sonst StopIteration.
- Untertitel mit 3 Zeilen reichen bis etwa y 1180: Pillen und Beschriftungen höchstens bis y 1100 setzen.
- Prüfer-Tipp: Bei Laborrekorden den Ort konkret nennen (Fallturm Bremen statt «Labor»), das gibt ein Bild und ist genauer.

## Fabrik, langes Video 2: jupiter-fall (18.12.2026)
- 1'111 Wörter ergaben 8:59 (Helmut 7:05 Sprechzeit, 3'545 Credits). Scribe-Wortzeiten (Sprach-Knoten als connect_from, 0 Credits) trafen alle Wörter; Oxi-Zeilen mit hoher Whisper-Fehlerquote vorher mit Scribe gegenhören, statt neu aufzunehmen (alle richtig).
- Eine Tiefenleiste links (Station + Kapsel) zieht sich durchs ganze Video und gibt der Reise eine Ordnung; Jupiter-Textur in jupiter-fall/kit.py (_jup_tex) ist wiederverwendbar.
- Render nie zweimal starten: `A && nohup B &` schickt die ganze Kette in den Hintergrund. Liefen zwei render_long.py gleichzeitig, waren alle Teile ohne Videospur («Output file does not contain any stream»). Erst prüfen: `ps aux | grep render_long`.
- Zum ersten Mal Musik aus der ElevenLabs-Bibliothek in einem langen Video (SL.music_plan, eine Stimmung pro Kapitel) statt Synth-Musik.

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

## 21.12.2026 – Analyse-Agent: Zuschauerbindung (YouTube-Kurven von 5 alten 7-Fakten-Shorts, 300–1'150 Aufrufe)
- 2026-12-21: Der Hook hält (95–99 % nach 3 s), aber bei 4–7 s fällt die Kurve am stärksten (−15 bis −25 %): beim Übergang «Erstens: …» in den ersten Fakt. Am schlimmsten bei Schwarzen Löchern («Nicht einmal Licht kann einem Schwarzen Loch entkommen» = bekanntester Fakt). Folge: keine Aufzählungs-Ansage («Erstens:»), direkt nach dem Hook die überraschendste Zahl oder Behauptung bringen; bekannte Fakten nie an Platz 1.
- 2026-12-21: Am Schluss (Frage «Welcher Fakt hat dich am meisten überrascht? Schreib mir in die Kommentare!» plus 3–3,6 s Schlusskarte) gehen in den letzten ~6 s 28–39 % der Zuschauer weg, und auf YouTube kam insgesamt 1 Kommentar. Folge: Kommentar-Aufforderung am Schluss weglassen (höchstens eine kurze Frage mitten im Video), kurzen Loop-Schluss beibehalten. Vergleich mit den neuen kurzen Schlüssen folgt, sobald 3 neue Shorts Kurven haben.
- 2026-12-21: Bester Short ist der Mond (Ø 87 % gesehen, Kurve startet bei 130 % = viele Wiederholungen): vertrautes Thema plus kleine, greifbare Zahl im ersten Fakt («knapp vier Zentimeter pro Jahr»). Auf Instagram hatte die Story «Sandwich» die geringste Wischrate in den ersten 3 s (39 % gegen 47–68 % bei den 7-Fakten-Reels): Story-Hooks halten besser als «7 Fakten über X».
- 2026-12-21: Am 20.12. rund 3'000 Short-Aufrufe, aber nur 13 Aufrufe beim langen Mond-Video. Folge fürs Skript: Shorts zum Thema eines langen Videos enden mit einem konkreten Satz, der eine offene Frage stellt und aufs lange Video verweist; beim Hochladen das lange Video als «Ähnliches Video» verknüpfen.

## Fabrik-Short 14: mond-golf (21.12.2026)
- 164 Helmut-Wörter ergaben 86 s mit `--tight` (618 Credits); Scribe-Wortzeiten (connect_from = Sprach-Node im selben Flow, 0 Credits) trafen alle 170 Wörter. Prüfer Runde 1 7.7: Der Widerspruch («angeblich meilenweit») muss in den ersten Satz, nicht in den zweiten; Vergleiche fair wählen (Eisen 6 gegen Eisen 6, nicht gegen den Driver-Durchschnitt). Runde 2 8.8.
- Der Prüfer zweifelte belegte Details an (Krater, Orbit-Fotos): Bei Rückfragen die Quellenzitate mitschicken statt den Text abzuschwächen.
- Eigene Figur golfer() (einhändiger Schwung, Schwungwinkel als Parameter) und ground() mit geseedeten Kratern in vid_mond_golf.py, wiederverwendbar für Mond-Geschichten.

## Fabrik, langes Video 3: lichtreise (21.12.2026, Lauf 1)
- 1'135 Wörter → Helmut 4 Takes (3'405 Credits), Sprechzeit rund 6:40 bei Tempo 1.1; geschätzt 8:45–9:00 mit Oxi, Pausen und Karten. Scribe-Wortzeiten trafen alle Wörter, Whisper-Check: alle Helmut-Zeilen in Ordnung.
- Prüfer Runde 1 7.9: «Für dich 2,5 Mio. Jahre» ist bei Lichtgeschwindigkeits-Reisen physikalisch falsch (Zeitdilatation) → Reise-Uhr ausdrücklich als «Uhr der Erde» benennen. Gleiches Muster «Sonde brauchte X Jahre» höchstens 2–3-mal, sonst ermüdet es.
- Oxis Stimme «Tibble Tink» (kWMPlWxejKeWQl1yXPc7) ist eine fremde Profi-Stimme aus der Bibliothek und wurde am 21.12. vom Besitzer deaktiviert (Generierung schlägt fehl, keine Credits). Fehlgeschlagene Takes kosten nichts; Helmut-Takes trotzdem sofort sichern. make_vo_el.py braucht alle Oxi-Zeilen: Für einen reinen Helmut-Check eine Kopie des Projekts mit leisen Platzhaltern (el/line_<idx>.mp3) nehmen und danach löschen.
- 21.12.2026: Neue Oxi-Stimme «Oxi (astroox)» (pZAYVvMsEfWO2GZq8aRA), eigene Design-Stimme im Konto, kann nicht mehr von Dritten abgeschaltet werden. Sie ist mittelhoch (wie die alte, ~210–280 Hz), nicht piepsig: Oxi-Sätze weiterhin kurz und klar halten.

## Fabrik-Short 15: filzstift (22.12.2026, erstes Fabrik-Short in 3D)
- 146 Helmut-Wörter plus 4 Oxi-Sätze ergaben 75,6 s (553 Credits). ElevenLabs lieferte die Wortzeiten diesmal auch für den 65-Sekunden-Take direkt mit. Prüfer: Runde 1 7.98 (Oberstufe fliegt zum Mutterschiff, nicht nach Hause), Runde 2 8.5.
- Lösung im Hook nur andeuten: Etui mit einer Lücke zwischen den Stiften zeigen, am Schluss steckt der Filzstift darin. So bleibt die Frage offen, und der Schluss passt zum Anfang.
- **Zeiten (Testlauf 04:21–07:10, rund 2 Std. 50 Min.):** Umgebung und Einlesen 3 Min. (parallel) · Skript, Prüfer, Aufnahmen 5 Min. · Requisiten modellieren, rendern und Regie schreiben 70 Min. · Oxis Animation 46 Min. (vorher gingen rund 15 Min. für Probeläufe und einen Neustart verloren) · Endrender je rund 11 Min., dreimal gestartet (einer brach ab, einer war die Nachbesserung) · Kontrolle und Abgabe 15 Min.
- **Ohne Hilfe geklappt:** Skript, Prüfung, Stimmen, alle Requisiten, Regie, Render, check3d.py beim ersten vollständigen Render «ALLES OK».
- **Nicht gut gelaufen:** Vor der Regie kein «git pull» gemacht und das parallel gewachsene Lager (Astronauten, Raumfahrt, seit 04:43 auf main) erst um 05:46 beim Zusammenführen bemerkt. Folge: doppelt modelliert und ein Merge-Konflikt in props3d.py und oxi_track.py. Darum vor dem Modellieren immer pullen und die Kataloge ansehen.
- **Gefehlt hat:** Ein Hinweis in check3d.py, wenn Requisiten halb ausserhalb des Bildes liegen oder Oxi etwas verdeckt; das sah nur das Auge. `bausteine.tag` muss als `bausteine.tag(P, …)` aufgerufen werden, `P.tag` gab beim Start über stage3d.py einen Fehler.
- Zeitfresser war die 3D-Vorarbeit (32 neue Requisiten, rund 50 Min.). Nie zwei Blender-Läufe gleichzeitig starten, beide werden dabei mehr als doppelt so langsam. Lange Renderläufe mit `setsid nohup … < /dev/null &` starten, sonst beendet ein Befehl, der ins Zeitlimit läuft, auch den Render.
- Der unabhängige Bildprüfer fand echte Fehler: Werkzeug halb ausserhalb des Bildes, helle Schrift auf Wolken, Triebwerkslicht unter der falschen Raketenstufe. Diese Prüfung immer machen.
- Eine Szene hat genau eine Farbwelt: Soll der letzte Satz anders aussehen, in lines.py einen eigenen Szenen-Schlüssel geben (kostet keine Credits, vo_split.py neu laufen lassen).

## Umbau 1: earthrise-3d (22.12.2026, Produktions-Agent 2)
- Aus 35 s altem Text wurden 65,7 s: 4 alte Helmut-Zeilen, 12 neue plus 3 Oxi-Rufe (353 Credits). `takes/earthrise-3d/mischen.py` setzt alte und neue Aufnahmen in Skript-Reihenfolge zu einem Take samt Wortzeiten zusammen, danach läuft vo_split.py normal (Vorlage für alle Umbauten).
- Der NASA-Bordfunk (Apollo Flight Journal) ist die beste Quelle für Apollo-Geschichten: echte Sätze mit Sekunden (27 s Filmsuche) geben Tempo und sind belegt.
- Neue Bildideen mit wenig Aufwand: `fenster()` (Kabinenwand mit echtem Durchblick), `foto()` (eigenes Foto aus Requisiten), Welt wird schwarz-weiss, Licht aus mit Taschenlampe, `lupe()` mit klarem Glas. Alles in scenes/earthrise_3d.py.
- Der Bildprüfer fand, dass der erste Daumen (`daumen_haut`) ungewollt anzüglich wirkte: für Hände `daumen_hand` nehmen (schräg, Gelenkfalten, Uhr).
- check3d «harte Sprünge» entstehen, wenn eine Wand das ganze Bild füllt und mit «zoom»/«none» gewechselt wird oder ein Objekt mit einem Schlag erscheint: «left»/«right» nehmen und Halos einblenden.
- pack_library.py kodiert auch entpackte Lager-Teile neu. Nur eigene Teile über einen Ordner mit Links übergeben, sonst mit `git checkout` zurücksetzen.
## 22.12. Bethlehem 3D
- Schriften und Hauptobjekte einer Teilszene brauchen einen Abgang (hinausfahren), sonst verschwinden sie mit einem Bildsprung hinter Oxi, wenn er gross ins Bild kommt.
- Einzelne Abschnitte lassen sich ersetzen, statt alles neu zu rendern: `Stage.render(f0, f1, datei)` genau von Schluesselbild zu Schluesselbild, dann mit dem concat-Demuxer verbinden (`-frames:v` statt `-t`, Dauer pro Datei in der Liste angeben) und die Zeitstempel pruefen.

## Fabrik-Short 3D-Umbau: schnellstes-objekt-3d (22.12.2026, Produktions-Agent 3)
- Helmut-Take wiederverwendet (Schlussfrage per ffmpeg und in words.json abgeschnitten), nur 4 Oxi-Zeilen neu (85 Credits). Emotions-Tags wie [excited] stehen in den Wortzeiten als eigene «Wörter»: vor vo_split aus oxi.words.json löschen.
- Echt gerechnete Bilder tragen das Video: Städte auf dem Globus (ort/route), Abstände im Massstab, Schwerkraft-Trichter mit Kepler-Bahn und echtem Tempo. Zum Wiederverwenden in scenes/schnellstes_objekt_3d.py.
- Der unabhängige Bildprüfer fand: Zähler erreichen den Endwert zu spät (Regel: Endwert steht spätestens, wenn die Zahl gesprochen ist, und bleibt kurz stehen), ein Schild am falschen Ding, ein zu leeres Massstab-Bild.
- Vor dem Endrender alle Bilder ohne Oxi trocken durchlaufen lassen (Stage.raw für jedes 2. Bild, 5 Min.): Ein Fehler beim Ausblenden (Radius 0) brach den ersten Render nach 10 Min. ab.
- Ruhige Stellen behebt man mit kleinen Strömen (Sonnenwind, Hitze) und leichtem Kamera-Zoom, geprüft mit `--range`.

## Umbau: titan-fliegen-3d (22.12.2026, Produktions-Agent 3)
- Neue Bewegungen für vorhandene Figuren ohne Eingriff in die Figuren-Maschine: Teile der Figur aus dem Closure der Bewegung holen (`_tteile` in lager/h_titan.py), dann Flügel, Anzug-Teile oder eigene Posen anhängen.
- Text knapp über 80 s: `--tempo 1.13` statt 1.1 spart gut 1,5 s und klingt noch natürlich.
- Ein wiederkehrendes Motiv (zwei Zauberhüte für «Trick 1» und «Trick 2») verbindet Anfang und Erklärung besser als ein Zähler.
- Szenen am Boden mit dichter Atmosphäre: Sterne über `st.stars` in der Szenen-Datei abschalten.
## Umbau: urknall-3d (22.12.2026, Produktions-Agent 1)
- Alte «7 Fakten»-Aufnahmen: «Erstens:», «Zweitens:» … lassen sich beim Zusammensetzen (`takes/urknall-3d/mischen.py`) sauber wegschneiden, der Zähler zeigt die Nummer. Danach ist die Reihenfolge der Fakten frei: stärkster Haken zuerst, die Pointe («auch dort, wo du sitzt») zuletzt. 7 alte Zeilen, 10 neue, 3 Oxi-Rufe = 352 Credits, 78,8 s.
- Eine Klammer mit Gegenstand (Fernseher am Anfang, Sofa mit dem gleichen Fernseher am Schluss) gibt einen natürlichen Loop, ohne dass der letzte Satz darauf verweisen muss.
- Bildprüfer: Bild und Zahl müssen gleichzeitig stimmen (Atome erst zeigen, wenn der Zähler 380'000 erreicht; Mensch erst, wenn DEZ leuchtet). Oxi mit `legs="tuck"` wirkt auf dem Sofa wie sitzend/hüpfend.
- Titel mit Zähler: Schrift bis 130 Punkt auf y 300, bis 180 auf y 330, sonst steckt sie hinter «FAKT x / 7». `P.strahlen` und `P.halo` addieren Licht: über hellen Galaxien höchstens a=.25.
- ffmpeg läuft hier mit crf 15 statt 18: Rauschbilder machen die Datei über 90 MB. Am Schluss mit `-b:v 7800k -preset slow` neu kodieren; einzelne Abschnitte mit `st.render(f0, f1, datei)` ersetzen und im selben Schritt mit trim/concat einsetzen.
- Der Bildprüfer fand: verbotenes Ding und erlaubtes Ding sahen gleich aus (Raumanzug gegen Raumanzug). Was durchgestrichen wird, muss klar anders aussehen. Sprinter ohne Helm in der Titan-Landschaft widersprach der späteren Kälte-Szene: zwei Bildfenster («Titan» / «Erde») lösen das.
- `render(..., crf=20)` statt 18, wenn viele Körner und Kiesel im Bild sind (sonst knapp 90 MB).
