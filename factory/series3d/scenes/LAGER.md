# Lager: besondere Teile pro Video
Nicht ganz lesen: `python3 suche.py <wort>` findet die passende Zeile. Neue Teile hier mit einer Zeile (Name, was es ist, Besonderheit) ergänzen.

## Lager «Apollo und Alltag» (22.12.2026, Bild katalog_apollo.jpg, Beispiel scenes/filzstift.py)
- Figuren: `buzz`, `neil` (stehen, 40 Bilder, fps=20), `buzz_hop`, `neil_hop` (Mondhüpfen, fps=22), `buzz_turn` (Drehung, mit `frame=0..29` steuern), `buzz_stift` (hält Stift hoch), `buzz_sleep`, `neil_sleep` (liegend mit rot=-80). Neue Köpfe: `astro()` in props3d.py.
- Mond und Raumschiffe: `moonfloor` (Mondboden mit Horizont, füllt das Bild bis unten: `P.p("moonfloor", 540, 1347, 1.08, sh=0)`), `lander`, `descent` + `ascent` (getrennt, für den Start), `csm` (Mutterschiff), `wall` + `cabin` (Kabine innen), `panel_apollo`, `panel_loch`, `panel_rund`, `knob`, `dish`.
- Alltag: `etui`, `etui_ohne`, `felt`, `feltcap`, `paper`, `hazelnut`, `glove`, `screwdriver`, `bolt`, `clock` (frame=0..47 = 0 bis 8 Uhr), `podium`, `gavel` (frame=0..19 = ein Schlag).
- Achtung Farben: `P.halo` und `P.label` nehmen RGB, `P.trail` nimmt BGR.
- Ort auf der Erde zeigen: `P.planet("earth", ..., lon=<Längengrad>, lat=<Breitengrad>)` schaut genau auf diese Stelle (USA: lon=-100).

## Lager «Sonde und Rekorde» (22.12.2026, Beispiel scenes/schnellstes_objekt_3d.py)
- Sonde: `parker`, `parker_glut` (Schild glüht). Der Schild zeigt im Bild nach oben; mit rot zur Sonne drehen. `schild_quer` (breite Trennwand heiss/kühl), `triebwerk`.
- Orte: `grossmuenster` (Zürich), `freiheit` (New York), `baer` (Bern), `wohnzimmer`, `brunnen_schacht` (aufgeschnitten, Dinge vor den Schacht zeichnen).
- Messen: `tacho` + `tacho_nadel` (gleiche Mitte, rot = -135 bis 135), `wippe_brett` + `wippe_fuss` (Gewicht vergleichen).
- In der Szenen-Datei zum Kopieren: `ort(länge, breite, ...)` (Städte auf dem Globus), `route()` (Flugroute), `netz()`/`tri()` (Schwerkraft-Trichter), `kepler()` (echte Bahn mit echtem Tempo).

## Lager «Apollo 8» (22.12.2026, Beispiel scenes/earthrise_3d.py)
- Besatzung im weissen Bordanzug ohne Helm: `bill_*` (wave, shock, sad, cheer, kamera), `jim_*` (wave, float, point), `frank_*` (wave, float, shock); weitere Bewegungen in blender/lager/g_apollo8.py anmelden.
- `fensterwand`, `fensterwand_rund` (Kabinenwand mit Loch, füllt das Bild; Fenstermitte 295 px über der Bildmitte), `telekamera`, `film_farbe`, `film_sw`, `rahmen_weihnacht` (Bilderrahmen mit Öffnung), `herd` (Topf kocht über), `taschenlampe`, `daumen_hand` (Daumen hoch, blosse Hand).

## Lager «Urknall» (22.12.2026, Bild katalog_urknall.jpg, Beispiel scenes/urknall_3d.py)
- `tv_gross` (Röhrenfernseher mit leerem Bildschirm) mit `tv(P, x, y, s, ur=0..1, gold=0..1)`: lebendiges Rauschen, darin glüht der Urknall oder einzelne Punkte leuchten golden. `kommode`, `popcorn`, `handspiegel`, `torte`, `pin`, `dachantenne` (Haus mit Antenne), `silvesteruhr` (frame 0..59 = 23:24 bis 24:00, 42 = 23:49).
- Teilchen: `proton`, `elektron`, `kugel` (weiss, mit `ball(P, x, y, r, (r, g, b))` in jeder Farbe), `photon()` = Licht als kleine Figur mit Gesicht. `teig` + `schuessel` + `schuessel_vorn()` (Teig liegt in der Schüssel), `rosine`, `doppel()` = deckender Doppelpfeil. Neue Rolle `urmensch` (cheer, wave, shock).

## Lager «Titan und Fliegen» (22.12.2026, Beispiel scenes/titan_fliegen_3d.py)
- Flieger im Flügelanzug: `flieger_vorn` (kommt auf uns zu), `flieger_flug`, `flieger_lauf`, `flieger_steht`, `flieger_heiz` (Heizdrähte glühen), mit grossen Flügeln `flieger_flug_gross`, `flieger_lauf_gross`. `sportler_sprint` läuft nach rechts, dazu `laufbahn`.
- Titan: `titanboden`, `titansee` (füllen das Bild wie `moonfloor`: `P.p("titanboden", 540, 1347, 1.10, sh=0)`), `boden_titan` (Insel), Farbwelt `titan` (in der Szenen-Datei angemeldet), `dragonfly`.
- Chemie und Luft: `methan`, `ethan`, `stickstoff`, `luftkasten` mit `teilchen()` (hüpfende Teilchen im Würfel), `gasflasche`, `sauerstoff`.
- Alltag: `zauberhut` (Trick-Motiv), `schultafel` mit `kreide()`, `putzeimer`, `feder`, `badeente`, `jetpack`, `eiszapfen_rand` (vereister Bildrand oben), `druckanzug` (prall aufgeblasen, mit Manometer).
- **Oxi mit Flügeln:** in `oxi["props"]` `["fluegel", t0, t1]` eintragen. `S3.blit(tint=...)` nimmt BGR. Das Zeichen «×» fehlt in der 3D-Schrift: «4x» schreiben.

## Lager «Schwarzes-Loch-Foto» (22.12.2026, Beispiel scenes/ehtfoto_3d.py)
- `ring(P, x, y, R, unschärfe)` in der Szenen-Datei: lebendiger Leuchtring nach dem EHT-Bild (Gas strömt, innen Schatten), dazu `foto()` (Sofortbild, das sich entwickelt), `m87()` (elliptische Riesengalaxie mit Strahl), `sonnsys()` (Sonnensystem von oben), `ort()` mit den acht EHT-Teleskopen.
- `sofortbild` (Bildfläche 2.18 x 2.18 Einheiten, 344 px je Einheit, 79 px über der Mitte), `monitor` (Bildfläche leer), `donut` (Loch zeigt zur Kamera), `festplatte`, `palette` (halbe Tonne Festplatten), `waage` darunter.
- `radioteleskop` (schwenkt), `riesenschuessel` (Drahtschüssel, Erde liegt darin), `suedpolstation`, `polstab`, `skiflugzeug` (Nase links), `kabine` + `vorhang` (zwei Hälften, mit `S3.blit(sx=...)` auf- und zuziehen).
- Mondphasen zeigen: `P.planet("moon", ..., sun=(Phasenwinkel, 4))`, 0 = Vollmond, positiv = zunehmend.

## Lager «Sonnenfinsternis» (22.12.2026, Beispiel scenes/finsternis2027_3d.py)
- `finsternisbrille` (Kartonbrille), `finsternisbrille_front` (flach, mit `oxibrille(P, k)` auf Oxis Visier), `sonnenbrille`, Zuschauer mit Finsternis-Brille: `fb_maedchen_cheer`, `fb_junge_cheer`, `fb_frau_cheer`, `fb_oma_cheer`, `fb_mann_idle`, `kamel_brille` (Dromedar).
- Orte: `kuestendorf` und `tempel` (Ägypten), je auch `_nacht`; `lichter(P, name, ...)` lässt nur die Fenster leuchten. `parkbank`, `laubdach` (Laub von oben ins Bild), `flagge_ch`, `abreisskalender` + `kalenderblatt` mit `kalender(P, x, y, s, "AUGUST", "2", "Montag", kreis=1)`.
- In der Szenen-Datei: `nacht(P, k)` (Nacht am Tag, vor den Requisiten), `pn(...)` (Requisite im Dunkeln), `korona(P, x, y, R)`, `neumond()`, `ring_blitz()`, `globus()` mit echt gerechnetem Halb- und Kernschatten, `fleck()` (Sonnensicheln am Boden).


## Vorbereitet für freigegebene Ideen
**Schon vorbereitet für freigegebene Ideen (Lager):** Apollo-13-Filter: filter_eckig, filter_rund, anschluss_rund, socke, plastiksack, handbuch, klebeband, notfilter · Venus-Landung: venera, boden_venus, Farbwelt venus · Weinen im All: wasserkugel, taschentuch, astronaut_sad · Leonov und die Wölfe: woschod, kapsel_verkohlt, fallschirm, boden_schnee, wolf, kosmonaut_*, Farbwelt schnee · Komet: philae, rosetta, boden_komet · Apollo 12: saturn5_start, gewitterwolke, blitz, schalttafel, ingenieur_* · Heissester Planet: exo_heiss, eisen_tropfen, thermometer · Mars-Sonnenuntergang: boden_mars, marsrover, Farbwelten mars und marsabend · Zwei Sonnen: stern_orange, stern_rot, exo_wueste · Ohne Magnetfeld: P.magnetfeld, P.polarlicht, regenschirm, strommast, kompass, mars_nass.

## Lager «Lichtreise k1» (22.12.2026, Beispiel scenes/lichtreise_k1.py)
- `weltraumtor` (Tor am Rand des Universums, frame 0 = zu bis 39 = offen, dahinter Licht), `startdorf` (Dorf bei Nacht, fuellt die ganze Breite im Querformat; Helfer `dorf(P, dy)` in der Szene), `wegweiser` (Mond, Neptun, Proxima, Andromeda), `startampel` (frame 0-3: aus, rot, gelb, gruen), `gedankenwolke` (innen dunkel, Inhalt hineinzeichnen).
- Reise: `wecker_sieben` (Wecker, 7 Uhr), `koffer_offen`, `teddy`, `zahnbuerste`, `reisebus`, `flughafen` (Piste mit Turm), `abreisskalender_tag` (leeres Blatt, Zahl mit `P.count` darauf), `kalenderblatt_leer` (flatternd), `karavelle` (Segelschiff um 1500).
- Helfer in der Szene: `leuchten()` (viele Lichtlinien auf einmal), `P.lichtspur` (trail in RGB), `runden(k)` (Lichtbahn raeumlich um die Erde, vorn und hinten getrennt), `leere_kapsel()`.

## Lager «Lichtreise k6» (23.12.2026, Beispiel scenes/lichtreise_k6.py)
- `rolltreppe` (steigt nach rechts, Stufen laufen nach links unten; frame 0..11 = eine Stufe, also `frame=weg*12`), `uhr_kapsel` und `uhr_erde` ohne Zeiger, dazu `zeiger_gross` und `zeiger_klein` (gleiche Mitte, mit `rot` drehen), `mauerstein`, `mauerstein_b` (einzeln, Mauer aus Code), `znacht_alt` (Rösti unter Spinnweben), `eiswand` (Gletscherfront).

## Lager «Lichtreise k2» (22.12.2026, Beispiel scenes/lichtreise_k2.py)
- `juno`, `cassini` (Raumsonden), `marsebene` (Marsboden, nebeneinander gespiegelt füllt er die Breite), `ringeis` (Eisbrocken der Saturnringe), `sternenstadion` (Fussballplatz als Insel im All), `anzeigetafel` (leere Tafel, Zahl mit `P.count` darauf), `sonnenschalter` (frame 0 = an bis 19 = aus), `zeitfernrohr` (Uhr am Rohr läuft rückwärts).
- In der Szenen-Datei: `flug(P, name, pos, ziel, fov)` = echter Kameraflug an einem Planeten vorbei, auch über Saturns Ringe; `platz()` = echte Planetenstellung; `foto_sonne()`; Mars-Abstand in Lichtminuten aus der echten Bahn.

## Lager «Lichtreise k3» (23.12.2026, Beispiel scenes/lichtreise_k3.py)
- `voyager_gross` (genaue Sonde mit Schallplatte, drei Atombatterien, Ausleger; auch gross scharf, mit `sprite(..., hell=.1)` dunkel), `voyager_winkt` (winkt mit dem Ausleger), `goldplatte` (goldene Schallplatte, schwenkt), `titanrakete` (Start 1977).
- `schweiz_relief` (Schweiz mit Alpen und Seen; Bildpunkt eines Orts mit `chort(lon, lat, x, y, s)`), `springbrunnen`, `jahrbuecher` (Turm aus genau 49 Büchern, waechst mit `turm(...)`), `dosentelefon` (Oeffnung links, Schnur rechts, dazu `schnur()`), `schulglocke`, `pausenbrot`, `schnecke` (kriecht nach rechts).
- Helfer: `welle()` (Funkbogen), `kegel()` (Scheinwerfer der Kapsel), `telefon()` + `nachricht()` (Chat), `wortzeiten(V)` (echte Wortzeiten aus den Aufnahmen auch für lange Videos).
- Lichtreise k5: `mammut` (Wollhaarmammut, geht nach rechts), `urmensch` (Frühmensch mit Stein), `eissteppe`, `almnacht` (Alp mit Hütte bei Nacht), `savanne`, `proximaufer` (See auf einem roten Exoplaneten): füllen quer die ganze Breite mit `land(P, name)` und eigenem `himmel(...)` aus lichtreise_k5.py. `zeituhr` (ohne Zeiger, Loch in der Mitte) + `zeituhr_zeiger`, `kinderwagen`, `tresor` (frame 0 = offen mit Uhr, 39 = zu), `nachbartuer` (Haustür mit Briefkasten «PROXIMA B»).
## Lager «Lichtreise k4» (22.12.2026, Beispiel scenes/lichtreise_k4.py)
- `oortbrocken_a/_b/_c` (schmutziges Eis mit blauen Rissen, volle Drehung), `ortsschild_sonnensystem` (blaues Ortsschild auf Eis; mit `P.strike` wird es zum Ortsende), `sandkorn` (stark vergrössert), `tagland` (Hügelland mit Strasse, Höfen und Alpen, füllt die Breite, gespiegelt aneinanderlegen für eine Kamerafahrt), `kapsel_schneehaube` (Schnee und Eiszapfen für Oxis Lichtkapsel, Helfer `haube(P, k)`).
- Helfer in der Szene: `oort()` (Oortsche Wolke als 9000 Punkte im Raum, hinten/vorne getrennt), `brockenflug(P, weg)` (Flug durch ein Feld), `stern()` (Lichtkreuz), `kas()` (Kassiopeia mit echten Sternorten), `reif(P, k)` (vereister Rand im Querformat, ohne Schneefall), `himmel()`, `lupe()`.

## Lager «Perihel / Jahreszeiten» (23.12.2026, Beispiel scenes/perihel_3d.py)
- `schneefeld` und `strand` (füllen das Bild als Boden: `P.boden(name, 1296, 1.12)`), `sonnenschirm`, `palme`, `kaenguru` (hüpft, Sonnenbrille), `glace`, `wecker` (Bild 10 = 3:32, Bild 45 = 3:33), `bett` (jemand schläft), `nachttisch`, `geschenk_box` + `geschenk_deckel`, `achse_stab` (Erdachse).
- Helfer in der Szene: `erde(..., kipp=)`, `achse()`, `flocken()` (Schneefall), `lampe_boden()` + `kegel()` (Taschenlampe mit echt gerechnetem Lichtfleck), `balk()` (plastische Balken), `licht()` (Lichtbündel), Oxi-Requisiten `schal` und `schwimmring`.

## Lager «Wasser im Helm / Raumstation» (23.12.2026, Beispiel scenes/wasser_im_helm.py)
- `helm_wasser` (von vorn) und `helm_seite` (mit Ventil): Bild = Wasserstand, am einfachsten über `helm(P, x, y, s, 0..1)`. Dazu `wasserkugel`, `siebtrommel` + `kruemel`, `kuehlanzug`, `anzug_schnorchel`, `astronaut_nass`, `astronaut_leine_nass`, `schleuse_innen` (Luke schliesst), `schleuse_aussen`, `petflasche_offen` (füllt sich) + `flaschendeckel`, Oxi-Requisite `taucherbrille`.
- Helfer in der Szene: `flasche_wasser()` (kräftiges Blau hinter durchsichtigen Flaschen), `seil()`, `rohr()` (fliessendes Wasser), `funk()` (Wellen, klar oder gestört), `kegel()` (Helmlampe), `boden()` (Spiegelung), `tropf()`.

## Lager «Eismonde» (23.12.2026, Beispiel scenes/eismonde_3d.py)
- `pflaster`, `korken`, `badehose`, `schlauchboot`, `sprungbecken` (Schnitt, 5 m), `eisfeld` (Boden mit Spalten), `eisdecke` (von unten), `clipper`, `juice`, `eisbohrer`, `haustuer`, `schnitt_ganymed`.
- Helfer in der Szene: `fontaene()` (Eisstrahl in jede Richtung), `enc()` (Enceladus mit Leck am Südpol), `meer()` + `blasen()` (unter Wasser), `methantropfen()`, `oval()` (Polarlicht-Ringe, kippbar), `zeiger()`.

## Lager «Apollo 13 / Bastelfilter» (23.12.2026, Beispiel scenes/apollo13_filter.py)
- `a13_stapel` und `a13_stapel_defekt` (Raumschiff mit angedockter Mondfähre, Nase links; defekt = aufgerissene Seite, Schaden 200 px rechts der Mitte), Besatzung `jack_*` (shock, cheer, float, talk), `fred_*` (sad, cheer, float), `jim_sad`, `jim_shock`, `jim_cheer`.
- Filter: `filter_saugt` (rund, frame 0 = frisch bis 38 = voll), `filter_loch` (eckig, kippt, frame 38 = Boden mit Loch), `filter_schnitt` (aufgeschnitten, Luftstrom mit `schnitt()`), `bastelbau` (Notfilter entsteht: 0-14 Sack, 24 Karton, 40 Schlauch, 58 Klebeband; nur gerade Bilder nehmen), `co2` (mürrisches Teilchen, `mol()`/`schwarm()`), `co2_anzeige` + `co2_zeiger` mit `messer(P, x, y, s, 0..1)`.
- Alltag: `socke_gross`, `socke_pfropf`, `fuesse_rot/_blau/_gelb` (Beine mit Ringelsocken von oben), `handtuch` (Ecke fehlt), `handtuch_pfropf`, `anzugschlauch`, `checkkarte`, `basteltisch`, `blatt_1..3` (Bastelanleitung), `steckspiel` + `holzwuerfel`, `meerboden` (Meer bis zum Horizont: `P.p("meerboden", 540, 1345, 1.10, sh=0)`), Helfer `himmel()`, `kabine()`.

## Lager «Venus-Landung» (23.12.2026, Beispiel scenes/venus_landung.py)
- `venera13` (genaue Sonde, schwenkt), `venera13_licht` (steht, Bild 0 = Lichter an, 1 = aus), `venusboden` (rissige Platten, füllt das Bild: `P.boden("venusboden", 1370, 1.08)`), `wolkenmeer` (Wolkendecke über die ganze Breite), `ballonhaus` + `ballonhuelle` (Wohnung im Ballon, Oxi dazwischen zeichnen), `rennwagen` (Räder drehen).
- `kuechenofen`, `bleisoldat` (Bild 0 steht, 38 = Pfütze), `dose` (0 heil, 29 zerquetscht), `finger` (liegend, Nagel oben), `schwerer_mann`, `liegestuhl`, `kokosdrink`, `saeuretropfen` (böses Gesicht), `regenmantel`, `atemmaske`.
- Helfer in der Szene: `hoehe()` (Höhenmesser), `fallw()` (Wolken fliegen vorbei), `see()` (Wolkenschichten), `loecher()` (Säure frisst Löcher in ein Teil), `luft()` (Luftteilchen umströmen etwas), `ballon()`, `balken_zeit()`, `rauch()`, `himmel()` (Farbverlauf), `tiefe()`.

## Lager «Komet Tschuri / Philae» (23.12.2026, Beispiel scenes/komet_huepfen.py)
- `tschuri` (Komet 67P in Entenform, 870 px breit = rund 4,3 km), `kometfeld` (Kometenboden mit Brocken) und `wiesenfeld` (Wiese mit Blumen), beide füllen das Bild wie `moonfloor`; Kometenteile mit `tint=(1.2, 1.17, 1.2)` aufhellen (Helfer `feld()`, `tschuri()`).
- `philae_genau` (Lander mit zwei Harpunen und Eisschrauben), `harpune` (gross), `philae_spalte` (eingeklemmt in der Felsspalte, dunkel zeichnen mit `dunkel()` und `sucher()`).
- `astronaut_huepft` (Bild 0-14 Absprung, 16-46 rudert schwebend, Helfer `huepf(P, x, fuesse_y, s, sekunden)`), `astronaut_klammert` (kopfüber am Felsen), `spaziergaenger` (geht nach rechts), `turnschuhe` (28 cm = 2,8 Einheiten) mit `lineal` (0-10 cm, 5 cm = Bildmitte).
- `waage_digital` (leere Anzeige 100 px unter der Mitte), `bueroklammer`, `cappuccino` (Eispickel versinkt, Bild 0-38, nur gerade), `brocken_ganz`, `brocken_schaum`, `schaumberg`, `leinenschiff` (Raumschiff mit Winde), `huepfverbot` (Schild).
- Helfer in der Szene: `fenster()` (Bildfenster mit eigener Farbwelt), `leine()` (hängt durch oder straff), `weg()` (Bahn, auch gestrichelt), `sucher()` + `dunkel()` (Kamerasucher), `abb()` (unten ins Dunkle auslaufen).

**Woschod 2 und Winterwald (leonov-woelfe, 23.12.2026)**
- Figuren: `leonow_*` (rot) und `beljajew_*` (blau) im weissen Anzug mit CCCP-Helm, `leo_prall` (Bild 0 schlank bis 46 aufgeblasen), `leo_prall_zappelt`, `leo_wickel` / `bel_wickel` (in Fallschirmstoff), `leo_ski` / `bel_ski` (Langlauf nach rechts).
- Raumfahrt: `woschod2` (Bild 0–38 Schleuse fährt aus), `woschod2_ohne`, `schleuse_h` + `schleuse_v` (Röhre, Figur dazwischen: Helfer `roehre()`), `kapsel_zu`, `kapsel_auf`, `kapsel_tuer`, `pult_auto`, `pult_streik`, `steuerhebel`, `anzug_ventil`, `druckmesser` (Zeiger `co2_zeiger`).
- Winter und Alltag: `tanne_gross`, `tanne_schmal`, `hubschrauber` (Nase links), `wolf_heult`, `baer_wild`, `jacke_warm`, `hose_warm`, `fellstiefel`, `ski_paar`, `sessellift`, `schirm_tuch`, `karte_taiga` (Karte ohne Weg), `hauseingang` (offene Tür), `luftmatratze` (Bild 0 schlapp bis 38 prall).
- Helfer in der Szene: `forst(P, tint)` (Wald in Tag, Abend, Nacht), `tp()` (Requisite einfärben), `augen()`, `leine()`, `himmel2()`, `nachhall()`, `ruhig()`.

## Lager «Apollo 12 / Blitz» (23.12.2026, Beispiel scenes/apollo12_blitz.py)
- `mondrakete` (Saturn V gross und scharf, 1500 px, ohne Flamme; mit `rakete(P, x, y, s, rot, mood, flamme, schweif)` samt Flamme, Feuerschweif und Gesicht), `startplatz` (nasse Betonfläche mit Wiese, füllt das Bild wie moonfloor), `eiffelturm` (Fusspunkt = Anker «foot», 330 m im Massstab).
- Technik: `kippschalter` (SCE: Bild 0 NORMAL bis 38 AUX), `schalterwand` (Wand voller Schalter, füllt das Bild), `warntafel_aus` + `warntafel_an` (über `warn(P, x, y, s, n)` mit n Lampen), `sicherungskasten` (Bild 0 alle drin, 12/24/36 = eine, zwei, drei draussen), `konsole` (Pult in Houston, Bildschirm über `pult()`), `abbruchknopf` (0–19 gedrückt), `steckdosen` (zwei) + `stecker`, `fallschirmpaket`, `salatschuessel` (Zahlensalat).
- Figuren: `aaron_*` (think, point, cheer), `flugdir_shock`, `flugdir_pst` (hält sich den Mund zu), `pete_*` (ratlos = Schulterzucken, shock, cheer), `alan_*` (shock, point, cheer, wave), `dick_*` (shock, cheer, wave). Oxi-Requisiten `regenhut` und `headset`.
- Helfer in der Szene: `blitz()` (verzweigter Blitz entlang von Punkten), `regen()`, `decke()` (dunkle Wolkendecke), `zugw()`, `qualm()` (Startwolken), `kegel()` (Suchscheinwerfer), `roentgen()` (runder Durchblick), `zeichen()` (Plus und Minus), `ziffer()` (einzelne 3D-Ziffer).

**Heissester Planet KELT-9b (heissester-planet, 23.12.2026)**
- Schmelzen: `pfanne` (Bild 0 kalt, 12 rotglühend, 38 Pfütze), `keramik` (Sechseck-Block, gleich gesteuert), `birne_alt` (Edison-Birne, 0 kalt, 18 leuchtet, ab 24 reisst der Wolframdraht, 38 kaputt), `pfanne_ei` (Spiegelei mit Gesicht), `pfanne_rest` (halb weggeschmolzen, tropft).
- `atom_o_froh/_shock`, `atom_h_froh/_shock` (Atome mit Gesicht, für jedes Molekül), `spritze` (Feuerwehr-Strahlrohr), `sauna` (innen, füllt das Bild: Mitte bei x 190, Grösse 1.35). Oxi-Requisiten `schlafmuetze`, `feuerwehrhelm`, `saunahut`.
- Helfer in der Szene: `kelt()` (selbst leuchtender Planet, Farbe aus der Temperatur, Blickwinkel Tag bis Nacht), `dampf()` (weiche Wolken, auch laufend), `pegel()` (steigende Hitze füllt das Bild), `saeule()` (Glasröhre mit Glut), `spektrum()` (Regenbogen mit echten Eisenlinien), `strahl()` (Wasserstrahl), `wind()` (Gasschweif), `wolkenboden()`, `blasen()` (kocht), `glutregen()`.

## Lager «Mars Climate Orbiter / Pfund und Newton» (23.12.2026, Beispiel scenes/mars_einheiten_3d.py)
- Sonde: `mco` (schwenkt), `mco_still`, Teile `mco_rumpf`, `mco_antenne`, `mco_fluegel`. `delta2` (Rakete mit flackernden Flammen) + `startturm`. `firmenhaus` (Schild DENVER), `nasahaus` (Funkschüssel, Schild PASADENA).
- Alltag: `taschenrechner` (leere Anzeige, Text mit `rechner()`), `geldpalette` (Palette Dollarnoten), `messblatt` (Klemmbrett, Zahl und Einheit mit `blatt()`), `pfundgewicht`, `apfelstueck` (0,45 Apfel), `rezeptkarte`, `zuckerschale`, `zuckerberg`, Koch `koch_think`, `koch_shock` (weitere in blender/lager/r_marsorbiter.py anmelden).
- Bildfüllende Räume mit `fuell(P, name, y, sc)`: `kuechenwand` (Arbeitsplatte), `kontrollraum` (grosser leerer Bildschirm zum Hineinzeichnen, mit `fuell(P, "kontrollraum", 832, 1.02)` liegt er bei x 540, y 497, rund 980 x 760).
- Helfer in der Szene: `limb()` + `hoch(km, x)` (Planetenrand mit Lufthülle, Höhen im Massstab), `schub()` (Düsenstrahl mit genauer Länge), `sonde()` (dreht um den Rumpf), `bahn()` (Flug Erde–Mars von oben).
## Lager «Tunnel durch die Erde» (23.12.2026, Beispiel scenes/tunnel_erde_3d.py)
- Springer (blauer Overall, Fliegerkappe): `sp_faellt`, `sp_bart` (gleich, mit langem weissem Bart), `sp_haengt` und `sp_haengt_bart` (Hände oben, an `haltestange` oder Trapez), `sp_steigt` (schwebt, staunt), `sp_schlaeft` (im Flugsitz mit Schlafmaske), dazu Rolle `springer_*` (wave, think, cheer, shock).
- Boden mit aufgeschnittenem Schacht: `erdschnitt_es` (Spanien), `erdschnitt_nz` (Neuseeland), Hügel `huegel_es`/`huegel_nz`; alles zusammen mit `welt(P, "es"|"nz", y0)`. `erdhaelfte` = halbe Erde mit Kern und Mantel im echten Verhältnis (Helfer `halb()`, `pkt()`).
- `windmuehle`, `baumfarn`, `schaf`, `kiwi` (Vogel), `krake`, `wegweiser_nz`, `wegweiser_es`, `pizzaroller` (fährt nach links), `standuhr` (Pendelkasten offen), `staubsauger`, `sonnencreme`, `spucktuete`, `stopknopf` (frame 10 = gedrückt), `bohrturm`, `bohrkopf` (Bild 0 kalt, 12 glüht, 38 geschmolzen).
- Helfer in der Szene: `rohr()` (rasender Blick in einen Tunnel, Farbe wählbar), `schacht()` (Schacht von der Seite), `strich()` (Fahrtwind), `glas()` + `stab()` (gläserner Globus mit Nadel mitten hindurch), `gummi()`, `tachometer()`, `funken()`, `kabine()` (Flugzeug innen), `zzz()`.
## Lager «Abend auf dem Mars» (23.12.2026, Beispiel scenes/mars_sonnenuntergang.py)
- `marsduene` (Dünen mit Felsen und Kraterrand, füllt das Bild, Horizont fast gerade), `zuschauer` / `zuschauer_zeigt` (Astronaut im Campingstuhl von hinten), `curiosity` (genauer Rover, Nase rechts), `stiefel`, `fussabdruck`.
- `korn_dieb` (Staubkorn mit Räubermaske), `korn_froh`, `staubkorn_klein` (dreht sich), `haar_riese` (Haar unter dem Mikroskop, 547 px breit, untereinander stapelbar), `karamell`, `farbeimer_blau` / `farbeimer_orange`, `staubwedel`, `tiefkuehler`, `segelboot`. Oxi-Requisite `detektivhut`.
- Helfer in der Szene: `abend(P, e)` (gerechneter Marshimmel für jede Sonnenhöhe e in Grad, samt Sonne, Schein, Sternen und Dünen; `pal="erde"` = Meer), `bt(e)` (passende Färbung der Dinge am Boden), `himmelfeld()` + `guck()` (kleines Himmelsbild im Fenster), `wand()` (Polizei-Gegenüberstellung), `strahl()` (fliessender Lichtstrahl), `funkel()`, `terminator()` (Abendlinie auf der Erde).
## Lager «Weinen im All / Hadfield» (23.12.2026, Beispiel scenes/weinen_im_all.py)
- Grosse Köpfe mit wachsender Tränenkugel (Bild 0 trocken, 20 Kugel an einem Auge, 40 über der Nase, 58 beide Augen; immer über `kopf(P, name, x, y, s, bild)` zeichnen, dann laufen die Schultern weich aus): `wein_maedchen`, `wein_astro`. Dazu `wein_astro_brennt` (ein Auge rot und zu), `wein_astro_froh` (Bild 0 Augen zu, ab 12 strahlend), `gum_junge` (Kaugummiblase, 0–38), `dusch_mann` (Schaum im Auge, mit `badewanne` davor).
- `auge_makro` (riesiges Auge füllt das Bild, 0 klar bis 38 feuerrot, über `auge()` oder im Kreis mit `rund()`), `issmodul` (Wand der Raumstation mit echtem Fensterloch, Planet dahinter zeichnen: `P.p("issmodul", 540, 778, 1.20, sh=0)`), `roboterarm` (faltet sich auf, 0–38), `ventil_gross` (0 zu, 38 offen), `astro_klopft` (Hand prallt an der Helmscheibe ab, Bild 0/10 = Aufprall), `ev1_float` (Astronaut mit roten Streifen, weitere Bewegungen `ev1_*`).
- Figuren: `traene_held` (Träne mit Umhang), `seife_boese` (grüner Seifenklecks), `shampoo` (Flasche).
- Helfer in der Szene: `unscharf()` (Blick durch Wasser, 0 klar bis 1 blind), `wabbel()` (Wasserkugel), `duese()` (Gasstrahl), `schatten()` (Umriss mit Fragezeichen), Taschenlampe im Dunkeln (Szene `blind`).
## Lager «Wasserspeicher / Quasar» (24.12.2026, Beispiel scenes/wasserspeicher_3d.py)
- `trinkglas` (Bild 0 leer bis 39 voll) mit `trinkhalm` (Helfer `glas(P, x, y, s, stand, halm)`), `olympiabecken` (50 x 25 m, 8 Bahnen, Bild 0 leer bis 19 voll), `tropfen_alt` (uralter Wassertropfen mit Bart, Brille, Gehstock), `everest` (Fuss mit Wolken verdecken), `wasserkarton` («WASSER»), `nuggi` (Schnuller).
- Helfer in der Szene: `wolke()` (Dampfwolke mit Gesicht), `scheibe()` (Gas kreist um ein Loch, hinten und vorne getrennt), `quasar()` (Loch mit Lichtstrahlen), `becken()` (2800 Schwimmbecken im Feld), `tropfenfeld()` (genau 4000 Tropfen), `kasten()` (durchsichtiger Riesenwürfel mit Dampf), `sonnenfeld()`, `h2o()`, `wasser()` + `blasen()` (Blick ins Glas), `oxibrille()` (Sonnenbrille auf Oxi).
- Aus `dino-asteroid-3d`: `urwiese` / `urwiese_kahl` (Frühlingswiese der Urzeit und dieselbe verdorrt, Boden: Mitte y 1440, Grösse 1.10), `trike`, `langhals` (schauen nach links), `ammonit`, `loeffelstoer` / `loeffelstoer_xray` (Fisch und sein Röntgenbild, gleiche Bewegung, Helfer `scan()`), `baumscheibe`, `knochenring` (Jahresringe, Helfer `ring()`), `krater_block` (Yucatán im Schnitt, Bild 0 zu bis 38 offen), `riesenwelle` (bricht nach links), `spatz` (hüpft Bild 12 bis 22), `zimmerfenster` (Wand mit Fensterloch, Helfer `zimmer()` + `wand()`), `karte_de` (Deutschland mit Brandenburger Tor und Frauenkirche). Helfer in der Szene: `himmel()`, `staub()`, `meerband()`, `karte()` (kippende Artenkarten), `masst()` (exakte Bildhöhe).
- Strasse zur Sonne (sonnenfahrt_3d.py): `cabrio_h` + `cabrio_v` (offenes Auto von der Seite, Figuren dazwischen, Helfer `auto()`), `heck_h` + `heck_v` (von hinten), `tanklaster`, `zapfsaeule` (leere Anzeige), `autobahnschild` (leer, Text mit `schild()`), `lenkrad`, `pferdekutsche` (trabt), `motorwagen` (dreirädrig, 1886), `rasthof` (Motel auf Asteroid). Helfer: `Weg` + `strasse()` (Strasse in die Tiefe), `fahrbahn()` (von der Seite), `tafel()` (Abfahrtstafel mit Klappziffern), `etappe()` (Leiste Erde–Sonne), `LKW()`.
- Aus `teeloeffel-3d`: `loeffel_stern` / `loeffel_leer` / `loeffel_zucker` (grosser Teelöffel, 1500 px breit, Laffe links; Helfer `loeffel()` setzt ihn an der Laffe an), `kran` (Raupenkran, Helfer `kran()` gibt die Mastspitze zurück und kippt, `seil()`, `KRANE()` = Reihen bis zum Horizont), `presse_gestell` / `presse_stempel` (Helfer `presskopf()` lässt die Stange verschwinden), `stadtinsel` (Stadt auf einer Scheibe, 48 Bilder = eine Umdrehung), `kaffeetasse` (gross, 1300 px), `zuckerwuerfel` (Gesicht mit `P.eyes`). In der Szene auch `wippe()`, `menge()` (Menschen-Pyramide) und `papiermann()`.

- Aus `schwarz-3d`: `waldstamm_a` / `waldstamm_b` (dicke Eiche und Birke, oben abgeschnitten, Fuss mit Moos), `waldboden` (Laub, Farn, Pilze, füllt das Bild, Helfer `waldboden()` + `waldflug()` = Kamerafahrt durch den Wald), `rabe` (schaut nach links, Bild 24-36 krächzt), `dichter_*` (think, point, shock), `dichterpult` (Kerze, Schädel, Feder), `mwbrille` (Spezialbrille gross; auf Oxi als Requisite `mwbrille` / `mwbrille_hoch`), `lichtopa` (uraltes Licht mit Bart). Helfer: `sonnenwand()` (Himmel lückenlos aus Sonnen), `sterne()` (Sterne bilden ? oder !), `alp()` (Nachtlandschaft), `cmb()` (Hintergrundstrahlung), `plakat()`, `welle()` + `spektrum()` (Licht wird gedehnt).
- Aus `zwei-sonnen`: `solarheizung` (Solarplatte auf Heizofen, Bild 0 kalt bis 12 rot glühend), `creme_eis` (Sonnencreme im Eisblock mit Schnee und Zapfen), `lagerfeuer` (Holz, Steine, Flammen), `daunen_rot` / `daunen_blau` (Daunenjacken), `garderobe` (Brett mit drei Haken). Oxi-Requisiten `jacke_rot` (mit Ärmeln), `jacke_blau` (zweite Jacke darüber), `pudelmuetze`. Helfer in der Szene: `welt()` (Mond mit zwei Sonnen, Licht am Boden gerechnet), `schatten()` (Oxis echter Umriss als farbiger Schatten am Boden), `stern2()`.
