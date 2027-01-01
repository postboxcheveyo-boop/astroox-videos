# Oxi in neuen Videos (freigegeben vom Nutzer am 16.12.2026)

Gilt nur für NEUE Videos. Bereits geplante oder erstellte Videos bleiben unverändert.

- Oxi ist fast über die ganze Länge im Bild, nicht nur am Anfang und Ende.
- Shorts (1080x1920): Oxi steht neben dem Inhalt (y 560–1150), Grösse etwa 0.8–1.0. Niemals über den Untertiteln (y 1250–1450). Bei grossen Grafiken rutscht er an den Rand und wird kleiner, statt ganz zu verschwinden.
- Lange Videos (1920x1080): Oxi ist unten links oder rechts (Grösse etwa 0.6) und reagiert auf das Gesagte. Wichtige Grafiken bleiben im Bereich y 150–820.
- Pose passend zum Satz: Hook = shock/wow, Erklärung = point/think, Vergleich = point, Überraschung = wow, Abschluss/Frage = wave/grin, sonst idle/float.
- Übergänge zwischen Posen weich (etwa 0.2 s). Wippen und Blinzeln laufen immer weiter.
- Er lenkt nicht von den Fakten ab: keine Bewegung direkt über Zahlen oder Untertiteln.

## Oxi spricht (Entscheid des Nutzers 16.12.2026)
- Helmut (ElevenLabs JiW03c2Gt43XNUQAumRP) bleibt der Erzähler. Oxi wirft kurze Sätze dazwischen.
- Oxis Stimme (seit 21.12.2026, vom Nutzer gewählt): eigene ElevenLabs-Stimme «Oxi (astroox)», voice_id pZAYVvMsEfWO2GZq8aRA (mit dem Stimm-Designer erstellt, gehört dem Konto). Die frühere Bibliotheksstimme «Tibble Tink» (kWMPlWxejKeWQl1yXPc7) wurde von ihrem Besitzer deaktiviert und darf nicht mehr verwendet werden. Fertige Videos behalten ihre alten Oxi-Aufnahmen.
- Oxi-Zeilen: kurz (2–8 Wörter), Reaktion oder Frage aus Zuschauersicht, z. B. «Waaas? Echt jetzt?!», «Ich will da hin!», «Moment… wie schwer?!». Nie Fakten erklären – das macht Helmut.
- Shorts: 3–4 Oxi-Zeilen pro Video (Nutzerwunsch 1.1.2027), verteilt über das Video. Lange Videos: etwa alle 45–60 Sekunden eine.
- Shorts dürfen länger sein, müssen aber mindestens 60 Sekunden dauern (Nutzerwunsch 16.12.).
- Im Skript (Shorts): `VIDEOS["name"] = [(key, gesprochen, angezeigt), (key, gesprochen, angezeigt, "oxi"), ...]`.
- Untertitel von Oxi erscheinen automatisch in einer orangen Box mit dunkler Schrift; Oxi wechselt dabei automatisch in eine aufgeregte Pose mit sprechendem Mund. Beim Platzieren darauf achten, dass Oxi die orange Box nicht überdeckt.

## Oxi in den langen Videos (16:9)
- Der Long-Engine (factory/long/engine.py) zeichnet Oxi automatisch fast die ganze Zeit unten rechts neben den Untertiteln (OXI_HOME), mit sanftem Wechsel zwischen Szenen.
- Eigene Plätze pro Szene: im scenes.py des Projekts `OXI = {"szene": (x, y, grösse, nach_links_schauen)}`; ganz ausblenden: `NO_OXI = True`.
- Oxi-Zeilen im script.py: `("szene", "gesprochen", "angezeigt oder None", "oxi")` → orange Untertitel-Box, sprechende Pose.
- Die bestehenden langen Videos (Schwarzes Loch, Sterne, Sonne) werden bei der Umstellung mit Helmut + Oxi neu vertont; dafür muss make_vo_long.py die Stimmen über ElevenLabs holen (Helmut/Tibble Tink) statt Thorsten – bei der Umstellung umbauen.
