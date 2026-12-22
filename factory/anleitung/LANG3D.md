# Lange Videos im 3D-Look (seit 22.12.2026, Beispiel «Lichtreise»)
Ein langes Video besteht aus Teilen von je rund 80 s. Jeder Teil wird wie ein 3D-Short gebaut (gleiche Bühne, gleiche Bausteine, gleicher Massstab wie `pluto3d` und `filzstift`), aber **quer 1920x1080**. So können mehrere Agenten gleichzeitig arbeiten. FACTORY.md gilt weiter (Harte Regeln, Reservieren nur für Shorts, Lager, Bildprüfung).

## Ablauf für EINEN Teil (`<projekt>-k3`)
1. `cd factory/series3d && python3 long3d.py teile <projekt>` (2 Min.) legt alle Teile mit Stimmen und Wortzeiten an. Steht dort «PLATZHALTER fuer Oxi», fehlt die Oxi-Aufnahme noch: Regie, 3D-Teile und Vorschau trotzdem fertig bauen. Oxis Animation und Render erst, wenn `long/<projekt>/el/oxi.mp3` im Repo liegt (`git pull`, dann `teile` nochmals; mit `worte(V)` verschiebt sich alles von selbst).
2. `python3 new3d.py <projekt>-k3` → `scenes/<projekt>_k3.py`. `long/<projekt>/bildplan.md` lesen: Ideen und Übergaben für deinen Teil.
3. Regie bauen, `fertig.py <projekt>-k3 --bilder …`, `ablaeufe.py ton`, `fertig.py … --oxi`, `fertig.py …`, unabhängige Bildprüfung, verbessern: alles wie beim Short.
4. `python3 long3d.py abgeben <projekt> k3` (legt den fertigen Teil auf den Branch `lang-<projekt>-k3`). Szene und neue Requisiten auf main committen.
Zusammensetzen: `long3d.py holen <projekt>`, `long3d.py fertig <projekt> /tmp/<projekt>.mp4`, danach Qualität und Abgabe wie in LANG.md (Punkt 5 und 6).

## Querformat
- **Gleiche Koordinaten wie im Short:** Mitte (540, 760). Sichtbar sind x **-420 bis 1500**, y **285 bis 1365**. Alle Bausteine funktionieren unverändert. Untertitel ab y 1190, Reise-Uhr oben links bis x -140, y 420. Grosse Schrift auf y 380–420, bis `maxw=1500`.
- **Breite nutzen:** links und rechts etwas zeigen (Erde links, Mond rechts, Flug dazwischen), nicht nur in der Mitte. Kein leeres Drittel.
- Böden, die das Bild füllen: `P.boden("moonfloor")` statt `P.p`. Kapitel-Titel: `P.kapitel(t, "8 MINUTEN", unter="…")`.
- **Oxi in der Lichtkapsel:** `kapsel=[(von, bis), …]` in der Rückgabe von `direct`. Plätze dafür: links, rechts, klein_links, klein_rechts, gross_links, gross_rechts, gross, mitte, oben_links, oben_rechts, flug_links, flug_rechts. Er fährt damit durchs Bild (weite Wege mit eigenen (x, y, grösse) in `oxi_plan`). Nichts Wichtiges hinter der Kapsel.
- `uhr=` Liste `[(zeit, "8 min 19 s"), …]` oder Funktion `t -> Text` (läuft mit). `mood` = eine Stimmung oder Liste `[(von, bis, stimmung), …]`.
- Tempo: Im langen Video darf ein starkes Bild 3–4 s stehen, wenn sich darin etwas bewegt. Mindestens alle 4 s ein neues Ereignis, pro Teil 2–3 grosse «Wow»-Bilder (Kamerafahrt, echter Massstab, Vorbeiflug nah an der Kamera).
