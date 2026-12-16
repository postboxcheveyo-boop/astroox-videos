# Langes Video 1: Was passiert, wenn du in ein Schwarzes Loch fällst?
# Each entry: (scene, spoken text for Thorsten, shown caption or None = spoken with ß -> ss)
# Spoken text keeps ß so that "Füße", "groß", "heißt" are pronounced with long vowels.

CHAPTERS = [  # (first scene of chapter, chapter title, YouTube chapter label)
    ("hook",      None,                               "Einstieg"),
    ("stern",     "Was ist ein Schwarzes Loch?",      "Was ist ein Schwarzes Loch?"),
    ("klein",     "Reise 1: Das kleine Loch",         "Reise 1: das kleine Schwarze Loch"),
    ("galaxie",   "Reise 2: Der Riese",               "Reise 2: das riesige Schwarze Loch"),
    ("freunde",   "Was deine Freunde sehen",          "Was deine Freunde sehen"),
    ("innen",     "Hinter dem Horizont",              "Hinter dem Horizont"),
    ("singular",  "Das Ende",                         "Das Ende und das grösste Rätsel"),
    ("fazit",     None,                               "Fazit"),
]

LINES = [
    # ---------------------------------------------------------------- Einstieg
    ("hook", "Du treibst allein im All.", None),
    ("hook", "Vor dir: ein Schwarzes Loch.", None),
    ("hook", "Und du fällst. Langsam, aber unaufhaltsam.", None),
    ("teaser1", "Gleich erlebst du zwei völlig verschiedene Stürze.", None),
    ("teaser1", "Einer zerreißt dich. Den anderen spürst du kaum.", None),
    ("teaser2", "Du erfährst, warum deine Freunde dich nie ankommen sehen.", None),
    ("teaser3", "Und am Schluss wartet eine Frage, auf die die Physik bis heute keine Antwort hat.", None),
    # ---------------------------------------------------------------- Kapitel 1
    ("stern", "Ein Schwarzes Loch entsteht, wenn sehr viel Masse auf winzigem Raum steckt.", None),
    ("stern", "Zum Beispiel, wenn ein riesiger Stern am Ende seines Lebens stirbt.", None),
    ("stern", "Sein Kern stürzt in sich zusammen. Kleiner und kleiner.", None),
    ("horizont", "Die Schwerkraft wird dabei so stark, dass ab einer Grenze nichts mehr entkommt.", None),
    ("horizont", "Nicht einmal Licht.", None),
    ("horizont", "Diese Grenze heißt Ereignishorizont.", None),
    ("horizont", "Sie ist keine Wand und keine Oberfläche.", None),
    ("horizont", "Sie ist ein Punkt ohne Wiederkehr.", None),
    ("dichte", "Wie stark müsste man etwas dafür zusammenpressen?", None),
    ("dichte", "Die ganze Erde müsste so klein werden wie eine Murmel.", None),
    ("dichte", "Um der Erde zu entkommen, brauchst du rund elf Kilometer pro Sekunde.",
               "Um der Erde zu entkommen, brauchst du rund 11 Kilometer pro Sekunde."),
    ("dichte", "Am Ereignishorizont müsstest du schneller sein als das Licht. Und das geht nicht.", None),
    ("linse", "Das Loch selbst siehst du nicht. Aber du siehst, was es mit dem Licht macht.", None),
    ("linse", "Das Licht der Sterne dahinter wird um das Loch herumgelenkt.", None),
    ("linse", "Und die glühende Gasscheibe scheint sich wie ein Bogen über das Loch zu wölben.", None),
    ("linse", "Du siehst dabei sogar ihre Rückseite. Das Licht nimmt einfach einen Umweg.", None),
    ("mythos", "Übrigens: Schwarze Löcher saugen nicht einfach alles ein.", None),
    ("mythos", "Würde unsere Sonne zu einem Schwarzen Loch, wäre es nur etwa sechs Kilometer groß.",
               "Würde unsere Sonne zu einem Schwarzen Loch, wäre es nur etwa 6 Kilometer gross."),
    ("mythos", "Und die Erde? Sie würde einfach weiter um sie kreisen. Wie bisher.", None),
    ("mythos", "Nur wäre es dunkel. Und sehr, sehr kalt.", None),
    ("eht", "Und ja: Wir haben Schwarze Löcher tatsächlich fotografiert.", None),
    ("eht", "Zweitausendneunzehn das Schwarze Loch in der Galaxie M siebenundachtzig.",
            "2019 das Schwarze Loch in der Galaxie M87."),
    ("eht", "Und zweitausendzweiundzwanzig das im Herzen unserer eigenen Milchstraße.",
            "Und 2022 das im Herzen unserer eigenen Milchstrasse."),
    ("arten", "Und wie viele davon gibt es?", None),
    ("arten", "Allein in unserer Milchstraße vermutlich rund hundert Millionen.",
              "Allein in unserer Milchstrasse vermutlich rund 100 Millionen."),
    ("arten", "Die meisten sind klein, nur einige Dutzend Kilometer groß.", None),
    ("arten", "Aber im Zentrum fast jeder großen Galaxie sitzt ein Riese.", None),
    ("arten", "Und genau diese beiden töten dich auf völlig verschiedene Weise.", None),
    ("arten", "Genug Theorie. Jetzt fällst du.", None),
    # ---------------------------------------------------------------- Kapitel 2
    ("klein", "Wir starten mit einem kleinen Schwarzen Loch.", None),
    ("klein", "Es hat etwa zehnmal so viel Masse wie die Sonne.", None),
    ("klein", "Sein Ereignishorizont ist aber nur etwa sechzig Kilometer breit.",
              "Sein Ereignishorizont ist aber nur etwa 60 Kilometer breit."),
    ("klein", "Ungefähr so lang wie der Bodensee.", None),
    ("fall1", "Du fällst mit den Füßen zuerst.", None),
    ("fall1", "Und jetzt wird es unangenehm.", None),
    ("fall1", "Deine Füße sind ein kleines Stück näher am Loch als dein Kopf.", None),
    ("fall1", "Auf der Erde spielt das keine Rolle.", None),
    ("fall1", "Hier schon. Deine Füße werden viel stärker angezogen als dein Kopf.", None),
    ("fall1", "Schon tausend Kilometer vor dem Horizont ist dieser Unterschied hunderte Male stärker als die Erdanziehung.",
              "Schon 1000 Kilometer vor dem Horizont ist dieser Unterschied hunderte Male stärker als die Erdanziehung."),
    ("spaghetti", "Du wirst in die Länge gezogen.", None),
    ("spaghetti", "Und gleichzeitig von den Seiten zusammengedrückt.", None),
    ("spaghetti", "Wie eine Nudel.", None),
    ("spaghetti", "Physiker nennen das tatsächlich: Spaghettifizierung.", None),
    ("spaghetti", "Und das passiert, lange bevor du den Ereignishorizont erreichst.", None),
    ("spaghetti", "Und das Ganze dauert nur einen Bruchteil einer Sekunde.", None),
    ("spaghetti", "Bei einem kleinen Schwarzen Loch kommst du also nie heil an.", None),
    ("spaghetti", "Aber es gibt einen Weg, den Horizont zu überleben. Und der ist überraschend.", None),
    # ---------------------------------------------------------------- Kapitel 3
    ("galaxie", "Im Zentrum unserer Milchstraße sitzt ein Riese.", None),
    ("galaxie", "Er heißt Sagittarius A Stern.", "Er heisst Sagittarius A*."),
    ("galaxie", "Er ist rund siebenundzwanzigtausend Lichtjahre von uns entfernt.",
                "Er ist rund 27'000 Lichtjahre von uns entfernt."),
    ("galaxie", "Und er hat über vier Millionen Mal so viel Masse wie die Sonne.",
                "Und er hat über 4 Millionen Mal so viel Masse wie die Sonne."),
    ("s2", "Woher wissen wir das? Sehen können wir ihn ja nicht.", None),
    ("s2", "Astronomen haben jahrzehntelang Sterne beobachtet, die um einen unsichtbaren Punkt rasen.", None),
    ("s2", "Einer davon umrundet ihn in nur sechzehn Jahren.", "Einer davon umrundet ihn in nur 16 Jahren."),
    ("s2", "Für diese Entdeckung gab es zweitausendzwanzig den Nobelpreis.", "Für diese Entdeckung gab es 2020 den Nobelpreis."),
    ("riese", "Sein Ereignishorizont ist rund fünfundzwanzig Millionen Kilometer breit.",
              "Sein Ereignishorizont ist rund 25 Millionen Kilometer breit."),
    ("riese", "Achtzehn Sonnen hätten nebeneinander darin Platz.", "18 Sonnen hätten nebeneinander darin Platz."),
    ("sanft", "Und jetzt kommt das Paradoxe.", None),
    ("sanft", "Je größer ein Schwarzes Loch ist, desto sanfter sind die Kräfte an seinem Horizont.", None),
    ("sanft", "Der Unterschied zwischen Kopf und Füßen ist hier winzig.", None),
    ("sanft", "Du spürst ihn kaum.", None),
    ("photon", "Kurz vor dem Horizont kommst du an einer seltsamen Zone vorbei.", None),
    ("photon", "Hier fliegt Licht im Kreis um das Loch herum.", None),
    ("photon", "Theoretisch könntest du hier deinen eigenen Hinterkopf sehen.", None),
    ("crossing", "Dann überquerst du den Ereignishorizont.", None),
    ("crossing", "Und du merkst: nichts.", None),
    ("crossing", "Kein Knall. Kein Ruck. Keine Warnung.", None),
    ("crossing", "Nur: Ab jetzt gibt es keinen Weg mehr zurück.", None),
    ("crossing", "Egal, wie stark dein Raketenantrieb ist.", None),
    ("gas", "Ein ehrlicher Hinweis: Wir tun hier so, als wäre das Loch ruhig.", None),
    ("gas", "Viele Schwarze Löcher sind aber von glühend heißem Gas umgeben.", None),
    ("gas", "Dessen Strahlung würde dich schon lange vorher töten.", None),
    # ---------------------------------------------------------------- Kapitel 4
    ("freunde", "Deine Freunde warten in sicherer Entfernung im Raumschiff.", None),
    ("freunde", "Was sehen sie?", None),
    ("freunde", "Etwas völlig anderes als du.", None),
    ("uhren", "Je näher du dem Horizont kommst, desto langsamer scheinst du dich zu bewegen.", None),
    ("uhren", "Denn in starker Schwerkraft vergeht die Zeit langsamer.", None),
    ("uhren", "Das hat Einstein vorhergesagt. Und es ist längst gemessen.", None),
    ("gps", "Sogar die Uhren in GPS-Satelliten müssen das berücksichtigen.",
            "Sogar die Uhren in GPS-Satelliten müssen das berücksichtigen."),
    ("gps", "Sonst wäre dein Navi nach einem Tag schon kilometerweit daneben.", None),
    ("einfrieren", "Dein Winken wird zur Zeitlupe.", None),
    ("einfrieren", "Dein Bild wird immer röter und dunkler.", None),
    ("einfrieren", "Für deine Freunde erreichst du den Horizont nie.", None),
    ("einfrieren", "Du scheinst dort festzufrieren und langsam zu verblassen.", None),
    ("einfrieren", "Bis du ganz verschwunden bist.", None),
    ("einfrieren", "Für dich selbst bist du aber längst hindurch.", None),
    ("einfrieren", "Zwei Wahrheiten. Und beide sind richtig.", None),
    # ---------------------------------------------------------------- Kapitel 5
    ("innen", "Drinnen wird es seltsam.", None),
    ("innen", "Wenn du zurückschaust, siehst du das Universum noch.", None),
    ("innen", "Aber sein Licht wird verzerrt und zusammengedrängt.", None),
    ("zukunft", "Und jetzt kommt die verrückteste Idee der Physik.", None),
    ("zukunft", "Hinter dem Horizont zeigen alle Wege nach innen.", None),
    ("zukunft", "Das Zentrum ist kein Ort mehr, der vor dir liegt.", None),
    ("zukunft", "Es ist so wie der morgige Tag.", None),
    ("zukunft", "Du kannst ihm so wenig ausweichen wie der Zukunft.", None),
    ("countdown", "Wie viel Zeit bleibt dir dann noch?", None),
    ("countdown", "Bei Sagittarius A Stern höchstens etwa eine Minute.",
                  "Bei Sagittarius A* höchstens etwa eine Minute."),
    ("countdown", "Bei den größten bekannten Schwarzen Löchern vielleicht einige Tage.", None),
    ("countdown", "Und jetzt der Clou: Zündest du deine Rakete, um zu fliehen, bleibt dir sogar weniger Zeit.", None),
    ("countdown", "Jeder Fluchtversuch bringt dich nur schneller ans Ende.", None),
    # ---------------------------------------------------------------- Kapitel 6
    ("singular", "Im Zentrum vermuten Physiker eine Singularität.", None),
    ("singular", "Einen Punkt, an dem unsere Gesetze der Physik versagen.", None),
    ("singular", "Was dort wirklich passiert, weiß niemand.", None),
    ("singular", "Hier endet nicht nur deine Reise.", None),
    ("singular", "Hier endet auch unser Wissen.", None),
    ("hawking", "Und jetzt die Frage, die ich dir am Anfang versprochen habe.", None),
    ("hawking", "Schwarze Löcher verdampfen.", None),
    ("hawking", "Das hat Stephen Hawking vor rund fünfzig Jahren herausgefunden.",
                "Das hat Stephen Hawking vor rund 50 Jahren herausgefunden."),
    ("hawking", "Nur geht das unvorstellbar langsam.", None),
    ("hawking", "Eines mit der Masse unserer Sonne bräuchte dafür etwa zehn hoch siebenundsechzig Jahre.",
                "Eines mit der Masse unserer Sonne bräuchte dafür etwa 10⁶⁷ Jahre."),
    ("hawking", "Das ist eine Eins mit siebenundsechzig Nullen.", "Das ist eine Eins mit 67 Nullen."),
    ("hawking", "Je kleiner ein Schwarzes Loch ist, desto schneller verdampft es.", None),
    ("hawking", "Ganz am Ende verschwindet es wohl in einem letzten, hellen Blitz.", None),
    ("hawking", "Die riesigen Schwarzen Löcher dürften zu den letzten Dingen gehören, die es im Universum noch gibt.", None),
    ("paradox", "Aber wenn es irgendwann ganz verschwunden ist:", None),
    ("paradox", "Was passiert dann mit allem, was hineingefallen ist?", None),
    ("paradox", "Mit dir?", None),
    ("paradox", "Ist alles, was dich ausgemacht hat, für immer verloren?", None),
    ("paradox", "Das ist eines der größten Rätsel der Physik. Man nennt es das Informationsparadoxon.", None),
    # ---------------------------------------------------------------- Fazit
    ("fazit", "Fassen wir zusammen.", None),
    ("fazit", "Kleines Schwarzes Loch: Du wirst zur Nudel.", None),
    ("fazit", "Riesiges Schwarzes Loch: ein sanfter, lautloser Abschied.", None),
    ("fazit", "Welche Reise würdest du wählen? Schreib es in die Kommentare.", None),
    ("ende", "Wenn dich das umgehauen hat, schau dir als Nächstes dieses Video an.", None),
    ("ende", "Und wenn du jeden Tag einen Weltall-Fakt willst: Abonniere astroox.", None),
    ("ende", "Bis zum nächsten Mal. Und pass auf, wo du hinfällst.", None),
]



def _oxi(scene, text, shown=None):
    """Oxi's interjection as the last line of a scene (keeps the line numbers the scenes use)"""
    i = max(j for j, l in enumerate(LINES) if l[0] == scene)
    LINES.insert(i + 1, (scene, text, shown, "oxi"))
_oxi('dichte', 'Die Erde als Murmel? Die steck ich in meine Tasche!')
_oxi('mythos', 'Puh, dann bleibt die Erde ja, wo sie ist!')
_oxi('klein', 'So gross wie der Bodensee? Und das nennst du klein?!')
_oxi('spaghetti', 'Spaghetti-Oxi? Nein danke!')
_oxi('riese', 'Achtzehn Sonnen? Das ist ja ein Monster!', '18 Sonnen? Das ist ja ein Monster!')
_oxi('photon', 'Meinen eigenen Hinterkopf? Hallo, Helm!')
_oxi('crossing', 'Gar nichts gemerkt? Das ist ja unheimlich!')
_oxi('gps', 'Ohne Einstein würde ich mich also verfahren!')
_oxi('einfrieren', 'Zwei Wahrheiten? Mir platzt gleich der Helm!')
_oxi('countdown', 'Fliehen macht es schlimmer? Dann bleib ich lieber zu Hause!')
_oxi('hawking', 'Dann sind sie die Letzten auf der Party!')
_oxi('fazit', 'Ich nehm den Riesen!')


def shown(spoken, sh):
    return sh if sh is not None else spoken.replace("ß", "ss")


if __name__ == "__main__":
    w = sum(len(shown(s, h).split()) for _, s, h, *_ in LINES)
    print(len(LINES), "lines", w, "words", "≈", round(w / 2.85 / 60, 1), "min speech")
