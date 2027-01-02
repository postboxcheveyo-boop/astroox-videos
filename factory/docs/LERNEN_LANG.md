# Lernnotizen astroox: lange Videos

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

## 17.12.2026 – Lange Videos automatisiert
- Gemessen: 1'200 Wörter = 9:40–9:58 (Helmut Tempo 1.1, Pausen, Karten, Endbild). Für 8–10 Min. also 1'100–1'250 Wörter planen.
- YouTube-Upload über Windsor: höchstens 100 MB und 1 Upload pro Tag. Das lange Video braucht einen eigenen Upload-Tag.
- Render ohne Schwarzes Loch rund 25 Bilder/s pro Kern, mit berechnetem Schwarzen Loch nur rund 4: solche Szenen gezielt einsetzen.

## Fabrik, langes Video 1: mond-weg (17.12.2026)
- Ein ganzer Durchlauf (Skript bis Abgabe) passte in einen Lauf: rund 1 1/2 Stunden, 3'572 Credits, 8:58 bei 1'151 Wörtern.
- Wortzeiten: `scribe_words.py` überträgt die Scribe-Zeiten auf den Sprechtext, damit Zahlen («1,3») die Schnitte nicht verschieben.
- `mond-weg/kit.py` hat wiederverwendbare Bausteine: echte Erdkugel mit Neigung (Natural Earth), Mond mit Phasen, Sternenhimmel. Titel-Pillen auf y 160, sonst stossen sie ans Kapitel-Schild.
- Schluss-Verweis: Termin zuerst prüfen. Das empfohlene Video muss vor diesem online sein (hier: Schwarze Löcher, 3.1.2027).
- Nur einen Teil neu rendern: scenes.py ändern, die übrigen seg_8_*.mp4 mit `touch` auffrischen, dann `render_long.py <name> --only 0`.
- WebFetch auf Adressen, die nicht aus einer Suche stammen, wartet 5 Min. auf eine Freigabe: zuerst WebSearch, dann den Treffer laden.

## Fabrik, langes Video 2: jupiter-fall (18.12.2026)
- 1'111 Wörter ergaben 8:59 (Helmut 7:05 Sprechzeit, 3'545 Credits). Scribe-Wortzeiten (Sprach-Knoten als connect_from, 0 Credits) trafen alle Wörter; Oxi-Zeilen mit hoher Whisper-Fehlerquote vorher mit Scribe gegenhören, statt neu aufzunehmen (alle richtig).
- Eine Tiefenleiste links (Station + Kapsel) zieht sich durchs ganze Video und gibt der Reise eine Ordnung; Jupiter-Textur in jupiter-fall/kit.py (_jup_tex) ist wiederverwendbar.
- Render nie zweimal starten: `A && nohup B &` schickt die ganze Kette in den Hintergrund. Liefen zwei render_long.py gleichzeitig, waren alle Teile ohne Videospur («Output file does not contain any stream»). Erst prüfen: `ps aux | grep render_long`.
- Zum ersten Mal Musik aus der ElevenLabs-Bibliothek in einem langen Video (SL.music_plan, eine Stimmung pro Kapitel) statt Synth-Musik.

## Fabrik, langes Video 3: lichtreise (21.12.2026, Lauf 1)
- 1'135 Wörter → Helmut 4 Takes (3'405 Credits), Sprechzeit rund 6:40 bei Tempo 1.1; geschätzt 8:45–9:00 mit Oxi, Pausen und Karten. Scribe-Wortzeiten trafen alle Wörter, Whisper-Check: alle Helmut-Zeilen in Ordnung.
- Prüfer Runde 1 7.9: «Für dich 2,5 Mio. Jahre» ist bei Lichtgeschwindigkeits-Reisen physikalisch falsch (Zeitdilatation) → Reise-Uhr ausdrücklich als «Uhr der Erde» benennen. Gleiches Muster «Sonde brauchte X Jahre» höchstens 2–3-mal, sonst ermüdet es.
- Oxis Stimme «Tibble Tink» (kWMPlWxejKeWQl1yXPc7) ist eine fremde Profi-Stimme aus der Bibliothek und wurde am 21.12. vom Besitzer deaktiviert (Generierung schlägt fehl, keine Credits). Fehlgeschlagene Takes kosten nichts; Helmut-Takes trotzdem sofort sichern. make_vo_el.py braucht alle Oxi-Zeilen: Für einen reinen Helmut-Check eine Kopie des Projekts mit leisen Platzhaltern (el/line_<idx>.mp3) nehmen und danach löschen.
- 21.12.2026: Neue Oxi-Stimme «Oxi (astroox)» (pZAYVvMsEfWO2GZq8aRA), eigene Design-Stimme im Konto, kann nicht mehr von Dritten abgeschaltet werden. Sie ist mittelhoch (wie die alte, ~210–280 Hz), nicht piepsig: Oxi-Sätze weiterhin kurz und klar halten.

## Lichtreise k6 (23.12.2026)
- In langen Zeilen lagen die Whisper-Wortzeiten bis 2 s daneben («18 Milliarden» bei 26,8 statt 24,3 s). In k6 sind die Wortzeiten aus den ElevenLabs-Dateien `el/helmut_N.words.json` übernommen (auf die Länge der geschnittenen Zeile gestreckt); Bild und Untertitel sitzen damit. Lohnt sich als fester Schritt in `long3d.py teile`.
- `fertig.py --oxi` meldet «OXI FEHLER», obwohl alles da ist, wenn im Log die CUEW-Warnung «Error opening the library» steht. Massgebend ist «OXIDONE».
- Lichtreise k5 (23.12.2026): Die geschätzten Wortzeiten der langen Videos lagen bis 2 s daneben («Menschenleben» war nur 0,02 s lang). `wortzeiten(V)` (in lichtreise_k3.py und _k5.py) als ERSTE Zeile von `direct` nehmen, bevor Oxi gerendert wird. «OXI FEHLER» mit «CUEW initialization failed» im Log ist ein Fehlalarm. Grosse Titel neben der Reise-Uhr erst ab x 130, Planetennamen mit kleinem b.


## Lichtreise k2 (22./23.12.2026)
- `worte(V)("als")` findet auch «also», `("die", 2)` auch «diesem» (Wortanfang zählt): Bei kurzen Wörtern die n-te Stelle in der Wortliste nachzählen.
- `fertig.py … --oxi` meldet «OXI FEHLER», sobald im Log eine Blender-Warnung «Error opening the library» steht. Steht darüber «OXIDONE», ist alles fertig.
- Wortzeiten einer Zeile können am Schluss zusammenfallen (viele Wörter mit gleicher Zeit): aus `el/*.words.json` umrechnen, nach jedem `long3d.py teile` nochmals nötig.
- `flug()` in scenes/lichtreise_k2.py: echter Kameraflug über Saturns Ringe, rund 1 s pro Bild.
## Lichtreise k3 (23.12.2026)
- In Zeilen mit Jahreszahlen («1977.», «2026») verrutschen die geschätzten Wortzeiten um bis zu 5 s, auch in den Untertiteln. `wortzeiten(V)` aus `scenes/lichtreise_k3.py` am Anfang von `direct` rechnet sie aus den `*.words.json` der Aufnahmen; Voraussetzung: Tempo 1.1.
- `h("Dauert")` findet auch «dauerten» weiter vorne in der Szene: bei Wortanfängen, die mehrfach vorkommen, die Nummer angeben.
- Bildprüfer: «noch 6-mal so weit» und «6-mal so weit wie» sind nicht dasselbe. Vielfache immer mit Bezug schreiben.

## Lichtreise k4 (23.12.2026)
- Abdunklungen und Himmel über das ganze Bild gehören nicht zu `P.teil`: Sie springen hart an und aus, weil der Abschnitt schon 0,3 s früher beginnt. Immer mit `ss(...)` an beiden Enden ein- und ausblenden. Auf Einzelbildern sieht man das nicht: nach dem Render um jeden Wechsel herum 8 Bilder mit 15 fps ansehen (`fps=15,tile=4x2`).
- «OXI FEHLER» mit «CUEW initialization failed» ist ein Fehlalarm (keine Grafikkarte); zählt «OXIDONE», sind alle Bilder da. Oxis Animation für 80 s dauerte 65 Min., das Video quer 30 Min.
- `Z["x"]("30'000")` mit Apostroph suchen; `("30")` trifft schon «300».

## planeten k2 (2.1.2027)
- Gemeinsame Bausteine eines langen Videos in eine eigene Datei legen (`scenes/planeten_teile.py`), nicht in die Szene eines Teils: Die anderen Teile können sie dann laden, während die Szene noch im Umbau ist.
- Der Bildprüfer fand: runde Maske am Stiel neben dem roten Ballon las sich als zweiter Ballon (jetzt Theatermaske mit offenen Augen, der Mars schaut durch); ein Seil hinter Oxis Kopf wirkt makaber (jetzt Rettungsring); ein Wärmebild mit leuchtend gelber Venus las sich als Sonne (jetzt echte Farben auf Hitze-Säulen).
- Drucknadel bei einer Tauchfahrt nicht linear mit der Tiefe führen: In 200 m herrscht schon 21-facher Druck. Logarithmisch rechnen (`v` in der Tauchszene); der mitgenommene Ballon schrumpft nach Boyle mit.
- Bildfüllende Himmel (`verlauf`) nie mit «zoom» wechseln, sondern «unten», «oben», «links», «rechts»; dazu denselben Himmel über `P.fixed` als Grund legen, dann blitzt beim Wischen keine fremde Farbwelt durch.
- `luftballon` ist ein Ablauf (Bild 0 prall, 38 geschrumpft): immer `frame=0`.

## planeten k5 (2.1.2027)
- Echte Kameraflüge ohne Three.js: `series3d/landschaft.py` rechnet Wolkenmeer und Dünen mit See für jedes Bild (Wolken rund 0,4 s, Dünen rund 1 s). Dinge mitten in den Wolken: Wolken zeichnen, Ding zeichnen, dann `LS.wolken(..., bis=4)` noch einmal für alles davor.
- Bildfüllende Landschaften fahren beim «zoom» nicht mit, das gibt harte Sprünge: mit «links», «rechts», «oben», «unten» wechseln oder 0,3 s überblenden (Bild vorher kopieren, `addWeighted`), dazu eine passende Grundfarbe über `P.fixed`, sonst blitzt am Rand der lila Nebel durch.
- Wolken aus vielen Kugeln mit je einer kleinen Kugel obendrauf wirken anzüglich: gerechnete Wolken nehmen.
- Der Bildprüfer fand: Ein Gegenstand, der die ganze Zeit zu sehen ist, lässt sich nicht «enthüllen» (Ballon jetzt vorher hinter Oxi versteckt); ein grüner Haken zwischen Person und verbotenem Ding liest sich als «ja» (Kreuz auf das Ding, Haken an die Füsse); ist der Mensch im echten Massstab winzig, hilft eine Lupe daneben.
- `fertig.py` bricht bei grossen Teilen (über 90 MB) beim Verkleinern manchmal wegen Speicher ab: derselbe Befehl nochmals genügt, die Szenen bleiben.

## planeten k6 (2.1.2027)
- Ein Teil mit vielen grossen Requisiten füllte beim Rendern 6 GB, der Lauf brach ab oder wurde siebenmal langsamer. Die Klasse `Lager` (planeten_k6.py) wirft lange nicht gezeigte Teile aus dem Speicher: danach 3,5 GB und rund 30 Min. für 82 s.
- `S3.blit` und `S3.halo` zeichnen immer auf ein Bild in voller Grösse (W x H). Auf einem kleineren Bild stürzt Python ohne Fehlermeldung ab («corrupted size»): auf einer vollen Fläche zeichnen und danach zuschneiden.
- YouTube-Endkarten gehen nur in den letzten 20 s. Stehen die Rahmen früher da, bis dahin ein eigenes Bild hineinlegen (`vorschau()`).
- Der Bildprüfer fand: runde Atemmaske mit Ring las sich als Schnuller (jetzt Vollmaske); die Figur stand frei in der Luft, obwohl gerade erklärt wurde, dass nur der Ballon trägt (jetzt Schaukel und Schlauch); «Abonnieren» lag hinter Oxis Ballon (Schild nach `oxi()` zeichnen).
- `h("beste")` trifft auch «bestehen», `h("Und")` auch «und» mitten im Satz: Nummer angeben.
