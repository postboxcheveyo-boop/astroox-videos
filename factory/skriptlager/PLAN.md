# Skript-Lager: 20 fertige Skripte für Sendetage ab 8.2.2027 (vom Nutzer am 1.1.2027 beauftragt)
Ziel: Hook, Faktencheck, Skript und Bildplan sind fertig, solange die doppelte Claude-Nutzung läuft. Die Produktions-Agenten müssen danach nur noch aufnehmen und bauen. **Hier wird nichts aufgenommen, nichts gerendert, nichts gepostet und kein Job im Studio angelegt.**

## Reihenfolge (von oben nach unten)
Geschichten und Rätsel zuerst, weil sie am besten gehalten haben (docs/LERNEN.md, «Reichweiten-Analyse»). Mix 12 Weltall, 4 extreme Erde, 4 wahre Geschichten.
| Nr. | Idee (id im Studio) | name | Bereich |
|---|---|---|---|
| 1 | 2026-12-25-feuer-auf-der-mir | feuer-mir | Weltall |
| 2 | 2026-12-23-see-verschwindet | see-weg | Wahre Geschichte |
| 3 | 2026-12-28-daumen-rettet-mir | daumen-mir | Weltall |
| 4 | 2026-12-31-oklo-reaktor-ohne-erbauer | oklo-reaktor | Extreme Erde |
| 5 | 2027-01-01-apollo14-geisterknopf | geisterknopf | Weltall |
| 6 | 2026-12-31-sojus-rampe-brennt | rampe-brennt | Weltall |
| 7 | 2026-12-30-elefant-schwebebahn | elefant-bahn | Wahre Geschichte |
| 8 | 2026-12-29-voyager-notiz-1981 | voyager-notiz | Weltall |
| 9 | 2026-12-23-welle-524-meter | welle-524 | Extreme Erde |
| 10 | 2026-12-26-sojus5-verkehrt-herum | sojus5-hitze | Weltall |
| 11 | 2026-12-27-shuttle-700-kacheln | kacheln-700 | Weltall |
| 12 | 2026-12-25-pilot-aus-dem-fenster | pilot-fenster | Wahre Geschichte |
| 13 | 2026-12-24-gemini8-trudeln | gemini8-trudeln | Weltall |
| 14 | 2026-12-28-erde-brummt-neun-tage | erde-brummt | Extreme Erde |
| 15 | 2026-12-30-genesis-stuntpiloten | stuntpiloten | Weltall |
| 16 | 2026-12-23-saljut7-gefroren | saljut7-eis | Weltall |
| 17 | 2026-12-31-rust-roter-platz | rust-kreml | Wahre Geschichte |
| 18 | 2027-01-01-merkur-sonnenaufgang-davonlaufen | merkur-lauf | Weltall |
| 19 | 2026-12-31-mond-heuschnupfen | mondstaub | Weltall |
| 20 | 2026-12-29-hoehle-flut-2000-meter | hoehle-flut | Extreme Erde |

## So entsteht ein Skript
1. **Nehmen:** `git pull --rebase`, dann die oberste Nummer, zu der es weder `scripts/<name>.md` noch einen Job im Studio mit der Ideen-id gibt. Sofort `scripts/<name>.md` mit der Zeile `Stand: in Arbeit (<ISO-Zeit>)` committen und pushen. Ist ein «in Arbeit» älter als 3 Stunden, übernehmen.
2. **Fakten zuerst:** Idee im Studio lesen (ideas/<id>: hook, why, sources, note). Jede Zahl und jede Wendung mit zwei unabhängigen Quellen belegen, möglichst eine Primärquelle. Stimmt der Kern nicht: Datei auf `Stand: verworfen` mit Grund setzen und die nächste Nummer nehmen, nie zurechtbiegen.
3. **Hook:** nach `docs/VIRALITAET.md`, Abschnitt «Hook-Regel für die ersten 3 Sekunden» (Pflicht seit 2.1.2027, mit Titel, Bild 0 und Ereignis bis Sekunde 3). Fünf Varianten schreiben, beste wählen. Erster Satz höchstens 12 Wörter: ein Ding oder eine Person, ein Widerspruch, eine offene Frage. Kein Jahr, kein Ort, kein Datum im ersten und zweiten Satz. Der zweite Satz verschärft das Problem.
4. **Text:** nach STRATEGIE.md, VIRALITAET.md und LERNEN.md. 13–17 Sätze, höchstens 145 Helmut-Wörter plus 3–4 Oxi-Zwischenrufe (rund 75 s, nie unter 61 s). Spannungsaufbau mit drei Pflichtpunkten, EINE Hauptfrage, Schluss ist die Pointe ohne Frage und ohne Aufforderung. Ernst bleiben, wo Menschen in Gefahr waren; bei Todesfällen schweigt Oxi.
5. **Prüfer** als separater Sub-Agent (sieht nur Skript, Titel, Thumbnail-Idee, Bildplan, Quellen und VIRALITAET.md). Score ≥ 8.0, höchstens 3 Runden. Darunter: `Stand: unter 8` und die nächste Nummer nehmen.
6. **Ablegen:**
   - `scripts/<name>.md`: `Stand: fertig (Score x.x)`, Ideen-id, Bereich, Kulisse, Hauptfrage und Antwort, Gegenstand (gezeigt/eingelöst), die 5 Hooks, Text mit Bildidee pro Satz, Abschnitt «Fakten» (Aussage und Quelle), «Teile» (Fund aus `series3d/suche.py` oder «neu», höchstens 12 neue), «Three.js-Stelle» (Vorschlag für 1 Stelle), «Posting» (YouTube-Titel höchstens 100 Zeichen mit #shorts, Caption mit #fy #fürdich, «Quellen:» 2–4 Links).
   - `series/lines.d/<name mit _ statt ->.py`: `VIDEOS["<name>"] = [...]` mit Szenen-Schlüsseln des Formats (FACTORY.md Punkt 4), gesprochen mit ß und Zahlen als Wörtern, angezeigt mit ss und Ziffern.
   - Im Studio nur das Ideen-Dokument ergänzen (update mit ifVersion): `skript` = «fertig», `skriptScore`, `skriptUrl` (GitHub-Link zur .md). Keinen Job anlegen.
   - Committen, `git pull --rebase`, pushen.
