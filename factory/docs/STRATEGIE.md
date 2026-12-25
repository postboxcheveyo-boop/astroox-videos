# Strategie ab 6.2.2027 – gilt für ALLE Agenten (vom Nutzer am 22.12.2026 freigegeben)

**Bereits geplante und erstellte Videos (alles bis 6.2.2027, auch die 3D-Umbauten der 7-Fakten-Videos) bleiben, wie sie geplant sind.** Diese Regeln gelten nur für NEUE Videos mit Sendetag ab 7.2.2027.

## Positionierung: «Der Extremtest»
Oxi geht dorthin, wo du keine Minute überleben würdest, und zeigt dir, was dann passiert.
Jede Idee muss die Frage beantworten: **Was ist extrem daran?** Ohne gute Antwort keine Produktion.
astroox ist nicht mehr nur Weltall. Weltall bleibt der grösste feste Bereich.

## Bereiche und Reihenfolge
0. Weltall · 1. Extreme Erde und Gedankenexperimente · 2. Wahre Geschichten aus Technik und Geschichte · 3. Körper im Extrem · 4. KI und Zukunft · 5. Leben
| Phase | Zeitraum | Mix |
|---|---|---|
| 1 | 7.2. bis Ende März 2027 | pro Woche **3 Weltall, 1 extreme Erde, 1 wahre Geschichte** |
| 2 | April bis Juni | rund 45 % Weltall, 20 % Erde, 15 % Geschichten, 15 % Körper, 5 % Weitere |
| 3 | ab Juli | 30–35 % Weltall, Rest verteilt |
Den Wechsel in die nächste Phase entscheidet **immer der Nutzer** anhand der Zahlen (siehe unten). Technische Geschichten im Weltall (Apollo, ISS) zählen als Weltall.

## Rhythmus ab 6.2.2027
**5 Shorts pro Woche um 18:00: Montag, Dienstag, Donnerstag, Freitag, Samstag.** Mittwoch und Sonntag kein Short (Sonntag 17:00 gehört dem langen Video).

## Formate (alle im 3D-Look, 65–80 s)
- **Extremtest:** 0–2 s Frage gesprochen und als 3D-Schrift · 2–8 s Oxi ist schon dort, erstes Problem · 8–55 s vier Stufen, jede schlimmer, mit laufender Anzeige (Zeit, Tiefe, Temperatur …) · 55–70 s Wendung · letzte 4 s Oxis Satz als Pointe.
- **Unglaublich, aber wahr:** 0–2 s das absurde Ergebnis · 2–10 s Ort, Jahr, Person · 10–50 s zwei falsche Spuren · 50–65 s Auflösung · der Schluss zeigt den Gegenstand vom Anfang neu.
- **Massstab** (höchstens einmal pro Woche): ein Alltagsding als Mass, 5–6 wachsende Stufen, am Schluss zurück zum Menschen.
- **Keine neuen Listen:** kein «7 Fakten», kein «Erstens, zweitens», kein Zähler. Pro Video genau EINE Hauptfrage, die Antwort kommt erst im letzten Drittel.
- **Oxi ist Hauptfigur:** Er erlebt das Experiment selbst (Taucherkapsel, Polarjacke, Mini-Oxi in der Ader, stiller Zeitreisender). Bei ernsten Momenten schweigt er.
- **Spannungsaufbau in jedem neuen Skript (vom Nutzer am 25.12.2026):** Einsatz bis Sekunde 8, neuer Haken bei Sekunde 30–40, ein früh gezeigtes Ding wird am Schluss die Lösung. Genau erklärt in `docs/VIRALITAET.md`, Abschnitt «Spannungsaufbau».
- **Schluss ohne Aufforderung (Shorts):** keine Kommentarfrage, kein «Folge uns» am Ende, der Schluss ist die Pointe. Ums Folgen bittet nur das Schild im Bild, siehe «Folgen, Liken, Kommentieren» in FACTORY.md.

## Titel und Thumbnail (vor dem Skript festlegen: 3 Titel, 2 Thumbnail-Ideen)
- Gut: «Was passiert, wenn …», Rekorde, unglaubliche wahre Ergebnisse. Schlecht: Ja-Nein-Fragen, Pro und Kontra, Fachwörter, «X erklärt».
- Das Thumbnail zeigt EIN Ereignis oder Ding, höchstens 3 Wörter, und wiederholt den Titel nicht. Keine geteilten Bilder.
- Der Prüfer beurteilt Titel und Thumbnail als Paar: `docs/VIRALITAET.md`, Abschnitt «Titel und Thumbnail als Paar».
- **Abstand zu Kurzgesagt:** keine Titel, Skripte, Vögel oder Bildideen übernehmen. Weisse Grossbuchstaben oben auf dunkelviolettem Grund meiden. Klingt ein Titel wie einer von dort: neu formulieren.

## Nicht machen
Parteipolitik, Klima-Debatten, Drogen, Gesundheitsratschläge (Körperthemen nur erklären, nie beraten, Oxi und Helmut nie als Arzt), Schockbilder.

## Faktencheck (Pflicht, eigener Schritt)
Ein **separater Sub-Agent**, der nur das Skript bekommt, prüft vor den Aufnahmen: jede Zahl mit zwei unabhängigen Quellen, davon möglichst eine Primärquelle; stimmt auch der Eindruck; ist es eine bekannte Legende? Unsicheres wird im Text als unsicher gesagt oder gestrichen. Ergebnis in `factory/scripts/<name>.md`, Abschnitt «Fakten».

## Quellen sichtbar machen (gilt AB SOFORT für jedes Video, das neu abgegeben wird)
Bei der Abgabe in job.post zusätzlich `quellen` schreiben: Liste mit 2–4 https-Links, die besten zuerst. Die Sende-Tasks hängen sie unter die YouTube-Beschreibung («Quellen: …»). Instagram und TikTok bleiben ohne Links.
Im Abschnitt «Posting» von `factory/scripts/<name>.md` die gleichen Links als «Quellen:» angeben; der Posting-Agent nimmt sie in die YouTube-Beschreibung auf.

## Offenheit zu KI
Nie «handgemacht», «ohne KI» oder Ähnliches behaupten. Fragt jemand, ehrlich antworten.

## Freigabe
Der Nutzer schaut höchstens 5 Videos pro Tag an, nach Sendetag sortiert. Ihn nie zu Sammelfreigaben drängen.

## Messen (Analyse-Agent, wöchentlich)
- Median der YouTube-Aufrufe **7 Tage nach Veröffentlichung**, getrennt nach Bereich (Feld `bereich` in Idee/Job) und Format; dazu neue Abos pro 1000 Aufrufe und Instagram-Weiterwischrate.
- **Basiswert** festlegen, sobald 20 Shorts im 3D-Look 7 Tage alt sind (ungefähr Mitte Januar), und dem Nutzer melden.
- Ampel pro neuem Bereich ab 8 Shorts: ab 90 % des Weltall-Medians = weitergehen · 60–90 % = Titel und Frage ändern, 6 weitere Versuche · unter 60 % = stoppen vorschlagen. Sinken gleichzeitig die Weltall-Shorts um mehr als 20 %: warnen. Nur vorschlagen, nichts selbst ändern.
