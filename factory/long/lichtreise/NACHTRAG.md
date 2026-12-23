# Nachtrag 23.12.2026: zweite Fassung (Notiz des Nutzers)
Die Pausen zwischen den Saetzen sind 0,25 s laenger (`ruhe` in teile.json), «Abendessen» statt «Znacht», Matchtafel 90 Minuten. Die Regie ist fertig und vom Nutzer als «sehr gut» gelobt: NICHTS umgestalten, nur neu rendern.
Pro Teil kX (kX steht im Auftrag):
1. `bash factory/setup.sh && bash factory/setup3d.sh`, dann `cd factory/series3d`
2. `python3 long3d.py teile lichtreise` (rund 2,5 Min.; zusammen 8:28,6)
3. Vorschau: `python3 fertig.py lichtreise-kX --bilder ...` (12 Zeiten ueber den Teil verteilt). Nur ansehen, ob durch die laengeren Pausen etwas zu frueh verschwindet, leer steht oder sich ueberdeckt. Nur solche Fehler beheben (klein, nur in scenes/lichtreise_kX.py).
4. `python3 fertig.py lichtreise-kX --oxi`, danach `python3 fertig.py lichtreise-kX` (Befehl wiederholen, solange «LAEUFT NOCH» dasteht). PROBLEM-Meldungen beheben, Kontaktbogen ansehen.
5. Aenderungen auf main pushen (git pull --rebase), dann `python3 long3d.py abgeben lichtreise kX`. Letzten Commit-Hash nennen, fertig. Nichts in die Studio-Datenbank schreiben, dem Nutzer keine Nachricht schicken, nichts bei ElevenLabs erzeugen.
