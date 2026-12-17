# Umstellung aller geplanten Videos auf Helmut + Oxi (Entscheid des Nutzers, 16.12.2026)

Start: sobald der Nutzer meldet, dass das ElevenLabs-Creator-Abo läuft.

- Alle geplanten Shorts ab 17.12.2026 bis 3.2.2027: Stimme Helmut (voice_id JiW03c2Gt43XNUQAumRP) + Oxi nach OXI.md, neu rendern, prüfen, Datei unter GLEICHEM Namen im Repo ersetzen (Posting-Automatik bleibt unverändert).
- Alle drei langen Videos (Schwarzes Loch 3.1., Sterne 17.1., Sonne 31.1.): Helmut + Oxi; danach zusammen mit dem Nutzer in YouTube Studio (neu) hochladen.
- TikTok: alle bereits eingeplanten Videos zusammen mit dem Nutzer in TikTok Studio durch die neuen Versionen ersetzen; weitere direkt mit den neuen Versionen einplanen.
- NICHT ersetzen: bereits gepostete Venus (14.12.), Mars (15.12.), Schwarze Löcher (16.12.).
- Reihenfolge chronologisch; alte Datei erst ersetzen, wenn die neue alle Prüfungen bestanden hat.
- Credits: Umstellung hat Vorrang vor neuen Fabrik-Videos (ca. 75–80k von 100k Credits im ersten Monat).

- NEU (16.12.): Erzähler Helmut + Oxi-Zwischenrufe (Tibble Tink). Bei der Umstellung pro Short 1–3 Oxi-Zeilen ergänzen, bei langen Videos etwa jede Minute eine. Vor dem Start der Umstellung dem Nutzer 1–2 umgestellte Beispiele zur Freigabe zeigen.

- Oxi-Positionen für alle 49 geplanten Shorts sind vorbereitet: factory/series/oxi_layout.json (pro Szene x, y, Grösse, Blickrichtung). Einbau im Video: `def post(V, im, t, i): return oxi_scene(im, V, t, "<name>")`. Szenen mit wenig Platz (sonne size, webb gold, schwarz forest/bright, teeloeffel size, supernova fuel) beim Umstellen nochmals von Auge prüfen.

## Stand (16.12.2026)
- Fertig umgestellt (Helmut + 3 Oxi-Sätze, ≥ 60 s, ersetzt im Repo): saturn, mond, jupiter, erde, sonne, merkur, uranus, bethlehem, earthrise, astronaut (bis 28.12.).
- Story-Videos: `mkdur.py <name> --min60` hebt die Dauer auf mindestens 60 s.
- Oxi-Sätze müssen auch mit der hohen Stimme klar verständlich sein (Uranus: «Helm zu» wurde nicht verstanden → «Schnell die Nase zuhalten!»).
- Nächste: milchstrasse, pluto, urknall, polarlichter, ehtfoto, finsternis2027, sl-reise, perihel, …

## Abgeschlossen (16.12.2026)
- Alle 49 geplanten Shorts umgestellt und im Repo ersetzt.
- Alle 3 langen Videos (Schwarzes Loch, Grösste Sterne, Sonne weg) mit Helmut + 11–12 Oxi-Sätzen neu gerendert (-14 LUFS), Untertitel und Kapitel aktualisiert. Dateien liegen in /home/claude/long/<proj>/, alte Fassungen in /home/claude/long/old_piper/.
- Offen (zusammen mit dem Nutzer): TikTok Studio – geplante Posts bis 12.1. ersetzen, Rest neu einplanen; YouTube Studio – die 3 langen Videos neu hochladen/ersetzen.

## 16.12.2026 abends: alles eingeplant
- TikTok: 17.12.–15.1. neue Versionen (Helmut + Oxi) je 18:00 eingeplant, alte gelöscht. TikTok erlaubt max. 30 geplante Beiträge und ~30 Tage im Voraus → ab 16.1. später nachplanen.
- Lehre: Alte Duplikate NIE nach Dauer «01:00» erkennen (neue Videos können genau 60 s haben, alte waren teils kürzer). Immer gegen die erwartete Dauer der neuen Datei prüfen und einzeln löschen.
- YouTube: Schwarzes Loch (3.1.), Grösste Sterne (17.1.), Sonne weg (31.1.) je 17:00 neu hochgeladen mit Thumbnail, Tags, Sprache, Untertiteln. Altes Schwarzes Loch (8:11) gelöscht. Endbildschirme noch nicht gesetzt.

## 17.12.2026 Lange Videos automatisiert
- Neuer Ablauf: FACTORY.md «Ablauf eines langen Videos». Neue Werkzeuge in factory/long: `render_long.py` (Teile parallel, Neustart möglich), `deliver_long.py` (prüft, verkleinert unter 90 MB, lädt auf den Branch `lang-<name>`, schreibt `studio.json`), `next_date.py` (nächster freier Sonntag nach Tempo), `selftest.py` (Test ohne Credits und ohne Upload). `make_vo_el.py` nimmt neu einzelne Ersatzzeilen (`el/line_<idx>.mp3`).
- Texte und Thumbnails eines langen Videos: `factory/lang/<name>/` (Vorlage: `factory/lang/VORLAGE_youtube.md`).
- Studio: Job-Karte mit Thumbnail-Wahl A/B, Handy-Vorschau und YouTube-Text; Posting-Plan kennt «lang-neu»; Schalter «alle 2 Wochen / jede Woche» unter «Produktion» (Feld `wochen` in `agents/lang`).
- Entscheide: alle 2 Wochen ab 14.2.2027, Kategorie 27 (Bildung), 1'100–1'250 Wörter (gemessen, statt 1'300–1'600), Video auf eigenem Branch statt auf main.
- Offen: Die Anweisungen der geplanten Tasks (Produktions-, Posting- und Ideen-Agent) konnte der automatische Lauf nicht ändern; das braucht die Zustimmung des Nutzers. Solange der Posting-Agent nicht erweitert ist, wird ein freigegebenes langes Video **nicht** auf YouTube hochgeladen.
- Getestet mit den alten Aufnahmen von «Sonne weg» in einem Testordner (0 Credits): ganze Kette bis zur verkleinerten Datei, Datei mit 90 MB auf einen Test-Branch. Der Test-Branch `lang-test-upload` lässt sich von den Agenten nicht löschen und kann auf GitHub gelöscht werden.
