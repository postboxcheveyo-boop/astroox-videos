# Langes Video 3: Was passiert, wenn die Sonne plötzlich verschwindet?
# (scene, spoken text for Thorsten with ß, shown caption or None = spoken with ß -> ss)

CHAPTERS = [
    ("hook",     None,                              "Einstieg"),
    ("acht",     "Die ersten 8 Minuten",            "Die ersten 8 Minuten"),
    ("dunkel",   "Die erste Stunde",                "Die erste Stunde"),
    ("bahn",     "Allein durchs All",               "Allein durchs All"),
    ("woche",    "Die erste Woche",                 "Die erste Woche"),
    ("jahr",     "Ein Jahr ohne Sonne",             "Ein Jahr ohne Sonne"),
    ("ferne",    "Millionen Jahre später",          "Millionen Jahre später"),
    ("fazit",    None,                              "Fazit"),
]

LINES = [
    # ---------------------------------------------------------------- Einstieg
    ("hook", "Stell dir vor, die Sonne verschwindet. Jetzt. In diesem Moment.", None),
    ("hook", "Kein Knall, keine Explosion. Sie ist einfach weg.", None),
    ("hook", "Und das Seltsame ist: Du würdest es zuerst gar nicht merken.", None),
    ("teaser", "In diesem Video gehen wir Schritt für Schritt durch, was dann passiert.", None),
    ("teaser", "Warum die Erde noch acht Minuten lang so tut, als wäre nichts.", "Warum die Erde noch 8 Minuten lang so tut, als wäre nichts."),
    ("teaser", "Wie die Planeten nacheinander vom Himmel verschwinden.", None),
    ("teaser", "Wie kalt es nach einer Woche wird. Und nach einem Jahr.", None),
    ("teaser", "Und wo auf der Erde trotzdem noch Leben überleben könnte.", None),
    # ---------------------------------------------------------------- Kapitel 1
    ("acht", "Die Sonne ist rund hundertfünfzig Millionen Kilometer von uns entfernt.", "Die Sonne ist rund 150 Millionen Kilometer von uns entfernt."),
    ("acht", "Ihr Licht braucht für diese Strecke etwa acht Minuten und zwanzig Sekunden.", "Ihr Licht braucht für diese Strecke etwa 8 Minuten und 20 Sekunden."),
    ("acht", "Das heißt: Wenn du in die Sonne schaust, siehst du sie immer so, wie sie vor acht Minuten war.", "Das heisst: Wenn du in die Sonne schaust, siehst du sie immer so, wie sie vor 8 Minuten war."),
    ("acht", "Verschwindet sie also, ist das letzte Licht noch unterwegs zu uns.", None),
    ("schwer", "Aber was ist mit der Schwerkraft? Die Sonne hält die Erde ja auf ihrer Bahn.", None),
    ("schwer", "Lange dachte man, die Schwerkraft wirkt sofort, über jede Entfernung.", None),
    ("schwer", "Dann kam Albert Einstein. Er sagte: Auch die Schwerkraft breitet sich nur mit Lichtgeschwindigkeit aus.", None),
    ("schwer", "Und im Jahr zweitausendsiebzehn wurde das tatsächlich gemessen.", "Und im Jahr 2017 wurde das tatsächlich gemessen."),
    ("schwer", "Gravitationswellen und Licht aus einer fernen Sternkollision kamen fast gleichzeitig an.", None),
    ("schwer", "Nach einer Reise von rund hundertdreißig Millionen Jahren.", "Nach einer Reise von rund 130 Millionen Jahren."),
    ("schwer", "Das bedeutet: Die Erde merkt erst nach acht Minuten, dass die Sonne fehlt.", "Das bedeutet: Die Erde merkt erst nach 8 Minuten, dass die Sonne fehlt."),
    ("schwer", "Bis dahin kreist sie brav weiter um einen Punkt, an dem gar nichts mehr ist.", None),
    # ---------------------------------------------------------------- Kapitel 2
    ("dunkel", "Dann, nach acht Minuten und zwanzig Sekunden, geht das Licht aus.", "Dann, nach 8 Minuten und 20 Sekunden, geht das Licht aus."),
    ("dunkel", "Mitten am Tag wird es Nacht. Überall gleichzeitig.", None),
    ("dunkel", "Es ist wie eine Sonnenfinsternis. Nur dass sie nie wieder aufhört.", None),
    ("dunkel", "Und wer gerade nach oben schaut, sieht auf einmal tausende Sterne. Am Mittag.", None),
    ("dunkel", "Auch die Tiere wären völlig verwirrt.", None),
    ("dunkel", "Schon bei Sonnenfinsternissen verstummen oft die Vögel. Und Grillen beginnen zu zirpen, als wäre es Abend.", None),
    ("mond", "Auch der Mond wird dunkel. Er leuchtet ja nicht selbst, er spiegelt nur das Sonnenlicht.", None),
    ("mond", "Nach etwas mehr als einer Sekunde ist auch sein letztes Licht bei uns angekommen.", None),
    ("planeten", "Dann beginnt ein seltsames Schauspiel am Himmel.", None),
    ("planeten", "Die Planeten verschwinden. Einer nach dem anderen.", None),
    ("planeten", "Venus und Mars verschwinden schon in den ersten Minuten danach.", None),
    ("planeten", "Jupiter leuchtet noch über eine Stunde lang weiter. So lange war sein letztes Licht unterwegs.", None),
    ("planeten", "Saturn verschwindet erst nach etwa zweieinhalb Stunden.", None),
    ("planeten", "Und der ferne Planet Neptun erst nach rund acht Stunden.", None),
    ("planeten", "Danach ist am Himmel nur noch eines übrig: die Sterne. Die meisten sind viel weiter weg und leuchten einfach weiter.", None),
    ("strom", "Auf der Erde kommt jetzt kein Strom mehr von der Sonne. Solaranlagen liefern nichts.", None),
    ("strom", "Die Raumstation ISS läuft nur noch mit ihren Batterien.", None),
    ("strom", "Aber die Lichter in den Städten brennen weiter. Zumindest am Anfang.", None),
    # ---------------------------------------------------------------- Kapitel 3
    ("bahn", "Jetzt zur Schwerkraft. Nach acht Minuten hält nichts mehr die Erde auf ihrer Bahn.", "Jetzt zur Schwerkraft. Nach 8 Minuten hält nichts mehr die Erde auf ihrer Bahn."),
    ("bahn", "Stell dir einen Hammerwerfer vor. Er dreht sich, und dann lässt er los.", None),
    ("bahn", "Der Hammer fliegt nicht im Kreis weiter, sondern geradeaus.", None),
    ("bahn", "Genau das passiert mit der Erde. Mit rund dreißig Kilometern pro Sekunde fliegt sie einfach geradeaus in den Weltraum.", "Genau das passiert mit der Erde. Mit rund 30 Kilometern pro Sekunde fliegt sie einfach geradeaus in den Weltraum."),
    ("bahn", "Das sind über hunderttausend Kilometer pro Stunde.", "Das sind über 100'000 Kilometer pro Stunde."),
    ("bahn", "Und alle anderen Planeten machen dasselbe. Jeder fliegt in seine eigene Richtung davon.", None),
    ("bahn", "Auch Kometen und Asteroiden ziehen davon. Unser Sonnensystem löst sich einfach auf.", None),
    ("bahn", "Der Mond aber bleibt bei uns. Er wird von der Erde festgehalten und fliegt einfach mit.", None),
    ("spuer", "Spüren würdest du davon übrigens nichts. Kein Ruck, kein Beben.", None),
    ("spuer", "Auch die Tage bleiben gleich lang. Die Erde dreht sich weiter wie bisher.", None),
    ("spuer", "Nur dass es nie wieder hell wird.", None),
    ("spuer", "Wie lange dauert es eigentlich, bis die Erde einem anderen Stern nahekommt?", None),
    ("spuer", "Der nächste ist über vier Lichtjahre entfernt. Mit unserem Tempo wären wir zehntausende Jahre unterwegs.", "Der nächste ist über 4 Lichtjahre entfernt. Mit unserem Tempo wären wir zehntausende Jahre unterwegs."),
    ("spuer", "Und selbst dann würden wir wohl einfach an ihm vorbeifliegen.", None),
    # ---------------------------------------------------------------- Kapitel 4
    ("woche", "Und jetzt kommt die Kälte.", None),
    ("woche", "Am Anfang geht es noch langsam. Die Erde hat viel Wärme gespeichert, vor allem in den Ozeanen.", None),
    ("woche", "Wie eine heiße Tasse Tee, die man in den Kühlschrank stellt. Sie wird nicht sofort kalt.", "Wie eine heisse Tasse Tee, die man in den Kühlschrank stellt. Sie wird nicht sofort kalt."),
    ("woche", "Aber nach einer Woche liegt die Durchschnittstemperatur auf der Erde schon bei etwa minus achtzehn Grad.", "Aber nach einer Woche liegt die Durchschnittstemperatur auf der Erde schon bei etwa minus 18 Grad."),
    ("woche", "Schon bei einer totalen Sonnenfinsternis wird es in wenigen Minuten um einige Grad kälter. Jetzt hört das einfach nie mehr auf.", None),
    ("pflanzen", "Für die Pflanzen ist das ein riesiges Problem. Ohne Licht gibt es keine Fotosynthese.", None),
    ("pflanzen", "Kleine Pflanzen sterben schon nach wenigen Tagen.", None),
    ("pflanzen", "Große Bäume haben Zucker gespeichert und könnten länger durchhalten. Doch die Kälte erwischt auch sie.", "Grosse Bäume haben Zucker gespeichert und könnten länger durchhalten. Doch die Kälte erwischt auch sie."),
    ("pflanzen", "Und mit den Pflanzen beginnt die Nahrungskette zu zerfallen.", None),
    ("pflanzen", "Immerhin: Atmen könnten wir noch lange. Der Sauerstoff in der Luft reicht für viele tausend Jahre.", None),
    ("wetter", "Auch das Wetter verändert sich. Es regnet nicht mehr, es schneit nur noch.", None),
    ("wetter", "Und dann hört auch der Schnee auf. Ohne Sonne verdunstet kaum noch Wasser.", None),
    ("wetter", "Kleine Teiche frieren nach wenigen Tagen zu. Große Seen nach Wochen oder Monaten.", "Kleine Teiche frieren nach wenigen Tagen zu. Grosse Seen nach Wochen oder Monaten."),
    # ---------------------------------------------------------------- Kapitel 5
    ("jahr", "Ein Jahr nach dem Verschwinden der Sonne.", None),
    ("jahr", "Die Durchschnittstemperatur liegt jetzt bei etwa minus dreiundsiebzig Grad.", "Die Durchschnittstemperatur liegt jetzt bei etwa minus 73 Grad."),
    ("jahr", "Das ist kälter als jeder Winter in der Antarktis.", None),
    ("ozean", "Die Ozeane sind jetzt von einer dicken Eisschicht bedeckt.", None),
    ("ozean", "Aber genau dieses Eis schützt das Wasser darunter. Es wirkt wie eine Decke.", None),
    ("ozean", "Darum bleibt das Meer in der Tiefe noch sehr lange flüssig.", None),
    ("ozean", "Und dort unten gibt es Leben, das die Sonne gar nicht braucht.", None),
    ("ozean", "An heißen Quellen am Meeresboden leben Bakterien, Würmer und Krebse von der Wärme und den Stoffen aus dem Erdinneren.", "An heissen Quellen am Meeresboden leben Bakterien, Würmer und Krebse von der Wärme und den Stoffen aus dem Erdinneren."),
    ("ozean", "Für sie würde sich fast nichts ändern.", None),
    ("menschen", "Und wir Menschen?", None),
    ("menschen", "Überleben wäre extrem schwer, aber nicht ganz unmöglich.", None),
    ("menschen", "Zum Beispiel an Orten mit viel Erdwärme, wie in Island.", None),
    ("menschen", "Oder in Bunkern mit Atomstrom, in denen Pflanzen unter künstlichem Licht wachsen.", None),
    ("menschen", "Ein Leben in ewiger Nacht. Für wenige Menschen, und für lange Zeit.", None),
    # ---------------------------------------------------------------- Kapitel 6
    ("ferne", "Und in der fernen Zukunft?", None),
    ("ferne", "Über Millionen von Jahren kühlt die Erde immer weiter ab.", None),
    ("ferne", "Irgendwann wird es so kalt, dass selbst die Luft gefriert.", None),
    ("ferne", "Sauerstoff und Stickstoff fallen als Schnee auf das Eis.", None),
    ("ferne", "Am Ende pendelt sich die Oberfläche bei etwa minus zweihundertvierzig Grad ein.", "Am Ende pendelt sich die Oberfläche bei etwa minus 240 Grad ein."),
    ("ferne", "Wärmer wird es nicht, weil die Erde von innen noch ein wenig heizt.", None),
    ("ferne", "Denn tief in ihrem Inneren ist die Erde noch rund fünftausend Grad heiß. Fast so heiß wie die Oberfläche der Sonne.", "Denn tief in ihrem Inneren ist die Erde noch rund 5000 Grad heiss. Fast so heiss wie die Oberfläche der Sonne."),
    ("ferne", "Die Erde ist dann ein gefrorener, dunkler Planet. Allein im Weltall.", None),
    ("ferne", "Und damit wäre sie nicht einmal etwas Besonderes.", None),
    ("ferne", "Forscher haben schon viele solcher Planeten ohne Stern entdeckt. Man nennt sie Einzelgänger-Planeten.", None),
    ("ferne", "Allein in unserer Milchstraße könnte es Milliarden davon geben.", None),
    # ---------------------------------------------------------------- Fazit
    ("fazit", "Die gute Nachricht: Die Sonne kann gar nicht einfach so verschwinden.", None),
    ("fazit", "Ihre gewaltige Masse kann sich nicht in Luft auflösen.", None),
    ("fazit", "Sie wird noch rund fünf Milliarden Jahre leuchten, bevor sie sich zum Roten Riesen aufbläht.", None),
    ("fazit", "Bis dahin wärmt sie uns jeden Tag. Aus hundertfünfzig Millionen Kilometern Entfernung.", "Bis dahin wärmt sie uns jeden Tag. Aus 150 Millionen Kilometern Entfernung."),
    ("fazit", "Ohne sie gäbe es keine Pflanzen, kein Wetter, keinen Tag. Und auch dich nicht.", None),
    ("fazit", "Also, wenn du das nächste Mal in den Himmel schaust: Sei ein bisschen dankbar.", None),
    ("fazit", "Was würdest du in den letzten acht Minuten machen? Schreib es in die Kommentare.", "Was würdest du in den letzten 8 Minuten machen? Schreib es in die Kommentare."),
    ("ende", "Und wenn du wissen willst, wie groß die größten Sterne wirklich sind, schau dir dieses Video an.", "Und wenn du wissen willst, wie gross die grössten Sterne wirklich sind, schau dir dieses Video an."),
]

PAUSES = {
    "Stell dir vor, die Sonne verschwindet. Jetzt. In diesem Moment.": 1.0,
    "Kein Knall, keine Explosion. Sie ist einfach weg.": 0.8,
    "Mitten am Tag wird es Nacht. Überall gleichzeitig.": 1.0,
    "Danach ist am Himmel nur noch eines übrig: die Sterne. Die meisten sind viel weiter weg und leuchten einfach weiter.": 1.0,
    "Auch Kometen und Asteroiden ziehen davon. Unser Sonnensystem löst sich einfach auf.": 1.2,
    "Und selbst dann würden wir wohl einfach an ihm vorbeifliegen.": 1.0,
    "Und mit den Pflanzen beginnt die Nahrungskette zu zerfallen.": 0.8,
    "Das ist kälter als jeder Winter in der Antarktis.": 1.0,
    "Was würdest du in den letzten 8 Minuten machen? Schreib es in die Kommentare.": 1.0,
    "Und das Seltsame ist: Du würdest es zuerst gar nicht merken.": 1.2,
    "Verschwindet sie also, ist das letzte Licht noch unterwegs zu uns.": 1.0,
    "Bis dahin kreist sie brav weiter um einen Punkt, an dem gar nichts mehr ist.": 1.5,
    "Dann, nach 8 Minuten und 20 Sekunden, geht das Licht aus.": 2.0,
    "Es ist wie eine Sonnenfinsternis. Nur dass sie nie wieder aufhört.": 1.0,
    "Und der ferne Planet Neptun erst nach rund acht Stunden.": 1.0,
    "Der Hammer fliegt nicht im Kreis weiter, sondern geradeaus.": 0.8,
    "Nur dass es nie wieder hell wird.": 1.5,
    "Und jetzt kommt die Kälte.": 1.2,
    "Aber nach einer Woche liegt die Durchschnittstemperatur auf der Erde schon bei etwa minus 18 Grad.": 1.2,
    "Die Durchschnittstemperatur liegt jetzt bei etwa minus 73 Grad.": 1.2,
    "Für sie würde sich fast nichts ändern.": 1.2,
    "Ohne sie gäbe es keine Pflanzen, kein Wetter, keinen Tag. Und auch dich nicht.": 1.5,
    "Ein Leben in ewiger Nacht. Für wenige Menschen, und für lange Zeit.": 1.5,
    "Die Erde ist dann ein gefrorener, dunkler Planet. Allein im Weltall.": 1.5,
    "Allein in unserer Milchstrasse könnte es Milliarden davon geben.": 1.2,
    "Also, wenn du das nächste Mal in den Himmel schaust: Sei ein bisschen dankbar.": 1.0,
}



def _oxi(scene, text, shown=None):
    """Oxi's interjection as the last line of a scene (keeps the line numbers the scenes use)"""
    i = max(j for j, l in enumerate(LINES) if l[0] == scene)
    LINES.insert(i + 1, (scene, text, shown, "oxi"))
_oxi('schwer', 'Die Erde kreist um gar nichts? Komisch!')
_oxi('dunkel', 'Hey! Wer hat das Licht ausgemacht?')
_oxi('planeten', 'Tschüss, Jupiter! Tschüss, Saturn!')
_oxi('bahn', 'Huiii! Die Erde geht auf Reisen!')
_oxi('spuer', 'Kein Ruck? Dann schlaf ich einfach weiter!')
_oxi('woche', 'Ich hol meinen dicksten Pulli!')
_oxi('pflanzen', 'Puh, wenigstens kann ich noch atmen!')
_oxi('jahr', 'Minus dreiundsiebzig? Meine Nase friert ab!', 'Minus 73? Meine Nase friert ab!')
_oxi('ozean', 'Die Krebse in der Tiefsee haben es gut!')
_oxi('ferne', 'Schnee aus Luft? Unglaublich!')
_oxi('fazit', 'Danke, liebe Sonne!')


def shown(spoken, sh):
    return sh if sh is not None else spoken.replace("ß", "ss")


if __name__ == "__main__":
    w = sum(len(shown(s, h).split()) for _, s, h, *_ in LINES)
    print(len(LINES), "lines", w, "words", "≈", round(w / 2.85 / 60, 1), "min speech")
