# Langes Video 5: Was wäre, wenn du in Jupiter fällst?
# (scene, spoken text with ß, shown caption or None = spoken with ß -> ss)

CHAPTERS = [
    ("hook",     None,                        "Einstieg"),
    ("eintritt", "Der Aufprall",              "Der Aufprall"),
    ("wolken",   "Wolken aus Eis",            "Wolken aus Eis"),
    ("stink",    "Gewitter aus der Tiefe",    "Gewitter aus der Tiefe"),
    ("galileo",  "58 Minuten",                "58 Minuten"),
    ("meer",     "Ein Meer ohne Ufer",        "Ein Meer ohne Ufer"),
    ("metall",   "Ein Meer aus Metall",       "Ein Meer aus Metall"),
    ("kern",     "Der verschwommene Kern",    "Der verschwommene Kern"),
    ("fazit",    None,                        "Die Antwort"),
]

LINES = [
    # ---------------------------------------------------------------- Einstieg
    ("hook", "Jupiter hat keine Oberfläche. Nirgends.", None),
    ("hook", "Kein Fels, kein Strand, keine Stelle zum Stehen. Und trotzdem springst du jetzt hinein.", None),
    ("hook", "Irgendwo tief drin muss doch ein Boden sein. Oder?", None),
    ("teaser", "Du stürzt durch Wolken aus Eis, durch Blitze, durch ein Meer, das zu Metall wird.", None),
    ("teaser", "Eine echte Raumsonde hat diesen Sturz gewagt. Nach achtundfünfzig Minuten war sie verstummt.", "Eine echte Raumsonde hat diesen Sturz gewagt. Nach 58 Minuten war sie verstummt."),
    ("teaser", "Und ganz am Ende wartet eine Frage: Kommst du jemals unten an?", None),
    ("teaser", "Die Antwort hat sogar Forscher überrascht.", None),
    ("teaser", "Wir finden es heraus. Schicht für Schicht. Spring!", None),
    # ---------------------------------------------------------------- Kapitel 1
    ("eintritt", "Stell dir vor, du fällst aus weiter Ferne auf Jupiter zu. Er zieht dich immer schneller an.", None),
    ("eintritt", "Wenn du auf seine Luft triffst, bist du fast sechzig Kilometer schnell. Pro Sekunde!", "Wenn du auf seine Luft triffst, bist du fast 60 Kilometer schnell. Pro Sekunde!"),
    ("eintritt", "Damit wärst du in knapp vier Sekunden von Zürich in Genf.", "Damit wärst du in knapp 4 Sekunden von Zürich in Genf."),
    ("eintritt", "Verfehlen kannst du ihn nicht. Jupiter ist so groß, dass über tausend Erden hineinpassen würden.", "Verfehlen kannst du ihn nicht. Jupiter ist so gross, dass über 1000 Erden hineinpassen würden."),
    ("feuer", "Die Luft vor dir wird zusammengepresst und glüht. Du wirst zu einer riesigen Sternschnuppe.", None),
    ("feuer", "Eine echte Sonde hat genau das erlebt: Galileo. Sie traf mit rund siebenundvierzig Kilometern pro Sekunde auf. Wir treffen sie gleich wieder.", "Eine echte Sonde hat genau das erlebt: Galileo. Sie traf mit rund 47 Kilometern pro Sekunde auf. Wir treffen sie gleich wieder."),
    ("feuer", "Vor ihrem Hitzeschild glühte es mit sechzehntausend Grad. Fast dreimal so heiß wie die Oberfläche der Sonne.", "Vor ihrem Hitzeschild glühte es mit 16'000 Grad. Fast 3-mal so heiss wie die Oberfläche der Sonne."),
    ("feuer", "Beim Abbremsen drückte es sie mit dem zweihundertachtundzwanzigfachen ihres Gewichts.", "Beim Abbremsen drückte es sie mit dem 228-fachen ihres Gewichts."),
    ("feuer", "Ein Mensch wäre dabei so schwer wie drei Elefanten. Darum fällst du in einer extrem starken Kapsel. Doch wie lange hält sie? Fallschirm auf!", "Ein Mensch wäre dabei so schwer wie 3 Elefanten. Darum fällst du in einer extrem starken Kapsel. Doch wie lange hält sie? Fallschirm auf!"),
    # ---------------------------------------------------------------- Kapitel 2
    ("wolken", "Unter dir liegt ein endloses Meer aus weißen und braunen Streifen.", "Unter dir liegt ein endloses Meer aus weissen und braunen Streifen."),
    ("wolken", "Die oberste Wolkenschicht ist wohl aus Ammoniakeis. Ammoniak kennst du als stechenden Geruch aus manchen Putzmitteln.", None),
    ("wolken", "Hier oben ist es eiskalt: rund minus hundertacht Grad.", "Hier oben ist es eiskalt: rund -108 Grad."),
    ("wolken", "Und es stürmt. Mit bis zu fünfhundertvierzig Kilometern pro Stunde. Schneller als ein Formel-eins-Wagen.", "Und es stürmt. Mit bis zu 540 Kilometern pro Stunde. Schneller als ein Formel-1-Wagen."),
    ("fleck", "Weit hinten dreht sich der Große Rote Fleck. Ein Wirbelsturm, größer als die ganze Erde.", "Weit hinten dreht sich der Grosse Rote Fleck. Ein Wirbelsturm, grösser als die ganze Erde."),
    ("fleck", "Und du wirst schwerer. Jupiter zieht mehr als doppelt so stark an dir wie die Erde.", None),
    ("fleck", "Ein Rucksack mit zehn Kilo fühlt sich hier an wie über zwanzig.", "Ein Rucksack mit 10 Kilo fühlt sich hier an wie über 20."),
    ("fleck", "Du sinkst tiefer. Und plötzlich fängt es an zu stinken.", None),
    # ---------------------------------------------------------------- Kapitel 3
    ("stink", "Die nächste Wolkenschicht besteht wohl aus Ammonium-Hydrogen-Sulfid.", "Die nächste Wolkenschicht besteht wohl aus Ammoniumhydrogensulfid."),
    ("stink", "Klingt kompliziert. Aber den Stoff gibt es auch bei uns: in Stinkbomben.", None),
    ("stink", "Dann wird es dunkler. Und wärmer. Unter dir türmen sich Wolken aus Wasser.", None),
    ("blitze", "Hier wachsen Gewittertürme über hundert Kilometer hoch. Auf der Erde ist meist bei rund zehn Schluss.", "Hier wachsen Gewittertürme über 100 Kilometer hoch. Auf der Erde ist meist bei rund 10 Schluss."),
    ("blitze", "Das sind mehr als elf Mount Everests übereinander.", "Das sind mehr als 11 Mount Everests übereinander."),
    ("blitze", "Und dann blitzt es. Die Juno-Sonde hat gemessen: Manche Blitze sind über hundertmal stärker als auf der Erde.", "Und dann blitzt es. Die Juno-Sonde hat gemessen: Manche Blitze sind über 100-mal stärker als auf der Erde."),
    ("blitze", "Bis hierhin kennen wir Jupiter ziemlich gut. Denn genau hier ist schon einmal etwas hindurchgefallen.", None),
    # ---------------------------------------------------------------- Kapitel 4
    ("galileo", "Am siebten Dezember neunzehnhundertfünfundneunzig hängt die Galileo-Sonde an ihrem Fallschirm.", "Am 7. Dezember 1995 hängt die Galileo-Sonde an ihrem Fallschirm."),
    ("galileo", "Sie wiegt dreihundertsiebenunddreißig Kilo, so viel wie vier Erwachsene zusammen.", "Sie wiegt 337 Kilo, so viel wie 4 Erwachsene zusammen."),
    ("galileo", "Sie misst Wind, Wärme und Druck und funkt alles zu ihrem Mutterschiff.", None),
    ("galileo", "Das Mutterschiff fliegt hoch über ihr vorbei und hört ihr zu, wie ein Freund am Telefon.", None),
    ("galileo", "Achtundfünfzig Minuten lang. Dann bricht der Funk ab.", "58 Minuten lang. Dann bricht der Funk ab."),
    ("funk", "Bis dahin ist sie rund hundertachtzig Kilometer tief gesunken.", "Bis dahin ist sie rund 180 Kilometer tief gesunken."),
    ("funk", "Der Druck ist dreiundzwanzigmal so hoch wie bei uns. So stark drückt das Meer in rund zweihundertzwanzig Metern Tiefe.", "Der Druck ist 23-mal so hoch wie bei uns. So stark drückt das Meer in rund 220 Metern Tiefe."),
    ("funk", "Danach sinkt sie stumm weiter. Irgendwann schmilzt sie und verdampft.", None),
    ("funk", "Ab hier sind wir allein. Was jetzt kommt, kennen Forscher nur aus Messungen von außen und aus Experimenten.", "Ab hier sind wir allein. Was jetzt kommt, kennen Forscher nur aus Messungen von aussen und aus Experimenten."),
    # ---------------------------------------------------------------- Kapitel 5
    ("meer", "Du sinkst weiter, Hunderte Kilometer. Bald ist es heißer als in einem Pizzaofen mit vierhundert Grad.", "Du sinkst weiter, Hunderte Kilometer. Bald ist es heisser als in einem Pizzaofen mit 400 Grad."),
    ("meer", "In knapp siebenhundert Kilometern Tiefe: über tausend Grad. Und der Druck ist tausendmal so stark wie bei uns.", "In knapp 700 Kilometern Tiefe: über 1000 Grad. Und der Druck ist 1000-mal so stark wie bei uns."),
    ("meer", "So einen Druck gibt es auf der Erde nur ganz unten im Marianengraben, der tiefsten Stelle des Meeres.", None),
    ("meer", "Und die Luft um dich wird immer dichter. Sie fühlt sich bald an wie eine Flüssigkeit.", None),
    ("ufer", "Irgendwo, weit über tausend Kilometer tief, ist aus dem Gas ein Meer aus flüssigem Wasserstoff geworden.", "Irgendwo, weit über 1000 Kilometer tief, ist aus dem Gas ein Meer aus flüssigem Wasserstoff geworden."),
    ("ufer", "Aber dieses Meer hat keine Oberfläche. Keine Welle, keinen Strand.", None),
    ("ufer", "Das Gas wird einfach immer dichter, bis es flüssig ist. Wie Nebel, der so dick wird, dass du plötzlich schwimmst.", None),
    ("ufer", "Du merkst nicht einmal, wann du eingetaucht bist. Und tief unter dir passiert etwas, das es auf der Erde nirgends gibt.", None),
    # ---------------------------------------------------------------- Kapitel 6
    ("metall", "Der Druck steigt auf rund zwei Millionen Mal den Luftdruck auf der Erde.", "Der Druck steigt auf rund 2 Millionen Mal den Luftdruck auf der Erde."),
    ("metall", "Das sind zweitausend Tonnen auf jedem Quadratzentimeter. Wie Hunderte Elefanten auf deinem Daumennagel.", "Das sind 2000 Tonnen auf jedem Quadratzentimeter. Wie Hunderte Elefanten auf deinem Daumennagel."),
    ("metall", "Bei acht- bis zehntausend Grad passiert etwas Verrücktes: Der Wasserstoff wird zu Metall.", "Bei 8000 bis 10'000 Grad passiert etwas Verrücktes: Der Wasserstoff wird zu Metall."),
    ("metall", "Zu einem flüssigen Metall, ähnlich wie Quecksilber, das Strom leitet.", None),
    ("magnet", "Und dieses Metallmeer ist ständig in Bewegung. Jupiter dreht sich in nicht einmal zehn Stunden einmal um sich selbst.", "Und dieses Metallmeer ist ständig in Bewegung. Jupiter dreht sich in nicht einmal 10 Stunden einmal um sich selbst."),
    ("magnet", "Das wirbelnde Metall wirkt wie ein riesiger Dynamo, wie an einem Fahrrad.", None),
    ("magnet", "Es erzeugt ein Magnetfeld, sechzehn- bis vierundfünfzigmal so stark wie das der Erde.", "Es erzeugt ein Magnetfeld, 16- bis 54-mal so stark wie das der Erde."),
    ("magnet", "Es fängt so viel Strahlung ein, dass Juno ihre Elektronik in einem Tresor aus Titan schützen muss.", None),
    ("magnet", "Wir sind jetzt tief im Metallmeer. Und vor uns liegt das größte Rätsel.", "Wir sind jetzt tief im Metallmeer. Und vor uns liegt das grösste Rätsel."),
    # ---------------------------------------------------------------- Kapitel 7
    ("kern", "Lange dachten Forscher: Ganz innen liegt ein fester Kern aus Gestein und Eis. Eine Kugel, vielleicht größer als die Erde.", "Lange dachten Forscher: Ganz innen liegt ein fester Kern aus Gestein und Eis. Eine Kugel, vielleicht grösser als die Erde."),
    ("kern", "Dort wärst du endlich gelandet.", None),
    ("kern", "Dann kam die Juno-Sonde. Ab zweitausendsechzehn vermaß sie Jupiters Schwerkraft ganz genau.", "Dann kam die Juno-Sonde. Ab 2016 vermass sie Jupiters Schwerkraft ganz genau."),
    ("kern", "Das Ergebnis überraschte alle: Der Kern hat keinen klaren Rand.", None),
    ("brei", "Gestein und Eis sind mit dem Wasserstoff vermischt. Wie Zucker im Tee, den niemand richtig umgerührt hat.", None),
    ("brei", "Dieser verschwommene Kern reicht vielleicht bis zur Hälfte des Weges nach außen.", "Dieser verschwommene Kern reicht vielleicht bis zur Hälfte des Weges nach aussen."),
    ("brei", "Im Zentrum ist es wohl rund zwanzigtausend Grad heiß. Mehr als dreimal so heiß wie die Oberfläche der Sonne.", "Im Zentrum ist es wohl rund 20'000 Grad heiss. Mehr als 3-mal so heiss wie die Oberfläche der Sonne."),
    ("brei", "Und der Druck ist rund vierzigtausendmal so groß wie am Grund des Pazifiks.", "Und der Druck ist rund 40'000-mal so gross wie am Grund des Pazifiks."),
    ("brei", "Warum ist der Kern so verschwommen? Vielleicht hat ihn vor Milliarden Jahren ein riesiger Brocken getroffen und durchgerührt.", None),
    # ---------------------------------------------------------------- Fazit
    ("fazit", "Also: Kommst du jemals unten an?", None),
    ("fazit", "Nein. Es gibt kein Unten. Es wird nur immer heißer, immer dichter, immer enger.", "Nein. Es gibt kein Unten. Es wird nur immer heisser, immer dichter, immer enger."),
    ("fazit", "Lange bevor du den Kern erreichst, wärst du zerdrückt, geschmolzen und verdampft. Auch mit der stärksten Kapsel.", None),
    ("fazit", "Deine Atome würden sich mit dem Wasserstoff vermischen. Du würdest ein Teil von Jupiter.", None),
    ("fazit", "Jupiter würde nicht einmal merken, dass du da warst. Für ihn bist du nur eine winzige Sternschnuppe mehr.", None),
    ("echt", "Genau das ist auch mit Galileo passiert. Und zwar nicht nur mit der kleinen Sonde.", None),
    ("echt", "Zweitausenddrei lenkte die NASA auch das Mutterschiff absichtlich in Jupiter hinein.", "2003 lenkte die NASA auch das Mutterschiff absichtlich in Jupiter hinein."),
    ("echt", "Sie wollte den Mond Europa schützen. Unter seinem Eis liegt vielleicht ein Ozean, und keine Bakterie von der Erde sollte jemals dorthin gelangen.", None),
    ("frage", "Würdest du in der Kapsel mitfallen? Schreib es in die Kommentare.", None),
    ("ende", "Und was passiert, wenn unser Mond heute Nacht verschwindet? Das Video dazu findest du hier. Abonniere, damit du nichts verpasst.", None),
]

PAUSES = {
    "Jupiter hat keine Oberfläche. Nirgends.": 1.0,
    "Irgendwo tief drin muss doch ein Boden sein. Oder?": 0.8,
    "Wir finden es heraus. Schicht für Schicht. Spring!": 1.0,
    "Wenn du auf seine Luft triffst, bist du fast 60 Kilometer schnell. Pro Sekunde!": 0.6,
    "Ein Mensch wäre dabei so schwer wie 3 Elefanten. Darum fällst du in einer extrem starken Kapsel. Doch wie lange hält sie? Fallschirm auf!": 0.8,
    "Du sinkst tiefer. Und plötzlich fängt es an zu stinken.": 0.6,
    "Klingt kompliziert. Aber den Stoff gibt es auch bei uns: in Stinkbomben.": 0.6,
    "58 Minuten lang. Dann bricht der Funk ab.": 1.4,
    "Danach sinkt sie stumm weiter. Irgendwann schmilzt sie und verdampft.": 0.8,
    "Aber dieses Meer hat keine Oberfläche. Keine Welle, keinen Strand.": 0.6,
    "Bei 8000 bis 10'000 Grad passiert etwas Verrücktes: Der Wasserstoff wird zu Metall.": 0.8,
    "Dort wärst du endlich gelandet.": 0.8,
    "Das Ergebnis überraschte alle: Der Kern hat keinen klaren Rand.": 0.8,
    "Also: Kommst du jemals unten an?": 1.0,
    "Nein. Es gibt kein Unten. Es wird nur immer heisser, immer dichter, immer enger.": 0.8,
    "Würdest du in der Kapsel mitfallen? Schreib es in die Kommentare.": 1.0,
}


def _oxi(scene, text, shown=None):
    """Oxi's interjection as the last line of a scene (keeps the line numbers the scenes use)"""
    i = max(j for j, l in enumerate(LINES) if l[0] == scene)
    LINES.insert(i + 1, (scene, text, shown, "oxi"))
_oxi("hook", "Moment mal! Ich hab keinen Fallschirm!")
_oxi("feuer", "Drei Elefanten? Auf mir drauf?!", "3 Elefanten? Auf mir drauf?!")
_oxi("wolken", "Brrr! Wer hat die Heizung abgedreht?")
_oxi("stink", "Iiih! Wer war das?!")
_oxi("blitze", "Ich will sofort nach Hause!")
_oxi("funk", "Tschüss, kleine Sonde!")
_oxi("ufer", "Wo ist hier der Bademeister?")
_oxi("metall", "Wasserstoff aus Metall? Echt jetzt?!")
_oxi("brei", "Also gibt es gar keinen Boden?!")
_oxi("echt", "Mach's gut, Galileo!")


def shown(spoken, sh):
    return sh if sh is not None else spoken.replace("ß", "ss")
