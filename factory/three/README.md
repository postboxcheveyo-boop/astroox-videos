# Three.js-Höhepunkte (vom Nutzer am 1.1.2027 beschlossen)

**Regel:** 1–2 Stellen pro neuem Video, zusammen höchstens rund 10 Sekunden, als echte 3D-Aufnahme: der Hook, ein Sturz, ein Flug, ein Ortswechsel ohne Schnitt. Alles andere bleibt im bewährten Weg (stage3d.py, Blender-Lager). **Nur für neue Shorts (Hochformat)**, lange Videos im Querformat kann `three3d.py` noch nicht. Geplante und fertige Videos nie nachträglich umstellen.

Lohnt sich, wenn sich die **Kamera um etwas herum bewegt** oder zwei Orte ineinander übergehen. Für ruhige Erklär-Bilder nicht: das Lager kann das gleich gut und schneller.

## Ablauf
0. **Zuerst 2–3 Referenzen** wählen und Licht, Kamera und Aufbau im Kopf der Szene notieren: `../docs/REFERENZEN.md` (Pflicht seit 2.1.2027). Das Storyboard (FACTORY.md, Schritt 4) muss vorher stehen.
1. Szene kopieren: `szenen/beispiel_gewicht.js` → `szenen/<name>_<was>.js` und umbauen. `bau(B)` stellt alles auf, `bild(t,B,erst)` setzt es für die Zeit `t` (Sekunden im Video). `bild` darf nur von `t` abhängen, kein Zufall, kein Zählen: jedes Bild wird mehrfach und einzeln gerechnet.
2. In der Regie (`direct`): `three=[dict(clip="<datei ohne .js>", t0=V.wt("hook",0,"Auf")-.1, t1=..., worte={"klebt": ["KLEBT!", "rot"], "kg": ["100 kg", "braun", "gelb"]}, teile=["hantel"])]`. In dieser Zeit ersetzt die Aufnahme das ganze Bild samt Oxi. Untertitel, Balken, Blitz und Ton kommen wie immer dazu. Anfang und Ende sind harte Schnitte: am besten genau auf eine Szenengrenze legen und dort `trans` auf `none` setzen. Die Szenen-Funktion darunter bleibt nötig, darf aber leer sein.
3. Probe: `python3 series3d/three3d.py <name> --bilder 3.2,4.1,…` und den Bogen ansehen (mindestens 2 Bilder pro Sekunde bei schnellen Stellen).
4. Rendern, **vor** `fertig.py <name>`. Zuerst die Render-Station auf dem Laptop des Nutzers versuchen (rund 5 Sekunden pro Sekunde Video), sonst in der Cloud (rund 2¼ Minuten pro Sekunde Video). Beides gibt dasselbe Bild. Siehe unten.
5. Szene, neue `.glb` (falls selbst gebaut) und Regie committen.

## Render-Station (Laptop des Nutzers, seit 1.1.2027)
Artefakt «astroox Render-Station», slug `e8365e3c-1690-47b3-bf06-888463fadf9b` (Quelle: `three/station/`). Solange der Nutzer die Seite offen hat, rendert sie wartende Aufträge von selbst. Tools: db_get, db_write, upload_asset, read_asset, delete_asset.
1. `db_get station/pc`: Ist `bereit` true und `gesehen` (UTC) höchstens 5 Minuten alt, ist der Laptop da. Sonst sofort Weg «Cloud». Nie auf den Laptop warten, wenn er nicht da ist, und den Nutzer nicht bitten, ihn einzuschalten.
2. `python3 series3d/three3d.py <name> --paket` druckt pro Höhepunkt `PAKET <datei>` und `AUFTRAG {…}`. Datei mit upload_asset hochladen (Name `paket.js`), dann db_write `set` auf `jobs/<zufällige id>` mit dem AUFTRAG und dazu `paket` = opaque_id.
3. Alle 30–60 s `db_get jobs/<id>`, bis `status` «fertig» ist. Abbrechen und in der Cloud rendern bei «fehler», wenn er nach 3 Minuten noch «wartet», oder wenn `updatedAt` bei «laeuft» älter als 3 Minuten ist: `status` dann auf «abgebrochen» setzen (update mit ifVersion).
4. Jede Datei aus `teile` mit read_asset holen (`max_bytes` 4194304; jede ist kleiner, ein Aufruf genügt). Sie liegt danach als .mp4 auf der Platte. In der Reihenfolge von `teile`: `python3 series3d/three3d.py <name> --holen <clip> <datei1> <datei2> …` → «FERTIG». Meldet es fehlende Bilder: Reihenfolge prüfen, sonst Cloud.
5. Aufräumen: nur die eigenen Dateien dieses Auftrags (das Paket und die `teile`) mit delete_asset löschen, sonst nichts.

**Cloud:** `python3 series3d/three3d.py <name>` (timeout 600000, bei «LAEUFT NOCH» nochmals), nie gleichzeitig mit einem anderen Render. `fertig.py` bricht ab, wenn Bilder fehlen oder die Szene danach geändert wurde.

## Was es gibt (`buehne.js`)
| Zweck | Aufruf |
|---|---|
| Himmel | `himmel([[r,g,b] oben, [r,g,b] unten], [zweiter Verlauf])`, `.stand(k)` mischt 0–1. Die Zahlen sind genau die Farben im Bild, wie bei `himmel()` in den alten Szenen |
| Licht | `scene.environment = umgebung("space" oder "day")`, `B.sonne`, `B.kalt`, `B.warm`, `B.domLicht` |
| Oxi | `X = await oxi(stirnband)`, Haltung über `X.root`, `X.head`, `X.glieder([arme], [füsse], hocke)`, fertige Arme `ARM.unten/jubel/zeigen/reden/schreck(seite, w)`, `X.welt(v)` = Punkt der Szene (zum Greifen) |
| Gesicht | `if(erst) gesicht("happy|joy|wow|open|strain|sad", B.mund(t), B.blinzeln(t))`, Lippen laufen mit der Stimme |
| Lager-Teile | `teil("hantel")`: jedes ruhige Modell aus `blender/lager/`, Name auch in `teile=[…]` eintragen. Muster aus Blender-Rauschen werden glatt |
| Planeten | `planet("mars")`, mit Ring `planet("saturn", true)` |
| 3D-Schrift | `wort("w_klebt")`, `.zeig(t, auf, ab, V(x,y,z), grösse, cam)`. Schild: `schild(await teil("w_kg"))` |
| Natur | `wiese()` mit `.lebt(t, druck)`, `wolke(seed, material)`, `staub()` mit `.zeig(sekunden_nach_aufprall)`, `sterne()`, `schein(farbe, grösse)` |
| Kamera | `fahrt([[t, x,y,z, blick x,y,z], …])` |
| Wortzeiten | `B.h("klebt")`, zweites Mal `B.h("klebt", 2)` |
| Schnelle Stellen | `schnell: t => …` gibt diesen Bildern mehr Durchgänge (keine Doppelkonturen) |

Masse wie in Blender: Oxi ist etwa 3,8 hoch, steht bei `root.z = 1.5`, schaut nach −y. Kamera bei y −12 bis −18, Brennweite `cam.fov` 36. Untertitel liegen ab 62 % der Höhe: Blickpunkt so wählen, dass Füsse und Boden darüber bleiben.
Farben sind auf den bisherigen Look abgestimmt (Vergleich mit gewicht-3d). Farbentwicklung in `buehne.js` nicht ändern, sonst springt der Look am Schnitt.
Keine fremden Figuren oder Marken nachbauen, keine KI-Bilder (Regel 0 gilt auch hier).
