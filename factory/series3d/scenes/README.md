# 3D-Shorts mit der Bühne v2 (stage3d.py), Stand 22.12.2026

**Vorlage: `pluto3d.py`.** Jedes neue 3D-Short soll so dicht und flüssig sein wie dieses. Die alte `engine.py` und `pluto2.py` sind überholt.

## Ablauf
1. Skript, Prüfer, Stimmen, Wortzeiten wie bisher (`lines.py`, `vo_split.py`, `word_times.py`). Pausen kurz: `pace.json` = `[0.25, 0.25, 0.2, 0.3]`, `end.txt` = 1.2, mindestens 61 s (sonst Zusatzsätze statt Pausen).
2. Regie-Datei `scenes/<name>.py` mit `direct(V)` schreiben (Kopie von `pluto3d.py`).
3. Fehlende Requisiten rendern: `python3 ../blender/props3d.py /home/claude/props3d '<json>' 12`, danach ablegen: `python3 ../blender/pack_library.py props /home/claude/props3d`.
4. Oxi-Testposen: `python3 stage3d.py <name> --oxi --only 30,120,...` und `--preview 1.0,4.0,...` (Bilder ansehen!).
5. Oxis ganze Animation: `nohup python3 stage3d.py <name> --oxi &` (ca. 60 Min. ohne andere Last, zwischengespeichert; nur geänderte Bilder werden neu gerendert).
6. Bewegung prüfen: `--range 4 8` (kurzer Clip mit Ton), dann das ganze Video: `nohup python3 stage3d.py <name> &` (ca. 25 Min.) → `<name>-3d.mp4`.

## Regeln für gute 3D-Shorts
- **Alle 1–2,5 Sekunden passiert etwas Neues**, genau auf dem Wort (`V.wt(key, zeile, "Wort")`). Keine Szene steht still. Lange Szenen in 2–4 Bildideen aufteilen (Kamerafahrt, neue Figur, Zähler, Reaktion).
- **Zeigen statt schreiben:** Figuren, Planeten mit Gesicht, Flugbahnen, Vergleiche im echten Massstab. Grosse 3D-Schrift nur für Name, Zahl, Pointe.
- **Farbwelt pro Fakt** wechseln (`theme`: space, rose, dusk, cold, teal, deep, gold).
- **Oxi spielt mit:** schaut immer auf das, was wichtig ist (`look`, `yaw`: positiv = nach rechts im Bild), wechselt pro Szene den Platz, reagiert mit Gesicht und Hüpfer. Seine Zeilen gross im Bild (Grösse 0.7–0.85), sonst 0.35–0.56.
- **Platz:** Inhalt y 250–1150, Untertitel-Kasten ab y 1200, oben Zähler bis y 230. Nichts wichtiges unter y 1550 (Bedienung der Apps).
- Jede Zahl und jedes Bild muss stimmen. Beispiele aus Pluto: Umlaufbahn als echte Ellipse mit echter Geschwindigkeit, Mond und Pluto im echten Grössenverhältnis, die drei echten Namens-Kandidaten.
- Anfang: Titel ist ab Bild 1 zu sehen. Schluss: passt zum Anfang (Loop), keine Kommentar-Frage.

## Was `direct(V)` zurückgibt
`scenes` (Funktion pro Szene: `fn(P, t, oxi)`; `oxi()` an der Stelle aufrufen, an der Oxi in der Tiefe liegen soll), `theme`, `trans` (left/right/up/down/zoom/none), `cam` (Kamerafahrt x, y, Zoom), `shake`, `rumble`, `flash`, `warp` (Sterne rasen), `blur` (Bewegungsunschärfe bei schnellen Schwenks), `oxi` (`keys` Posen, `pos` Platz/Grösse, `face` Gesicht, `hops`, `spins`, `props`), `sfx`, `mood`.

Stift `P`: `P.p(requisite, x, y, grösse, auftritt, abgang, anchor="foot", inn="drop|pop")`, `P.planet(name, x, y, radius, lon, lat)`, `P.eyes(x, y, radius, "happy|sad|love|wow", t)` (Gesicht auf Planeten), `P.word(text, x, y, grösse, auftritt, abgang, "cream|gold", versatz, "drop|pop")`, `P.count(...)` (laufender Zähler), `P.dim(x0, x1, y, t)` (Massband), `P.strike`, `P.burst(x, y, t, anzahl, "spark|heart|star|confetti|ice")`, `P.trail(punkte)`, `P.halo`, `P.label`. `P.fixed` = Stift ohne Kameraschwenk.

Oxi-Posen: down wave point pointL side sideL up talk hug shock sad think shrug thumbs fly salute hold hips. Gesichter: happy joy wow talk think sad meh love.
Requisiten: siehe `assets/3d/library.json` (Bereich props) und `kind` in `props3d.py`. Figuren: venetia (Mädchen), grandpa, clyde (Mann mit Brille); neue Figuren in `person()` ergänzen.

Keine KI-Bilder oder KI-Videos (Regel 0). Bestehende geplante Videos nie ändern.
