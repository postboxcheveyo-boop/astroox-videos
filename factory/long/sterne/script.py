# Langes Video 2: Die grössten Sterne, die wir kennen
# (scene, spoken text for Thorsten with ß, shown caption or None = spoken with ß -> ss)

CHAPTERS = [
    ("hook",     None,                          "Einstieg"),
    ("neutron",  "Ganz klein anfangen",         "Ganz klein anfangen"),
    ("leiter1",  "Die Leiter der Sterne",       "Die Leiter der Sterne"),
    ("antares",  "Die roten Überriesen",        "Die roten Überriesen"),
    ("uyscuti",  "Die Giganten",                "Die Giganten"),
    ("grenze",   "Warum nicht noch grösser?",   "Warum nicht noch grösser?"),
    ("tod",      "Wie die Riesen enden",        "Wie die Riesen enden"),
    ("fazit",    None,                          "Fazit"),
]

LINES = [
    # ---------------------------------------------------------------- Einstieg
    ("hook", "Das ist unsere Sonne.", None),
    ("hook", "Über eine Million Erden würden in sie hineinpassen.", None),
    ("hook", "Und trotzdem ist sie, verglichen mit den größten Sternen, kaum mehr als ein Staubkorn.", None),
    ("teaser", "Heute reisen wir vom kleinsten bis zum größten Stern, den wir kennen.", None),
    ("teaser", "Du siehst einen Stern, der vor ein paar Jahren plötzlich dunkler wurde.", None),
    ("teaser", "Einen Stern, der sich gerade vor unseren Augen verwandelt.", None),
    ("teaser", "Und warum der schwerste Stern nicht der größte ist.", None),
    ("teaser", "Und ganz am Ende einen Riesen, um den selbst das Licht Stunden braucht.", None),
    # ---------------------------------------------------------------- Kapitel 1
    ("neutron", "Fangen wir ganz klein an.", None),
    ("neutron", "Ein Neutronenstern ist nur etwa zwanzig Kilometer groß. Ungefähr so groß wie eine Stadt.",
                "Ein Neutronenstern ist nur etwa 20 Kilometer gross. Ungefähr so gross wie eine Stadt."),
    ("neutron", "Trotzdem wiegt er mehr als unsere ganze Sonne.", None),
    ("neutron", "Und manche drehen sich hunderte Male pro Sekunde um sich selbst.", None),
    ("zwerge", "Ein Weißer Zwerg ist ungefähr so groß wie die Erde.", None),
    ("zwerge", "Er ist der glühende Rest eines Sterns wie unserer Sonne.", None),
    ("zwerge", "Dann kommen die Roten Zwerge. Sie sind die häufigsten Sterne überhaupt.", None),
    ("zwerge", "Unser nächster Nachbar, Proxima Centauri, ist einer davon. Er ist nur etwa anderthalbmal so groß wie Jupiter.", None),
    ("sonne", "Und dann: unsere Sonne.", None),
    ("sonne", "Sie ist rund eins Komma vier Millionen Kilometer breit.", "Sie ist rund 1,4 Millionen Kilometer breit."),
    ("sonne", "Ihr Licht braucht gut acht Minuten bis zu uns.", "Ihr Licht braucht gut 8 Minuten bis zu uns."),
    ("sonne", "Sie enthält über neunundneunzig Prozent der Masse unseres ganzen Sonnensystems.",
              "Sie enthält über 99 Prozent der Masse unseres ganzen Sonnensystems."),
    ("sonne", "Für uns ist sie riesig. Aber jetzt beginnt die Leiter.", None),
    # ---------------------------------------------------------------- Kapitel 2
    ("leiter1", "Sirius, der hellste Stern am Nachthimmel, ist knapp doppelt so groß wie die Sonne.", None),
    ("leiter1", "Er ist nur rund achteinhalb Lichtjahre von uns entfernt.", "Er ist nur rund 8,6 Lichtjahre von uns entfernt."),
    ("leiter1", "Pollux im Sternbild Zwillinge ist schon neunmal so groß.", "Pollux im Sternbild Zwillinge ist schon 9-mal so gross."),
    ("leiter1", "Um ihn kreist sogar ein Planet.", None),
    ("leiter1", "Arktur bringt es auf das Fünfundzwanzigfache.", "Arktur bringt es auf das 25-Fache."),
    ("leiter1", "Er ist ein alternder Stern. So ähnlich wird auch unsere Sonne in rund fünf Milliarden Jahren aussehen.",
                "Er ist ein alternder Stern. So ähnlich wird auch unsere Sonne in rund 5 Milliarden Jahren aussehen."),
    ("leiter2", "Aldebaran, das rote Auge des Stiers, ist fünfundvierzigmal so groß wie die Sonne.",
                "Aldebaran, das rote Auge des Stiers, ist 45-mal so gross wie die Sonne."),
    ("leiter2", "Und Rigel im Orion ist fast achtzigmal so groß.", "Und Rigel im Orion ist fast 80-mal so gross."),
    ("leiter2", "Er leuchtet dabei zehntausende Male heller als unsere Sonne.", None),
    ("leiter2", "Klingt gewaltig? Das war erst der Anfang.", None),
    # ---------------------------------------------------------------- Kapitel 3
    ("antares", "Jetzt wird unsere Sonne zu einem winzigen Punkt.", None),
    ("antares", "Antares, das Herz des Skorpions, ist rund sechshundertachtzigmal so groß wie die Sonne.",
                "Antares, das Herz des Skorpions, ist rund 680-mal so gross wie die Sonne."),
    ("antares", "Er leuchtet rot, weil seine Oberfläche viel kühler ist als die der Sonne.", None),
    ("beteigeuze", "Und Beteigeuze, die rote Schulter des Orion, ist etwa siebenhundertfünfzigmal so groß.",
                   "Und Beteigeuze, die rote Schulter des Orion, ist etwa 750-mal so gross."),
    ("beteigeuze", "Du kannst sie an jedem klaren Winterabend mit bloßem Auge sehen.", None),
    ("beteigeuze", "Stünde sie an der Stelle der Sonne, würde sie bis weit hinter die Umlaufbahn des Mars reichen.", None),
    ("dimming", "Ende zweitausendneunzehn passierte etwas Seltsames.", "Ende 2019 passierte etwas Seltsames."),
    ("dimming", "Beteigeuze wurde plötzlich viel dunkler. Sie verlor über zwei Drittel ihrer Helligkeit.", None),
    ("dimming", "Das konnte man sogar ohne Teleskop sehen.", None),
    ("dimming", "Manche dachten schon, sie würde gleich explodieren.", None),
    ("dimming", "Die Erklärung: Der Stern hatte eine riesige Staubwolke ausgestoßen, die sein Licht verdeckte.", None),
    ("supernova", "Explodieren wird sie trotzdem. Irgendwann in den nächsten hunderttausend Jahren.",
                  "Explodieren wird sie trotzdem. Irgendwann in den nächsten 100'000 Jahren."),
    ("supernova", "Dann wäre sie wochenlang sogar am Taghimmel zu sehen.", None),
    # ---------------------------------------------------------------- Kapitel 4
    ("uyscuti", "Lange galt U Ypsilon Skuti als größter Stern überhaupt. Über siebzehnhundertmal so groß wie die Sonne.",
                "Lange galt UY Scuti als grösster Stern überhaupt. Über 1700-mal so gross wie die Sonne."),
    ("uyscuti", "Dann hat das Weltraumteleskop Gaia seine Entfernung genauer gemessen.", None),
    ("uyscuti", "Er ist näher als gedacht. Und damit auch kleiner: nur noch rund neunhundertmal so groß wie die Sonne.",
                "Er ist näher als gedacht. Und damit auch kleiner: nur noch rund 900-mal so gross wie die Sonne."),
    ("uyscuti", "So funktioniert Wissenschaft. Neue Messungen, neue Antworten.", None),
    ("vycma", "Ein echter Gigant ist V Ypsilon Kanis Majoris.", "Ein echter Gigant ist VY Canis Majoris."),
    ("vycma", "Er ist etwa vierzehnhundertmal so groß wie die Sonne.", "Er ist etwa 1400-mal so gross wie die Sonne."),
    ("vycma", "An der Stelle der Sonne würde er über die Umlaufbahn des Jupiter hinausreichen.", None),
    ("vycma", "Er stößt so viel Gas aus, dass er sich in einen riesigen Nebel hüllt.", None),
    ("vycma", "Licht bräuchte sechs Stunden, um einmal um ihn herumzufliegen. Um die Sonne schafft es das in knapp fünfzehn Sekunden.",
              "Licht bräuchte 6 Stunden, um einmal um ihn herumzufliegen. Um die Sonne schafft es das in knapp 15 Sekunden."),
    ("woh", "Dann gibt es W O H G vierundsechzig, in einer Nachbargalaxie der Milchstraße.",
            "Dann gibt es WOH G64, in einer Nachbargalaxie der Milchstrasse."),
    ("woh", "Jahrzehntelang war er einer der größten roten Überriesen, die wir kannten.", None),
    ("woh", "Doch seit zweitausendvierzehn verwandelt er sich. Er ist kleiner und heißer geworden, ein gelber Hyperriese.",
            "Doch seit 2014 verwandelt er sich. Er ist kleiner und heisser geworden, ein gelber Hyperriese."),
    ("woh", "Vielleicht ein Zeichen, dass er bald explodiert.", None),
    ("stephenson", "Und jetzt: der größte Stern, den wir kennen.", None),
    ("stephenson", "Stephenson zwei-achtzehn. Rund neunzehntausend Lichtjahre von uns entfernt.",
                   "Stephenson 2-18. Rund 19'000 Lichtjahre von uns entfernt."),
    ("stephenson", "Nach heutigen Schätzungen ist er etwa zweitausendeinhundertfünfzigmal so groß wie die Sonne.",
                   "Nach heutigen Schätzungen ist er etwa 2150-mal so gross wie die Sonne."),
    ("stephenson", "An der Stelle der Sonne würde er bis hinter die Umlaufbahn des Saturn reichen.", None),
    ("stephenson", "Zehn Milliarden Sonnen hätten in ihm Platz.", "10 Milliarden Sonnen hätten in ihm Platz."),
    ("stephenson", "Und das Licht bräuchte rund neun Stunden, um ihn einmal zu umrunden.",
                   "Und das Licht bräuchte rund 9 Stunden, um ihn einmal zu umrunden."),
    ("stephenson", "Ein Flugzeug bräuchte über tausend Jahre dafür.", "Ein Flugzeug bräuchte über 1000 Jahre dafür."),
    ("stephenson", "Und daneben ist unsere Sonne nicht einmal ein Pixel.", "Daneben ist unsere Sonne nicht einmal ein Pixel."),
    # ---------------------------------------------------------------- Kapitel 5
    ("grenze", "Aber gibt es eine Grenze? Kann ein Stern beliebig groß werden?", None),
    ("grenze", "Nach heutigen Modellen sollten Sterne kaum größer als etwa fünfzehnhundert Sonnen werden.",
               "Nach heutigen Modellen sollten Sterne kaum grösser als etwa 1500 Sonnen werden."),
    ("grenze", "Werden sie noch größer, werden ihre äußeren Schichten instabil und einfach davongeweht.", None),
    ("grenze", "Stephenson zwei-achtzehn liegt deutlich darüber. Vielleicht ist er also kleiner, als wir denken.",
               "Stephenson 2-18 liegt deutlich darüber. Vielleicht ist er also kleiner, als wir denken."),
    ("grenze", "Seine Größe ist sehr unsicher. Die nächste Messung könnte alles ändern.", None),
    ("messen", "Aber wie misst man überhaupt die Größe eines Sterns, der Tausende Lichtjahre entfernt ist?", "Aber wie misst man überhaupt die Grösse eines Sterns, der Tausende Lichtjahre entfernt ist?"),
    ("messen", "Selbst im besten Teleskop sind fast alle Sterne nur winzige Lichtpunkte.", None),
    ("messen", "Der Trick: Man misst, wie hell der Stern wirklich leuchtet. Und welche Farbe er hat.", None),
    ("messen", "Die Farbe verrät die Temperatur. Und ein kühler Stern, der trotzdem extrem hell leuchtet, muss riesig sein.", None),
    ("messen", "Dafür braucht man aber die genaue Entfernung. Und genau die ist oft unsicher.", None),
    ("messen", "Deshalb schwanken die Größen dieser Riesen so stark.", "Deshalb schwanken die Grössen dieser Riesen so stark."),
    ("duenn", "Und noch etwas ist verrückt: Diese Riesen sind unglaublich dünn.", None),
    ("duenn", "Ihr Gas ist im Mittel über hunderttausendmal weniger dicht als die Luft, die du gerade atmest.",
              "Ihr Gas ist im Mittel über 100'000-mal weniger dicht als die Luft, die du gerade atmest."),
    ("duenn", "Eher eine riesige, glühende Gaswolke als eine Kugel.", None),
    ("r136", "Der größte Stern ist darum auch nicht der schwerste.", None),
    ("r136", "Der schwerste bekannte Stern heißt R hundertsechsunddreißig a eins.", "Der schwerste bekannte Stern heisst R136a1."),
    ("r136", "Er hat rund zweihundertmal so viel Masse wie die Sonne. Aber er ist nur etwa vierzigmal so groß.",
             "Er hat rund 200-mal so viel Masse wie die Sonne. Aber er ist nur etwa 40-mal so gross."),
    ("r136", "Seine Oberfläche ist rund achtmal heißer als die der Sonne.", None),
    ("r136", "Dafür leuchtet er fast fünf Millionen Mal heller als die Sonne.", "Dafür leuchtet er fast 5 Millionen Mal heller als die Sonne."),
    # ---------------------------------------------------------------- Kapitel 6
    ("tod", "Je größer und schwerer ein Stern ist, desto kürzer ist sein Leben.", "Je grösser und schwerer ein Stern ist, desto kürzer ist sein Leben."),
    ("tod", "Unsere Sonne leuchtet insgesamt rund zehn Milliarden Jahre.", "Unsere Sonne leuchtet insgesamt rund 10 Milliarden Jahre."),
    ("tod", "Die Riesen verbrauchen ihren Brennstoff in wenigen Millionen Jahren.", None),
    ("explosion", "Dann explodieren sie als Supernova. Für kurze Zeit heller als eine ganze Galaxie.", None),
    ("explosion", "Zurück bleibt ein Neutronenstern. Oder ein Schwarzes Loch.", None),
    ("explosion", "Und noch etwas: Das Kalzium in deinen Knochen und das Eisen in deinem Blut sind in Sternen entstanden.", None),
    ("explosion", "Du bist also buchstäblich aus Sternenstaub gemacht.", None),
    ("sonnende", "Und unsere Sonne? In etwa fünf Milliarden Jahren bläht sie sich zu einem Roten Riesen auf.", None),
    ("sonnende", "Sie wird dann wohl Merkur und Venus verschlucken. Vielleicht sogar die Erde.", None),
    ("sonnende", "Für eine Supernova ist sie aber zu leicht. Sie endet ruhig, als Weißer Zwerg.", "Für eine Supernova ist sie aber zu leicht. Sie endet ruhig, als Weisser Zwerg."),
    # ---------------------------------------------------------------- Fazit
    ("fazit", "Vom Neutronenstern, so groß wie eine Stadt, bis zum Riesen hinter der Saturnbahn.", None),
    ("fazit", "Und unsere Sonne liegt irgendwo dazwischen. Ein ganz normaler Stern. Aber unser Stern.", None),
    ("fazit", "Welcher Stern hat dich am meisten überrascht? Schreib es in die Kommentare.", None),
    ("ende", "Und was passiert, wenn du in ein Schwarzes Loch fällst, das so ein Riese hinterlässt? Das siehst du in diesem Video.", None),
    ("ende", "Abonniere astroox, damit du keinen Weltall-Fakt verpasst. Bis zum nächsten Mal.", None),
]


PAUSES = {
    "Ein Flugzeug bräuchte über 1000 Jahre dafür.": 1.2,
    "Und jetzt: der grösste Stern, den wir kennen.": 1.5,
    "Die Farbe verrät die Temperatur. Und ein kühler Stern, der trotzdem extrem hell leuchtet, muss riesig sein.": 1.0,
    "Sie wird dann wohl Merkur und Venus verschlucken. Vielleicht sogar die Erde.": 1.2,
    "Selbst im besten Teleskop sind fast alle Sterne nur winzige Lichtpunkte.": 0.8,
    "Und trotzdem ist sie, verglichen mit den grössten Sternen, kaum mehr als ein Staubkorn.": 1.0,
    "Für uns ist sie riesig. Aber jetzt beginnt die Leiter.": 1.2,
    "Klingt gewaltig? Das war erst der Anfang.": 1.0,
    "Antares, das Herz des Skorpions, ist rund 680-mal so gross wie die Sonne.": 1.4,
    "Und Beteigeuze, die rote Schulter des Orion, ist etwa 750-mal so gross.": 1.0,
    "Dann wäre sie wochenlang sogar am Taghimmel zu sehen.": 0.8,
    "Er ist etwa 1400-mal so gross wie die Sonne.": 1.2,
    "Vielleicht ein Zeichen, dass er bald explodiert.": 0.8,
    "Nach heutigen Schätzungen ist er etwa 2150-mal so gross wie die Sonne.": 2.0,
    "Daneben ist unsere Sonne nicht einmal ein Pixel.": 2.0,
    "Zurück bleibt ein Neutronenstern. Oder ein Schwarzes Loch.": 1.0,
    "Du bist also buchstäblich aus Sternenstaub gemacht.": 1.5,
    "Deshalb schwanken die Grössen dieser Riesen so stark.": 1.2,
    "Seine Grösse ist sehr unsicher. Die nächste Messung könnte alles ändern.": 0.8,
    "Für eine Supernova ist sie aber zu leicht. Sie endet ruhig, als Weisser Zwerg.": 1.2,
    "Vom Neutronenstern, so gross wie eine Stadt, bis zum Riesen hinter der Saturnbahn.": 1.5,
}


def _oxi(scene, text, shown=None):
    """Oxi's interjection as the last line of a scene (keeps the line numbers the scenes use)"""
    i = max(j for j, l in enumerate(LINES) if l[0] == scene)
    LINES.insert(i + 1, (scene, text, shown, "oxi"))
_oxi('neutron', 'So klein und so schwer? Ein echtes Mini-Monster!')
_oxi('zwerge', 'Proxima ist ja ein richtiger Winzling!')
_oxi('leiter1', 'Ein Planet um Pollux? Den will ich besuchen!')
_oxi('antares', 'Unsere Sonne ist jetzt nur noch ein Krümel!')
_oxi('dimming', 'Huch! Hat da jemand das Licht gedimmt?')
_oxi('uyscuti', 'Geschrumpft? Hoppla!')
_oxi('vycma', 'Sechs Stunden für eine Runde? Mir wird schwindlig!')
_oxi('stephenson', 'Nicht mal ein Pixel? Arme Sonne!')
_oxi('duenn', 'Ein Riese aus fast nichts? Wie Zuckerwatte!')
_oxi('explosion', 'Ich bin aus Sternenstaub? Darum funkle ich so!')
_oxi('fazit', 'Ich bleib bei unserer Sonne!')


def shown(spoken, sh):
    return sh if sh is not None else spoken.replace("ß", "ss")


if __name__ == "__main__":
    w = sum(len(shown(s, h).split()) for _, s, h, *_ in LINES)
    print(len(LINES), "lines", w, "words", "≈", round(w / 2.85 / 60, 1), "min speech")
