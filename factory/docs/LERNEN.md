# Lernnotizen astroox: 3D-Shorts und alles Aktuelle
Neue Einträge unten anhängen, kurz und nur Neues. Lange Videos: `LERNEN_LANG.md`. Alte 2D-Shorts: `LERNEN_ALT2D.md`.

## Kurz-Regeln aus den ersten 15 Shorts (gelten auch für 3D; Einzelheiten in LERNEN_ALT2D.md, nur bei Bedarf)
**Skript**
- Länge: rund 145–155 Helmut-Wörter ergeben 75 s, über 160 wird zu lang. Ausgeschriebene Jahreszahlen zählen viele Wörter (Geschichten: höchstens 145).
- Im Hook nur das Rätsel und einen Hinweis, die Lösung erst nach der Hälfte. Auch Thumbnail und YouTube-Titel verraten sie nicht. Der Widerspruch oder die echte Wendung gehört in den ersten Satz, nicht in den zweiten.
- Titel der Idee vor dem Skript gegen die Quelle prüfen. Bei Geschichten die zeitliche Reihenfolge der Ursachen prüfen. Vergleiche fair wählen (gleiches mit gleichem). Durchmesser ist nicht Breite, doppeltes Volumen ist nur 41 % dicker (bei gleicher Länge). Bei Überlebenszeiten «kannst» und «rund» sagen. «Lichtlaufzeit» statt «weit weg». Bei Reisen mit Lichttempo sagen, wessen Uhr gemeint ist.
- Bei Rekorden den Ort konkret nennen (Fallturm Bremen statt «Labor»), das gibt ein Bild.
- Dem Prüfer immer auch die geplanten Bilder und die Quellenzitate geben; er findet Bildfehler und zweifelt sonst belegte Details an.
- Keine Oxi-Zeile, die einem Fakt widerspricht, ausser Helmut korrigiert sie sofort (dann ist es eine gute Pointe). Oxi kurz und klar: Seine Stimme verschluckt Wörter wie «Helm zu».

**Stimme und Wortzeiten**
- Takes über rund 60 s kommen manchmal ohne Wortzeiten: `creative_transcribe_audio` mit dem Sprach-Knoten als connect_from (0 Credits), im selben Flow.
- Angezeigten und gesprochenen Text immer zusammen ändern, danach vo_split.py neu laufen lassen (keine Credits). Lange Sätze am Satzende oder Doppelpunkt in zwei Zeilen teilen (Untertitel 2–3 Zeilen); das geht auch nach der Aufnahme.
- Wortmarken sind die **angezeigten** Wörter («272», nicht «zweihundert…»). Einheiten ausgeschrieben anzeigen («Kilometer pro Stunde», nicht «km/h»), sonst stimmen Fehlerquote und Marken nicht.
- Hohe Whisper-Fehlerquote ist oft ein Messfehler (kurze Sätze, buchstabierte Namen, Oxi): zuerst mit Scribe gegenhören, erst dann neu aufnehmen.
- ß im Sprechtext behalten (Füße, groß), angezeigt wird ss.

**Bild und Technik**
- Kein lauter Effekt unter dem ersten Wort einer Szene. Wisch-Geräusche leise.
- Thumbnail auf RGB zeichnen, nicht auf RGBA.
- setup.sh mit vollem Pfad aufrufen (über 2 Min.). `A && nohup B &` schickt die ganze Kette in den Hintergrund.
- WebFetch auf Adressen, die nicht aus einer Suche stammen, wartet 5 Min.: zuerst WebSearch, dann den Treffer laden.

## 21.12.2026 – Analyse-Agent: Zuschauerbindung (YouTube-Kurven von 5 alten 7-Fakten-Shorts, 300–1'150 Aufrufe)
- 2026-12-21: Der Hook hält (95–99 % nach 3 s), aber bei 4–7 s fällt die Kurve am stärksten (−15 bis −25 %): beim Übergang «Erstens: …» in den ersten Fakt. Am schlimmsten bei Schwarzen Löchern («Nicht einmal Licht kann einem Schwarzen Loch entkommen» = bekanntester Fakt). Folge: keine Aufzählungs-Ansage («Erstens:»), direkt nach dem Hook die überraschendste Zahl oder Behauptung bringen; bekannte Fakten nie an Platz 1.
- 2026-12-21: Am Schluss (Frage «Welcher Fakt hat dich am meisten überrascht? Schreib mir in die Kommentare!» plus 3–3,6 s Schlusskarte) gehen in den letzten ~6 s 28–39 % der Zuschauer weg, und auf YouTube kam insgesamt 1 Kommentar. Folge: Kommentar-Aufforderung am Schluss weglassen (höchstens eine kurze Frage mitten im Video), kurzen Loop-Schluss beibehalten. Vergleich mit den neuen kurzen Schlüssen folgt, sobald 3 neue Shorts Kurven haben.
- 2026-12-21: Bester Short ist der Mond (Ø 87 % gesehen, Kurve startet bei 130 % = viele Wiederholungen): vertrautes Thema plus kleine, greifbare Zahl im ersten Fakt («knapp vier Zentimeter pro Jahr»). Auf Instagram hatte die Story «Sandwich» die geringste Wischrate in den ersten 3 s (39 % gegen 47–68 % bei den 7-Fakten-Reels): Story-Hooks halten besser als «7 Fakten über X».
- 2026-12-21: Am 20.12. rund 3'000 Short-Aufrufe, aber nur 13 Aufrufe beim langen Mond-Video. Folge fürs Skript: Shorts zum Thema eines langen Videos enden mit einem konkreten Satz, der eine offene Frage stellt und aufs lange Video verweist; beim Hochladen das lange Video als «Ähnliches Video» verknüpfen.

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

## Umbau: sl-reise-3d (23.12.2026, Produktions-Agent 5, fertig gebaut von 6)
- `loch3d.py` rechnet Schwarze Löcher mit echten Lichtwegen (`loch`, `schatten`, `gesicht`) und passt in jede Szene. `dehn()` in scenes/sl_reise_3d.py zieht jede Figur zur Nudel.
- Bildprüfer: Beschriftungen gehören an das bewegte Ding (Schild wandert mit dem Lichtteilchen), nicht als Liste an den Rand. Uhren im Bild müssen die gesprochene Zahl zeigen (`frame=` bei `stoppuhr`). Eine Waage muss gerade stehen, bevor «GLEICH SCHWER» erscheint.
- Meldet check3d «ruhige Stellen»: Alltagsdinge, die mitfallen (Ente, Donut, Ball), sind lustiger und wirksamer als Kamerazittern.
- `fertig.py --oxi` meldet am Schluss «OXI FEHLER», wenn nur die Warnung «CUEW initialization failed: Error …» im Log steht: harmlos, zählt «OXIDONE».
## Umbau: ehtfoto-3d (22./23.12.2026, Agent 2, fertig gebaut von Agent 4)
- Ein am Nutzungslimit abgebrochener Lauf liess sich ohne Verlust übernehmen, weil Aufnahmen, `mischen.py` und Regie mit `V.wt` im Repo lagen: Tempo 1.1 auf 1.15 (82,5 auf 79,6 s) verschob alle Bilder von selbst mit.
- `fertig.py --oxi` meldet «OXI FEHLER» auch bei der harmlosen Blender-Warnung «CUEW initialization failed: Error opening the library». Steht «OXIDONE» da, ist alles gut.
- Bild gegen Text prüfen: Konfetti spritzte aus dem Schwarzen Loch, gleich nach «kommt nie wieder heraus». Effekte (`burst`) bei einem Loch nie in die Mitte setzen; Lichtblitze (`halo`) vor dem Ring zeichnen, sonst wird der Schatten braun.

## Umbau: finsternis2027-3d (Produktions-Agenten 4 und 5, 23.12.2026)
- Rekorde bei Finsternissen: immer «totale» dazusagen, ringförmige dauern länger (26.1.2028 rund 10 min). «Spanien» war zu pauschal, ganz dunkel wird es nur im Süden. Beides fand erst der Bildprüfer, darum ihm immer auch den Text geben.
- Eine Abdunklung über das ganze Bild (`nacht`) endet mit der Szene schlagartig und gibt «harte Sprünge»: am Anfang der nächsten Szene dieselbe Abdunklung in 0,45 s ausblenden. Bildfüllende Wände kommen mit «left» statt «up» herein, Böden blenden ein.
- `fertig.py --oxi` meldet «OXI FEHLER», wenn im Protokoll nur die GPU-Warnung «CUEW … Error opening» steht. Entscheidend ist die Zeile «OXIDONE».

## Umbau: perihel-3d (Produktions-Agenten 6 und 1, 23.12.2026)
- `P.planet(..., spin=)` dreht die Kugel um die eigene Achse, es kippt sie nicht. Für eine schiefe Erdachse `erde(P, ..., kipp=23.4)` aus scenes/perihel_3d.py nehmen: Kugel kippt im Bild, das Licht bleibt richtig (Nordpol im Januar dunkel).
- Zeigt ein Video die Erdachse mehrmals, muss sie in jedem Bild in dieselbe Richtung zeigen. Eine Bahn «kein Kreis» immer von oben zeigen und einen echten Kreis daneben legen; schräg gesehen ist auch der Kreis ein Oval.
- Nach Westen drehende Erde: Der Wert `lon` muss mit der Zeit kleiner werden, sonst dreht sie falsch herum.

## Fabrik-Short: wasser-im-helm (Produktions-Agenten 7, 3 und 1, 23.12.2026)
- Durchsichtige Gefässe wirken gerade dann leer, wenn sie voll sind: hinter die Flasche eine kräftige Wasserfarbe legen (`flasche_wasser` in der Szene). Wasser, das «immer mehr» wird, muss im Bild sichtbar über das Gesicht steigen, Pfeile allein reichen nicht.
- `P.silhouette` endet mit einem harten Sprung, wenn man danach auf `P.p` wechselt: Strahlen und Schein in 0,45 s ausblenden.
- Oxis gerenderte Bilder liegen nur in der Umgebung des Laufs. Nach einem Abbruch kostet die Übernahme rund 38 Min. neues Rendern, auch wenn der Status sagt, die Animation sei fertig.

## Umbau: eismonde-3d (Produktions-Agenten 3 und 2, 23.12.2026)
- Zwei Bildprüfungen lohnen sich: eine auf Vorschaubögen, während Oxi rendert (kostet keine Zeit), eine auf dem fertigen Video. Die Korrekturen der ersten brauchten so keinen zusätzlichen Render.
- Ein Vergleich darf nicht wie ein Ereignis aussehen: Schneeflocken im Titan-Regen lasen sich als «dort schneit es». Besser eine Flocke und ein Tropfen nebeneinander mit «=».
- Kleiner Mond gegen Erde immer im echten Verhältnis zeichnen (Europa 26, Erde 106 Punkte): Erst das macht «mehr Wasser» überraschend.
- Bildfüllende Umgebung (Unterwasser) nicht an einen Abschnitt `Q` binden, sondern am Stift `P` zeichnen und beim Wechsel ausblenden, sonst gibt es einen harten Sprung.

## Fabrik-Short: apollo13-filter (Produktions-Agent 2, 23.12.2026)
- Bekannte Geschichten am Funkprotokoll prüfen: Fast jeder Artikel sagt «Socke», im Protokoll nahm die Crew beim ersten Filter ein Stück Handtuch. Der Unterschied zur Legende wurde Haken und Pointe.
- Einmalige Abläufe im Lager (Aufbau, Kippen) nie bis zum letzten Bild abspielen: Bei 60 oder 40 Bildern wird jedes zweite berechnet, das letzte mischt sich mit Bild 0 (Geisterbild). Höchstens Bild 58 bzw. 38 und nur gerade Bilder nehmen.
- Eine Wand, die in einem `P.teil` hereinfährt, nicht mit einer Abdunklung über das ganze Bild dunkler machen (harter Sprung), sondern das Teil selbst mit `S3.blit(tint=...)`.
- Vorschau schon während Blender läuft: fehlende Teile aus den TESTF-Probebildern ersetzen. So war die Regie fertig, bevor die Teile fertig waren.

## Fabrik-Short: venus-landung (Produktions-Agent 1, 23.12.2026)
- Fall durch Schichten: Höhenmesser am Rand (`hoehe()`) und Temperatur oben, beide aus derselben Höhe gerechnet (`grad(km)`). Getrennt gesteuerte Anzeigen widersprachen sich, das fand der Bildprüfer.
- Figur «verkohlt» nie als schwarzes Gesicht mit weissen Augen zeigen, das erinnert an rassistische Karikaturen. Besser: Puff, und nur die Sonnenbrille fällt zu Boden.
- Bildfüllende helle Flächen (Wolkenmeer) beim Wegfahren ausblenden und unten abdunkeln (`tiefe()`), sonst meldet check3d bei jedem Szenen- und Untertitelwechsel harte Sprünge.

## Fabrik-Short: leonov-woelfe (Produktions-Agent 3, 23.12.2026)
- Memoiren sind keine Primärquelle: Leonows spätere Fassung (Kopf voran, Finger aus den Handschuhen) ist durch seinen eigenen Bericht von 1965 und den Film widerlegt. Bei berühmten Rettungen immer nach «declassified report» und Korrekturartikeln suchen.
- «Passt nicht» muss man messen können: Die Öffnung schmaler zeichnen als der Bauch, und der Fehlversuch braucht eine andere Haltung als die Lösung.
- Titel-Schriften ohne Ton lesen: «STEIF!», «WIRD PRALL!» und ein Hebel vor dem Körper wirken anzüglich. Hebel seitlich, Wort neutral («UNBEWEGLICH!»).
- «Harte Sprünge» auf hellem Schnee kamen vom Untertitel-Wechsel: `nachhall(P)` (alter Kasten blendet 0,16 s aus) und `ruhig(P)` (Boden unter dem Text abgedunkelt) aus scenes/leonov_woelfe.py lösen das.
- Landschaft mit eigenem Himmel nie mit «zoom» wechseln (sichtbares Rechteck), sondern «left»/«right».
## Fabrik-Short: komet-huepfen (Produktions-Agent 2, 23.12.2026)
- Eine Balkenwaage vergleicht Massen und steht auf jedem Himmelskörper gleich. Für «Du wiegst dort nur …» immer eine Digitalwaage mit Zahl nehmen, das Vergleichsding auf einer zweiten Waage daheim.
- `h("Wort")` in der Regie sucht nach dem Wortanfang: «wie» findet zuerst «wiegst» oder «wieder». Ein längeres, eindeutiges Wort nehmen.
- Abdunkeln über das ganze Bild (`dunkel()`) am Szenen- und Abschnittsende auf 0 fahren, sonst meldet check3d harte Sprünge. Bildfüllende Böden in Abschnitten mit «links»/«rechts» wechseln, nicht «oben»/«unten».
- Einzelteile (Harpune) nie frei schweben lassen: am Gerät zeigen, zu dem sie gehören. Bei echten Missionen den Landeort auch auf der Karte prüfen.

## Fabrik-Short: heissester-planet (Produktions-Agent 3, 23.12.2026)
- «Test mit Gegenständen» statt Zahlenreihe: Pfanne, Glühdraht, Keramik, Wasser und zuletzt der Planet selbst. Die Frage aus dem Hook («Was übersteht das?») bleibt so bis zum letzten Satz offen.
- Ein Teil verschwindet nicht einfach, es muss sichtbar kaputtgehen: Schmelzende Dinge als 39 Bilder mit Farbe und Form rendern (`_qschmelz`, `_qglut` in lager/q_heissester.py) und genau auf dem Wort abspielen. Kleine Dinge (Glühdraht) dafür gross zeigen.
- Der Bildprüfer fand: Ein einzelner Stiel mit rosa Spitze wirkte anzüglich (jetzt halbe Pfanne), Anzeige und Wort müssen zum gleichen Zeitpunkt stimmen («kocht» = 2862 °C), Sterne neben «kühler» dürfen nicht wie die Sonne aussehen.
- Faktencheck: Nachtseite von KELT-9b ist 2300 bis 2900 °C, nicht «rund 2000», und der Planet verdampft trotz Schweif nicht ganz. Darum im Text «über» und «wohl».
- `git add` mit einem fehlenden Pfad bricht ganz ab, ohne etwas hinzuzufügen: Pfade einzeln hinzufügen und danach `git status` ansehen.
- `stage3d.py --oxi --only` braucht Bildnummern (Sekunde mal 30), keine Sekunden.

## Fabrik-Short: apollo12-blitz (Produktions-Agent 1, 23.12.2026)
- Der NASA-Untersuchungsbericht gab den besten Haken: sechs Stunden lang kein Blitz, die Rakete löste ihn selbst aus. So bleibt eine Frage bis zum Schluss offen, die Schalter-Rettung ist nur die Mitte.
- Schrift braucht mindestens 0,8 s, bis der nächste Abschnitt sie wegwischt: `P.teil` fängt 0,3 s vor seiner Zeit an zu wischen. Titel darum auf ein früheres Wort legen, nicht auf das letzte des Satzes. Das fand der Bildprüfer an vier Stellen.
- Alles, was der Auflösung widerspricht, vorher aus dem Bild nehmen: In der geladenen Wolke blitzte es zuerst ohne Rakete, jetzt zeigt sie nur Plus und Minus.
- Oxis Animation erst starten, wenn die erste Bildprüfung eingebaut ist: Geänderte Plätze und Posen kosteten nachher 541 neue Bilder (16 Min.).

## Umbau: mars-einheiten-3d (Produktions-Agent 2, 23.12.2026)
- Lange Pausen innerhalb alter Aufnahmen lassen sich in `mischen.py` auf 0,27 s kürzen (samt Wortzeiten): spart rund 3 s, ohne hörbaren Schnitt. Zusammen mit Streichen und Tempo 1.165 wurden aus 90 s 79,5 s.
- Eine Einheit braucht ein Ding: 1 Newton = 1 Apfel, 1 Pfund = 4,45 Äpfel. Strahl, Apfelreihe und Waage zeigen dann dasselbe Verhältnis, ohne Erklärung. Beide Einheiten müssen gleichzeitig im Bild stehen, sonst versteht man den Fehler ohne Ton nicht.
- Der Bildprüfer fand: Die Sonde zerbrach und war in der nächsten Einstellung wieder ganz. Was kaputtgeht, bleibt in allen folgenden Bildern kaputt, oder es glüht vorher nur. Geplante Bahnen am Planeten vorbei zeichnen, nie über die Scheibe.
- Einen Oxi-Render nie mit `kill` abbrechen, ohne danach die zuletzt geschriebenen PNG zu prüfen: Zwei halb geschriebene Bilder liessen den nächsten Lauf nach 80 Min. abbrechen (mit cv2.imread suchen, löschen, `--oxi` nochmals).

## Umbau: tunnel-erde-3d (Produktions-Agent 3, 23.12.2026)
- Eine Figur an einem Pendel, Seil oder Faden nie am Kopf enden lassen (wirkte wie ein Erhängter): Querstange, die sie mit beiden Händen hält, macht daraus eine fröhliche Schaukel. Das fand der Bildprüfer.
- Bildfüllende Hintergründe (Tunnel, Himmel, Kabine) in einem `P.teil` müssen mitfahren: `schieb(P)` und `lege(P, bild, dx, dy)` aus scenes/tunnel_erde_3d.py, sonst springen sie 0,3 s zu früh ins Bild.
- Bei Rennen («30-mal schneller») die Strecke nur einmal laufen und am Ziel warten lassen; mehrere Runden lesen sich im Standbild als falsches Verhältnis.
- `cam`-Zoom vergrössert auch `P.fixed`: Titel in diesen Szenen rund 15 % kleiner setzen, vor dem Render eine Vorschau am Zoom-Ende ansehen.
- Glühende Kugel mit Flecken liest sich immer als Sonne. Für den Erdkern den Schnitt durch die Erde (`halb()`) gross zeigen.

## Fabrik-Short: weinen-im-all (Produktions-Agent 2, 23.12.2026)
- Der NASA-Missionsbericht dreht die bekannte Geschichte um: Nicht das Ventil half Hadfield, sondern seine eigenen Tränen. Missionsberichte der Shuttles liegen als PDF bei ibiblio.org, der wichtige Teil steckt oft weit hinten. So wurde die Ursache zugleich die Rettung (Haken und Pointe).
- Eine Folge, die sich verändert (Kugel wächst, wandert, bedeckt beide Augen), als EINE Bildreihe mit fester Bildnummer rendern: Sie lässt sich in jeder Szene vor, zurück und in jedem Tempo abspielen, das ersetzt viele einzelne Teile. Wasser aus Metabällen, durchsichtig mit Fresnel statt echter Brechung.
- Vor dem fertigen Rendern der Modelle die Regie mit wenigen Probebildern (`TESTF`) ansehen und prüfen lassen: Der Bildprüfer fand so 4 Modellfehler, bevor sie voll gerechnet waren.
- Abdunkeln oder Einfärben über die ganze Bildbreite in einem Abschnitt, der hereinfährt, gibt harte Sprünge: über die Zeit einblenden oder die Weichzeichnung ins Teil selbst legen (`auge()`, `kopf()`).
- Augenfarbe und Seite (links/rechts) müssen in Nahaufnahme und Figur gleich sein, sonst wirkt es wie eine andere Person.
## Fabrik-Short: mars-sonnenuntergang (Produktions-Agent 1, 23.12.2026)
- Erklärvideo als Krimi: drei Verdächtige vor der Messwand der Polizei (Kamera, Luft, Staub), Oxi mit Detektivhut. Die Warum-Frage muss schon im zweiten Satz fallen, sonst fehlt laut Prüfer das Ziel der Spuren.
- Titel in Grossbuchstaben immer ohne Zusammenhang lesen: «MACHT BLAU» klang nach blaumachen, jetzt «ABEND: BLAU».
- Eine Figur von hinten nie vor die Sonne setzen, um die es geht: Sonne links, Zuschauer rechts. Der Kraterrand verdeckt sonst auch die tiefe Sonne (`KANTE`).
- `fertig.py <name>` erst starten, wenn im Oxi-Log «OXIDONE» steht. «LAEUFT NOCH» direkt davor heisst nicht fertig: Der Render nahm sonst nur die Testposen (9 Min. verloren). Auf einen Prozess nie mit `pgrep -f` in derselben Zeile warten, es findet sich selbst.
- Dunkle Nachtszenen gelten in check3d als ruhig: langsame Kamerafahrt, treibender Staub und Sternschnuppen lösen es.

## Umbau: wasserspeicher-3d (Produktions-Agent 1, 24.12.2026)
- Ein Vergleichsding darf im ganzen Video nur eine Bedeutung haben: Erst war «1 Tropfen» die Milchstrasse, vier Sekunden später alle Ozeane. Das fand der Bildprüfer, jetzt sind es Mini-Wolken und Tropfen.
- Zähler und Bild aus derselben Zahl rechnen (Zahl der sichtbaren Schwimmbecken = Zähler, Lichtweg = Milliarden Jahre). Meilensteine auf der Strecke mit ihrer eigenen Zahl beschriften («nach 7,4 Mrd. Jahren»), sonst gilt der laufende Zähler.
- Massstab-Vergleich: Der grosse Körper bleibt ganz im Bild, der bekannte (Everest) schrumpft. Ragt der grosse aus dem Bild, erkennt man ihn nicht mehr.
- `git pull` holte im mitgelieferten Klon die ganze Vorgeschichte (Zeitlimit): in einem neuen Ordner schlank klonen (`--filter=blob:none --sparse`, 90 s) und dort arbeiten.

## Umbau: dino-asteroid-3d (Produktions-Agent 2, 24.12.2026)
- Ein Aufbau-Modell mit Deckel (`krater_block`: Bild 38 offen, 0 zu) erklärt «liegt darunter» und «Rand oben sichtbar» in einem Zug; Marken auf dem Deckel mit derselben Projektion rechnen (`bk()` in der Szene).
- Grösse muss von Szene zu Szene stimmen: Nach «grösser als der Everest» darf der Brocken nicht wieder klein über den Dinos hängen. Was im Dunkeln stirbt, muss auch im Bild welken (`wiese_stirbt()` blendet zur kahlen Wiese über). Beides fand der Bildprüfer.
- `P.trail` mit grosser Dicke (60) kostet 5 s pro Bild: breite Lichtstrahlen klein (1/8) rechnen und vergrössern. Zwei `Stage`-Prozesse gleichzeitig sprengen den Speicher und töten den Render.
- Alte Zeilen mit «Er …» brauchen vorher den passenden Bezug: eine kurze neue Frage («Und der Asteroid selbst?») repariert das für wenige Credits.

## Umbau: sonnenfahrt-3d (Produktions-Agent 1, 25.12.2026)
- Zeigt das Bild eine Auflösung (Tafel mit Jahreszahl), darf der Untertitel sie nicht vorher verraten: `schnitt(P.st)` aus scenes/sonnenfahrt_3d.py teilt den Kasten genau vor der Zahl. Sterne dabei immer hinter die Tafel zeichnen.
- Ein Ring mit Speichen und rotem Punkt vor einem Gesicht liest sich als Fadenkreuz (Lenkrad). Runde Dinge auf Brusthöhe halten, Mitte neutral färben. Das fand der Bildprüfer.
- Viele gleiche Dinge («300 Tanklaster») nie als flaches Raster zeigen, das flimmert. `LKW()` stellt sie in Reihen bis zum Horizont, vorn gross.
- Oxi in einem Fahrzeug: zwei Schichten rendern (`cabrio_h`, `cabrio_v`) und ihn mit `oxi_an(P, x, y, s)` dazwischen zeichnen, so fährt er bei jedem Übergang mit.
- `pack_library.py` kodiert auch entpackte alte Teile neu: danach `git status` ansehen und geänderte alte Dateien mit `git checkout` zurückholen, nur die neuen committen.

## Umbau: teeloeffel-3d (Produktions-Agent 2, 25.12.2026)
- Eine Faktenliste bekommt Spannung durch einen Wunsch: Oxi will den Löffel in den Kaffee, jede Tatsache wird ein Hindernis (Gewicht, Kran, Drehung, Schwerkraft, Explosion). Drei Oxi-Rufe und vier neue Zeilen genügten dafür (177 Credits).
- Zeigt ein Bild «hält zusammen» und danach «fällt weg», den ersten Zustand schon einen Satz früher zeigen und beschriften, sonst stehen die Pfeile genau beim Wort «ohne» falsch herum. Das fand der Bildprüfer.
- Dinge am Haken brauchen eine sichtbare Schlinge und ein senkrechtes Seil, sonst wirkt «lässt sich nicht heben» wie «nicht eingehängt».
- `h("Wort")` findet auch längere Wörter («Neutronen» trifft zuerst «Neutronenstern»): zweites Vorkommen mit `h("Neutronen", 2)`.

## Umbau: schwarz-3d (Produktions-Agent 1, 26.12.2026)
- Zwei Karten mit denselben Plätzen (Bäume von oben, dann Sterne, `karte()`) erklären einen Vergleich ohne Worte: Jeder Blickstrahl ist echt gerechnet und endet an einem Ding.
- Zwei verschiedene «helle Himmel» brauchen klar verschiedene Farben und Muster (Sonnenlicht gelb, Mikrowellen rosa gefleckt), sonst widerspricht das zweite Bild dem ersten. Das fand der Bildprüfer.
- Brille vor Oxis Visier: Die Augen werden sonst auf die Gläser gemalt. `_mitbrille` in scenes/schwarz_3d.py lässt dann nur den Mund zeichnen.
- Ruhige Nachtszenen: Sternschnuppen, Lichtstrahlen und eine schnelle Kamerafahrt gleich mit einplanen, das spart zwei Render-Runden.

## Fabrik-Short: zwei-sonnen (Produktions-Agent 2, 26.12.2026)
- Zahlen gelten nur für einen Standort: Von der Erde aus kostet die Finsternis von Kepler-16 13 % Licht, vom Planeten aus rund ein Viertel, weil die kleine Sonne dort näher steht. Der Faktencheck muss immer fragen: von wo aus gesehen?
- Eine laufende Anzeige (`P.anzeige`) fängt 1,5 s vor der nächsten Stufe an zu laufen, auch über das Szenenende: für jede Szene nur die Stufen bis dorthin übergeben (`stufen(t)`), sonst steigt sie schon wieder, während «schwächer» gesagt wird. Das fand der Bildprüfer.
- `flirren()` (Staub im Licht) und `schnuppe()` gleich von Anfang an in ruhige Szenen setzen: Standbilder sanken von 43 auf 1.
- Oxi trägt Kleidung mit Ärmeln (`jacke_rot`, `jacke_blau`), das trägt eine Pointe ohne Worte.

## Umbau: gewicht-3d (Produktions-Agent 1, 27.12.2026)
- Eine Zahlenliste (Kilo pro Planet) wird zur Geschichte, wenn ein Ding überallhin mitkommt: Oxis Wette mit der 100-Kilo-Hantel gibt Einsatz, Mitte und Pointe. Schild immer «wie 17 kg», denn die Masse bleibt gleich.
- Wer an einem Ort schwer ist, darf dort nie fliegen oder springen, und auf der Erde darf Oxi die Hantel in keinem Bild halten. Beides las sich ohne Ton als «leicht». Das fand der Bildprüfer.
- Abschnitte mit `himmel()` nur mit «links»/«rechts» wechseln: Bei «oben»/«unten» springt der Hintergrund sofort ins Bild (harter Sprung).
- In Prüfbögen nur Bilder zeigen, für die Oxi schon gerendert ist, sonst bemängelt der Prüfer das orange Platzhalter-Oval.

## Umbau: neptun-3d (Produktions-Agent 2, 27.12.2026)
- Eine 7-Fakten-Liste trägt ein verlorenes Ding: Der Eimer wird bei Fakt 1 weggeweht, die Suche ist der Haken in der Mitte, bei Fakt 5 taucht er wieder auf und am Schluss bleibt er leer. Der alte Listen-Einstieg («Sieben Fakten über …») kostete beim Prüfer am meisten (6.7), ein neuer erster Satz reichte für 8.1.
- Laufende Zähler nie mit «ÜBER» oder «ERST IN» beschriften: Zwischenwerte («ÜBER 16 KM/H», «ERST IN 77 JAHREN») sind im Standbild falsche Aussagen. Den Zusatz erst beim Endwert zeigen oder die Zahl fest hinstellen. Das fand der Bildprüfer.
- Forscher mit weissen Wuschelhaaren (`professor_*`) liest man als Einstein: für Geschichten vor 1900 `rechner1846_*` oder eine eigene Rolle nehmen.
- Szenen-Schlüssel des Schlusses bei Fakten-Videos `end` nennen, nicht `ende`, sonst zählt der Zähler einen Fakt zu viel.

## Umbau: sonne-aus-3d (Produktions-Agent 1, 28.12.2026)
- Ein Ding, das die Lage misst, trägt eine Ereigniskette: Oxis Planschbecken ist erst sonnig, dann dunkel, dann Eisbahn, und die Badeente kommt überallhin mit. Der Haken in der Mitte («Ist es wenigstens dort noch warm?») wirkte erst, als er vor die nächste Verschlechterung rückte (Prüfer 7.4 auf 8.2).
- Wechselt Oxi zwischen einem Abschnitt mit `oxi_an` und einem mit `oxi()`, stehen beim Wischen kurz zwei Oxis im Bild. In allen Abschnitten der Szene `oxi_an` nehmen, und jedem Abschnitt einen deckenden Himmel geben. Das fand der Bildprüfer.
- Ohne Sonne keine Lichtstrahlen im Wasser: `flut()` statt `meer()` nehmen, es fährt auch mit dem Abschnitt mit (keine harten Sprünge).
- Tiefsee-Schlote mit runder Kuppe wirken anzüglich, mit orangen Zacken wie Lagerfeuer. Kantige, schiefe Türme mit dunklem Krater und blauem Wasser lesen sich richtig. Röhrenwürmer dort weglassen: Sie brauchen Sauerstoff aus der Photosynthese.

## 28.12.2026 – Analyse-Agent: Zuschauerbindung W52 (YouTube-Kurven von 7 neuen und 6 alten Shorts, dazu Instagram-Wischraten)
- 2026-12-28: **Der kurze Schluss wirkt.** In den letzten 6 s gehen bei den neuen Shorts 11–43 % der Zuschauer weg (Ausnahme Sandwich 65 %), bei den alten mit langer Schlusskarte 49–84 %. Am besten halten die zwei Geschichten ohne Schlussfrage: Earthrise 11 %, Bethlehem 12 % (nur 116 Aufrufe, Vorbehalt). Schlecht sind Schlüsse mit «Schreib es!»: Sandwich 65 %, Mikrowelle 43 % (nur 141 Aufrufe). Folge: kurzer Schluss bleibt, letzter Satz ist die Pointe, keine Frage und keine Aufforderung.
- 2026-12-28: **Die neue Schwachstelle ist der Satz direkt nach dem Hook** (Sekunde 5–14, Sätze ungefähr zugeordnet), wenn er nur Jahr, Ort oder Namen liefert: «1965. John Young startet mit Gemini 3 ins All.» (nach 15 s nur noch 41 % der Zuschauer von Sekunde 3), «Mit Apollo 8 flogen drei Astronauten als erste Menschen zum Mond.» (52 %), «Skylab. Die erste Raumstation der USA, gestartet 1973.» (60 %). Besser hält der Kälteste Ort (70 %): Er führt das Rätsel im zweiten Satz weiter («Selbst das leere All hat noch einen Rest Wärme»). Folge: nach dem Hook zuerst das Problem verschärfen, Jahr und Name erst danach oder als Schild im Bild.
- 2026-12-28: **Instagram: Wischrate in den ersten 3 s und Aufrufe hängen zusammen.** Rätselsignal (24 % wischen weg), Sowjetbürger (27 %), Kältester Ort (34 %) und Erde mit Ringen (40 %) kamen auf je 1'230–1'320 Aufrufe. Merkur, Uranus, Bethlehem und Earthrise (61–68 %) blieben bei 157–249. Gute Hooks nennen in einem Satz einen Widerspruch mit offener Frage («Bei der Landung ist sein Land weg»). «War vielleicht gar kein Stern» und «Dieses Weihnachtsfoto ging um die Welt» sind zu weich. Garantie ist das keine: Sandwich hatte 41 % und nur 120 Aufrufe.

## Umbau: sonne-820-3d (Produktions-Agent 1, 29.12.2026)
- Liegen zwei verwandte Themen an Folgetagen, zählt der erste Satz am meisten: Der alte Hook («8 Minuten passiert: nichts») verriet die Antwort und glich dem Vortag. Mit der Frage «Fliegt die Erde davon, noch bevor es dunkel wird?» stieg der Prüfer von 7.35 auf 8.33. Der alte Hook wurde zur Pointe (Oxi holt die Sonne zurück, und wieder passiert 8 Minuten nichts).
- Zeitunterschiede in echter Zeit zeigen: Die Schwerkraft läuft durchs Ziel, das Licht genau 1,7 s später, die Uhr läuft mit.
- Kontrollbögen vor dem Oxi-Render finden Verdecktes nur, wenn auch die Flugbahnen geprüft werden: Was wegfliegt (Erde, Ball), nie durch die Titelzone schicken, Abflugwinkel darum flach wählen.
- Schilder ohne Ton lesen: «In echt: schon weg!» widersprach «Gedankenexperiment», jetzt «Längst weggezaubert!».

## Umbau: mond-golf-3d (Produktions-Agent 1, 30.12.2026)
- `P.trail` will die Punkte von alt nach neu: Beginnt die Liste beim Ball, ist der Schweif verkehrt herum (dick am Ende). Helfer `spur()` in scenes/mond_golf_3d.py dreht sie um. Farben sind dort BGR.
- Schlusspointe, die den Anfang umdreht («Angeblich meilenweit» → die Bälle fliegen mit dem Mond um die Erde), ersetzt Schlussfrage und Museums-Fakt mit einem einzigen neuen Satz.
- Figuren ohne Helm (`alan_*`) nie auf den Mondboden stellen, dafür `ev1_*` nehmen. Zwei weisse Kugeln oben auf dem Mond sehen aus wie Ohren: Dinge auf die Vorderseite legen.
- Massstab-Balken als Vieleck zeichnen, runde Linienenden machen kurze Striche dreimal zu lang. Das fand der Bildprüfer.
- Prüfer-Regel in der Praxis (funkeln-3d): 7.6, 7.98, 7.95, dann Schluss. Verrät der feste Titel die Antwort, fehlen dem Skript beim Umbau rund 0,5 Punkte.

## Umbau: sonne-planeten-3d (Produktions-Agent 1, 31.12.2026)
- Eine Liste (Venus, Mars, Jupiter …) wird zur Geschichte, wenn jemand auf das letzte Stück warten muss: Nachtwächter Oxi darf erst schlafen, wenn alle aus sind. Pointe: Beim nächsten Stern dauert die Schicht über 4 Jahre (Prüfer 7.70 auf 8.38).
- `h("Wort")` findet Wortanfänge in der ganzen Szene: «noch», «Die» und «Stunden» standen schon in der Zeile davor. Bei Wörtern, die zweimal vorkommen, immer die Nummer angeben. `fertig.py --bilder` lässt bei einem Fehler den alten Bogen liegen.
- Breite Landschaften ragen beim Wischen in den vorigen Abschnitt: mit `@rand` aus der Szene zeichnen.
- Roter Punkt mit Strichen im runden Fernrohrbild wirkt wie ein Zielfernrohr: Sterne dort als Kugel ohne Kreuz. Rot-weisse Zipfelmütze liest sich als Weihnachtsmann.

## Umbau: pluto-planet-3d (Produktions-Agent 1, 1.1.2027)
- Eine Streitfrage wird zur Geschichte als Gerichtsprozess: drei Regeln = drei Prüfungen, Oxi als Anwalt mit Robe, ein Brief ab Sekunde 8 auf jedem Pult und am Schluss die Lösung (Prüfer 6.90 auf 8.38). Der grösste Gewinn kam vom kürzeren Einstieg und vom Vergleich Elefant gegen Würfelzucker statt «eine Million Mal».
- Titel über einem Vergleich müssen den gleichen Umfang haben wie der gesprochene Satz: «Alle Asteroiden» war falsch, gemeint waren nur die auf der Erdbahn. Und ein Nebending, das der These widerspricht (dichter Ring auf der Erdbahn), im Bild klein halten. Beides fand der Bildprüfer.
- Die Pointe einer Szene (Würfelzucker) schon eine halbe Sekunde vor dem Wort zeigen und den Wechsel erst auf den Anfang des nächsten Satzes legen, sonst steht sie nur 0,4 s.
- Im 3D-Schriftsatz fehlt «=»: `P.word` lässt es still weg.

## 01.01.2027 – Reichweiten-Analyse (Claude im Chat, 24 Instagram-Reels und 21 YouTube-Shorts vom 14.–31.12.)
- **Instagram: Die Wischrate in den ersten 3 s entscheidet.** Unter 40 % weggewischt: 6 Reels, Median 1'244 Aufrufe (496–1'320). Ab 40 %: 18 Reels, Median 175 (123–913). Rangkorrelation −0,57. Alle sechs sind Geschichten oder Rätsel (Rätselsignal 24 %, Sowjetbürger 27 %, Kältester Ort 34 %, Foto des Schwarzen Lochs 35 %, Filzstift 37 %, Ringe 40 %). «7 Fakten» (12 Reels) lag nie unter 47 %.
- **Der 3D-Look allein hilft nicht:** 3D-Shorts mit weichem Einstieg haben 42–68 % Wischrate (Bethlehem, Earthrise, Urknall, Parker, Titan), 3D-Geschichten mit Rätsel 35–37 %. Also zuerst der Satz, dann das Bild.
- **Ziel für neue Hooks: unter 40 %.** Muster, das hält: ein Ding oder eine Person, ein Widerspruch, eine offene Frage, alles im ersten Satz. Zahlen ohne Bild («33 Sekunden», «692'000 km/h») und Termine («Trag dir … ein», 42 %) halten schlechter.
- **YouTube:** Der Anteil, der dranbleibt, ist gleich geblieben (rund die Hälfte der Aufrufe zählt als «engaged», Ø 55–77 % gesehen), aber YouTube zeigt die Shorts seit dem 26.12. viel seltener im Feed (Median rund 880 auf 100 Aufrufe). YouTube hat am 21.12. eine technische Störung mit eingebrochenen Shorts-Aufrufen bestätigt und als behoben gemeldet; viele Kanäle melden sie weiter. Darum aus YouTube-Zahlen seit Dezember keine Schlüsse über einzelne Themen ziehen, bis der Basiswert steht.
- **TikTok:** Fast alle Videos landen bei 70–120 Aufrufen, egal welches Thema, mit 5 bis 27 s Wiedergabezeit. Das spricht für ein Problem des Kontos, nicht der Videos (nicht bewiesen). TikTok-Zahlen nicht für die Themenwahl benutzen.

## 02.01.2027 – Hook-Analyse TikTok (Claude im Chat, 26 eigene Videos und 3 andere deutsche Weltall-Konten)
- **Eigene Videos, noch dabei nach 3 s:** Mittel 31 %. Geschichten und «Was wäre wenn» 39 % (14 Videos), «7 Fakten» 22 % (12 Videos). Beste: Sowjetbürger 58, Rätselsignal 53, Kältester Ort 50, Erde mit Ringen 47, Filzstift 45. Schwächste: Venus 14, Mars 15, Erde 16, Urknall 17, Merkur und Earthrise 19.
- **Unterschied im Bild:** Bei Venus, Mars, Erde und Merkur ist das erste Bild fast leer (kein Titel, nur Hintergrund, Oxi oder Planetenrand), danach steht nur der Name da. Bei Urknall und Earthrise ist das Bild voll, der Titel aber nur Thema oder Datum. Alle fünf Besten zeigen Titel und Hauptding schon in Bild 0, und der Titel nennt ein Problem oder etwas Unmögliches.
- **Gegenbeispiel:** Titan («DU KANNST FLIEGEN!») hat ein volles Bild 0 und kommt trotzdem nur auf 21 %: Der Satz löst alles sofort auf, niemand ist in Gefahr, keine Frage bleibt offen.
- **Andere Konten (Stand 2.1.2027, seit Ende November aktiv, 52–99 s lang):** @abinsweltall 80'500 Follower, mittleres Video rund 83'000 Aufrufe (12'900–743'400); @weltallalarm 53'100, rund 39'000 (4'540–1,9 Mio.); @akte.kosmos 7'976, rund 9'000 (828–484'900). Gleiche Themen wie wir. Die Nische funktioniert auf Deutsch.
- **Was ihre Starken gemeinsam haben:** Die Erde gross im Bild, und in den ersten 3 s passiert ihr etwas (Schwarzes Loch verformt sie, sie wird zur Scheibe, ein Signal trifft sie). Der erste Satz betrifft den Zuschauer («auf uns», «dein Gehirn», «die Erde, auf der du stehst»). Ein Wort Untertitel aufs Mal, wenig Text. Schwache Videos derselben Konten sind fern und allgemein («irgendwo da draussen gibt es vielleicht eine zweite Erde»).
- **Grenzen:** Dieselben Konten haben mit ähnlichem Hook 12'900 und 743'400 Aufrufe, und ihr 1,9-Millionen-Video beginnt sogar schwarz (Thema Vollmond an Heiligabend, drei Tage vorher). Thema und Zeitpunkt zählen also auch. Die Kurven der anderen Konten sehen wir nicht.
- **Offen:** Auch unsere besten Hooks blieben bei rund 80 Aufrufen. Das Konto kann zusätzlich bremsen. Ausserdem liefen unsere stärksten Geschichten fast alle um 12:00, und rund 80 Aufrufe pro Video sind wenig für genaue Prozentwerte.
## Werkzeuge (1./2.1.2027, an pluto-planet-3d ganz durchgetestet, gleiche Prüfwerte wie das Original)
- `fertig.py`: Die Endkontrolle ersetzt jetzt den Render-Prozess, der Speicher ist vorher frei. Bricht trotzdem etwas ab, steht «PROBLEM Der Lauf brach ohne Ergebnis ab» da, mit dem nächsten Befehl.
- `fertig.py --bilder` löscht den alten Bogen zuerst: Fehlt danach die Datei, ist die Vorschau gescheitert.
- `h("Wort")` warnt mit «ANSEHEN Wortsuche», wenn ein anderes Wort oder mehrere passen; die Nummer steht dabei. Am Treffer selbst hat sich nichts geändert.
- `long3d.py teile` übernimmt die echten Wortzeiten selbst, `wortzeiten(V)` braucht es nicht mehr.

## Umbau: funkeln-3d (Produktions-Agent 2, 2.1.2027)
- Ein «Welcher von zwei?»-Rätsel braucht immer dieselben zwei Plätze im Bild, und die falsche Wahl am Schluss muss man sehen: Schild, gepunktete Flugbahn und die Rakete, die wirklich zum linken Punkt fliegt. Winken allein las der Bildprüfer als Abschied.
- Beim Schnitt auf ein Gegenbild («Der andere verbrennt dich») muss das alte Bild bis zum letzten Wort davor stehen bleiben, sonst heisst die Sonne ohne Ton «Planet».
- check3d «Spitze 0.7 dBTP», obwohl die Mischung sauber ist: Aussetzer des AAC-Encoders bei 256k an einer einzigen Stelle. Ohne neuen Render beheben: Video kopieren, `mix3d.wav` mit dem gleichen Filter und `-b:a 320k` neu einsetzen, dann `python3 check3d.py <name>`.
