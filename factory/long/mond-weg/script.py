# Langes Video 4: Was wäre, wenn der Mond heute Nacht verschwindet?
# (scene, spoken text with ß, shown caption or None = spoken with ß -> ss)

CHAPTERS = [
    ("hook",       None,                           "Einstieg"),
    ("nacht",      "Die erste Nacht",              "Die erste Nacht"),
    ("meer",       "Das Meer sackt zusammen",      "Das Meer sackt zusammen"),
    ("tiere",      "Jäger im Dunkeln",             "Jäger im Dunkeln"),
    ("finsternis", "Nie mehr Sonnenfinsternis",    "Nie mehr Sonnenfinsternis"),
    ("bremse",     "Als der Tag 6 Stunden hatte",  "Als der Tag 6 Stunden hatte"),
    ("achse",      "Die Erde kippt",               "Die Erde kippt"),
    ("wendung",    "Die Wendung",                  "Die Wendung"),
    ("fazit",      None,                           "Fazit: Der Mond haut wirklich ab"),
]

LINES = [
    # ---------------------------------------------------------------- Einstieg
    ("hook", "Du schaust zum Vollmond. Du blinzelst. Und er ist weg.", None),
    ("hook", "Kein Knall. Keine Trümmer. Nur ein leerer Himmel.", None),
    ("hook", "Klingt harmlos? Aber er ist die Hand, die unsere Erde ruhig hält.", None),
    ("teaser", "Ohne ihn könnte unser ganzer Planet ins Kippen geraten.", None),
    ("teaser", "So weit, dass die Sonne fast senkrecht über dem Nordpol steht.", None),
    ("teaser", "Hat das Leben auf der Erde dann überhaupt noch eine Chance?", None),
    ("teaser", "Um das herauszufinden, reisen wir Millionen Jahre in die Zukunft. Los geht es heute Nacht.", None),
    # ---------------------------------------------------------------- Kapitel 1
    ("nacht", "Es wird dunkel. Richtig dunkel.", None),
    ("nacht", "Mondlicht braucht nur eins Komma drei Sekunden bis zu uns. Fast im selben Moment ist es weg.", "Mondlicht braucht nur 1,3 Sekunden bis zu uns. Fast im selben Moment ist es weg."),
    ("nacht", "Eine klare Vollmondnacht ist rund hundertmal heller als eine Nacht ohne Mond.", "Eine klare Vollmondnacht ist rund 100-mal heller als eine Nacht ohne Mond."),
    ("nacht", "Eben hattest du auf dem Feldweg noch einen Schatten. Jetzt siehst du kaum den Weg.", None),
    ("sterne", "Aber schau nach oben! Tausende Sterne tauchen auf.", None),
    ("sterne", "Der Vollmond hat sie bisher überstrahlt, wie ein Scheinwerfer ein Glühwürmchen.", None),
    ("sterne", "Der hellste Punkt der Nacht ist jetzt oft die Venus. Und sie ist fast zweitausendmal schwächer als der Vollmond.", "Der hellste Punkt der Nacht ist jetzt oft die Venus. Und sie ist fast 2000-mal schwächer als der Vollmond."),
    ("sterne", "Für Sternengucker ist das ein Traum. Aber am Meer läuft gerade etwas gewaltig schief.", None),
    # ---------------------------------------------------------------- Kapitel 2
    ("meer", "Stell dir Ferien am Meer vor: Am Morgen ist das Wasser weit weg. Am Nachmittag leckt es an deinem Badetuch.", None),
    ("meer", "Das macht vor allem der Mond. Seine Schwerkraft zieht das Meer zu zwei flachen Wasserbergen.", None),
    ("meer", "Die Erde dreht sich unter ihnen hindurch. Darum gibt es meist zweimal am Tag Flut.", None),
    ("meer", "Ohne Mond sacken die Berge zusammen. Aber nicht ganz!", None),
    ("meer", "Denn auch die Sonne zieht am Meer. Darum bleibt rund ein Drittel der Flut.", None),
    ("michel", "Am Mont-Saint-Michel in Frankreich steigt das Meer um bis zu fünfzehn Meter. So hoch wie ein Haus mit fünf Stockwerken.", "Am Mont-Saint-Michel in Frankreich steigt das Meer um bis zu 15 Meter. So hoch wie ein Haus mit 5 Stockwerken."),
    ("michel", "Ohne Mond blieben davon, grob gerechnet, noch fünf.", "Ohne Mond blieben davon, grob gerechnet, noch 5."),
    ("watt", "Und genau zwischen Ebbe und Flut leben Muscheln, Krebse und Seesterne.", None),
    ("watt", "Für sie ist die Flut ein Lieferdienst: Sie bringt frisches Wasser und Futter.", None),
    ("watt", "Schrumpft sie, schrumpft ihr Zuhause. Und die Vögel finden dort deutlich weniger zu fressen.", None),
    ("watt", "An Land dagegen freut sich jemand über die Dunkelheit. Jemand mit sehr großen Zähnen.", "An Land dagegen freut sich jemand über die Dunkelheit. Jemand mit sehr grossen Zähnen."),
    # ---------------------------------------------------------------- Kapitel 3
    ("tiere", "Löwen jagen am besten, wenn es dunkel ist.", None),
    ("tiere", "Forscher haben in Tansania vierhundertfünfzig Löwenangriffe auf Menschen untersucht.", "Forscher haben in Tansania 450 Löwenangriffe auf Menschen untersucht."),
    ("tiere", "In den zehn Tagen nach Vollmond ist die Gefahr am Abend zwei- bis viermal so groß wie in den zehn Tagen davor.", "In den 10 Tagen nach Vollmond ist die Gefahr am Abend 2- bis 4-mal so gross wie in den 10 Tagen davor."),
    ("tiere", "Denn nach Vollmond geht der Mond jeden Abend später auf. Die Sonne ist weg, der Mond noch nicht da: stockdunkel.", None),
    ("tiere", "Ohne Mond wäre jeder Abend so dunkel.", None),
    ("korallen", "Anderen Tieren fehlt der Mond als Wecker.", None),
    ("korallen", "Viele Korallen geben ihre Eier nur in wenigen Nächten im Jahr ab. Kurz nach Vollmond, alle zusammen.", None),
    ("korallen", "Ohne Mond könnten sie aus dem Takt geraten. Wie bei einer Party, zu der jeder an einem anderen Tag kommt.", None),
    ("korallen", "Und dann fehlt noch etwas. Mitten am Tag. Es dauert nur Minuten, und Menschen reisen dafür um die halbe Welt.", None),
    # ---------------------------------------------------------------- Kapitel 4
    ("finsternis", "Die totale Sonnenfinsternis. Ohne Mond gibt es sie nie wieder.", None),
    ("finsternis", "Dabei ist sie ein unglaublicher Zufall.", None),
    ("finsternis", "Die Sonne ist rund vierhundertmal so breit wie der Mond. Aber sie ist auch rund vierhundertmal so weit weg.", "Die Sonne ist rund 400-mal so breit wie der Mond. Aber sie ist auch rund 400-mal so weit weg."),
    ("finsternis", "Darum sehen beide am Himmel fast gleich groß aus. So groß wie eine Erbse an deinem ausgestreckten Arm.", "Darum sehen beide am Himmel fast gleich gross aus. So gross wie eine Erbse an deinem ausgestreckten Arm."),
    ("cadiz", "Am zweiten August zweitausendsiebenundzwanzig soll es in Cádiz in Spanien fast drei Minuten lang dunkel werden. Am helllichten Tag.", "Am 2. August 2027 soll es in Cádiz in Spanien fast 3 Minuten lang dunkel werden. Am helllichten Tag."),
    ("cadiz", "Verschwindet der Mond heute, fällt das aus.", None),
    ("cadiz", "Aber er nimmt noch etwas viel Größeres mit: die Bremse der Erde.", "Aber er nimmt noch etwas viel Grösseres mit: die Bremse der Erde."),
    # ---------------------------------------------------------------- Kapitel 5
    ("bremse", "Spulen wir zurück. Rund viereinhalb Milliarden Jahre.", "Spulen wir zurück. Rund 4,5 Milliarden Jahre."),
    ("bremse", "Ein Brocken, etwa so groß wie der Mars, kracht in die junge Erde. Aus den Trümmern entsteht wohl der Mond.", "Ein Brocken, etwa so gross wie der Mars, kracht in die junge Erde. Aus den Trümmern entsteht wohl der Mond."),
    ("bremse", "Danach dreht sich die Erde wie verrückt. Ein Tag dauert vielleicht nur sechs Stunden.", "Danach dreht sich die Erde wie verrückt. Ein Tag dauert vielleicht nur 6 Stunden."),
    ("muschel", "Dann beginnt der Mond zu bremsen. Die Flutberge wirken wie Bremsklötze an einem Rad.", None),
    ("muschel", "Der Beweis steckt in uralten Muscheln. Ihre Schale wuchs jeden Tag um eine feine Linie, wie ein Tagebuch.", None),
    ("muschel", "Sie verraten: Vor siebzig Millionen Jahren, bei den Dinosauriern, war der Tag eine halbe Stunde kürzer.", "Sie verraten: Vor 70 Millionen Jahren, bei den Dinosauriern, war der Tag eine halbe Stunde kürzer."),
    ("muschel", "Hätte es den Mond nie gegeben, wäre dein Tag heute wohl nur sechs bis zwölf Stunden lang.", "Hätte es den Mond nie gegeben, wäre dein Tag heute wohl nur 6 bis 12 Stunden lang."),
    ("muschel", "Verschwindet er erst jetzt, bleibt es bei vierundzwanzig. Glück gehabt! Aber jetzt wird es wirklich gefährlich.", "Verschwindet er erst jetzt, bleibt es bei 24. Glück gehabt! Aber jetzt wird es wirklich gefährlich."),
    # ---------------------------------------------------------------- Kapitel 6
    ("achse", "Die Erde steht schief. Um rund dreiundzwanzigeinhalb Grad.", "Die Erde steht schief. Um rund 23,5 Grad."),
    ("achse", "Das macht unsere Jahreszeiten. Im Sommer neigen wir uns zur Sonne, im Winter von ihr weg.", None),
    ("achse", "Heute schwankt die Achse nur um gut zwei Grad. Und schon dieses kleine Wackeln hilft mit, Eiszeiten zu starten.", "Heute schwankt die Achse nur um gut 2 Grad. Und schon dieses kleine Wackeln hilft mit, Eiszeiten zu starten."),
    ("achse", "Der Mond hält sie stabil, wie eine Hand, die einen Kreisel führt.", None),
    ("achse", "Fehlt diese Hand, bringen Jupiter und die anderen Planeten die Achse ins Wandern.", None),
    ("kipp", "Neunzehnhundertdreiundneunzig rechnen Forscher in Paris das durch. Das Ergebnis ist ein Schock.", "1993 rechnen Forscher in Paris das durch. Das Ergebnis ist ein Schock."),
    ("kipp", "Ohne Mond könnte die Achse irgendwo zwischen null und fünfundachtzig Grad landen.", "Ohne Mond könnte die Achse irgendwo zwischen 0 und 85 Grad landen."),
    ("kipp", "Bei null Grad gäbe es keine Jahreszeiten mehr.", "Bei 0 Grad gäbe es keine Jahreszeiten mehr."),
    ("kipp", "Bei fünfundachtzig Grad läge die Erde auf der Seite, wie ein umgefallener Kreisel.", "Bei 85 Grad läge die Erde auf der Seite, wie ein umgefallener Kreisel."),
    ("kipp", "In Zürich wäre es dann im Sommer drei Monate lang Tag. Und im Winter drei Monate lang Nacht.", "In Zürich wäre es dann im Sommer 3 Monate lang Tag. Und im Winter 3 Monate lang Nacht."),
    ("mars", "Dass Planeten so taumeln können, zeigt der Mars. Er hat nur zwei winzige Monde.", "Dass Planeten so taumeln können, zeigt der Mars. Er hat nur 2 winzige Monde."),
    ("mars", "Seine Achse kann zwischen null und sechzig Grad schwanken.", "Seine Achse kann zwischen 0 und 60 Grad schwanken."),
    ("mars", "Lange schien darum klar: ohne großen Mond kein höheres Leben. War es das also mit uns?", "Lange schien darum klar: ohne grossen Mond kein höheres Leben. War es das also mit uns?"),
    # ---------------------------------------------------------------- Kapitel 7
    ("wendung", "Zweitausendelf rechnet ein Team in den USA nochmals nach. Mit besseren Computern und über viel längere Zeit.", "2011 rechnet ein Team in den USA nochmals nach. Mit besseren Computern und über viel längere Zeit."),
    ("wendung", "Die Forscher nehmen der Erde den Mond weg und warten.", None),
    ("wendung", "Eine halbe Milliarde Jahre später ist die Achse gewandert. Aber sie ist nicht umgefallen!", None),
    ("wendung", "In ihren Rechnungen schwankt sie nur um etwa zehn bis zwanzig Grad.", "In ihren Rechnungen schwankt sie nur um etwa 10 bis 20 Grad."),
    ("wendung", "Ganz ausgeschlossen ist das große Kippen nicht. Aber es wäre eher wie bei einem Öltanker als bei einem Kreisel: Er dreht nur ganz langsam ab.", "Ganz ausgeschlossen ist das grosse Kippen nicht. Aber es wäre eher wie bei einem Öltanker als bei einem Kreisel: Er dreht nur ganz langsam ab."),
    ("zehn", "Harmlos ist das trotzdem nicht. Schon bei zehn Grad mehr hätte Göteborg in Schweden Mitternachtssonne.", "Harmlos ist das trotzdem nicht. Schon bei 10 Grad mehr hätte Göteborg in Schweden Mitternachtssonne."),
    ("zehn", "Und im Winter Tage, an denen die Sonne gar nicht aufgeht.", None),
    ("zehn", "Wälder, Wüsten und Eis würden wandern.", None),
    ("zehn", "Aber sie hätten Millionen Jahre Zeit dafür. Nur: Ganz erfunden ist unsere Geschichte nicht.", None),
    # ---------------------------------------------------------------- Fazit
    ("fazit", "Hat das Leben ohne Mond also eine Chance? Ja! Sogar eine gute.", None),
    ("fazit", "Es wäre nur ein anderes Leben. Mit dunklen Nächten, kleinen Fluten und anderen Jahreszeiten.", None),
    ("echt", "Und jetzt kommt das Verrückte: Der Mond haut wirklich ab. Genau jetzt, während du zuschaust.", None),
    ("echt", "Jedes Jahr um drei Komma acht Zentimeter. Etwa so schnell, wie deine Fingernägel wachsen.", "Jedes Jahr um 3,8 Zentimeter. Etwa so schnell, wie deine Fingernägel wachsen."),
    ("echt", "Das messen Forscher mit Lasern. Sie zielen auf Spiegel, die Astronauten dort aufgestellt haben.", None),
    ("echt", "Seit der ersten Mondlandung sind schon über zwei Meter zusammengekommen.", "Seit der ersten Mondlandung sind schon über 2 Meter zusammengekommen."),
    ("echt", "Ganz verlieren werden wir ihn aber wohl nie. Vorher bläht sich die Sonne auf und verschluckt vielleicht beide.", None),
    ("frage", "Was würdest du ohne Mond am meisten vermissen? Schreib es in die Kommentare.", None),
    ("ende", "Am dritten Januar kommt mein nächstes langes Video: Was passiert, wenn du in ein Schwarzes Loch fällst? Abonniere, damit du es nicht verpasst.", "Am 3. Januar kommt mein nächstes langes Video: Was passiert, wenn du in ein Schwarzes Loch fällst? Abonniere, damit du es nicht verpasst."),
]

PAUSES = {
    "Du schaust zum Vollmond. Du blinzelst. Und er ist weg.": 1.2,
    "Kein Knall. Keine Trümmer. Nur ein leerer Himmel.": 0.6,
    "Hat das Leben auf der Erde dann überhaupt noch eine Chance?": 0.8,
    "Es wird dunkel. Richtig dunkel.": 0.8,
    "Aber schau nach oben! Tausende Sterne tauchen auf.": 0.8,
    "Ohne Mond sacken die Berge zusammen. Aber nicht ganz!": 0.8,
    "Ohne Mond blieben davon, grob gerechnet, noch 5.": 0.8,
    "Ohne Mond wäre jeder Abend so dunkel.": 0.8,
    "Dabei ist sie ein unglaublicher Zufall.": 0.4,
    "Verschwindet der Mond heute, fällt das aus.": 0.6,
    "Danach dreht sich die Erde wie verrückt. Ein Tag dauert vielleicht nur 6 Stunden.": 0.6,
    "Die Erde steht schief. Um rund 23,5 Grad.": 0.6,
    "Ohne Mond könnte die Achse irgendwo zwischen 0 und 85 Grad landen.": 1.0,
    "Lange schien darum klar: ohne grossen Mond kein höheres Leben. War es das also mit uns?": 1.2,
    "Die Forscher nehmen der Erde den Mond weg und warten.": 1.4,
    "Eine halbe Milliarde Jahre später ist die Achse gewandert. Aber sie ist nicht umgefallen!": 0.8,
    "Hat das Leben ohne Mond also eine Chance? Ja! Sogar eine gute.": 0.8,
    "Was würdest du ohne Mond am meisten vermissen? Schreib es in die Kommentare.": 1.0,
}


def _oxi(scene, text, shown=None):
    """Oxi's interjection as the last line of a scene (keeps the line numbers the scenes use)"""
    i = max(j for j, l in enumerate(LINES) if l[0] == scene)
    LINES.insert(i + 1, (scene, text, shown, "oxi"))
_oxi("hook", "Hey! Wer hat den Mond geklaut?")
_oxi("nacht", "Autsch! Wer stellt hier einen Baum hin?")
_oxi("michel", "Endlich bleibt meine Sandburg stehen!")
_oxi("tiere", "Ähm, ich bleib heute lieber drin!")
_oxi("finsternis", "Der ganze Mond passt hinter eine Erbse? Verrückt!")
_oxi("bremse", "Sechs Stunden? Das reicht nicht mal zum Ausschlafen!", "6 Stunden? Das reicht nicht mal zum Ausschlafen!")
_oxi("achse", "Festhalten! Mir wird schwindlig!")
_oxi("kipp", "Drei Monate Nacht? Gute Nacht!", "3 Monate Nacht? Gute Nacht!")
_oxi("wendung", "Puh! Wir fallen doch nicht um!")
_oxi("echt", "Bleib da, Mond! Ich mag dich!")


def shown(spoken, sh):
    return sh if sh is not None else spoken.replace("ß", "ss")


if __name__ == "__main__":
    w = sum(len(shown(s, h).split()) for _, s, h, *_ in LINES)
    print(len(LINES), "lines", w, "words", "≈", round(w / 2.85 / 60, 1), "min speech")
