# 3D-Shorts mit der Bühne v2 (stage3d.py), Stand 22.12.2026

**Vorlage: `pluto3d.py`.** Jedes neue 3D-Short soll so dicht und flüssig sein wie dieses. Die alte `engine.py` und `pluto2.py` sind überholt.

## Ablauf
1. Skript, Prüfer, Stimmen, Wortzeiten (`lines.py`, `vo_split.py`, `word_times.py`), dann `python3 mk3d.py <name>` (Länge 61–80 s, alle Wortzeiten).
2. `python3 new3d.py <name>` (bei Fakten-Videos mit `--fakten`): schreibt `scenes/<name>.py` als lauffähiges Gerüst mit Wortzeiten, Oxi-Grundregie, Farben, Übergängen und Geräuschen.
3. **Lager ansehen** (Bilder öffnen!): `katalog_bausteine.jpg` (fertige Bildideen), `katalog_figuren*.jpg`, `katalog_requisiten*.jpg`, `katalog_planeten.jpg`. Dann die Szenen füllen: pro Szene 2–4 Bildideen, möglichst aus Bausteinen.
4. Fehlt etwas: Modell in `../blender/lager/*.py` anmelden (eine Funktion mit `@M(...)`, Beispiele stehen dort), mit `TESTF=0 python3 ../blender/props3d.py /tmp/test lager 7 <name>` ein Probebild rendern und ansehen, dann `python3 ../blender/props3d.py /home/claude/props3d lager 7 <name>` (rund 1 Min.) und ablegen: `python3 ../blender/pack_library.py props /home/claude/props3d`.
   Jede **Figur** gibt es in 12 Bewegungen: `<rolle>_<bewegung>`, z. B. `forscherin_think`. Fehlende Kombination: gleicher Befehl mit diesem Namen. Neue Rolle: eine Zeile in `lager/a_figuren.py`.
5. Oxi-Testposen: `python3 stage3d.py <name> --oxi --only 30,120,...` und `--preview 1.0,4.0,...` (Bilder ansehen!). `python3 stage3d.py <name> --pruef` (2 Min.) meldet Requisiten, die aus dem Bild ragen oder hinter dem Untertitel liegen.
6. Oxis ganze Animation: `nohup python3 stage3d.py <name> --oxi &` (ca. 40 Min. ohne andere Last, zwischengespeichert). Nichts anderes nebenher rendern.
7. Bewegung prüfen: `--range 4 8`, dann das ganze Video: `nohup python3 stage3d.py <name> &` (ca. 10 Min.) und `python3 check3d.py <name>`.

## Bausteine (`import bausteine`, alles am Stift `P`; genaue Parameter in bausteine.py)
| Zweck | Aufruf |
|---|---|
| Grössen im echten Massstab | `P.vergleich(t0, [(planet, durchmesser, "Name", "Zahl"), ...])` |
| Zahlen vergleichen | `P.balken(t0, werte, texte, namen)` · `P.skala(t0, [(anteil, "Text")], zeiger)` · `P.fuellen(t0, x, y, R, n, "earth")` («passt 1300-mal hinein») |
| Zeit | `P.zeitstrahl(t0, [(t, "Jahr", "Text", requisite, grösse)])` · `P.countdown(t0, 10, 1., ende="START!")` |
| Bewegung im Raum | `P.umlauf(x, y, "sun", R, [(planet, bahn, grösse, tempo, phase)])` · `P.reise(t0, t1, von, nach, "rakete_flug")` · `P.bahn(...)` |
| Zwei Dinge gegeneinander | `P.gegen(t0, ("Text", "blau"), ("Text", "orange"))` |
| Menschen und Dialog | `P.figur("astronaut_talk", x, y, 1., t0, t1, boden="boden_mond")` · `P.blase("Text", x, y, t0=..)` |
| Beliebiger Text ohne Blender | `P.tag("Text", x, y, 54, "gruen", t0, t1)` (9 Farben) · `P.stempel("GEHEIM", x, y, t0)` · `P.word`, `P.count`, `P.label` |
| Bild im Bild, Betonung | `P.bildschirm(t0, x, y, w, h, lambda P: ...)` · `P.strahlen(x, y, r)` · `P.regen("muenze", t0, t1)` · `P.lupe_auf(...)` |
| Himmel | `P.sonne(x, y, R, "stern_blau")` · `P.pulsar` · `P.galaxie("galaxie", x, y, R)` · `P.nebel("nebel_rosa", x, y, R)` · `P.p("schwarzes_loch", x, y, 1.1, sh=0)` · `P.ablauf("nova", x, y, 1.1, t0)` · `P.p("wurmloch", ...)` · `P.komet` · `P.eintritt` · `P.magnetfeld` · `P.polarlicht` |
| Innerer Aufbau | `P.p("schnitt_erde", ...)` (auch mars, mond, jupiter, saturn, sonne, eismond) |

Böden für Szenen am Ort: `boden_mond`, `boden_mars`, `boden_eis`, `boden_lava`, `boden_wiese`, `boden_wueste`, `boden_metall`, `boden_venus`, `boden_komet`, `boden_schnee`.
Namen und Rohdaten: Exoplaneten (`exo_*`) und Sterne sind Künstlerbilder, nie als echtes Foto ausgeben. Echte Personen nur als allgemeine Figur zeigen, nie ein Gesicht nachbauen.

## Regeln für gute 3D-Shorts
- **Alle 1–2,5 Sekunden passiert etwas Neues**, genau auf dem Wort (`V.wt(key, zeile, "Wort")`). Keine Szene steht still. Lange Szenen in 2–4 Bildideen aufteilen (Kamerafahrt, neue Figur, Zähler, Reaktion).
- **Zeigen statt schreiben:** Figuren, Planeten mit Gesicht, Flugbahnen, Vergleiche im echten Massstab. Grosse 3D-Schrift nur für Name, Zahl, Pointe.
- **Farbwelt pro Fakt** wechseln (`theme`: space, rose, dusk, cold, teal, deep, gold; für Orte auch mars, marsabend, venus, schnee, abend, tag).
- **Oxi spielt mit:** schaut immer auf das, was wichtig ist (`look`, `yaw`: positiv = nach rechts im Bild), wechselt pro Szene den Platz, reagiert mit Gesicht und Hüpfer. Seine Zeilen gross im Bild (Grösse 0.7–0.85), sonst 0.35–0.56.
- **Platz:** Inhalt y 250–1150, Untertitel-Kasten ab y 1200, oben Zähler bis y 230. Nichts wichtiges unter y 1550 (Bedienung der Apps).
- Jede Zahl und jedes Bild muss stimmen. Beispiele aus Pluto: Umlaufbahn als echte Ellipse mit echter Geschwindigkeit, Mond und Pluto im echten Grössenverhältnis, die drei echten Namens-Kandidaten.
- Anfang: Titel ist ab Bild 1 zu sehen. Schluss: passt zum Anfang (Loop), keine Kommentar-Frage.

## Was `direct(V)` zurückgibt
`scenes` (Funktion pro Szene: `fn(P, t, oxi)`; `oxi()` an der Stelle aufrufen, an der Oxi in der Tiefe liegen soll), `theme`, `trans` (left/right/up/down/zoom/none), `cam` (Kamerafahrt x, y, Zoom), `shake`, `rumble`, `flash`, `warp` (Sterne rasen), `blur` (Bewegungsunschärfe bei schnellen Schwenks), `oxi` (`keys` Posen, `pos` Platz/Grösse, `face` Gesicht, `hops`, `spins`, `props`), `sfx`, `mood`.

Stift `P`: `P.p(requisite, x, y, grösse, auftritt, abgang, anchor="foot", inn="drop|pop")`, `P.planet(name, x, y, radius, lon, lat)`, `P.eyes(x, y, radius, "happy|sad|love|wow", t)` (Gesicht auf Planeten), `P.word(text, x, y, grösse, auftritt, abgang, "cream|gold|rot|blau|gruen|lila|eis|weiss", versatz, "drop|pop")`, `P.count(...)` (laufender Zähler), `P.dim(x0, x1, y, t)` (Massband), `P.strike`, `P.burst(x, y, t, anzahl, "spark|heart|star|confetti|ice")`, `P.trail(punkte)`, `P.halo`, `P.label`. `P.fixed` = Stift ohne Kameraschwenk.

Oxi-Posen: down wave point pointL side sideL up talk hug shock sad think shrug thumbs fly salute hold hips. Gesichter: happy joy wow talk think sad meh love.
Requisiten und Figuren: `katalog_*.jpg` (Namen stehen auf den Bildern), Dateien in `assets/3d/props`. Figuren-Rollen: astronaut, astronautin, astronaut_visier, kosmonaut, ingenieur, ingenieurin, forscherin, forscher, professor, junge, maedchen, frau, mann, oma, chef, praesident, reporterin, polizist, bauer, richter, pilot, galilei, koenig, aerztin, sportler, alien, alien_blau. Bewegungen: talk, wave, cheer, shock, think, point, sad, walk, hold, laugh, float, idle.

**Zähler:** `counter="FAKT"` (Fakt 1 / 7), ein anderes Wort oder `None` (Geschichten). **Grösse:** Requisiten sind 520 Bildpunkte gross, Figuren stehen gut mit 0.9–1.1; über 1.4 werden sie weich.

Keine KI-Bilder oder KI-Videos (Regel 0). Bestehende geplante Videos nie ändern.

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
