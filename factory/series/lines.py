# (scene key, spoken text for Piper, on-screen caption).  "{n}" after a caption word = it covers n spoken words
# (only needed for word-count matching when digits stand for several spoken words).
OUTRO = ("outro", "Welcher Fakt hat dich am meisten überrascht? Schreib mir in die Kommentare!",
         "Welcher Fakt hat dich am meisten überrascht? Schreib mir in die Kommentare!")

VIDEOS = {
"mars": [
    ("hook", "Sieben Fakten über den Mars, die dich umhauen werden.", "7 Fakten über den Mars, die dich umhauen werden."),
    ("rust", "Erstens: Der Mars ist rot, weil sein Staub voller Rost ist.", "Erstens: Der Mars ist rot, weil sein Staub voller Rost ist."),
    ("volcano", "Zweitens: Dort steht der höchste Vulkan im ganzen Sonnensystem.", "Zweitens: Dort steht der höchste Vulkan im ganzen Sonnensystem."),
    ("volcano", "Er ist über zwanzig Kilometer hoch, mehr als doppelt so hoch wie der Mount Everest.", "Er ist über 20 Kilometer hoch, mehr als doppelt so hoch wie der Mount Everest."),
    ("sunset", "Drittens: Sonnenuntergänge auf dem Mars sind blau.", "Drittens: Sonnenuntergänge auf dem Mars sind blau."),
    ("gravity", "Viertens: Die Schwerkraft ist dort viel schwächer.", "Viertens: Die Schwerkraft ist dort viel schwächer."),
    ("gravity", "Du könntest fast dreimal so hoch springen.", "Du könntest fast dreimal so hoch springen."),
    ("storm", "Fünftens: [[ ʃtˈaʊp ʃtˈʏɾmə ]] können den ganzen Planeten bedecken, manchmal monatelang.", "Fünftens: Staubstürme können den ganzen Planeten bedecken, manchmal monatelang."),
    ("sol", "Sechstens: Ein Tag auf dem Mars ist nur rund vierzig Minuten länger als bei uns.", "Sechstens: Ein Tag auf dem Mars ist nur rund 40 Minuten länger als bei uns."),
    ("phobos", "Und [[ zˈiːptəns: ]] Sein Mond [[ fˈoːbɔs ]] kommt dem Mars immer näher.", "Und siebtens: Sein Mond Phobos kommt dem Mars immer näher."),
    ("phobos", "In etwa fünfzig Millionen Jahren wird er zerbrechen.", "In etwa 50 Millionen Jahren wird er zerbrechen."),
    OUTRO,
],
"jupiter": [
    ("hook", "Sieben Fakten über Jupiter, den Riesen unter den Planeten.", "7 Fakten über Jupiter, den Riesen unter den Planeten."),
    ("size", "Erstens: In Jupiter würden über tausenddreihundert Erden passen.", "Erstens: In Jupiter würden über 1300 Erden passen."),
    ("gas", "Zweitens: Jupiter hat keinen festen Boden. Er besteht fast nur aus Gas.", "Zweitens: Jupiter hat keinen festen Boden. Er besteht fast nur aus Gas."),
    ("spot", "Drittens: Der Große Rote Fleck ist ein Sturm, breiter als die ganze Erde.", "Drittens: Der Grosse Rote Fleck ist ein Sturm, breiter als die ganze Erde."),
    ("spot", "Und er tobt schon seit fast zweihundert Jahren.", "Und er tobt schon seit fast 200 Jahren."),
    ("day", "Viertens: Ein Tag auf Jupiter dauert nicht einmal zehn Stunden.", "Viertens: Ein Tag auf Jupiter dauert nicht einmal 10 Stunden."),
    ("moons", "Fünftens: Über hundert Monde kreisen um Jupiter.", "Fünftens: Über 100 Monde kreisen um Jupiter."),
    ("ganymede", "Sechstens: Sein Mond, [[ ɡˈaːnymeːt, ]] ist größer als der Planet Merkur.", "Sechstens: Sein Mond, Ganymed, ist grösser als der Planet Merkur."),
    ("rings", "Und siebtens: Auch Jupiter hat Ringe. Sie sind nur sehr schwach.", "Und siebtens: Auch Jupiter hat Ringe. Sie sind nur sehr schwach."),
    OUTRO,
],
"sonne": [
    ("hook", "Sieben Fakten über die Sonne, die du noch nicht kennst.", "7 Fakten über die Sonne, die du noch nicht kennst."),
    ("size", "Erstens: In die Sonne würden über eine Million Erden passen.", "Erstens: In die Sonne würden über 1 Million Erden passen."),
    ("mass", "Zweitens: Sie enthält fast die gesamte Masse des Sonnensystems.", "Zweitens: Sie enthält fast die gesamte Masse des Sonnensystems."),
    ("mass", "Neunundneunzig Komma acht Prozent!", "99,8{3} Prozent!"),
    ("light", "Drittens: Ihr Licht braucht etwa acht Minuten bis zu uns.", "Drittens: Ihr Licht braucht etwa 8 Minuten bis zu uns."),
    ("light", "Du siehst die Sonne also immer, wie sie vor acht Minuten war.", "Du siehst die Sonne also immer, wie sie vor 8 Minuten war."),
    ("core", "Viertens: In ihrem Kern ist es fünfzehn Millionen Grad heiß.", "Viertens: In ihrem Kern ist es 15 Millionen Grad heiss."),
    ("photon", "Fünftens: Energie aus dem Kern braucht bis zu eine Million Jahre an die Oberfläche.", "Fünftens: Energie aus dem Kern braucht bis zu 1 Million Jahre an die Oberfläche."),
    ("loss", "Sechstens: Jede Sekunde verliert die Sonne rund vier Millionen Tonnen Masse.", "Sechstens: Jede Sekunde verliert die Sonne rund 4 Millionen Tonnen Masse."),
    ("giant", "Und siebtens: In etwa fünf Milliarden Jahren wird sie zum Roten Riesen.", "Und siebtens: In etwa 5 Milliarden Jahren wird sie zum Roten Riesen."),
    OUTRO,
],
"schwarze-loecher": [
    ("hook", "Sieben unheimliche Fakten über Schwarze Löcher.", "7 unheimliche Fakten über Schwarze Löcher."),
    ("light", "Erstens: Nicht einmal Licht kann einem Schwarzen Loch entkommen.", "Erstens: Nicht einmal Licht kann einem Schwarzen Loch entkommen."),
    ("time", "Zweitens: In seiner Nähe vergeht die Zeit langsamer.", "Zweitens: In seiner Nähe vergeht die Zeit langsamer."),
    ("spaghetti", "Drittens: Wer hineinfällt, wird in die Länge gezogen, wie eine Spaghetti.", "Drittens: Wer hineinfällt, wird in die Länge gezogen, wie eine Spaghetti."),
    ("sgr", "Viertens: Im Zentrum unserer Milchstraße sitzt ein Schwarzes Loch mit vier Millionen Sonnenmassen.", "Viertens: Im Zentrum unserer Milchstrasse sitzt ein Schwarzes Loch mit 4 Millionen Sonnenmassen."),
    ("marble", "Fünftens: Würde man die Erde zu einem Schwarzen Loch pressen, wäre sie so klein wie eine Murmel.", "Fünftens: Würde man die Erde zu einem Schwarzen Loch pressen, wäre sie so klein wie eine Murmel."),
    ("photo", "Sechstens: Das erste Foto eines Schwarzen Lochs gibt es erst seit zweitausendneunzehn.", "Sechstens: Das erste Foto eines Schwarzen Lochs gibt es erst seit 2019."),
    ("sun", "Und siebtens: Wäre die Sonne ein Schwarzes Loch, würde die Erde einfach weiter kreisen.", "Und siebtens: Wäre die Sonne ein Schwarzes Loch, würde die Erde einfach weiter kreisen."),
    ("sun", "Nur dunkel wäre es.", "Nur dunkel wäre es."),
    OUTRO,
],
}

S6 = "[[ zˈɛkstəns, ]]"
VIDEOS.update({
"saturn": [
    ("hook", "Sieben Fakten über Saturn, den schönsten Planeten.", "7 Fakten über Saturn, den schönsten Planeten."),
    ("float", "Erstens: Saturn ist leichter als Wasser.", "Erstens: Saturn ist leichter als Wasser."),
    ("float", "In einer riesigen Badewanne würde er schwimmen.", "In einer riesigen Badewanne würde er schwimmen."),
    ("rings", "Zweitens: Seine Ringe sind riesig breit, aber meist nur etwa zehn Meter dick.", "Zweitens: Seine Ringe sind riesig breit, aber meist nur etwa 10 Meter dick."),
    ("moons", "Drittens: Saturn hat fast dreihundert Monde, mehr als jeder andere Planet.", "Drittens: Saturn hat fast 300 Monde, mehr als jeder andere Planet."),
    ("hexagon", "Viertens: An seinem Nordpol tobt ein Sturm in Form eines Sechsecks.", "Viertens: An seinem Nordpol tobt ein Sturm in Form eines Sechsecks."),
    ("day", "Fünftens: Ein Tag auf Saturn dauert nur knapp elf Stunden.", "Fünftens: Ein Tag auf Saturn dauert nur knapp 11 Stunden."),
    ("wind", S6 + " Dort wehen Winde mit bis zu achtzehnhundert Kilometern pro Stunde.", "Sechstens: Dort wehen Winde mit bis zu 1800 Kilometern pro Stunde."),
    ("rain", "Und siebtens: Die Ringe regnen langsam auf Saturn herab.", "Und siebtens: Die Ringe regnen langsam auf Saturn herab."),
    ("rain", "Irgendwann könnten sie ganz verschwinden.", "Irgendwann könnten sie ganz verschwinden."),
    OUTRO,
],
"mond": [
    ("hook", "Sieben Fakten über den Mond, die du garantiert nicht wusstest.", "7 Fakten über den Mond, die du garantiert nicht wusstest."),
    ("away", "Erstens: Der Mond entfernt sich jedes Jahr knapp vier Zentimeter von uns.", "Erstens: Der Mond entfernt sich jedes Jahr knapp 4 Zentimeter von uns."),
    ("side", "Zweitens: Wir sehen immer nur dieselbe Seite des Mondes.", "Zweitens: Wir sehen immer nur dieselbe Seite des Mondes."),
    ("gap", "Drittens: Zwischen Erde und Mond würden alle anderen Planeten nebeneinander passen.", "Drittens: Zwischen Erde und Mond würden alle anderen Planeten nebeneinander passen."),
    ("walk", "Viertens: Nur zwölf Menschen sind jemals auf dem Mond gelaufen.", "Viertens: Nur 12 Menschen sind jemals auf dem Mond gelaufen."),
    ("steps", "Fünftens: Ihre Spuren bleiben dort wohl Millionen Jahre, denn es gibt keinen Wind.", "Fünftens: Ihre Spuren bleiben dort wohl Millionen Jahre, denn es gibt keinen Wind."),
    ("birth", S6 + " Der Mond entstand wahrscheinlich, als ein anderer Himmelskörper die junge Erde rammte.", "Sechstens: Der Mond entstand wahrscheinlich, als ein anderer Himmelskörper die junge Erde rammte."),
    ("weight", "Und siebtens: Auf dem Mond wiegst du nur ein Sechstel so viel wie auf der Erde.", "Und siebtens: Auf dem Mond wiegst du nur ein Sechstel so viel wie auf der Erde."),
    OUTRO,
],
"erde": [
    ("hook", "Sieben Fakten über unsere Erde, die dich zum Staunen bringen.", "7 Fakten über unsere Erde, die dich zum Staunen bringen."),
    ("spin", "Erstens: Am Äquator dreht sich die Erde mit über sechzehnhundert Kilometern pro Stunde.", "Erstens: Am Äquator dreht sich die Erde mit über 1600 Kilometern pro Stunde."),
    ("orbit", "Zweitens: Gleichzeitig rast sie mit über hunderttausend Kilometern pro Stunde um die Sonne.", "Zweitens: Gleichzeitig rast sie mit über 100'000 Kilometern pro Stunde um die Sonne."),
    ("core", "Drittens: Ihr innerer Kern ist etwa so heiß wie die Oberfläche der Sonne.", "Drittens: Ihr innerer Kern ist etwa so heiss wie die Oberfläche der Sonne."),
    ("shape", "Viertens: Die Erde ist nicht ganz rund. Am Äquator ist sie etwas dicker.", "Viertens: Die Erde ist nicht ganz rund. Am Äquator ist sie etwas dicker."),
    ("water", "Fünftens: Rund siebzig Prozent ihrer Oberfläche sind mit Wasser bedeckt.", "Fünftens: Rund 70 Prozent ihrer Oberfläche sind mit Wasser bedeckt."),
    ("trees", S6 + " Auf der Erde gibt es mehr Bäume als Sterne in der Milchstraße.", "Sechstens: Auf der Erde gibt es mehr Bäume als Sterne in der Milchstrasse."),
    ("days", "Und siebtens: Unsere Tage werden ganz langsam länger, weil der Mond die Erde bremst.", "Und siebtens: Unsere Tage werden ganz langsam länger, weil der Mond die Erde bremst."),
    OUTRO,
],
"merkur": [
    ("hook", "Sieben Fakten über Merkur, den kleinsten Planeten.", "7 Fakten über Merkur, den kleinsten Planeten."),
    ("small", "Erstens: Merkur ist nur etwas größer als unser Mond.", "Erstens: Merkur ist nur etwas grösser als unser Mond."),
    ("year", "Zweitens: Ein Jahr auf Merkur dauert nur achtundachtzig Tage.", "Zweitens: Ein Jahr auf Merkur dauert nur 88 Tage."),
    ("day", "Drittens: Von einem Sonnenaufgang zum nächsten vergehen aber hundertsechsundsiebzig Tage.", "Drittens: Von einem Sonnenaufgang zum nächsten vergehen aber 176 Tage."),
    ("day", "Ein Tag dauert also zwei Merkurjahre.", "Ein Tag dauert also zwei Merkurjahre."),
    ("temp", "Viertens: Tagsüber wird es vierhundertdreißig Grad heiß, nachts minus hundertachtzig Grad.", "Viertens: Tagsüber wird es 430 Grad heiss, nachts minus 180 Grad."),
    ("ice", "Fünftens: Trotzdem gibt es dort Eis, in Kratern, die nie Sonnenlicht sehen.", "Fünftens: Trotzdem gibt es dort Eis, in Kratern, die nie Sonnenlicht sehen."),
    ("speed", S6 + " Merkur ist der schnellste Planet, mit fast fünfzig Kilometern pro Sekunde.", "Sechstens: Merkur ist der schnellste Planet, mit fast 50 Kilometern pro Sekunde."),
    ("shrink", "Und siebtens: Merkur schrumpft, weil sein Inneres langsam abkühlt.", "Und siebtens: Merkur schrumpft, weil sein Inneres langsam abkühlt."),
    OUTRO,
],
"uranus": [
    ("hook", "Sieben Fakten über Uranus, den seltsamsten Planeten.", "7 Fakten über Uranus, den seltsamsten Planeten."),
    ("tilt", "Erstens: Uranus rollt auf der Seite um die Sonne. Er ist um achtundneunzig Grad gekippt.", "Erstens: Uranus rollt auf der Seite um die Sonne. Er ist um 98 Grad gekippt."),
    ("dark", "Zweitens: Deshalb ist es an seinen Polen zweiundvierzig Jahre lang dunkel.", "Zweitens: Deshalb ist es an seinen Polen 42 Jahre lang dunkel."),
    ("cold", "Drittens: Er hat die kälteste Atmosphäre aller Planeten, bis minus zweihundertvierundzwanzig Grad.", "Drittens: Er hat die kälteste Atmosphäre aller Planeten, bis minus 224 Grad."),
    ("smell", "Viertens: Uranus riecht wahrscheinlich nach faulen Eiern.", "Viertens: Uranus riecht wahrscheinlich nach faulen Eiern."),
    ("telescope", "Fünftens: Er war der erste Planet, der mit einem Teleskop entdeckt wurde, im Jahr siebzehnhunderteinundachtzig.", "Fünftens: Er war der erste Planet, der mit einem Teleskop entdeckt wurde, im Jahr 1781."),
    ("names", S6 + " Viele seiner Monde sind nach Figuren von [[ ʃˈeːkspiːɐ ]] benannt.", "Sechstens: Viele seiner Monde sind nach Figuren von Shakespeare benannt."),
    ("rings", "Und siebtens: Uranus hat dreizehn dünne, dunkle Ringe.", "Und siebtens: Uranus hat 13 dünne, dunkle Ringe."),
    OUTRO,
],
"neptun": [
    ("hook", "Sieben Fakten über Neptun, den fernsten Planeten.", "7 Fakten über Neptun, den fernsten Planeten."),
    ("math", "Erstens: Neptun wurde zuerst berechnet und erst danach im Teleskop gefunden.", "Erstens: Neptun wurde zuerst berechnet und erst danach im Teleskop gefunden."),
    ("wind", "Zweitens: Dort wehen die schnellsten Winde im Sonnensystem, über zweitausend Kilometer pro Stunde.", "Zweitens: Dort wehen die schnellsten Winde im Sonnensystem, über 2000 Kilometer pro Stunde."),
    ("year", "Drittens: Ein Jahr auf Neptun dauert hundertfünfundsechzig Erdjahre.", "Drittens: Ein Jahr auf Neptun dauert 165 Erdjahre."),
    ("lap", "Viertens: Seit seiner Entdeckung hat er die Sonne erst einmal umrundet. Das war zweitausendelf.", "Viertens: Seit seiner Entdeckung hat er die Sonne erst einmal umrundet. Das war 2011."),
    ("eye", "Fünftens: Neptun ist der einzige Planet, den man nicht mit bloßem Auge sehen kann.", "Fünftens: Neptun ist der einzige Planet, den man nicht mit blossem Auge sehen kann."),
    ("triton", S6 + " Sein großer Mond Triton kreist in die falsche Richtung um ihn.", "Sechstens: Sein grosser Mond Triton kreist in die falsche Richtung um ihn."),
    ("diamonds", "Und siebtens: Forscher vermuten, dass es tief in seinem Inneren Diamanten regnet.", "Und siebtens: Forscher vermuten, dass es tief in seinem Inneren Diamanten regnet."),
    OUTRO,
],
"pluto": [
    ("hook", "Sieben Fakten über Pluto, den berühmtesten Zwergplaneten.", "7 Fakten über Pluto, den berühmtesten Zwergplaneten."),
    ("dwarf", "Erstens: Seit zweitausendsechs gilt Pluto nicht mehr als Planet, sondern als Zwergplanet.", "Erstens: Seit 2006 gilt Pluto nicht mehr als Planet, sondern als Zwergplanet."),
    ("small", "Zweitens: Er ist sogar kleiner als unser Mond.", "Zweitens: Er ist sogar kleiner als unser Mond."),
    ("year", "Drittens: Ein Jahr auf Pluto dauert zweihundertachtundvierzig Erdjahre.", "Drittens: Ein Jahr auf Pluto dauert 248 Erdjahre."),
    ("heart", "Viertens: Auf seiner Oberfläche gibt es ein riesiges Herz aus Eis.", "Viertens: Auf seiner Oberfläche gibt es ein riesiges Herz aus Eis."),
    ("name", "Fünftens: Ein elfjähriges Mädchen hat Pluto seinen Namen gegeben.", "Fünftens: Ein elfjähriges Mädchen hat Pluto seinen Namen gegeben."),
    ("probe", S6 + " Die Sonde New Horizons flog neuneinhalb Jahre bis zu Pluto.", "Sechstens: Die Sonde New Horizons flog neuneinhalb Jahre bis zu Pluto."),
    ("ashes", "Und siebtens: An Bord war ein Teil der Asche seines Entdeckers [[ klˈaɪt tˈɔmbaʊ. ]]", "Und siebtens: An Bord war ein Teil der Asche seines Entdeckers Clyde Tombaugh."),
    OUTRO,
],
"milchstrasse": [
    ("hook", "Sieben Fakten über unsere Heimat, die Milchstraße.", "7 Fakten über unsere Heimat, die Milchstrasse."),
    ("stars", "Erstens: Sie enthält zwischen hundert und vierhundert Milliarden Sterne.", "Erstens: Sie enthält zwischen 100 und 400 Milliarden Sterne."),
    ("size", "Zweitens: Licht braucht rund hunderttausend Jahre, um sie zu durchqueren.", "Zweitens: Licht braucht rund 100'000 Jahre, um sie zu durchqueren."),
    ("lap", "Drittens: Unsere Sonne braucht etwa zweihundertdreißig Millionen Jahre für eine Runde um das Zentrum.", "Drittens: Unsere Sonne braucht etwa 230 Millionen Jahre für eine Runde um das Zentrum."),
    ("dinos", "Viertens: Als wir das letzte Mal an dieser Stelle waren, lebten gerade die ersten Dinosaurier.", "Viertens: Als wir das letzte Mal an dieser Stelle waren, lebten gerade die ersten Dinosaurier."),
    ("andromeda", "Fünftens: In etwa vier bis fünf Milliarden Jahren stößt sie mit der Galaxie Andromeda zusammen.", "Fünftens: In etwa vier bis fünf Milliarden Jahren stösst sie mit der Galaxie Andromeda zusammen."),
    ("band", S6 + " Wir sehen sie von innen, deshalb erscheint sie am Himmel als helles Band.", "Sechstens: Wir sehen sie von innen, deshalb erscheint sie am Himmel als helles Band."),
    ("center", "Und siebtens: In ihrem Zentrum sitzt ein gigantisches Schwarzes Loch.", "Und siebtens: In ihrem Zentrum sitzt ein gigantisches Schwarzes Loch."),
    OUTRO,
],
"kometen": [
    ("hook", "Sieben Fakten über Kometen und Asteroiden.", "7 Fakten über Kometen und Asteroiden."),
    ("snow", "Erstens: Kometen sind wie schmutzige Schneebälle aus Eis, Staub und Gestein.", "Erstens: Kometen sind wie schmutzige Schneebälle aus Eis, Staub und Gestein."),
    ("tail", "Zweitens: Ihr Schweif zeigt immer von der Sonne weg.", "Zweitens: Ihr Schweif zeigt immer von der Sonne weg."),
    ("meteor", "Drittens: Sternschnuppen sind meist winzige Staubkörner, die in der Luft verglühen.", "Drittens: Sternschnuppen sind meist winzige Staubkörner, die in der Luft verglühen."),
    ("halley", "Viertens: Der Halleysche Komet kommt etwa alle sechsundsiebzig Jahre. Das nächste Mal zweitausendeinundsechzig.", "Viertens: Der Halleysche Komet kommt etwa alle 76 Jahre. Das nächste Mal 2061."),
    ("dino", "Fünftens: Vor sechsundsechzig Millionen Jahren beendete ein Asteroid die Zeit der Dinosaurier.", "Fünftens: Vor 66 Millionen Jahren beendete ein Asteroid die Zeit der Dinosaurier."),
    ("belt", S6 + " Der Asteroidengürtel ist fast leer. Raumsonden fliegen einfach hindurch.", "Sechstens: Der Asteroidengürtel ist fast leer. Raumsonden fliegen einfach hindurch."),
    ("dart", "Und siebtens: Zweitausendzweiundzwanzig rammte die NASA absichtlich einen Asteroiden und veränderte seine Bahn.", "Und siebtens: 2022 rammte die NASA absichtlich einen Asteroiden und veränderte seine Bahn."),
    OUTRO,
],
"astronaut": [
    ("hook", "Sieben Fakten über das Leben als Astronaut.", "7 Fakten über das Leben als Astronaut."),
    ("speed", "Erstens: Die Raumstation I S S umkreist die Erde mit rund achtundzwanzigtausend Kilometern pro Stunde.", "Erstens: Die Raumstation ISS umkreist die Erde mit rund 28'000 Kilometern pro Stunde."),
    ("sunrise", "Zweitens: Deshalb sehen Astronauten jeden Tag sechzehn Sonnenaufgänge.", "Zweitens: Deshalb sehen Astronauten jeden Tag 16 Sonnenaufgänge."),
    ("taller", "Drittens: Im All werden Astronauten ein paar Zentimeter größer.", "Drittens: Im All werden Astronauten ein paar Zentimeter grösser."),
    ("water", "Viertens: Ihr Urin wird zu Trinkwasser recycelt.", "Viertens: Ihr Urin wird zu Trinkwasser recycelt."),
    ("sleep", "Fünftens: Sie schlafen in Schlafsäcken, die an der Wand festgebunden sind.", "Fünftens: Sie schlafen in Schlafsäcken, die an der Wand festgebunden sind."),
    ("bones", S6 + " Ohne tägliches Training würden ihre Knochen und Muskeln schwach.", "Sechstens: Ohne tägliches Training würden ihre Knochen und Muskeln schwach."),
    ("tears", "Und siebtens: Tränen fließen im All nicht herunter. Sie bleiben als Tropfen am Auge kleben.", "Und siebtens: Tränen fliessen im All nicht herunter. Sie bleiben als Tropfen am Auge kleben."),
    OUTRO,
],
})

# ---------------- batch 3
VIDEOS.update({
"urknall": [
    ("hook", "Sieben Fakten über den Urknall, den Anfang von allem.", "7 Fakten über den Urknall, den Anfang von allem."),
    ("age", "Erstens: Das Universum ist rund dreizehn Komma acht Milliarden Jahre alt.", "Erstens: Das Universum ist rund 13,8{3} Milliarden Jahre alt."),
    ("nobang", "Zweitens: Der Urknall war keine Explosion im Raum.", "Zweitens: Der Urknall war keine Explosion im Raum."),
    ("nobang", "Der Raum selbst hat sich ausgedehnt.", "Der Raum selbst hat sich ausgedehnt."),
    ("hot", "Drittens: Kurz nach dem Urknall war alles Billionen Grad heiß.", "Drittens: Kurz nach dem Urknall war alles Billionen Grad heiss."),
    ("atoms", "Viertens: Die ersten Atome entstanden erst nach rund dreihundertachtzigtausend Jahren.", "Viertens: Die ersten Atome entstanden erst nach rund 380'000 Jahren."),
    ("tv", "Fünftens: Ein kleiner Teil vom Rauschen alter Fernseher stammt vom Urknall.", "Fünftens: Ein kleiner Teil vom Rauschen alter Fernseher stammt vom Urknall."),
    ("expand", S6 + " Das Universum dehnt sich bis heute aus, und zwar immer schneller.", "Sechstens: Das Universum dehnt sich bis heute aus, und zwar immer schneller."),
    ("center", "Und siebtens: Der Urknall hat kein Zentrum. Er geschah überall gleichzeitig.", "Und siebtens: Der Urknall hat kein Zentrum. Er geschah überall gleichzeitig."),
    OUTRO,
],
"sterne": [
    ("hook", "Sieben Fakten über Sterne, die dich zum Staunen bringen.", "7 Fakten über Sterne, die dich zum Staunen bringen."),
    ("sand", "Erstens: Im Universum gibt es mehr Sterne als Sandkörner an allen Stränden der Erde.", "Erstens: Im Universum gibt es mehr Sterne als Sandkörner an allen Stränden der Erde."),
    ("past", "Zweitens: Manche Sterne, die du nachts siehst, gibt es vielleicht gar nicht mehr.", "Zweitens: Manche Sterne, die du nachts siehst, gibt es vielleicht gar nicht mehr."),
    ("colors", "Drittens: Blaue Sterne sind viel heißer als rote.", "Drittens: Blaue Sterne sind viel heisser als rote."),
    ("colors", "Blaue haben über zwanzigtausend Grad, rote nur etwa dreitausend.", "Blaue haben über 20'000 Grad, rote nur etwa 3000."),
    ("sun", "Viertens: Unsere Sonne ist auch ein Stern, und zwar ein ganz durchschnittlicher.", "Viertens: Unsere Sonne ist auch ein Stern, und zwar ein ganz durchschnittlicher."),
    ("giant", "Fünftens: Die größten Sterne sind über tausendmal breiter als unsere Sonne.", "Fünftens: Die grössten Sterne sind über 1000-mal breiter als unsere Sonne."),
    ("near", S6 + " Der nächste Stern nach der Sonne ist über vier Lichtjahre entfernt.", "Sechstens: Der nächste Stern nach der Sonne ist über vier Lichtjahre entfernt."),
    ("dust", "Und siebtens: Die Atome in deinem Körper wurden in Sternen gebaut. Du bist aus Sternenstaub.", "Und siebtens: Die Atome in deinem Körper wurden in Sternen gebaut. Du bist aus Sternenstaub."),
    OUTRO,
],
"supernova": [
    ("hook", "Sieben Fakten über Supernovas, die größten Explosionen im All.", "7 Fakten über Supernovas, die grössten Explosionen im All."),
    ("bright", "Erstens: Eine Supernova kann heller leuchten als eine ganze Galaxie.", "Erstens: Eine Supernova kann heller leuchten als eine ganze Galaxie."),
    ("energy", "Zweitens: In wenigen Wochen strahlt sie so viel Licht ab wie die Sonne in ihrem ganzen Leben.", "Zweitens: In wenigen Wochen strahlt sie so viel Licht ab wie die Sonne in ihrem ganzen Leben."),
    ("fuel", "Drittens: Riesige Sterne explodieren so, wenn ihnen der Brennstoff ausgeht.", "Drittens: Riesige Sterne explodieren so, wenn ihnen der Brennstoff ausgeht."),
    ("collapse", "Viertens: Dann stürzt ihr Kern in weniger als einer Sekunde in sich zusammen.", "Viertens: Dann stürzt ihr Kern in weniger als einer Sekunde in sich zusammen."),
    ("day", "Fünftens: Im Jahr tausendvierundfünfzig war eine Supernova sogar am Tag zu sehen.", "Fünftens: Im Jahr 1054 war eine Supernova sogar am Tag zu sehen."),
    ("rate", S6 + " In unserer Milchstraße explodiert etwa zweimal pro Jahrhundert ein Stern.", "Sechstens: In unserer Milchstrasse explodiert etwa zweimal pro Jahrhundert ein Stern."),
    ("betel", "Und siebtens: Der Stern [[ bətˈaɪɡɔʏtsə ]] wird irgendwann explodieren. Dann sieht man ihn sogar am Tag.", "Und siebtens: Der Stern Beteigeuze wird irgendwann explodieren. Dann sieht man ihn sogar am Tag."),
    OUTRO,
],
"neutronensterne": [
    ("hook", "Sieben Fakten über Neutronensterne, die extremsten Sterne im All.", "7 Fakten über Neutronensterne, die extremsten Sterne im All."),
    ("size", "Erstens: Ein Neutronenstern ist nur etwa zwanzig Kilometer groß, so groß wie eine Stadt.", "Erstens: Ein Neutronenstern ist nur etwa 20 Kilometer gross, so gross wie eine Stadt."),
    ("mass", "Zweitens: Trotzdem ist er schwerer als unsere Sonne.", "Zweitens: Trotzdem ist er schwerer als unsere Sonne."),
    ("spoon", "Drittens: Ein Teelöffel davon würde auf der Erde Milliarden Tonnen wiegen.", "Drittens: Ein Teelöffel davon würde auf der Erde Milliarden Tonnen wiegen."),
    ("spin", "Viertens: Manche drehen sich über siebenhundert Mal pro Sekunde.", "Viertens: Manche drehen sich über 700 Mal pro Sekunde."),
    ("pulsar", "Fünftens: Viele von ihnen blinken im Takt, wie ein [[ lˈɔʏçt tʊɾm ]] im All.", "Fünftens: Viele von ihnen blinken im Takt, wie ein Leuchtturm im All."),
    ("mountain", S6 + " Ihre Schwerkraft ist so stark, dass Berge darauf nur wenige Millimeter hoch sind.", "Sechstens: Ihre Schwerkraft ist so stark, dass Berge darauf nur wenige Millimeter hoch sind."),
    ("gold", "Und siebtens: Wenn zwei Neutronensterne zusammenstoßen, entsteht Gold.", "Und siebtens: Wenn zwei Neutronensterne zusammenstossen, entsteht Gold."),
    OUTRO,
],
"exoplaneten": [
    ("hook", "Sieben Fakten über Exoplaneten, fremde Welten im All.", "7 Fakten über Exoplaneten, fremde Welten im All."),
    ("count", "Erstens: Forscher haben schon über sechstausend Planeten bei anderen Sternen entdeckt.", "Erstens: Forscher haben schon über 6000 Planeten bei anderen Sternen entdeckt."),
    ("first", "Zweitens: Der erste bei einem sonnenähnlichen Stern wurde erst neunzehnhundertfünfundneunzig gefunden.", "Zweitens: Der erste bei einem sonnenähnlichen Stern wurde erst 1995 gefunden."),
    ("glass", "Drittens: Auf einem Planeten regnet es wahrscheinlich Glas, und zwar seitwärts.", "Drittens: Auf einem Planeten regnet es wahrscheinlich Glas, und zwar seitwärts."),
    ("diamond", "Viertens: Ein anderer könnte zu einem großen Teil aus Diamant bestehen.", "Viertens: Ein anderer könnte zu einem grossen Teil aus Diamant bestehen."),
    ("trappist", "Fünftens: Um den Stern Trappist eins kreisen gleich sieben erdgroße Planeten.", "Fünftens: Um den Stern Trappist-1{2} kreisen gleich sieben erdgrosse Planeten."),
    ("dark", S6 + " Einer der dunkelsten Planeten wirft weniger Licht zurück als Kohle.", "Sechstens: Einer der dunkelsten Planeten wirft weniger Licht zurück als Kohle."),
    ("every", "Und siebtens: Wahrscheinlich hat fast jeder Stern mindestens einen Planeten.", "Und siebtens: Wahrscheinlich hat fast jeder Stern mindestens einen Planeten."),
    OUTRO,
],
"polarlichter": [
    ("hook", "Sieben Fakten über Polarlichter, das schönste Leuchten am Himmel.", "7 Fakten über Polarlichter, das schönste Leuchten am Himmel."),
    ("sun", "Erstens: Polarlichter entstehen durch winzige Teilchen von der Sonne.", "Erstens: Polarlichter entstehen durch winzige Teilchen von der Sonne."),
    ("field", "Zweitens: Das Magnetfeld der Erde lenkt diese Teilchen zu den Polen.", "Zweitens: Das Magnetfeld der Erde lenkt diese Teilchen zu den Polen."),
    ("green", "Drittens: Das grüne Leuchten kommt von Sauerstoff in der Luft.", "Drittens: Das grüne Leuchten kommt von Sauerstoff in der Luft."),
    ("height", "Viertens: Polarlichter leuchten in hundert bis dreihundert Kilometern Höhe.", "Viertens: Polarlichter leuchten in 100 bis 300 Kilometern Höhe."),
    ("swiss", "Fünftens: Bei starken Sonnenstürmen sieht man sie sogar in der Schweiz.", "Fünftens: Bei starken Sonnenstürmen sieht man sie sogar in der Schweiz."),
    ("planets", S6 + " Auch Jupiter und Saturn haben Polarlichter.", "Sechstens: Auch Jupiter und Saturn haben Polarlichter."),
    ("south", "Und siebtens: Auch am Südpol gibt es Polarlichter. Sie sind oft ein Spiegelbild der Lichter im Norden.", "Und siebtens: Auch am Südpol gibt es Polarlichter. Sie sind oft ein Spiegelbild der Lichter im Norden."),
    OUTRO,
],
"sternschnuppen": [
    ("hook", "Sieben Fakten über Sternschnuppen und Meteoriten.", "7 Fakten über Sternschnuppen und Meteoriten."),
    ("sand", "Erstens: Die meisten Sternschnuppen sind nicht größer als ein Sandkorn.", "Erstens: Die meisten Sternschnuppen sind nicht grösser als ein Sandkorn."),
    ("speed", "Zweitens: Sie rasen mit bis zu zweihundertsechzigtausend Kilometern pro Stunde in die Luft.", "Zweitens: Sie rasen mit bis zu 260'000 Kilometern pro Stunde in die Luft."),
    ("height", "Drittens: Sie verglühen in etwa hundert Kilometern Höhe.", "Drittens: Sie verglühen in etwa 100 Kilometern Höhe."),
    ("perseids", "Viertens: Jeden August kommen die [[ pɛɾzeˈiːdən, ]] mit bis zu hundert Sternschnuppen pro Stunde.", "Viertens: Jeden August kommen die Perseiden, mit bis zu 100 Sternschnuppen pro Stunde."),
    ("dust", "Fünftens: Jeden Tag fallen viele Tonnen Weltraumstaub auf die Erde.", "Fünftens: Jeden Tag fallen viele Tonnen Weltraumstaub auf die Erde."),
    ("meteorite", S6 + " Erreicht ein Stück den Boden, nennt man es Meteorit.", "Sechstens: Erreicht ein Stück den Boden, nennt man es Meteorit."),
    ("mars", "Und siebtens: Manche Meteoriten auf der Erde stammen sogar vom Mars.", "Und siebtens: Manche Meteoriten auf der Erde stammen sogar vom Mars."),
    OUTRO,
],
"mondlandung": [
    ("hook", "Sieben Fakten über die erste Mondlandung.", "7 Fakten über die erste Mondlandung."),
    ("date", "Erstens: Am zwanzigsten Juli neunzehnhundertneunundsechzig landeten zum ersten Mal Menschen auf dem Mond.", "Erstens: Am 20. Juli 1969 landeten zum ersten Mal Menschen auf dem Mond."),
    ("first", "Zweitens: [[ nˈiːl ˈaɾmstɾɔŋ ]] war der erste Mensch auf dem Mond.", "Zweitens: Neil Armstrong war der erste Mensch auf dem Mond."),
    ("computer", "Drittens: Der Bordcomputer war schwächer als jedes heutige Handy.", "Drittens: Der Bordcomputer war schwächer als jedes heutige Handy."),
    ("fuel", "Viertens: Bei der Landung reichte der Treibstoff nur noch für weniger als dreißig Sekunden.", "Viertens: Bei der Landung reichte der Treibstoff nur noch für weniger als 30 Sekunden."),
    ("tv", "Fünftens: Rund sechshundert Millionen Menschen schauten live im Fernsehen zu.", "Fünftens: Rund 600 Millionen Menschen schauten live im Fernsehen zu."),
    ("flag", S6 + " Beim Rückstart fiel ihre Flagge um.", "Sechstens: Beim Rückstart fiel ihre Flagge um."),
    ("mirror", "Und siebtens: Die Astronauten ließen Spiegel zurück. Mit Lasern messen Forscher damit bis heute den Abstand zum Mond.", "Und siebtens: Die Astronauten liessen Spiegel zurück. Mit Lasern messen Forscher damit bis heute den Abstand zum Mond."),
    OUTRO,
],
"eismonde": [
    ("hook", "Sieben Fakten über die [[ ˈaɪsmoːndə ]] in unserem Sonnensystem.", "7 Fakten über die Eismonde in unserem Sonnensystem."),
    ("europa", "Erstens: Unter dem Eis des Jupitermonds Europa liegt ein riesiger Ozean.", "Erstens: Unter dem Eis des Jupitermonds Europa liegt ein riesiger Ozean."),
    ("water", "Zweitens: Er enthält wahrscheinlich mehr Wasser als alle Meere der Erde zusammen.", "Zweitens: Er enthält wahrscheinlich mehr Wasser als alle Meere der Erde zusammen."),
    ("geyser", "Drittens: Auf dem Saturnmond [[ ɛntsˈeːladʊs ]] schießen Wasserfontänen ins All.", "Drittens: Auf dem Saturnmond Enceladus schiessen Wasserfontänen ins All."),
    ("lakes", "Viertens: Auf Titan gibt es Seen und Flüsse, aber aus flüssigem Methan.", "Viertens: Auf Titan gibt es Seen und Flüsse, aber aus flüssigem Methan."),
    ("air", "Fünftens: Titan hat eine dicke Lufthülle, sogar dichter als die der Erde.", "Fünftens: Titan hat eine dicke Lufthülle, sogar dichter als die der Erde."),
    ("ganymede", S6 + " Ganymed, der größte Mond im Sonnensystem, hat ein eigenes Magnetfeld.", "Sechstens: Ganymed, der grösste Mond im Sonnensystem, hat ein eigenes Magnetfeld."),
    ("life", "Und siebtens: In diesen Ozeanen suchen Forscher nach Leben. Zwei Raumsonden sind schon unterwegs.", "Und siebtens: In diesen Ozeanen suchen Forscher nach Leben. Zwei Raumsonden sind schon unterwegs."),
    OUTRO,
],
"dunkle-materie": [
    ("hook", "Sieben Fakten über Dunkle Materie, eines der größten Geheimnisse im All.", "7 Fakten über Dunkle Materie, eines der grössten Geheimnisse im All."),
    ("invisible", "Erstens: Dunkle Materie kann man nicht sehen. Sie sendet kein Licht aus.", "Erstens: Dunkle Materie kann man nicht sehen. Sie sendet kein Licht aus."),
    ("five", "Zweitens: Es gibt etwa fünfmal mehr davon als normale Materie.", "Zweitens: Es gibt etwa fünfmal mehr davon als normale Materie."),
    ("percent", "Drittens: Alles, was wir sehen können, ist nur etwa fünf Prozent des Universums.", "Drittens: Alles, was wir sehen können, ist nur etwa 5 Prozent des Universums."),
    ("galaxy", "Viertens: Ohne Dunkle Materie würden Galaxien auseinanderfliegen.", "Viertens: Ohne Dunkle Materie würden Galaxien auseinanderfliegen."),
    ("body", "Fünftens: Wahrscheinlich fliegt sie gerade durch deinen Körper, ohne dass du etwas merkst.", "Fünftens: Wahrscheinlich fliegt sie gerade durch deinen Körper, ohne dass du etwas merkst."),
    ("lens", S6 + " Ihre Schwerkraft verbiegt Licht wie eine riesige Lupe.", "Sechstens: Ihre Schwerkraft verbiegt Licht wie eine riesige Lupe."),
    ("energy", "Und siebtens: Noch rätselhafter ist die Dunkle Energie. Sie treibt das Universum auseinander.", "Und siebtens: Noch rätselhafter ist die Dunkle Energie. Sie treibt das Universum auseinander."),
    OUTRO,
],
})

# ---------------- batch 4
VIDEOS.update({
"andromeda": [
    ("hook", "Sieben Fakten über Galaxien und unsere Nachbarin Andromeda.", "7 Fakten über Galaxien und unsere Nachbarin Andromeda."),
    ("count", "Erstens: Im sichtbaren Universum gibt es wahrscheinlich über hundert Milliarden Galaxien.", "Erstens: Im sichtbaren Universum gibt es wahrscheinlich über 100 Milliarden Galaxien."),
    ("eye", "Zweitens: Die Galaxie Andromeda kann man in dunklen Nächten sogar ohne Fernrohr sehen.", "Zweitens: Die Galaxie Andromeda kann man in dunklen Nächten sogar ohne Fernrohr sehen."),
    ("light", "Drittens: Ihr Licht ist zweieinhalb Millionen Jahre zu uns unterwegs.", "Drittens: Ihr Licht ist 2,5{2} Millionen Jahre zu uns unterwegs."),
    ("crash", "Viertens: In etwa fünf Milliarden Jahren stößt sie mit unserer Milchstraße zusammen.", "Viertens: In etwa fünf Milliarden Jahren stösst sie mit unserer Milchstrasse zusammen."),
    ("miss", "Fünftens: Dabei stoßen kaum Sterne zusammen, weil die Abstände zwischen ihnen riesig sind.", "Fünftens: Dabei stossen kaum Sterne zusammen, weil die Abstände zwischen ihnen riesig sind."),
    ("wide", S6 + " Am Himmel ist Andromeda sechsmal so breit wie der Vollmond, nur sehr schwach.", "Sechstens: Am Himmel ist Andromeda sechsmal so breit wie der Vollmond, nur sehr schwach."),
    ("name", "Und siebtens: Die neue Riesengalaxie hat schon einen Spitznamen: [[ mɪlkoˈmeːda ]].", "Und siebtens: Die neue Riesengalaxie hat schon einen Spitznamen: Milkomeda."),
    OUTRO,
],
"finsternis": [
    ("hook", "Sieben Fakten über Sonnenfinsternisse und Mondfinsternisse.", "7 Fakten über Sonnenfinsternisse und Mondfinsternisse."),
    ("ratio", "Erstens: Die Sonne ist rund vierhundertmal größer als der Mond, aber auch vierhundertmal weiter weg.", "Erstens: Die Sonne ist rund 400-mal grösser als der Mond, aber auch 400-mal weiter weg."),
    ("dur", "Zweitens: Eine totale Sonnenfinsternis dauert höchstens etwa siebeneinhalb Minuten.", "Zweitens: Eine totale Sonnenfinsternis dauert höchstens etwa 7,5{2} Minuten."),
    ("cold", "Drittens: Während der Finsternis kann es mehrere Grad kälter werden.", "Drittens: Während der Finsternis kann es mehrere Grad kälter werden."),
    ("animals", "Viertens: Viele Tiere verhalten sich dann, als wäre es Nacht.", "Viertens: Viele Tiere verhalten sich dann, als wäre es Nacht."),
    ("red", "Fünftens: Bei einer Mondfinsternis wird der Mond oft blutrot.", "Fünftens: Bei einer Mondfinsternis wird der Mond oft blutrot."),
    ("eyes", S6 + " Schau nie ohne spezielle Schutzbrille in die Sonne, auch nicht bei einer Finsternis.", "Sechstens: Schau nie ohne spezielle Schutzbrille in die Sonne, auch nicht bei einer Finsternis."),
    ("future", "Und siebtens: Der Mond entfernt sich langsam. In ferner Zukunft gibt es keine totalen Sonnenfinsternisse mehr.", "Und siebtens: Der Mond entfernt sich langsam. In ferner Zukunft gibt es keine totalen Sonnenfinsternisse mehr."),
    OUTRO,
],
"webb": [
    ("hook", "Sieben Fakten über das Weltraumteleskop [[ dʒˈeːms vˈɛp ]].", "7 Fakten über das Weltraumteleskop James Webb."),
    ("mirror", "Erstens: Sein Spiegel ist sechseinhalb Meter breit und besteht aus achtzehn Teilen.", "Erstens: Sein Spiegel ist 6,5{2} Meter breit und besteht aus 18 Teilen."),
    ("gold", "Zweitens: Die Spiegel sind mit einer hauchdünnen Schicht Gold überzogen.", "Zweitens: Die Spiegel sind mit einer hauchdünnen Schicht Gold überzogen."),
    ("far", "Drittens: Es steht eineinhalb Millionen Kilometer von der Erde entfernt.", "Drittens: Es steht 1,5{1} Millionen Kilometer von der Erde entfernt."),
    ("shield", "Viertens: Sein Sonnenschild ist so groß wie ein Tennisplatz.", "Viertens: Sein Sonnenschild ist so gross wie ein Tennisplatz."),
    ("cold", "Fünftens: Dahinter ist es kälter als minus zweihundert Grad.", "Fünftens: Dahinter ist es kälter als minus 200 Grad."),
    ("ir", S6 + " Es sieht Infrarotlicht und blickt so durch dichte Staubwolken.", "Sechstens: Es sieht Infrarotlicht und blickt so durch dichte Staubwolken."),
    ("old", "Und siebtens: Es sieht Galaxien, deren Licht über dreizehn Milliarden Jahre unterwegs war.", "Und siebtens: Es sieht Galaxien, deren Licht über 13 Milliarden Jahre unterwegs war."),
    OUTRO,
],
"raketen": [
    ("hook", "Sieben Fakten über Raketen, die dich zum Staunen bringen.", "7 Fakten über Raketen, die dich zum Staunen bringen."),
    ("speed", "Erstens: Um die Erde zu umkreisen, braucht eine Rakete rund achtundzwanzigtausend Kilometer pro Stunde.", "Erstens: Um die Erde zu umkreisen, braucht eine Rakete rund 28'000 Kilometer pro Stunde."),
    ("fuel", "Zweitens: Der größte Teil einer Rakete ist Treibstoff, meist rund neunzig Prozent ihres Gewichts.", "Zweitens: Der grösste Teil einer Rakete ist Treibstoff, meist rund 90 Prozent ihres Gewichts."),
    ("saturn", "Drittens: Die Mondrakete Saturn fünf war über hundertzehn Meter hoch.", "Drittens: Die Mondrakete Saturn V war über 110 Meter hoch."),
    ("starship", "Viertens: Das [[ stˈaːɐʃɪp ]] ist mit rund hundertzwanzig Metern noch größer.", "Viertens: Das Starship ist mit rund 120 Metern noch grösser."),
    ("reuse", "Fünftens: Manche Raketenstufen landen heute wieder senkrecht und fliegen erneut.", "Fünftens: Manche Raketenstufen landen heute wieder senkrecht und fliegen erneut."),
    ("loud", S6 + " Ein Raketenstart gehört zu den lautesten Geräuschen, die Menschen je erzeugt haben.", "Sechstens: Ein Raketenstart gehört zu den lautesten Geräuschen, die Menschen je erzeugt haben."),
    ("sputnik", "Und siebtens: Neunzehnhundertsiebenundfünfzig brachte eine Rakete den ersten Satelliten ins All, Sputnik.", "Und siebtens: 1957 brachte eine Rakete den ersten Satelliten ins All, Sputnik."),
    OUTRO,
],
"weltraumschrott": [
    ("hook", "Sieben Fakten über Weltraumschrott.", "7 Fakten über Weltraumschrott."),
    ("count", "Erstens: Zehntausende größere Schrottteile kreisen um die Erde.", "Erstens: Zehntausende grössere Schrottteile kreisen um die Erde."),
    ("tiny", "Zweitens: Dazu kommen über hundert Millionen winzige Splitter.", "Zweitens: Dazu kommen über 100 Millionen winzige Splitter."),
    ("speed", "Drittens: Sie rasen mit bis zu achtundzwanzigtausend Kilometern pro Stunde.", "Drittens: Sie rasen mit bis zu 28'000 Kilometern pro Stunde."),
    ("hit", "Viertens: Schon ein Splitter von einem Zentimeter kann einen Satelliten zerstören.", "Viertens: Schon ein Splitter von einem Zentimeter kann einen Satelliten zerstören."),
    ("iss", "Fünftens: Die I S S muss manchmal ausweichen, um keinen Schrott zu treffen.", "Fünftens: Die ISS{3} muss manchmal ausweichen, um keinen Schrott zu treffen."),
    ("glove", S6 + " Neunzehnhundertfünfundsechzig verlor ein Astronaut einen Handschuh im All.", "Sechstens: 1965 verlor ein Astronaut einen Handschuh im All."),
    ("chain", "Und siebtens: Zu viel Schrott könnte eine Kettenreaktion auslösen, die ganze Umlaufbahnen unbrauchbar macht.", "Und siebtens: Zu viel Schrott könnte eine Kettenreaktion auslösen, die ganze Umlaufbahnen unbrauchbar macht."),
    OUTRO,
],
"marsrover": [
    ("hook", "Sieben Fakten über die Roboter auf dem Mars.", "7 Fakten über die Roboter auf dem Mars."),
    ("first", "Erstens: Der erste Marsrover landete neunzehnhundertsiebenundneunzig und war so groß wie eine Mikrowelle.", "Erstens: Der erste Marsrover landete 1997 und war so gross wie eine Mikrowelle."),
    ("oppy", "Zweitens: Ein Rover sollte drei Monate fahren und hielt fast fünfzehn Jahre durch.", "Zweitens: Ein Rover sollte drei Monate fahren und hielt fast 15 Jahre durch."),
    ("car", "Drittens: Die neuesten Rover sind etwa so groß wie ein Auto.", "Drittens: Die neuesten Rover sind etwa so gross wie ein Auto."),
    ("heli", "Viertens: Ein kleiner Helikopter war das erste Fluggerät, das auf einem anderen Planeten flog.", "Viertens: Ein kleiner Helikopter war das erste Fluggerät, das auf einem anderen Planeten flog."),
    ("delay", "Fünftens: Funksignale brauchen bis zu zwanzig Minuten zum Mars. Darum fahren Rover oft selbstständig.", "Fünftens: Funksignale brauchen bis zu 20 Minuten zum Mars. Darum fahren Rover oft selbstständig."),
    ("slow", S6 + " Rover fahren sehr langsam, oft nur wenige Zentimeter pro Sekunde.", "Sechstens: Rover fahren sehr langsam, oft nur wenige Zentimeter pro Sekunde."),
    ("song", "Und siebtens: Ein Rover hat sich zu seinem ersten Jahrestag auf dem Mars selbst ein Geburtstagslied gesummt.", "Und siebtens: Ein Rover hat sich zu seinem ersten Jahrestag auf dem Mars selbst ein Geburtstagslied gesummt."),
    OUTRO,
],
"leben-im-all": [
    ("hook", "Sieben Fakten über die Suche nach Leben im All.", "7 Fakten über die Suche nach Leben im All."),
    ("water", "Erstens: Leben, wie wir es kennen, braucht flüssiges Wasser.", "Erstens: Leben, wie wir es kennen, braucht flüssiges Wasser."),
    ("zone", "Zweitens: Den Bereich um einen Stern, in dem Wasser flüssig bleibt, nennt man die lebensfreundliche Zone.", "Zweitens: Den Bereich um einen Stern, in dem Wasser flüssig bleibt, nennt man die lebensfreundliche Zone."),
    ("tardi", "Drittens: Bärtierchen überleben sogar ungeschützt im Weltall.", "Drittens: Bärtierchen überleben sogar ungeschützt im Weltall."),
    ("wow", "Viertens: Neunzehnhundertsiebenundsiebzig empfingen Forscher ein rätselhaftes Funksignal, das Wau-Signal.", "Viertens: 1977 empfingen Forscher ein rätselhaftes Funksignal, das Wow-Signal."),
    ("record", "Fünftens: Zwei Raumsonden tragen eine goldene Schallplatte mit Grüßen von der Erde.", "Fünftens: Zwei Raumsonden tragen eine goldene Schallplatte mit Grüssen von der Erde."),
    ("none", S6 + " Bis heute haben wir keinen Beweis für Leben außerhalb der Erde gefunden.", "Sechstens: Bis heute haben wir keinen Beweis für Leben ausserhalb der Erde gefunden."),
    ("billions", "Und siebtens: Allein in unserer Milchstraße gibt es wahrscheinlich Milliarden erdähnliche Planeten.", "Und siebtens: Allein in unserer Milchstrasse gibt es wahrscheinlich Milliarden erdähnliche Planeten."),
    OUTRO,
],
"licht": [
    ("hook", "Sieben Fakten über die Lichtgeschwindigkeit.", "7 Fakten über die Lichtgeschwindigkeit."),
    ("speed", "Erstens: Licht ist knapp dreihunderttausend Kilometer pro Sekunde schnell.", "Erstens: Licht ist knapp 300'000 Kilometer pro Sekunde schnell."),
    ("earth", "Zweitens: In einer Sekunde könnte Licht siebeneinhalb Mal um die Erde rasen.", "Zweitens: In einer Sekunde könnte Licht 7,5{2} Mal um die Erde rasen."),
    ("moon", "Drittens: Vom Mond zur Erde braucht Licht nur gut eine Sekunde.", "Drittens: Vom Mond zur Erde braucht Licht nur gut eine Sekunde."),
    ("sun", "Viertens: Von der Sonne zu uns braucht es etwa acht Minuten.", "Viertens: Von der Sonne zu uns braucht es etwa acht Minuten."),
    ("limit", "Fünftens: Nichts, was eine Masse hat, kann so schnell werden wie das Licht.", "Fünftens: Nichts, was eine Masse hat, kann so schnell werden wie das Licht."),
    ("diamond", S6 + " In einem Diamanten ist Licht weniger als halb so schnell.", "Sechstens: In einem Diamanten ist Licht weniger als halb so schnell."),
    ("year", "Und siebtens: Ein Lichtjahr ist keine Zeit, sondern eine Strecke: fast zehn Billionen Kilometer.", "Und siebtens: Ein Lichtjahr ist keine Zeit, sondern eine Strecke: fast zehn Billionen Kilometer."),
    OUTRO,
],
"schwerkraft": [
    ("hook", "Sieben Fakten über die Schwerkraft.", "7 Fakten über die Schwerkraft."),
    ("moon", "Erstens: Auf dem Mond wiegst du nur etwa ein Sechstel so viel wie auf der Erde.", "Erstens: Auf dem Mond wiegst du nur etwa ein Sechstel so viel wie auf der Erde."),
    ("jupiter", "Zweitens: Auf Jupiter wärst du rund zweieinhalbmal so schwer.", "Zweitens: Auf Jupiter wärst du rund 2,5-mal so schwer."),
    ("iss", "Drittens: Auf der I S S ist die Schwerkraft fast so stark wie am Boden. Die Astronauten fallen nur ständig um die Erde herum.", "Drittens: Auf der ISS{3} ist die Schwerkraft fast so stark wie am Boden. Die Astronauten fallen nur ständig um die Erde herum."),
    ("tides", "Viertens: Die Schwerkraft des Mondes erzeugt Ebbe und Flut.", "Viertens: Die Schwerkraft des Mondes erzeugt Ebbe und Flut."),
    ("mountain", "Fünftens: Auf einem hohen Berg bist du ein winziges bisschen leichter als am Meer.", "Fünftens: Auf einem hohen Berg bist du ein winziges bisschen leichter als am Meer."),
    ("time", S6 + " Schwerkraft verlangsamt sogar die Zeit. Uhren im Tal gehen langsamer als auf dem Berg.", "Sechstens: Schwerkraft verlangsamt sogar die Zeit. Uhren im Tal gehen langsamer als auf dem Berg."),
    ("weak", "Und siebtens: Schwerkraft ist die schwächste Grundkraft. Ein kleiner Magnet hebt eine Büroklammer gegen die ganze Erde.", "Und siebtens: Schwerkraft ist die schwächste Grundkraft. Ein kleiner Magnet hebt eine Büroklammer gegen die ganze Erde."),
    OUTRO,
],
"dino-asteroid": [
    ("hook", "Sieben Fakten über den Asteroiden, der die Dinosaurier auslöschte.", "7 Fakten über den Asteroiden, der die Dinosaurier auslöschte."),
    ("when", "Erstens: Er schlug vor rund sechsundsechzig Millionen Jahren ein.", "Erstens: Er schlug vor rund 66 Millionen Jahren ein."),
    ("size", "Zweitens: Er war etwa zehn Kilometer groß, größer als der höchste Berg der Erde hoch ist.", "Zweitens: Er war etwa zehn Kilometer gross, grösser als der höchste Berg der Erde hoch ist."),
    ("crater", "Drittens: Sein Krater in Mexiko ist rund hundertachtzig Kilometer breit.", "Drittens: Sein Krater in Mexiko ist rund 180 Kilometer breit."),
    ("speed", "Viertens: Er raste mit etwa zwanzig Kilometern pro Sekunde auf die Erde.", "Viertens: Er raste mit etwa 20 Kilometern pro Sekunde auf die Erde."),
    ("wave", "Fünftens: Der Einschlag löste Tsunamis aus, die über hundert Meter hoch waren.", "Fünftens: Der Einschlag löste Tsunamis aus, die über 100 Meter hoch waren."),
    ("species", S6 + " Etwa drei Viertel aller Tier- und Pflanzenarten starben aus.", "Sechstens: Etwa drei Viertel aller Tier- und Pflanzenarten starben aus."),
    ("birds", "Und siebtens: Ganz ausgestorben sind die Dinosaurier nicht. Vögel sind ihre Nachfahren.", "Und siebtens: Ganz ausgestorben sind die Dinosaurier nicht. Vögel sind ihre Nachfahren."),
    OUTRO,
],
})

# --- story shorts (Content-Framework): no fact list, hook first, loop ending
VIDEOS["sonnenfahrt"] = [
    ("hook", "Hundertsiebzig Jahre. So lange fährst du mit dem Auto zur Sonne.", "170 Jahre. So lange fährst du mit dem Auto zur Sonne."),
    ("dist", "Die Sonne ist rund hundertfünfzig Millionen Kilometer entfernt.", "Die Sonne ist rund 150 Millionen Kilometer entfernt."),
    ("dist", "Du fährst hundert Kilometer pro Stunde. Ohne einen einzigen Halt.", "Du fährst 100 Kilometer pro Stunde. Ohne einen einzigen Halt."),
    ("breaks", "Mit Pausen zum Schlafen und Tanken wären es eher fünfhundert Jahre.", "Mit Pausen zum Schlafen und Tanken wären es eher 500 Jahre."),
    ("breaks", "Das sind rund zwanzig Generationen.", "Das sind rund 20 Generationen."),
    ("probe", "Die Raumsonde Parker ist das schnellste Objekt, das Menschen gebaut haben.", "Die Raumsonde Parker ist das schnellste Objekt, das Menschen gebaut haben."),
    ("probe", "Mit ihrem Spitzentempo wäre sie in neun Tagen dort.", "Mit ihrem Spitzentempo wäre sie in 9 Tagen dort."),
    ("light", "Und das Licht? Nur acht Minuten und zwanzig Sekunden.", "Und das Licht? Nur 8 Minuten und 20 Sekunden."),
    ("light", "Das Sonnenlicht, das du gerade siehst, ist also schon acht Minuten alt.", "Das Sonnenlicht, das du gerade siehst, ist also schon 8 Minuten alt."),
    ("end", "Schnell genug fürs Licht. Aber für dich im Auto: hundertsiebzig Jahre.", "Schnell genug fürs Licht. Aber für dich im Auto: 170 Jahre."),
]
VIDEOS["teeloeffel"] = [
    ("hook", "Dieser Teelöffel wiegt mehr als alle Menschen der Erde zusammen.", "Dieser Teelöffel wiegt mehr als alle Menschen der Erde zusammen."),
    ("what", "Er ist voll mit Material aus einem Neutronenstern.", "Er ist voll mit Material aus einem Neutronenstern."),
    ("what", "Das ist der Rest eines riesigen Sterns nach seiner Explosion.", "Das ist der Rest eines riesigen Sterns nach seiner Explosion."),
    ("size", "Neutronensterne sind nur etwa zwanzig Kilometer groß.", "Neutronensterne sind nur etwa 20 Kilometer gross."),
    ("size", "So groß wie eine Stadt. Aber schwerer als unsere ganze Sonne.", "So gross wie eine Stadt. Aber schwerer als unsere ganze Sonne."),
    ("dense", "Ein Teelöffel davon wiegt Milliarden Tonnen.", "Ein Teelöffel davon wiegt Milliarden Tonnen."),
    ("dense", "Alle Menschen zusammen wiegen nicht einmal eine Milliarde Tonnen.", "Alle Menschen zusammen wiegen nicht einmal eine Milliarde Tonnen."),
    ("spin", "Der schnellste Neutronenstern dreht sich über siebenhundertmal pro Sekunde.", "Der schnellste Neutronenstern dreht sich über 700-mal pro Sekunde."),
    ("spin", "Eine ganze Stadt, schneller als jeder Mixer in deiner Küche.", "Eine ganze Stadt, schneller als jeder Mixer in deiner Küche."),
    ("end", "Kein Kran der Welt könnte diesen Löffel heben.", "Kein Kran der Welt könnte diesen Löffel heben."),
]

# --- story shorts from the 14-day plan (other chat), facts checked 14.12.2026
VIDEOS["bethlehem"] = [
    ("hook", "Astronomen suchen seit Jahrhunderten nach dem Stern von Bethlehem.", "Astronomen suchen seit Jahrhunderten nach dem Stern von Bethlehem."),
    ("kepler", "Schon Johannes Kepler hatte eine Idee.", "Schon Johannes Kepler hatte eine Idee."),
    ("kepler", "Um sieben vor Christus standen Jupiter und Saturn mehrmals dicht beieinander.", "Um 7 vor Christus standen Jupiter und Saturn mehrmals dicht beieinander."),
    ("meet", "So eine Begegnung zweier heller Planeten fällt am Himmel auf.", "So eine Begegnung zweier heller Planeten fällt am Himmel auf."),
    ("meet", "Für Sterndeuter damals hatte sie eine besondere Bedeutung.", "Für Sterndeuter damals hatte sie eine besondere Bedeutung."),
    ("other", "Andere Forscher denken an einen Kometen.", "Andere Forscher denken an einen Kometen."),
    ("other", "Oder an einen Stern, der plötzlich hell aufleuchtete: eine Nova.", "Oder an einen Stern, der plötzlich hell aufleuchtete: eine Nova."),
    ("y2020", "Im Dezember zweitausendzwanzig kamen sich Jupiter und Saturn wieder ganz nah.", "Im Dezember 2020 kamen sich Jupiter und Saturn wieder ganz nah."),
    ("y2020", "So nah wie seit fast vierhundert Jahren nicht mehr.", "So nah wie seit fast 400 Jahren nicht mehr."),
    ("end", "Welche Theorie stimmt, ist bis heute offen.", "Welche Theorie stimmt, ist bis heute offen."),
]
VIDEOS["earthrise"] = [
    ("hook", "Das berühmteste Foto der Erde entstand an Heiligabend. Neunzehnhundertachtundsechzig.", "Das berühmteste Foto der Erde entstand an Heiligabend. 1968."),
    ("apollo", "Mit Apollo acht flogen drei Astronauten als erste Menschen zum Mond.", "Mit Apollo 8 flogen drei Astronauten als erste Menschen zum Mond."),
    ("orbit", "An Heiligabend kreisten sie um den Mond.", "An Heiligabend kreisten sie um den Mond."),
    ("orbit", "Als erste Menschen sahen sie seine Rückseite mit eigenen Augen.", "Als erste Menschen sahen sie seine Rückseite mit eigenen Augen."),
    ("rise", "Plötzlich tauchte die Erde über dem Mondhorizont auf.", "Plötzlich tauchte die Erde über dem Mondhorizont auf."),
    ("rise", "Astronaut Bill Anders griff sofort zur Kamera.", "Astronaut Bill Anders griff sofort zur Kamera."),
    ("blue", "Zum ersten Mal sahen Menschen ihren Planeten als kleine blaue Kugel.", "Zum ersten Mal sahen Menschen ihren Planeten als kleine blaue Kugel."),
    ("end", "Bis heute eines der berühmtesten Fotos der Welt.", "Bis heute eines der berühmtesten Fotos der Welt."),
]
VIDEOS["finsternis2027"] = [
    ("hook", "Trag dir diesen Tag ein: Montag, der zweite August zweitausendsiebenundzwanzig.", "Trag dir diesen Tag ein: Montag, der 2. August 2027."),
    ("what", "Am Vormittag schiebt sich der Mond vor die Sonne.", "Am Vormittag schiebt sich der Mond vor die Sonne."),
    ("what", "Eine Sonnenfinsternis, die man auch in der Schweiz sieht.", "Eine Sonnenfinsternis, die man auch in der Schweiz sieht."),
    ("time", "In Zürich beginnt sie kurz nach zehn Uhr.", "In Zürich beginnt sie kurz nach 10 Uhr."),
    ("time", "Kurz nach elf verdeckt der Mond mehr als die Hälfte der Sonne.", "Kurz nach 11 verdeckt der Mond mehr als die Hälfte der Sonne."),
    ("total", "In Spanien und Nordafrika wird es sogar ganz dunkel.", "In Spanien und Nordafrika wird es sogar ganz dunkel."),
    ("total", "In Ägypten bis zu sechs Minuten und dreiundzwanzig Sekunden lang.", "In Ägypten bis zu 6 Minuten und 23 Sekunden lang."),
    ("record", "Länger als jede andere Finsternis dieses Jahrhunderts mit Höhepunkt über Land.", "Länger als jede andere Finsternis dieses Jahrhunderts mit Höhepunkt über Land."),
    ("end", "Wichtig: Schau nur mit einer Sonnenfinsternis-Brille in die Sonne.", "Wichtig: Schau nur mit einer Sonnenfinsternis-Brille in die Sonne."),
]
VIDEOS["perihel"] = [
    ("hook", "Heute Nacht war die Sonne so nah wie das ganze Jahr nicht.", "Heute Nacht war die Sonne so nah wie das ganze Jahr nicht."),
    ("hook", "Und trotzdem ist Winter.", "Und trotzdem ist Winter."),
    ("orbit", "Die Erdbahn ist kein perfekter Kreis.", "Die Erdbahn ist kein perfekter Kreis."),
    ("orbit", "Um drei Uhr dreiunddreißig früh war der Abstand am kleinsten.", "Um 3 Uhr 33 früh war der Abstand am kleinsten."),
    ("orbit", "Rund hundertsiebenundvierzig Millionen Kilometer.", "Rund 147 Millionen Kilometer."),
    ("july", "Im Juli sind es rund hundertzweiundfünfzig Millionen.", "Im Juli sind es rund 152 Millionen."),
    ("july", "Ein Unterschied von fünf Millionen Kilometern.", "Ein Unterschied von 5 Millionen Kilometern."),
    ("axis", "Warum ist dann Winter? Wegen der schiefen Erdachse.", "Warum ist dann Winter? Wegen der schiefen Erdachse."),
    ("axis", "Unsere Hälfte ist von der Sonne weggeneigt. Das Licht trifft flach auf.", "Unsere Hälfte ist von der Sonne weggeneigt. Das Licht trifft flach auf."),
    ("end", "Ganz nah an der Sonne. Und trotzdem ist Winter.", "Ganz nah an der Sonne. Und trotzdem ist Winter."),
]
VIDEOS["schwarz"] = [
    ("hook", "Es gibt Milliarden Sterne. Warum ist der Himmel nachts dann schwarz?", "Es gibt Milliarden Sterne. Warum ist der Himmel nachts dann schwarz?"),
    ("forest", "Denk an einen riesigen Wald.", "Denk an einen riesigen Wald."),
    ("forest", "Egal wohin du schaust, irgendwann triffst du auf einen Baum.", "Egal wohin du schaust, irgendwann triffst du auf einen Baum."),
    ("bright", "Wäre das Weltall unendlich und ewig, wäre es mit Sternen genauso.", "Wäre das Weltall unendlich und ewig, wäre es mit Sternen genauso."),
    ("bright", "Der Himmel wäre überall hell wie die Sonne.", "Der Himmel wäre überall hell wie die Sonne."),
    ("age", "Die Lösung: Das Weltall ist etwa dreizehn Komma acht Milliarden Jahre alt.", "Die Lösung: Das Weltall ist etwa 13,8{3} Milliarden Jahre alt."),
    ("age", "Das Licht der meisten Sterne hat uns noch gar nicht erreicht.", "Das Licht der meisten Sterne hat uns noch gar nicht erreicht."),
    ("stretch", "Und das Universum dehnt sich aus.", "Und das Universum dehnt sich aus."),
    ("stretch", "Sehr fernes Licht wird so gestreckt, dass wir es nicht sehen.", "Sehr fernes Licht wird so gestreckt, dass wir es nicht sehen."),
    ("end", "Der dunkle Himmel verrät also: Das Weltall hatte einen Anfang.", "Der dunkle Himmel verrät also: Das Weltall hatte einen Anfang."),
]
VIDEOS["gewicht"] = [
    ("hook", "Auf diesem Planeten würde deine Waage hundertsiebenundsiebzig Kilo anzeigen.", "Auf diesem Planeten würde deine Waage 177 Kilo anzeigen."),
    ("earth", "Sagen wir, du wiegst auf der Erde siebzig Kilo.", "Sagen wir, du wiegst auf der Erde 70 Kilo."),
    ("earth", "Dein Körper bleibt gleich. Nur die Anziehungskraft ändert sich.", "Dein Körper bleibt gleich. Nur die Anziehungskraft ändert sich."),
    ("moon", "Auf dem Mond zeigt die Waage knapp zwölf Kilo.", "Auf dem Mond zeigt die Waage knapp 12 Kilo."),
    ("moon", "Du könntest meterhoch springen.", "Du könntest meterhoch springen."),
    ("mars", "Auf dem Mars sind es rund siebenundzwanzig Kilo.", "Auf dem Mars sind es rund 27 Kilo."),
    ("jupiter", "Und auf dem Jupiter, oben in den Wolken: hundertsiebenundsiebzig Kilo.", "Und auf dem Jupiter, oben in den Wolken: 177 Kilo."),
    ("jupiter", "Als trügst du mehr als einen Menschen auf dem Rücken.", "Als trügst du mehr als einen Menschen auf dem Rücken."),
    ("end", "Du bist nicht schwerer geworden. Nur der Planet zieht stärker.", "Du bist nicht schwerer geworden. Nur der Planet zieht stärker."),
]
VIDEOS["sonne-aus"] = [
    ("hook", "Die Sonne geht aus. Und du merkst es acht Minuten lang nicht.", "Die Sonne geht aus. Und du merkst es 8 Minuten lang nicht."),
    ("light", "Ihr Licht braucht rund acht Minuten und zwanzig Sekunden bis zu uns.", "Ihr Licht braucht rund 8 Minuten und 20 Sekunden bis zu uns."),
    ("light", "So lange scheint die Sonne für uns einfach weiter.", "So lange scheint die Sonne für uns einfach weiter."),
    ("orbit", "Dann wird es dunkel.", "Dann wird es dunkel."),
    ("orbit", "Aber die Erde kreist weiter. Die Schwerkraft der Sonne bleibt ja.", "Aber die Erde kreist weiter. Die Schwerkraft der Sonne bleibt ja."),
    ("cold", "Dafür wird es schnell kalt.", "Dafür wird es schnell kalt."),
    ("cold", "Nach Modellrechnungen friert es nach einer Woche fast überall.", "Nach Modellrechnungen friert es nach einer Woche fast überall."),
    ("ocean", "Die Meere frieren an der Oberfläche zu.", "Die Meere frieren an der Oberfläche zu."),
    ("ocean", "Doch an heißen Quellen in der Tiefsee könnte Leben weiter existieren.", "Doch an heissen Quellen in der Tiefsee könnte Leben weiter existieren."),
    ("end", "Keine Sorge: Unsere Sonne leuchtet noch Milliarden Jahre.", "Keine Sorge: Unsere Sonne leuchtet noch Milliarden Jahre."),
]
VIDEOS["funkeln"] = [
    ("hook", "Einer dieser Punkte ist ein Stern, der andere ein Planet.", "Einer dieser Punkte ist ein Stern, der andere ein Planet."),
    ("hook", "Du erkennst es in einer Sekunde.", "Du erkennst es in einer Sekunde."),
    ("air", "Sterne funkeln, weil ihr Licht durch unsere Luft muss.", "Sterne funkeln, weil ihr Licht durch unsere Luft muss."),
    ("air", "Warme und kalte Luftschichten lenken es ständig ab.", "Warme und kalte Luftschichten lenken es ständig ab."),
    ("point", "Sterne sind so weit weg, dass sie nur winzige Punkte sind.", "Sterne sind so weit weg, dass sie nur winzige Punkte sind."),
    ("point", "Ein Planet ist viel näher und erscheint als kleine Scheibe.", "Ein Planet ist viel näher und erscheint als kleine Scheibe."),
    ("calm", "Bei der Scheibe gleicht sich das Flackern aus.", "Bei der Scheibe gleicht sich das Flackern aus."),
    ("calm", "Darum leuchtet ein Planet ruhig.", "Darum leuchtet ein Planet ruhig."),
    ("sirius", "Tief am Horizont funkeln Sterne am stärksten, manchmal sogar bunt.", "Tief am Horizont funkeln Sterne am stärksten, manchmal sogar bunt."),
    ("sirius", "Im Winter siehst du das gut bei Sirius.", "Im Winter siehst du das gut bei Sirius."),
    ("end", "Dein Test heute Abend: Funkelt er? Dann ist es ein Stern.", "Dein Test heute Abend: Funkelt er? Dann ist es ein Stern."),
]
VIDEOS["venus-tag"] = [
    ("hook", "Auf der Venus dauert ein Tag länger als ein ganzes Jahr.", "Auf der Venus dauert ein Tag länger als ein ganzes Jahr."),
    ("spin", "Die Venus dreht sich unglaublich langsam.", "Die Venus dreht sich unglaublich langsam."),
    ("spin", "Für eine Drehung braucht sie zweihundertdreiundvierzig Erdentage.", "Für eine Drehung braucht sie 243 Erdentage."),
    ("year", "Für eine Runde um die Sonne braucht sie nur zweihundertfünfundzwanzig Tage.", "Für eine Runde um die Sonne braucht sie nur 225 Tage."),
    ("back", "Außerdem dreht sie sich rückwärts, anders als die Erde.", "Ausserdem dreht sie sich rückwärts, anders als die Erde."),
    ("back", "Die Sonne geht dort im Westen auf und im Osten unter.", "Die Sonne geht dort im Westen auf und im Osten unter."),
    ("solar", "Von Sonnenaufgang zu Sonnenaufgang vergehen rund hundertsiebzehn Erdentage.", "Von Sonnenaufgang zu Sonnenaufgang vergehen rund 117 Erdentage."),
    ("end", "Eine Nacht von fast zwei Monaten.", "Eine Nacht von fast zwei Monaten."),
]
VIDEOS["pluto-planet"] = [
    ("hook", "Pluto war sechsundsiebzig Jahre lang ein Planet. Dann nicht mehr.", "Pluto war 76 Jahre lang ein Planet. Dann nicht mehr."),
    ("found", "Entdeckt wurde Pluto neunzehnhundertdreißig.", "Entdeckt wurde Pluto 1930."),
    ("found", "Lange galt er als neunter Planet.", "Lange galt er als neunter Planet."),
    ("small", "Aber Pluto ist winzig. Er ist sogar kleiner als unser Mond.", "Aber Pluto ist winzig. Er ist sogar kleiner als unser Mond."),
    ("rule", "Zweitausendsechs legten Astronomen drei Regeln für Planeten fest.", "2006 legten Astronomen drei Regeln für Planeten fest."),
    ("rule", "Pluto erfüllt nur zwei davon. Er teilt seine Bahn mit vielen Eisbrocken.", "Pluto erfüllt nur zwei davon. Er teilt seine Bahn mit vielen Eisbrocken."),
    ("nh", "Seitdem gilt er offiziell als Zwergplanet.", "Seitdem gilt er offiziell als Zwergplanet."),
    ("nh", "Zweitausendfünfzehn entdeckte eine Raumsonde dort ein riesiges Herz.", "2015 entdeckte eine Raumsonde dort ein riesiges Herz."),
    ("end", "Ist Pluto ein Planet? Manche Forscher streiten bis heute darüber.", "Ist Pluto ein Planet? Manche Forscher streiten bis heute darüber."),
]

VIDEOS["sl-reise"] = [
    ("hook", "Du fällst in ein Schwarzes Loch. Was passiert jetzt mit dir?", "Du fällst in ein Schwarzes Loch. Was passiert jetzt mit dir?"),
    ("klein", "Ist es klein, zerreißt es dich lange vor dem Horizont.", "Ist es klein, zerreisst es dich lange vor dem Horizont."),
    ("klein", "Du wirst in die Länge gezogen. Wie eine Nudel.", "Du wirst in die Länge gezogen. Wie eine Nudel."),
    ("riese", "Ist es riesig, gleitest du einfach hindurch. Und merkst: nichts.", "Ist es riesig, gleitest du einfach hindurch. Und merkst: nichts."),
    ("freunde", "Deine Freunde sehen dich dabei nie ankommen.", "Deine Freunde sehen dich dabei nie ankommen."),
    ("freunde", "Für sie frierst du am Rand ein und verblasst.", "Für sie frierst du am Rand ein und verblasst."),
    ("end", "Die ganze Reise siehst du ab Sonntag im langen Video auf YouTube bei astroox.", "Die ganze Reise siehst du ab Sonntag im langen Video auf YouTube bei astroox."),
]

VIDEOS["perihel"].append(("end", "Und heute um siebzehn Uhr kommt mein erstes langes Video. Über ein Schwarzes Loch.", "Und heute um 17 Uhr kommt mein erstes langes Video. Über ein Schwarzes Loch."))

VIDEOS["ehtfoto"] = [
    ("hook", "Das ist das erste Foto eines Schwarzen Lochs. Und es war fast unmöglich.", "Das ist das erste Foto eines Schwarzen Lochs. Und es war fast unmöglich."),
    ("ziel", "Es liegt fünfundfünfzig Millionen Lichtjahre entfernt.", "Es liegt 55 Millionen Lichtjahre entfernt."),
    ("ziel", "Und es ist sechseinhalb Milliarden Mal so schwer wie die Sonne.", "Und es ist 6,5 Milliarden Mal so schwer wie die Sonne."),
    ("erde", "Kein Teleskop war groß genug. Also schalteten Forscher acht Teleskope auf der ganzen Welt zusammen.", "Kein Teleskop war gross genug. Also schalteten Forscher 8 Teleskope auf der ganzen Welt zusammen."),
    ("erde", "Zusammen wirkten sie wie ein Teleskop, so groß wie die Erde.", "Zusammen wirkten sie wie ein Teleskop, so gross wie die Erde."),
    ("daten", "Die Datenmenge war so riesig, dass man die Festplatten per Flugzeug verschickte.", "Die Datenmenge war so riesig, dass man die Festplatten per Flugzeug verschickte."),
    ("bild", "Zwei Jahre später, im April zweitausendneunzehn, war das Bild fertig.", "2 Jahre später, im April 2019, war das Bild fertig."),
    ("end", "Am Sonntag um siebzehn Uhr kommt mein erstes langes Video: Was passiert, wenn du hineinfällst?", "Am Sonntag um 17 Uhr kommt mein erstes langes Video: Was passiert, wenn du hineinfällst?"),
]

# ---- Teaser-Shorts für das lange Video 3 (Sonne verschwindet)
VIDEOS["sonne-820"] = [
    ("hook", "Die Sonne verschwindet. Und acht Minuten lang passiert: nichts.", "Die Sonne verschwindet. Und 8 Minuten lang passiert: nichts."),
    ("licht", "Ihr letztes Licht ist ja noch acht Minuten und zwanzig Sekunden zu uns unterwegs.", "Ihr letztes Licht ist ja noch 8 Minuten und 20 Sekunden zu uns unterwegs."),
    ("schwer", "Und die Schwerkraft? Die ist genauso schnell wie das Licht.", "Und die Schwerkraft? Die ist genauso schnell wie das Licht."),
    ("schwer", "Das hat Einstein vorhergesagt. Und zweitausendsiebzehn wurde es gemessen.", "Das hat Einstein vorhergesagt. Und 2017 wurde es gemessen."),
    ("kreis", "Die Erde kreist also noch acht Minuten lang um einen Punkt, an dem gar nichts mehr ist.", "Die Erde kreist also noch 8 Minuten lang um einen Punkt, an dem gar nichts mehr ist."),
    ("dunkel", "Und dann geht auf einen Schlag das Licht aus.", "Und dann geht auf einen Schlag das Licht aus."),
    ("end", "Was danach passiert, siehst du im langen Video auf YouTube bei astroox.", "Was danach passiert, siehst du im langen Video auf YouTube bei astroox."),
]
VIDEOS["sonne-planeten"] = [
    ("hook", "Wenn die Sonne verschwindet, verschwinden auch die Planeten. Einer nach dem anderen.", "Wenn die Sonne verschwindet, verschwinden auch die Planeten. Einer nach dem anderen."),
    ("warum", "Denn Planeten leuchten nicht selbst. Sie spiegeln nur das Licht der Sonne.", "Denn Planeten leuchten nicht selbst. Sie spiegeln nur das Licht der Sonne."),
    ("venus", "Venus und Mars sind schon wenige Minuten nach dem Dunkelwerden weg.", "Venus und Mars sind schon wenige Minuten nach dem Dunkelwerden weg."),
    ("jupiter", "Jupiter leuchtet noch über eine Stunde lang weiter.", "Jupiter leuchtet noch über eine Stunde lang weiter."),
    ("saturn", "Der Ringplanet Satuurn verschwindet erst nach etwa zweieinhalb Stunden.", "Der Ringplanet Saturn verschwindet erst nach etwa 2,5 Stunden."),
    ("neptun", "Und der ferne Planet Neptun hält rund acht Stunden durch.", "Und der ferne Planet Neptun hält rund acht Stunden durch."),
    ("sterne", "Danach bleiben nur noch die Sterne. Die leuchten nämlich selbst.", "Danach bleiben nur noch die Sterne. Die leuchten nämlich selbst."),
    ("end", "Die ganze Geschichte siehst du im langen Video auf YouTube bei astroox.", "Die ganze Geschichte siehst du im langen Video auf YouTube bei astroox."),
]
VIDEOS["sonne-flug"] = [
    ("hook", "Ohne Sonne würde die Erde einfach davonfliegen. Mit über hunderttausend Kilometern pro Stunde.", "Ohne Sonne würde die Erde einfach davonfliegen. Mit über 100'000 Kilometern pro Stunde."),
    ("hammer", "Wie beim Hammerwurf: Lässt der Werfer los, fliegt der Hammer geradeaus.", "Wie beim Hammerwurf: Lässt der Werfer los, fliegt der Hammer geradeaus."),
    ("mond", "Der Mond aber bleibt bei uns. Er fliegt einfach mit.", "Der Mond aber bleibt bei uns. Er fliegt einfach mit."),
    ("proxima", "Bis zum nächsten Stern wären wir etwa vierzigtausend Jahre unterwegs.", "Bis zum nächsten Stern wären wir etwa 40'000 Jahre unterwegs."),
    ("proxima", "Und wahrscheinlich würden wir einfach an ihm vorbeifliegen.", "Und wahrscheinlich würden wir einfach an ihm vorbeifliegen."),
    ("rogue", "Die Erde wäre dann ein Einzelgänger-Planet. Von denen gibt es vielleicht Milliarden.", "Die Erde wäre dann ein Einzelgänger-Planet. Von denen gibt es vielleicht Milliarden."),
    ("end", "Was dann auf der Erde passiert, siehst du im langen Video auf YouTube bei astroox.", "Was dann auf der Erde passiert, siehst du im langen Video auf YouTube bei astroox."),
]

VIDEOS["test-oxi"] = [
    ("hook", "Die Sonne verschwindet. Und acht Minuten lang passiert: nichts.", "Die Sonne verschwindet. Und 8 Minuten lang passiert: nichts."),
    ("licht", "Ihr letztes Licht ist ja noch acht Minuten und zwanzig Sekunden zu uns unterwegs.", "Ihr letztes Licht ist ja noch 8 Minuten und 20 Sekunden zu uns unterwegs."),
    ("schwer", "Und die Schwerkraft? Die ist genauso schnell wie das Licht.", "Und die Schwerkraft? Die ist genauso schnell wie das Licht."),
    ("schwer", "Das hat Einstein vorhergesagt. Und zweitausendsiebzehn wurde es gemessen.", "Das hat Einstein vorhergesagt. Und 2017 wurde es gemessen."),
    ("kreis", "Die Erde kreist also noch acht Minuten lang um einen Punkt, an dem gar nichts mehr ist.", "Die Erde kreist also noch 8 Minuten lang um einen Punkt, an dem gar nichts mehr ist."),
    ("dunkel", "Und dann geht auf einen Schlag das Licht aus.", "Und dann geht auf einen Schlag das Licht aus."),
    ("end", "Was danach passiert, siehst du im langen Video auf YouTube bei astroox.", "Was danach passiert, siehst du im langen Video auf YouTube bei astroox."),
]

VIDEOS["test-oxi2"] = [('hook', 'Die Sonne verschwindet. Und acht Minuten lang passiert: nichts.', 'Die Sonne verschwindet. Und 8 Minuten lang passiert: nichts.'), ('licht', 'Ihr letztes Licht ist ja noch acht Minuten und zwanzig Sekunden zu uns unterwegs.', 'Ihr letztes Licht ist ja noch 8 Minuten und 20 Sekunden zu uns unterwegs.'), ('licht', 'Saturn würde in einer riesigen Badewanne schwimmen! Er ist so leicht, dass er auf dem Wasser treiben könnte. Und das ist noch nicht alles: An seinem Nordpol tobt ein Sturm in Form eines Sechsecks.', 'Saturn würde in einer riesigen Badewanne schwimmen! Er ist so leicht, dass er auf dem Wasser treiben könnte. Und das ist noch nicht alles: An seinem Nordpol tobt ein Sturm in Form eines Sechsecks.', 'oxi'), ('schwer', 'Und die Schwerkraft? Die ist genauso schnell wie das Licht.', 'Und die Schwerkraft? Die ist genauso schnell wie das Licht.'), ('schwer', 'Das hat Einstein vorhergesagt. Und zweitausendsiebzehn wurde es gemessen.', 'Das hat Einstein vorhergesagt. Und 2017 wurde es gemessen.'), ('kreis', 'Die Erde kreist also noch acht Minuten lang um einen Punkt, an dem gar nichts mehr ist.', 'Die Erde kreist also noch 8 Minuten lang um einen Punkt, an dem gar nichts mehr ist.'), ('dunkel', 'Und dann geht auf einen Schlag das Licht aus.', 'Und dann geht auf einen Schlag das Licht aus.'), ('end', 'Was danach passiert, siehst du im langen Video auf YouTube bei astroox.', 'Was danach passiert, siehst du im langen Video auf YouTube bei astroox.')]

VIDEOS["erde-stoppt"] = [
    ("hook", "Die Erde stoppt. Du fliegst los. Außer an zwei Orten.", "Die Erde stoppt. Du fliegst los. Ausser an 2 Orten."),
    ("osten", "Waaas? Welche zwei?!", "Waaas? Welche zwei?!", "oxi"),
    ("osten", "Dein Schwung reißt dich nach Osten.", "Dein Schwung reisst dich nach Osten."),
    ("tempo", "In Zürich mit über tausendeinhundert Kilometern pro Stunde:", "In Zürich mit über 1100 Kilometern pro Stunde:"),
    ("tempo", "drei Fußballfelder pro Sekunde!", "3 Fussballfelder pro Sekunde!"),
    ("sturm", "Auch die Luft rast los:", "Auch die Luft rast los:"),
    ("sturm", "doppelt so schnell wie der stärkste Tornado.", "doppelt so schnell wie der stärkste Tornado."),
    ("meer", "Und das Meer rollt weit ins Land.", "Und das Meer rollt weit ins Land."),
    ("pole", "Stehen bleibst du nur am Nordpol und am Südpol.", "Stehen bleibst du nur am Nordpol und am Südpol."),
    ("pingu", "Ich ziehe zu den Pinguinen!", "Ich ziehe zu den Pinguinen!", "oxi"),
    ("pingu", "Pech: Die wohnen an der Küste. Die fliegen mit.", "Pech: Die wohnen an der Küste. Die fliegen mit."),
    ("bremse", "Zum Glück bremst die Erde nur sanft:", "Zum Glück bremst die Erde nur sanft:"),
    ("bremse", "Ein Tag wird in hundert Jahren rund zwei Millisekunden länger.", "Ein Tag wird in 100 Jahren rund 2 Millisekunden länger."),
    ("end", "Wo fliegst du los? Schreib deine Stadt!", "Wo fliegst du los? Schreib deine Stadt!"),
]


# ---- Umstellung Helmut + Oxi (16.12.2026)
# Thorsten brauchte Lautschrift [[ ... ]]; Helmut (ElevenLabs) spricht die normalen Wörter richtig.
_IPA = {"zˈɛkstəns,": "Sechstens:", "mɪlkoˈmeːda": "Milkomeda", "ɛntsˈeːladʊs": "Enceladus", "ˈaɪsmoːndə": "Eismonde",
        "ɡˈaːnymeːt,": "Ganymed,", "ʃtˈaʊp ʃtˈʏɾmə": "Staubstürme", "zˈiːptəns:": "siebtens:", "fˈoːbɔs": "Phobos",
        "nˈiːl ˈaɾmstɾɔŋ": "Neil Armstrong", "lˈɔʏçt tʊɾm": "Leuchtturm", "klˈaɪt tˈɔmbaʊ.": "Clyde Tombaugh.",
        "stˈaːɐʃɪp": "Starship", "pɛɾzeˈiːdən,": "Perseiden,", "bətˈaɪɡɔʏtsə": "Beteigeuze", "ʃˈeːkspiːɐ": "Shakespeare", "dʒˈeːms vˈɛp": "James Webb"}
def _helmut(txt):
    import re as _re
    txt = _re.sub(r"\[\[\s*(.*?)\s*\]\]", lambda m: _IPA.get(m.group(1).strip(), m.group(1)), txt)
    return txt.replace("Satuurn", "Saturn").replace("I S S", "ISS")
for _n, _L in VIDEOS.items():
    VIDEOS[_n] = [(l[0], _helmut(l[1])) + tuple(l[2:]) for l in _L]
# Oxi-Einwürfe jeweils als letzte Zeile einer Szene
def _oxi(name, after_key, text, shown=None):
    L = VIDEOS[name]; last = max(i for i, l in enumerate(L) if l[0] == after_key)
    L.insert(last + 1, (after_key, text, shown or text, "oxi"))
_oxi("saturn", "float", "Ich hol schon mal die Badeente!")
_oxi("saturn", "hexagon", "Ein Sechseck? Wer hat das gemalt?!")
_oxi("mond", "away", "Tschüss, Mond! Komm bald wieder!")
_oxi("mond", "weight", "Ein Sechstel? Dann wieg ich ja fast nichts!")
_oxi("saturn", "wind", "Huiii, da fliegt mein Helm weg!")
_oxi("mond", "walk", "Nur zwölf? Ich will Nummer dreizehn sein!")
_oxi("jupiter", "size", "Über tausenddreihundert? Da wird's aber eng!", "Über 1300? Da wird's aber eng!")
_oxi("jupiter", "gas", "Kein Boden? Wo soll ich denn landen?!")
_oxi("jupiter", "spot", "Zweihundert Jahre schlechtes Wetter? Puh!", "200 Jahre schlechtes Wetter? Puh!")
_oxi("erde", "spin", "Kein Wunder, dass mir manchmal schwindlig ist!")
_oxi("erde", "core", "So heiss wie die Sonne? Und wir stehen da drauf?!")
_oxi("erde", "trees", "Dann pflanz ich heute noch einen dazu!")
_oxi("sonne", "size", "Eine Million? Wer hat die denn gezählt?!")
_oxi("sonne", "light", "Dann winke ich der Sonne von vor acht Minuten!", "Dann winke ich der Sonne von vor 8 Minuten!")
_oxi("sonne", "giant", "Gut, dass ich bis dann umgezogen bin!")
_oxi("merkur", "day", "Zwei Jahre für einen Tag? Da mach ich Ferien!")
_oxi("merkur", "temp", "Mittags schwitzen, nachts frieren? Nein danke!")
_oxi("merkur", "speed", "So schnell? Den hol ich nie ein!")
_oxi("uranus", "tilt", "Der rollt ja wie eine Bowlingkugel!")
_oxi("uranus", "smell", "Iiih! Schnell die Nase zuhalten!")
_oxi("uranus", "names", "Gibt's da etwa auch eine Julia?")
_oxi("bethlehem", "kepler", "Ein Planeten-Treffen? Wie romantisch!")
_oxi("bethlehem", "other", "Komet, Nova, Planeten? Jetzt bin ich verwirrt!")
_oxi("bethlehem", "y2020", "Das hab ich gesehen! Ganz nah beieinander!")
_oxi("earthrise", "apollo", "Als Erste zum Mond? Ganz schön mutig!")
_oxi("earthrise", "rise", "Schnell, die Kamera! Nicht verwackeln!")
_oxi("earthrise", "blue", "Klein, blau und unser Zuhause!")
_oxi("astronaut", "sunrise", "Sechzehnmal Frühstück am Tag? Super!", "16-mal Frühstück am Tag? Super!")
_oxi("astronaut", "taller", "Endlich bin ich mal gross!")
_oxi("astronaut", "water", "Ähm... ich trink lieber Saft.")
_oxi("milchstrasse", "stars", "Vierhundert Milliarden? Da verzähl ich mich ja!", "400 Milliarden? Da verzähl ich mich ja!")
_oxi("milchstrasse", "dinos", "Hallo, Dinos! Lange nicht gesehen!")
_oxi("milchstrasse", "andromeda", "Ein Galaxien-Crash? Ich halt mich gut fest!")
_oxi("pluto", "dwarf", "Armer Pluto! Ich hab dich trotzdem lieb!")
_oxi("pluto", "heart", "Ein Herz? Pluto ist ja verliebt!")
_oxi("pluto", "name", "Elf Jahre alt? Dann taufe ich auch einen Planeten!", "11 Jahre alt? Dann taufe ich auch einen Planeten!")
_oxi("urknall", "age", "So alt? Und keine einzige Falte!")
_oxi("urknall", "tv", "Mein alter Fernseher zeigt den Urknall? Cool!")
_oxi("urknall", "expand", "Hey, Universum! Warte auf mich!")
_oxi("polarlichter", "green", "Grün ist auch meine Lieblingsfarbe!")
_oxi("polarlichter", "swiss", "In der Schweiz? Ich hol schon mal die Kamera!")
_oxi("polarlichter", "planets", "Polarlichter auf Jupiter? Da will ich hin!")
_oxi("ehtfoto", "ziel", "Sechseinhalb Milliarden Sonnen? Wahnsinn!", "6,5 Milliarden Sonnen? Wahnsinn!")
_oxi("ehtfoto", "daten", "Per Flugzeug? Nicht per E-Mail?")
_oxi("ehtfoto", "bild", "Endlich! Bitte lächeln, Schwarzes Loch!")
_oxi("finsternis2027", "what", "Hey Mond, du stehst im Licht!")
_oxi("finsternis2027", "total", "Sechs Minuten Nacht am Tag? Unheimlich!")
_oxi("finsternis2027", "end", "Meine Brille hab ich schon!")
_oxi("sl-reise", "klein", "Spaghetti-Oxi? Nein danke!")
_oxi("sl-reise", "riese", "Nie mehr zurück? Dann bleib ich lieber hier!")
_oxi("sl-reise", "freunde", "Hallo? Hört mich jemand?")
_oxi("perihel", "hook", "Und warum frier ich dann?")
_oxi("perihel", "july", "Fünf Millionen? Das ist doch viel!")
_oxi("perihel", "axis", "Ach so! Die Erde steht schief!")
def _add(name, key, text, shown=None):
    """extra narrator line at the end of a scene (before Oxi's line), e.g. to reach 60 s"""
    L = VIDEOS[name]; i = max(j for j, l in enumerate(L) if l[0] == key and len(l) < 4)
    L.insert(i + 1, (key, text, shown or text))
_add("sl-reise", "klein", "Forscher nennen das wirklich so: Spaghettifizierung.")
_add("sl-reise", "riese", "Doch zurück kommst du nie mehr. Nicht einmal Licht schafft das.")
_add("sl-reise", "freunde", "Dabei bist du in Wahrheit längst hindurchgefallen.")
_oxi("sterne", "sand", "Mehr als Sand? Dann fang ich gar nicht erst an zu zählen!")
_oxi("sterne", "past", "Gruselig! Ein Geister-Stern!")
_oxi("sterne", "dust", "Ich bin aus Sternenstaub? Darum glitzere ich so!")
_oxi("eismonde", "europa", "Ein Ozean unter dem Eis? Ich hol meine Badehose!")
_oxi("eismonde", "lakes", "Baden in Methan? Lieber nicht!")
_oxi("eismonde", "life", "Hoffentlich finden sie Fische!")
_oxi("neutronensterne", "mass", "So klein und trotzdem so schwer? Unglaublich!")
_oxi("neutronensterne", "spoon", "Ein Teelöffel? Den krieg ich nie hoch!")
_oxi("neutronensterne", "gold", "Gold? Ich will auch einen Neutronenstern!")
_oxi("dunkle-materie", "invisible", "Hallo? Ist da wer?")
_oxi("dunkle-materie", "body", "Huch! Hat mich gerade was gekitzelt?")
_oxi("dunkle-materie", "energy", "Noch rätselhafter? Mir brummt der Kopf!")
_oxi("andromeda", "eye", "Ohne Fernrohr? Ich schau gleich heute Nacht!")
_oxi("andromeda", "crash", "Ein Zusammenstoss im All? Anschnallen!")
_oxi("andromeda", "name", "Milkomeda? Klingt wie ein Milchshake!")
_oxi("finsternis", "cold", "Huch, ist das kalt! Wo ist meine Jacke?")
_oxi("finsternis", "animals", "Gute Nacht, ihr Vögel! Ach nein, es ist ja Mittag!")
_oxi("finsternis", "red", "Blutrot? Das sieht ja gruselig aus!")
_oxi("webb", "gold", "Echtes Gold? Darf ich ein Stück haben?")
_oxi("webb", "shield", "Ein Tennisplatz? Wer spielt mit mir?")
_oxi("webb", "cold", "Minus zweihundert? Ich frier schon beim Zuhören!", "Minus 200? Ich frier schon beim Zuhören!")
_oxi("raketen", "fuel", "Neunzig Prozent Tank? Kein Platz mehr für Snacks!", "90 Prozent Tank? Kein Platz mehr für Snacks!")
_oxi("raketen", "reuse", "Landen und nochmal fliegen? Wie ein Bumerang!")
_oxi("raketen", "loud", "Aua! Das ist ja richtig laut!")
_oxi("weltraumschrott", "tiny", "Hundert Millionen? Da brauch ich einen grossen Staubsauger!")
_oxi("weltraumschrott", "glove", "Hat jemand meinen Handschuh gesehen?")
_oxi("weltraumschrott", "chain", "Oh nein! Schnell aufräumen!")
_oxi("marsrover", "first", "So klein wie eine Mikrowelle? Süss!")
_oxi("marsrover", "heli", "Ein Helikopter auf dem Mars? Ich will mitfliegen!")
_oxi("marsrover", "song", "Alles Gute zum Geburtstag, kleiner Rover!")
_oxi("leben-im-all", "tardi", "Bärtierchen sind meine Helden!")
_oxi("leben-im-all", "wow", "Wow! Wer hat da wohl angerufen?")
_oxi("leben-im-all", "record", "Hoffentlich ist mein Lieblingslied auch drauf!")
_oxi("licht", "earth", "Siebeneinhalb Runden? Mir wird schwindlig!")
_oxi("licht", "limit", "Nicht mal ich? Schade!")
_oxi("licht", "diamond", "Ein Diamant bremst das Licht? Glitzer-Stau!")
_oxi("schwerkraft", "moon", "Juhu, dann kann ich ganz hoch hüpfen!")
_oxi("schwerkraft", "jupiter", "Uff! Ich komm ja gar nicht mehr hoch!")
_oxi("schwerkraft", "weak", "Ein kleiner Magnet gewinnt gegen die Erde? Stark!")
_oxi("dino-asteroid", "size", "So gross? Oh je, arme Dinos!")
_oxi("dino-asteroid", "wave", "Hundert Meter hohe Wellen? Nichts wie weg!", "100 Meter hohe Wellen? Nichts wie weg!")
_oxi("dino-asteroid", "birds", "Der Spatz vor meinem Fenster ist ein Dino?!")
_oxi("sonnenfahrt", "dist", "Sind wir bald da?")
_oxi("sonnenfahrt", "breaks", "Zwanzig Generationen? Dann pack ich viele Snacks ein!", "20 Generationen? Dann pack ich viele Snacks ein!")
_oxi("sonnenfahrt", "probe", "Neun Tage? Ich nehm die Sonde!", "9 Tage? Ich nehm die Sonde!")
_oxi("teeloeffel", "what", "Ein ganzer Stern in einem Löffel?")
_oxi("teeloeffel", "dense", "Und ich dachte, mein Rucksack ist schwer!")
_oxi("teeloeffel", "spin", "Hilfe, mein Kopf dreht sich schon mit!")
_add("teeloeffel", "what", "Dabei wird alles so stark zusammengepresst, dass fast nur noch Neutronen übrig bleiben.")
_add("teeloeffel", "dense", "Dein kleiner Löffel wäre also schwerer als die ganze Menschheit.")
_add("teeloeffel", "spin", "Und seine Schwerkraft würde dich sofort flach wie ein Blatt Papier drücken.")
_oxi("schwarz", "forest", "Ich seh den Wald vor lauter Bäumen nicht!")
_oxi("schwarz", "bright", "Dann bräuchte ich nachts eine Sonnenbrille!")
_oxi("schwarz", "age", "Das Licht ist noch unterwegs? Ich warte!")
_oxi("kometen", "snow", "Ein Schneeball aus dem All? Schneeballschlacht!")
_oxi("kometen", "halley", "Zweitausendeinundsechzig? Hab ich mir notiert!", "2061? Hab ich mir notiert!")
_oxi("kometen", "dart", "Zack! Volltreffer!")
_oxi("gewicht", "moon", "Ich spring bis zu den Sternen!")
_oxi("gewicht", "mars", "Siebenundzwanzig Kilo? Fühlt sich gut an!", "27 Kilo? Fühlt sich gut an!")
_oxi("gewicht", "jupiter", "Uff! Ich bleib lieber auf der Erde!")
_oxi("neptun", "wind", "Huiii! Halt mich fest!")
_oxi("neptun", "lap", "Erst eine Runde? Der ist aber gemütlich!")
_oxi("neptun", "diamonds", "Diamantenregen? Schnell, einen Eimer!")
_oxi("sonne-aus", "light", "Acht Minuten? Dann schnell noch ein Sonnenbad!")
_oxi("sonne-aus", "cold", "Ich hol meinen dicksten Pulli!")
_oxi("sonne-aus", "end", "Puh, da bin ich aber froh!")
_oxi("sonne-820", "licht", "Ich merk gar nichts!")
_oxi("sonne-820", "kreis", "Um gar nichts herum? Komisch!")
_oxi("sonne-820", "dunkel", "Licht aus und ab ins All? Warte auf mich!")
_oxi("funkeln", "air", "Die Sterne zwinkern mir zu!")
_oxi("funkeln", "calm", "Planeten sind also die Ruhigen!")
_oxi("funkeln", "end", "Ich geh gleich raus und teste es!")
_oxi("exoplaneten", "glass", "Glasregen? Da nehm ich lieber einen Schirm!")
_oxi("exoplaneten", "diamond", "Ein Diamant-Planet? Den will ich haben!")
_oxi("exoplaneten", "trappist", "Sieben auf einmal? Wie im Märchen!")
_add("gewicht", "earth", "Sie hängt davon ab, wie gross und wie schwer der Planet ist.")
_add("gewicht", "mars", "Weniger als die Hälfte. Treppensteigen wäre ein Kinderspiel.")
_add("gewicht", "jupiter", "Jeder einzelne Schritt wäre eine echte Qual.")
_add("sonne-820", "licht", "Am Himmel siehst du die Sonne also ganz normal weiter leuchten.")
_add("sonne-820", "schwer", "Damals spürten Messgeräte Schwerkraftwellen von zwei Neutronensternen, fast gleichzeitig mit ihrem Licht.")
_add("sonne-820", "dunkel", "Und im selben Moment fliegt die Erde geradeaus weiter ins All.")
def _ins(name, after_text, text, shown=None):
    """extra narrator line directly after a given line (keeps the story order)"""
    L = VIDEOS[name]; i = next(j for j, l in enumerate(L) if l[1].startswith(after_text))
    L.insert(i + 1, (L[i][0], text, shown or text))
_add("sonne-planeten", "warum", "Doch das letzte Sonnenlicht braucht Zeit, bis es bei ihnen ankommt und zu uns zurückkehrt.")
_add("sonne-planeten", "sterne", "Und der Himmel sieht für uns dann fast aus wie immer.")
_oxi("sonne-planeten", "warum", "Planeten leuchten gar nicht selbst? Schummler!")
_oxi("sonne-planeten", "jupiter", "Halt durch, Jupiter!")
_oxi("sonne-planeten", "neptun", "Acht Stunden? Neptun macht als Letzter das Licht aus!")
_add("pluto-planet", "small", "Fünf Monde hat er trotzdem.")
_ins("pluto-planet", "Zweitausendsechs legten", "Ein Planet muss um die Sonne kreisen, rund sein und seine Bahn freiräumen.")
_add("pluto-planet", "end", "Was meinst du? Schreib es in die Kommentare!")
_oxi("pluto-planet", "small", "Kleiner als der Mond? Aber trotzdem süss!")
_oxi("pluto-planet", "rule", "Nur zwei von drei? Knapp daneben!")
_oxi("pluto-planet", "nh", "Ein Herz? Pluto hat uns trotzdem lieb!")
_add("sonne-flug", "hammer", "Genau so würde die Erde in gerader Linie weiterfliegen.")
_add("sonne-flug", "mond", "Denn die Erde hält ihn mit ihrer eigenen Schwerkraft fest.")
_add("sonne-flug", "rogue", "Planeten ohne Stern, die allein durch die Dunkelheit treiben.")
_oxi("sonne-flug", "hammer", "Huiii, ich flieg mit!")
_oxi("sonne-flug", "mond", "Gut, der Mond kommt mit!")
_oxi("sonne-flug", "proxima", "Vierzigtausend Jahre? Dann nehm ich viele Bücher mit!", "40'000 Jahre? Dann nehm ich viele Bücher mit!")
_oxi("mondlandung", "first", "Ich will der Nächste sein!")
_oxi("mondlandung", "computer", "Mein Handy könnte also zum Mond fliegen?")
_oxi("mondlandung", "flag", "Ups! Ich stell sie wieder auf!")
_oxi("supernova", "bright", "Schnell, Sonnenbrille auf!")
_oxi("supernova", "collapse", "Weniger als eine Sekunde? Blitzschnell!")
_oxi("supernova", "betel", "Wann denn? Ich will's nicht verpassen!")
_add("venus-tag", "year", "Ein Tag ist dort also länger als ein Jahr.")
_add("venus-tag", "solar", "Weil sie sich rückwärts dreht und gleichzeitig um die Sonne läuft.")
_add("venus-tag", "end", "Und ein Tag, der genauso lang ist.")
_oxi("venus-tag", "spin", "Gähn! Die Venus ist aber verschlafen!")
_oxi("venus-tag", "back", "Rückwärts? Die Venus macht alles anders!")
_oxi("venus-tag", "solar", "Hundertsiebzehn Tage? So lange schlaf ich nicht mal!", "117 Tage? So lange schlaf ich nicht mal!")
_oxi("sternschnuppen", "sand", "So klein? Und trotzdem so hell?")
_oxi("sternschnuppen", "perseids", "Hundert pro Stunde? Dann wünsch ich mir ganz viel!", "100 pro Stunde? Dann wünsch ich mir ganz viel!")
_oxi("sternschnuppen", "mars", "Ein Stück Mars auf der Erde? Will ich sehen!")

# ---- Fabrik-Short 2: Was passiert im All ohne Raumanzug? (16.12.2026)
VIDEOS["ohne-raumanzug"] = [
    ("hook", "Deine Spucke kocht.", "Deine Spucke kocht."),
    ("hook", "In zehn Sekunden wird alles schwarz.", "In 10 Sekunden wird alles schwarz."),
    ("hook", "Überlebst du das?", "Überlebst du das?"),
    ("luft", "Der schlimmste Fehler: Luft anhalten!", "Der schlimmste Fehler: Luft anhalten!"),
    ("luft", "Hä? Luft anhalten hilft doch!", "Hä? Luft anhalten hilft doch!", "oxi"),
    ("luft", "Nein! Ohne Druck von außen dehnt sich die Luft aus.", "Nein! Ohne Druck von aussen dehnt sich die Luft aus."),
    ("luft", "Das kann deine Lunge zerreißen.", "Das kann deine Lunge zerreissen."),
    ("spucke", "Und die Spucke?", "Und die Spucke?"),
    ("spucke", "Auf dem Everest kocht Wasser schon bei rund siebzig Grad.", "Auf dem Everest kocht Wasser schon bei rund 70 Grad."),
    ("spucke", "Im All reicht dafür deine Körperwärme.", "Im All reicht dafür deine Körperwärme."),
    ("dick", "Dein Körper schwillt an, vielleicht aufs Doppelte.", "Dein Körper schwillt an, vielleicht aufs Doppelte."),
    ("dick", "Doch du platzt nicht: Die Haut hält!", "Doch du platzt nicht: Die Haut hält!"),
    ("kalt", "Puh! Aber ich erfriere sofort, oder?", "Puh! Aber ich erfriere sofort, oder?", "oxi"),
    ("kalt", "Nein, nicht sofort.", "Nein, nicht sofort."),
    ("kalt", "Das Vakuum isoliert dich wie eine Thermosflasche.", "Das Vakuum isoliert dich wie eine Thermosflasche."),
    ("aus", "Dein größtes Problem: kein Sauerstoff.", "Dein grösstes Problem: kein Sauerstoff."),
    ("aus", "Nach zehn bis fünfzehn Sekunden bist du bewusstlos.", "Nach 10 bis 15 Sekunden bist du bewusstlos."),
    ("jim", "Neunzehnhundertsechsundsechzig, ein NASA-Test in einer fast luftleeren Kammer:", "1966, ein NASA-Test in einer fast luftleeren Kammer:"),
    ("jim", "Bei Jim Löblank löst sich der Luftschlauch am Anzug.", "Bei Jim LeBlanc löst sich der Luftschlauch am Anzug."),
    ("jim", "Das Letzte, was er spürt: Spucke blubbert auf seiner Zunge.", "Das Letzte, was er spürt: Spucke blubbert auf seiner Zunge."),
    ("jim", "Iiih! Und was dann?", "Iiih! Und was dann?", "oxi"),
    ("luftda", "Luft strömt zurück. Jim wacht auf.", "Luft strömt zurück. Jim wacht auf."),
    ("luftda", "Er hat nur Ohrenschmerzen.", "Er hat nur Ohrenschmerzen."),
    ("end", "Du kannst also überleben,", "Du kannst also überleben,"),
    ("end", "wenn dich jemand in rund neunzig Sekunden reinholt.", "wenn dich jemand in rund 90 Sekunden reinholt."),
    ("end", "Wer wäre das? Schreib den Namen!", "Wer wäre das? Schreib den Namen!"),
]

VIDEOS["sandwich-schmuggel"] = [
    ("hook", "Wegen dieses Sandwichs bekam die NASA Ärger. Im US-Kongress!", "Wegen dieses Sandwichs bekam die NASA Ärger. Im US-Kongress!"),
    ("hook", "Was ist an Brot so gefährlich?", "Was ist an Brot so gefährlich?"),
    ("start", "Neunzehnhundertfünfundsechzig. John Young startet mit Gemini drei ins All.", "1965. John Young startet mit Gemini 3 ins All."),
    ("start", "In seiner Anzugtasche: ein geschmuggeltes Sandwich mit Corned Beef.", "In seiner Anzugtasche: ein geschmuggeltes Sandwich mit Corned Beef."),
    ("start", "Hihi! Ein blinder Passagier!", "Hihi! Ein blinder Passagier!", "oxi"),
    ("biss", "Nach knapp zwei Stunden zieht er es heraus.", "Nach knapp 2 Stunden zieht er es heraus."),
    ("biss", "Kommandant Gus Grissom beißt hinein. Und das Brot zerbröselt!", "Kommandant Gus Grissom beisst hinein. Und das Brot zerbröselt!"),
    ("kruemel", "In deiner Küche fallen Krümel auf den Boden.", "In deiner Küche fallen Krümel auf den Boden."),
    ("kruemel", "Im All schweben sie.", "Im All schweben sie."),
    ("kruemel", "Sie können hinter die Instrumente geraten. Oder sogar in deine Lunge!", "Sie können hinter die Instrumente geraten. Oder sogar in deine Lunge!"),
    ("kruemel", "Hilfe! Wo ist der Staubsauger?!", "Hilfe! Wo ist der Staubsauger?!", "oxi"),
    ("weg", "Grissom steckt das Sandwich schnell ein.", "Grissom steckt das Sandwich schnell ein."),
    ("weg", "Nach nicht mal einer Minute ist alles vorbei.", "Nach nicht mal 1 Minute ist alles vorbei."),
    ("kongress", "Aber nicht in Washington! Ein Abgeordneter nennt die Aktion: dumm!", "Aber nicht in Washington! Ein Abgeordneter nennt die Aktion: dumm!"),
    ("kongress", "Die NASA verspricht: Das passiert nie wieder.", "Die NASA verspricht: Das passiert nie wieder."),
    ("tortilla", "Wegen der Krümel essen Astronauten auf der Raumstation heute Tortillas statt Brot.", "Wegen der Krümel essen Astronauten auf der Raumstation heute Tortillas statt Brot."),
    ("shuttle", "Und John Young?", "Und John Young?"),
    ("shuttle", "Neunzehnhunderteinundachtzig ist er Kommandant beim allerersten Flug des Space Shuttle.", "1981 ist er Kommandant beim allerersten Flug des Space Shuttle."),
    ("shuttle", "Mit an Bord, diesmal ganz offiziell: Corned Beef!", "Mit an Bord, diesmal ganz offiziell: Corned Beef!"),
    ("shuttle", "Haha! Er hat doch noch gewonnen!", "Haha! Er hat doch noch gewonnen!", "oxi"),
    ("end", "Was würdest du ins All schmuggeln? Schreib es!", "Was würdest du ins All schmuggeln? Schreib es!"),
]

# ---- Fabrik-Short 4: Das Rätselsignal aus der Küche (17.12.2026)
VIDEOS["mikrowellen-signal"] = [
    ("hook", "Siebzehn Jahre lang stört ein Rätselsignal dieses Teleskop.", "17 Jahre lang stört ein Rätselsignal dieses Teleskop."),
    ("hook", "Der Täter sitzt nur hundert Meter daneben!", "Der Täter sitzt nur 100 Meter daneben!"),
    ("schuessel", "Australien. Das Parks-Teleskop lauscht ins All.", "Australien. Das Parkes-Teleskop lauscht ins All."),
    ("schuessel", "Seine Schüssel ist vierundsechzig Meter breit.", "Seine Schüssel ist 64 Meter breit."),
    ("schuessel", "Wie ein Jumbojet samt Flügeln!", "Wie ein Jumbojet samt Flügeln!"),
    ("blitz", "Ab neunzehnhundertachtundneunzig zeichnet es seltsame Radioblitze auf.", "Ab 1998 zeichnet es seltsame Radioblitze auf."),
    ("blitz", "Kürzer als eine Sekunde.", "Kürzer als 1 Sekunde."),
    ("blitz", "Erst Jahre später fallen sie Forschern auf.", "Erst Jahre später fallen sie Forschern auf."),
    ("blitz", "Aliens! Das sind bestimmt Aliens!", "Aliens! Das sind bestimmt Aliens!", "oxi"),
    ("hirsch", "Sind es Gewitter? Kein Beweis!", "Sind es Gewitter? Kein Beweis!"),
    ("hirsch", "Nun heißen sie Perütone.", "Nun heissen sie Perytone."),
    ("hirsch", "Wie ein Fabelwesen: ein Hirsch mit Flügeln.", "Wie ein Fabelwesen: ein Hirsch mit Flügeln."),
    ("uhr", "Seltsam: Sie kommen meist tagsüber.", "Seltsam: Sie kommen meist tagsüber."),
    ("uhr", "Besonders gern um die Mittagszeit.", "Besonders gern um die Mittagszeit."),
    ("uhr", "Mittag? Da knurrt mir der Bauch!", "Mittag? Da knurrt mir der Bauch!", "oxi"),
    ("jagd", "Zweitausendfünfzehn jagt Doktorandin Emily Petroff mit ihrem Team den Täter.", "2015 jagt Doktorandin Emily Petroff mit ihrem Team den Täter."),
    ("jagd", "Ein Messgerät verrät: Da funkt etwas mit rund zweieinhalb Gigahertz.", "Ein Messgerät verrät: Da funkt etwas mit rund 2,5 Gigahertz."),
    ("jagd", "Wie eine Mikrowelle!", "Wie eine Mikrowelle!"),
    ("test", "Sie testen die Küchen-Mikrowelle.", "Sie testen die Küchen-Mikrowelle."),
    ("test", "Sie läuft, sie piept. Nichts!", "Sie läuft, sie piept. Nichts!"),
    ("test", "Dann reißt jemand die Tür zu früh auf.", "Dann reisst jemand die Tür zu früh auf."),
    ("test", "Boom! Das Signal!", "Boom! Das Signal!"),
    ("welle", "Für einen winzigen Moment entwischen Radiowellen.", "Für einen winzigen Moment entwischen Radiowellen."),
    ("welle", "Und die Schüssel hört sie!", "Und die Schüssel hört sie!"),
    ("welle", "Ups! Ich wollte nur meine Suppe!", "Ups! Ich wollte nur meine Suppe!", "oxi"),
    ("echt", "Aber ganz ähnliche Blitze sind echt.", "Aber ganz ähnliche Blitze sind echt."),
    ("echt", "Sie kommen aus fernen Galaxien!", "Sie kommen aus fernen Galaxien!"),
    ("echt", "Manche setzen in einer Tausendstelsekunde so viel Energie frei", "Manche setzen in 1 Tausendstelsekunde so viel Energie frei"),
    ("echt", "wie die Sonne in drei Tagen.", "wie die Sonne in 3 Tagen."),
    ("end", "Reißt du die Mikrowelle auch zu früh auf? Schreib es!", "Reisst du die Mikrowelle auch zu früh auf? Schreib es!"),
]

# ---- Fabrik-Short 5: Der Strafzettel für die NASA (18.12.2026)
VIDEOS["skylab-strafzettel"] = [
    ("hook", "Eine Raumstation stürzt auf Australien. Und die Nasa kriegt einen Strafzettel!", "Eine Raumstation stürzt auf Australien. Und die NASA kriegt einen Strafzettel!"),
    ("hook", "Bezahlt hat ihn dreißig Jahre später ein ganz anderer.", "Bezahlt hat ihn 30 Jahre später ein ganz anderer."),
    ("station", "Skailäb. Die erste Raumstation der USA, gestartet neunzehnhundertdreiundsiebzig.", "Skylab. Die erste Raumstation der USA, gestartet 1973."),
    ("station", "Siebenundsiebzig Tonnen schwer. So viel wie rund fünfzig Autos.", "77 Tonnen schwer. So viel wie rund 50 Autos."),
    ("sinkt", "Doch die Sonne bläht die Lufthülle der Erde auf.", "Doch die Sonne bläht die Lufthülle der Erde auf."),
    ("sinkt", "Skailäb wird gebremst und sinkt.", "Skylab wird gebremst und sinkt."),
    ("chance", "Niemand weiß genau, wo sie runterkommt.", "Niemand weiss genau, wo sie runterkommt."),
    ("chance", "Die Nasa rechnet: Die Chance, dass ein Mensch getroffen wird: eins zu hundertzweiundfünfzig.", "Die NASA rechnet: Die Chance, dass ein Mensch getroffen wird: 1 zu 152."),
    ("chance", "Schnell! Ich hol meinen Helm!", "Schnell! Ich hol meinen Helm!", "oxi"),
    ("absturz", "Elfter Juli neunzehnhundertneunundsiebzig. Skailäb zerbricht in der Luft.", "11. Juli 1979. Skylab zerbricht in der Luft."),
    ("absturz", "Glühende Trümmer regnen über Westaustralien.", "Glühende Trümmer regnen über Westaustralien."),
    ("absturz", "Zum Glück wird niemand verletzt.", "Zum Glück wird niemand verletzt."),
    ("busse", "Doch die Kleinstadt Esperens sieht das anders: Das ist Abfall!", "Doch die Kleinstadt Esperance sieht das anders: Das ist Abfall!"),
    ("busse", "Die Nasa bekommt eine Buße: vierhundert Dollar. Wegen Littering!", "Die NASA bekommt eine Busse: 400 Dollar. Wegen Littering!"),
    ("busse", "Eine Buße für eine Raumstation?!", "Eine Busse für eine Raumstation?!", "oxi"),
    ("teen", "Ein Siebzehnjähriger aus Esperens fliegt mit Trümmern nach San Francisco.", "Ein 17-Jähriger aus Esperance fliegt mit Trümmern nach San Francisco."),
    ("teen", "Eine Zeitung zahlt ihm dafür zehntausend Dollar!", "Eine Zeitung zahlt ihm dafür 10'000 Dollar!"),
    ("zahlt", "Und der Strafzettel? Die Nasa zahlt nie.", "Und der Strafzettel? Die NASA zahlt nie."),
    ("zahlt", "Zweitausendneun sammelt ein Radiomoderator aus Kalifornien bei seinen Hörern Geld.", "2009 sammelt ein Radiomoderator aus Kalifornien bei seinen Hörern Geld."),
    ("zahlt", "Er schickt die vierhundert Dollar nach Esperens. Fall erledigt!", "Er schickt die 400 Dollar nach Esperance. Fall erledigt!"),
    ("zahlt", "Der beste Radiomoderator der Welt!", "Der beste Radiomoderator der Welt!", "oxi"),
    ("end", "Hätte die Nasa die Buße zahlen müssen?", "Hätte die NASA die Busse zahlen müssen?"),
]

# ---- Fabrik-Short 6: Der kälteste bekannte Ort im Universum (18.12.2026)
VIDEOS["kaeltester-ort"] = [
    ("hook", "Dieser Nebel ist kälter als das leere Weltall.", "Dieser Nebel ist kälter als das leere Weltall."),
    ("hook", "Wie kann etwas kälter sein als nichts?", "Wie kann etwas kälter sein als nichts?"),
    ("leer", "Selbst das leere All hat noch einen Rest Wärme.", "Selbst das leere All hat noch einen Rest Wärme."),
    ("leer", "Das Nachglühen des Urknalls wärmt es auf rund minus zweihundertsiebzig Grad.", "Das Nachglühen des Urknalls wärmt es auf rund -270 Grad."),
    ("nebel", "Doch fünftausend Lichtjahre entfernt liegt der Bumerangnebel.", "Doch 5'000 Lichtjahre entfernt liegt der Bumerangnebel."),
    ("nebel", "Unscharfe Bilder zeigten einst einen Bumerang. Heute eher ein Gespenst aus Gas.", "Unscharfe Bilder zeigten einst einen Bumerang. Heute eher ein Gespenst aus Gas."),
    ("kalt", "Dort misst man rund minus zweihundertzweiundsiebzig Grad.", "Dort misst man rund -272 Grad."),
    ("kalt", "Nur einen Hauch über dem absoluten Nullpunkt.", "Nur einen Hauch über dem absoluten Nullpunkt."),
    ("kalt", "Brrr! Wo ist meine Mütze?!", "Brrr! Wo ist meine Mütze?!", "oxi"),
    ("stern", "In seiner Mitte stirbt ein alter Riesenstern.", "In seiner Mitte stirbt ein alter Riesenstern."),
    ("stern", "Er bläst seine Gashülle ins All. Mit rund hundertsechzig Kilometern pro Sekunde.", "Er bläst seine Gashülle ins All. Mit rund 160 Kilometern pro Sekunde."),
    ("stern", "Damit wärst du in vier Sekunden von Zürich in Berlin!", "Damit wärst du in 4 Sekunden von Zürich in Berlin!"),
    ("kuehl", "Und genau das macht ihn so kalt.", "Und genau das macht ihn so kalt."),
    ("kuehl", "Gas, das sich ausdehnt, kühlt ab.", "Gas, das sich ausdehnt, kühlt ab."),
    ("kuehl", "So funktioniert auch dein Kühlschrank.", "So funktioniert auch dein Kühlschrank."),
    ("kuehl", "Ein Kühlschrank so groß wie ein Nebel?!", "Ein Kühlschrank so gross wie ein Nebel?!", "oxi"),
    ("labor", "Ist er der kälteste Ort überhaupt? Nicht ganz!", "Ist er der kälteste Ort überhaupt? Nicht ganz!"),
    ("labor", "In einem Fallturm in Bremen kühlten Forscher Atome noch viel tiefer.", "In einem Fallturm in Bremen kühlten Forscher Atome noch viel tiefer."),
    ("labor", "Bis auf achtunddreißig Billionstel Grad über dem Nullpunkt.", "Bis auf 38 Billionstel Grad über dem Nullpunkt."),
    ("labor", "Dann zieh ich lieber in den Nebel!", "Dann zieh ich lieber in den Nebel!", "oxi"),
    ("end", "Nebel oder Fallturm: Wo hältst du es länger aus?", "Nebel oder Fallturm: Wo hältst du es länger aus?"),
]

VIDEOS["erde-mit-ringen"] = [
    ("hook", "Die Erde hatte vielleicht schon mal einen Ring. Wie Saturn.", "Die Erde hatte vielleicht schon mal einen Ring. Wie Saturn."),
    ("hook", "Wie sähe das heute über deinem Haus aus?", "Wie sähe das heute über deinem Haus aus?"),
    ("saturn", "Saturns Ringe messen von Kante zu Kante zweihundertzweiundachtzigtausend Kilometer.", "Saturns Ringe messen von Kante zu Kante 282'000 Kilometer."),
    ("saturn", "Fast drei Viertel des Wegs von der Erde zum Mond.", "Fast drei Viertel des Wegs von der Erde zum Mond."),
    ("saturn", "Aber oft nur zehn Meter dick. Wie ein Haus.", "Aber oft nur 10 Meter dick. Wie ein Haus."),
    ("bogen", "Unser Ring wäre kleiner, aber bei uns ein riesiger Bogen am Himmel.", "Unser Ring wäre kleiner, aber bei uns ein riesiger Bogen am Himmel."),
    ("bogen", "Wie ein Regenbogen, der nie verblasst. Tag und Nacht am selben Fleck.", "Wie ein Regenbogen, der nie verblasst. Tag und Nacht am selben Fleck."),
    ("bogen", "Da will ich hochklettern!", "Da will ich hochklettern!", "oxi"),
    ("aequator", "Am Äquator nur eine dünne Linie, senkrecht aus dem Horizont.", "Am Äquator nur eine dünne Linie, senkrecht aus dem Horizont."),
    ("schatten", "Doch der Ring wirft Schatten.", "Doch der Ring wirft Schatten."),
    ("schatten", "Genau auf die Erdhälfte, wo gerade Winter ist.", "Genau auf die Erdhälfte, wo gerade Winter ist."),
    ("schatten", "Die Winter könnten noch kälter werden.", "Die Winter könnten noch kälter werden."),
    ("schatten", "Noch kälter?! Nein danke!", "Noch kälter?! Nein danke!", "oxi"),
    ("krater", "Zurück zum Ring von damals.", "Zurück zum Ring von damals."),
    ("krater", "Vor rund vierhundertsechsundsechzig Millionen Jahren zerbrach wohl ein Asteroid nahe der Erde.", "Vor rund 466 Millionen Jahren zerbrach wohl ein Asteroid nahe der Erde."),
    ("krater", "Einundzwanzig Krater aus jener Zeit lagen alle nahe am damaligen Äquator.", "21 Krater aus jener Zeit lagen alle nahe am damaligen Äquator."),
    ("krater", "Genau dort, wo Ringtrümmer herunterfielen.", "Genau dort, wo Ringtrümmer herunterfielen."),
    ("eiszeit", "Vielleicht hat der Ringschatten sogar eine Eiszeit mitverursacht.", "Vielleicht hat der Ringschatten sogar eine Eiszeit mitverursacht."),
    ("eiszeit", "Hatten die Dinos also einen Ring?!", "Hatten die Dinos also einen Ring?!", "oxi"),
    ("eiszeit", "Nein, Oxi. Die kamen erst über zweihundert Millionen Jahre später.", "Nein, Oxi. Die kamen erst über 200 Millionen Jahre später."),
    ("end", "Würdest du gern unter einem Ring leben?", "Würdest du gern unter einem Ring leben?"),
]

VIDEOS["schnellstes-objekt"] = [
    ('hook', 'Zürich bis New York in dreiunddreißig Sekunden.', 'Zürich bis New York in 33 Sekunden.'),
    ('hook', 'Das schafft ein Ding, das Menschen gebaut haben. Und das Tempo kommt nicht von ihrem Motor.', 'Das schafft ein Ding, das Menschen gebaut haben. Und das Tempo kommt nicht von ihrem Motor.'),
    ('sonde', 'Es ist die Parker Solar Prohb, eine Sonde der NASA.', 'Es ist die Parker Solar Probe, eine Sonde der NASA.'),
    ('sonde', 'Sie wiegt weniger als ein Kleinwagen.', 'Sie wiegt weniger als ein Kleinwagen.'),
    ('rekord', 'Am vierundzwanzigsten Dezember zweitausendvierundzwanzig raste sie an der Sonne vorbei.', 'Am 24. Dezember 2024 raste sie an der Sonne vorbei.'),
    ('rekord', 'Mit sechshundertzweiundneunzigtausend Kilometern pro Stunde.', "Mit 692'000 Kilometern pro Stunde."),
    ('vergleich', 'Von Zürich nach Bern in einer halben Sekunde.', 'Von Zürich nach Bern in einer halben Sekunde.'),
    ('vergleich', 'Einmal um die ganze Erde in dreieinhalb Minuten.', 'Einmal um die ganze Erde in 3,5 Minuten.'),
    ('vergleich', 'Und bis zum Mond in gut einer halben Stunde.', 'Und bis zum Mond in gut einer halben Stunde.'),
    ('vergleich', 'Ich will mitfahren!', 'Ich will mitfahren!', 'oxi'),
    ('hitze', 'Sie kam der Sonne näher als jede Sonde zuvor. Nur sechs Komma eins Millionen Kilometer.', 'Sie kam der Sonne näher als jede Sonde zuvor. Nur 6,1 Millionen Kilometer.'),
    ('hitze', 'Ihr Hitzeschild wird vorne fast tausend Grad heiß.', 'Ihr Hitzeschild wird vorne fast 1000 Grad heiss.'),
    ('hitze', 'Dahinter ist es so warm wie in deinem Wohnzimmer.', 'Dahinter ist es so warm wie in deinem Wohnzimmer.'),
    ('hitze', 'Ich will doch nicht mitfahren!', 'Ich will doch nicht mitfahren!', 'oxi'),
    ('fall', 'Aber woher kommt das ganze Tempo? Von der Sonne selbst.', 'Aber woher kommt das ganze Tempo? Von der Sonne selbst.'),
    ('fall', 'Die Sonde fällt auf sie zu, wie ein Stein in einen Brunnen.', 'Die Sonde fällt auf sie zu, wie ein Stein in einen Brunnen.'),
    ('fall', 'Je näher sie kommt, desto stärker zieht die Sonne. Und desto schneller wird sie.', 'Je näher sie kommt, desto stärker zieht die Sonne. Und desto schneller wird sie.'),
    ('fall', 'Ganz unten ist sie am schnellsten. Dann schwingt sie wieder hinaus.', 'Ganz unten ist sie am schnellsten. Dann schwingt sie wieder hinaus.'),
    ('fall', 'Moment... sie fällt also die ganze Zeit?!', 'Moment... sie fällt also die ganze Zeit?!', 'oxi'),
    ('fall', 'Genau, Oxi. Und verfehlt die Sonne jedes Mal.', 'Genau, Oxi. Und verfehlt die Sonne jedes Mal.'),
    ('end', 'Würdest du einsteigen? Ja oder nein?', 'Würdest du einsteigen? Ja oder nein?'),
]

VIDEOS["sowjetbuerger"] = [
    ('hook', 'Er fliegt ins All. Bei der Landung ist sein Land weg.', 'Er fliegt ins All. Bei der Landung ist sein Land weg.'),
    ('hook', 'Kein Krieg, kein Unfall. Es löst sich auf, während er oben ist.', 'Kein Krieg, kein Unfall. Es löst sich auf, während er oben ist.'),
    ('start', 'Mai neunzehnhunderteinundneunzig. Sergej Krikaljoff startet zur Raumstation Mir.', 'Mai 1991. Sergei Krikaljow startet zur Raumstation Mir.'),
    ('start', 'In seinem Pass steht: Sowjetunion. Geplant sind rund fünf Monate.', 'In seinem Pass steht: Sowjetunion. Geplant sind rund fünf Monate.'),
    ('bleiben', 'Doch im Sommer werden zwei Flüge zusammengelegt. Sein Ersatzmann fliegt nicht.', 'Doch im Sommer werden zwei Flüge zusammengelegt. Sein Ersatzmann fliegt nicht.'),
    ('bleiben', 'Krikaljoff sagt ja und bleibt oben. Eine Rückkehrkapsel ist immer angedockt.', 'Krikaljow sagt ja und bleibt oben. Eine Rückkehrkapsel ist immer angedockt.'),
    ('unten', 'Dann, im September, heißt seine Heimatstadt Leningrad plötzlich Sankt Petersburg.', 'Dann, im September, heisst seine Heimatstadt Leningrad plötzlich Sankt Petersburg.'),
    ('unten', 'Als kämst du aus den Ferien, und deine Stadt hat einen neuen Namen.', 'Als kämst du aus den Ferien, und deine Stadt hat einen neuen Namen.'),
    ('unten', 'Sein Startplatz Baikonur liegt bald im Ausland: in Kasachstan.', 'Sein Startplatz Baikonur liegt bald im Ausland: in Kasachstan.'),
    ('unten', 'Moment... wo landet er denn jetzt?!', 'Moment... wo landet er denn jetzt?!', 'oxi'),
    ('dezember', 'Am sechsundzwanzigsten Dezember neunzehnhunderteinundneunzig gibt es die Sowjetunion nicht mehr.', 'Am 26. Dezember 1991 gibt es die Sowjetunion nicht mehr.'),
    ('dezember', 'Er kreist da oben, als Bürger eines Landes, das nicht mehr existiert.', 'Er kreist da oben, als Bürger eines Landes, das nicht mehr existiert.'),
    ('dezember', 'Waaas? Einfach weg?!', 'Waaas? Einfach weg?!', 'oxi'),
    ('landung', 'Erst am fünfundzwanzigsten März neunzehnhundertzweiundneunzig landet er. Im Ausland, in Kasachstan. Nach dreihundertelf Tagen.', 'Erst am 25. März 1992 landet er. Im Ausland, in Kasachstan. Nach 311 Tagen.'),
    ('landung', 'Er hat die Erde fast fünftausend Mal umrundet.', 'Er hat die Erde fast 5000 Mal umrundet.'),
    ('landung', 'Bleich und geschwächt steigt er aus. Gestartet als Sowjetbürger, gelandet als Russe.', 'Bleich und geschwächt steigt er aus. Gestartet als Sowjetbürger, gelandet als Russe.'),
    ('landung', 'Willkommen zurück... im neuen Land!', 'Willkommen zurück... im neuen Land!', 'oxi'),
    ('landung', 'Man nennt ihn: den letzten Bürger der Sowjetunion.', 'Man nennt ihn: den letzten Bürger der Sowjetunion.'),
    ('end', 'Wärst du oben geblieben?', 'Wärst du oben geblieben?'),
]

VIDEOS["titan-fliegen"] = [
    ('hook', 'Auf diesem Mond kannst du fliegen. Mit Flügeln an den Armen.', 'Auf diesem Mond kannst du fliegen. Mit Flügeln an den Armen.'),
    ('hook', 'Kein Motor. Nur Anlauf. Wie das geht? Zwei Tricks.', 'Kein Motor. Nur Anlauf. Wie das geht? Zwei Tricks.'),
    ('titan', 'Es ist Titan, der größte Saturnmond. Größer als der Planet Merkur.', 'Es ist Titan, der grösste Saturnmond. Grösser als der Planet Merkur.'),
    ('luft', 'Trick eins: Die Luft aus Stickstoff ist am Boden viermal dichter als bei uns.', 'Trick eins: Die Luft aus Stickstoff ist am Boden viermal dichter als bei uns.'),
    ('schwer', 'Trick zwei: Die Schwerkraft ist nur ein Siebtel so stark.', 'Trick zwei: Die Schwerkraft ist nur ein Siebtel so stark.'),
    ('schwer', 'Wiegst du hier siebzig Kilo, fühlst du dich dort an wie zehn. So schwer wie ein voller Putzeimer.', 'Wiegst du hier 70 Kilo, fühlst du dich dort an wie 10. So schwer wie ein voller Putzeimer.'),
    ('schwer', 'Ich wiege dort ja fast nichts!', 'Ich wiege dort ja fast nichts!', 'oxi'),
    ('flug', 'Studenten aus Lester haben nachgerechnet: Mit einem Flügelanzug reichen vierzig Kilometer pro Stunde Anlauf.', 'Studenten aus Leicester haben nachgerechnet: Mit einem Flügelanzug reichen 40 km/h Anlauf.'),
    ('flug', 'So schnell sprintet Jusehn Bolt. Mit dreimal größeren Flügeln reichen gut zwanzig Kilometer pro Stunde. Dann hebst du ab und gleitest.', 'So schnell sprintet Usain Bolt. Mit dreimal grösseren Flügeln reichen gut 20 km/h. Dann hebst du ab und gleitest.'),
    ('flug', 'Anlauf nehmen... und abheben!', 'Anlauf nehmen... und abheben!', 'oxi'),
    ('haken', 'Aber auf Titan ist es minus hundertneunundsiebzig Grad kalt.', 'Aber auf Titan ist es minus 179 Grad kalt.'),
    ('haken', 'Einen Druckanzug brauchst du nicht. Aber einen beheizten Anzug mit Helm und Sauerstoff.', 'Einen Druckanzug brauchst du nicht. Aber einen beheizten Anzug mit Helm und Sauerstoff.'),
    ('haken', 'Unter dir liegen Seen. Nicht aus Wasser, sondern aus flüssigem Methan und Ethan.', 'Unter dir liegen Seen. Nicht aus Wasser, sondern aus flüssigem Methan und Ethan.'),
    ('haken', 'Bitte nicht reinfallen!', 'Bitte nicht reinfallen!', 'oxi'),
    ('drohne', 'Die NASA schickt schon eine Flugdrohne hin: Drägenflai. Start zweitausendachtundzwanzig, Ankunft zweitausendvierunddreißig.', 'Die NASA schickt schon eine Flugdrohne hin: Dragonfly. Start 2028, Ankunft 2034.'),
    ('end', 'Würdest du dort fliegen? Ja oder nein?', 'Würdest du dort fliegen? Ja oder nein?'),
]

VIDEOS["tunnel-erde"] = [
    ('hook', 'Spring in dieses Loch. In achtunddreißig Minuten stehst du in Neuseeland.', 'Spring in dieses Loch. In 38 Minuten stehst du in Neuseeland.'),
    ('hook', 'Aber nur, wenn du am Ende eines nicht vergisst.', 'Aber nur, wenn du am Ende eines nicht vergisst.'),
    ('tunnel', 'Der Tunnel ist luftleer und geht quer durch die ganze Erde: zwölftausendsiebenhundert Kilometer, mitten durch den Erdkern.', "Der Tunnel ist luftleer und geht quer durch die ganze Erde: 12'700 Kilometer, mitten durch den Erdkern."),
    ('ziel', 'Aus der Schweiz kämst du am Grund des Pazifiks raus. Darum starten wir in Spanien. Genau gegenüber liegt Neuseeland.', 'Aus der Schweiz kämst du am Grund des Pazifiks raus. Darum starten wir in Spanien. Genau gegenüber liegt Neuseeland.'),
    ('ziel', 'Ich pack schon mal die Sonnencreme ein!', 'Ich pack schon mal die Sonnencreme ein!', 'oxi'),
    ('fall', 'Du fällst immer schneller. Im Erdmittelpunkt bist du über achtundzwanzigtausend Kilometer pro Stunde schnell.', "Du fällst immer schneller. Im Erdmittelpunkt bist du über 28'000 Kilometer pro Stunde schnell."),
    ('fall', 'Mehr als dreißigmal schneller als ein Passagierflugzeug.', 'Mehr als dreissigmal schneller als ein Passagierflugzeug.'),
    ('fall', 'Mir wird schlecht!', 'Mir wird schlecht!', 'oxi'),
    ('brems', 'Danach zieht dich die Erde zurück. Du bremst ab, bis auf null.', 'Danach zieht dich die Erde zurück. Du bremst ab, bis auf null.'),
    ('brems', 'Nach achtunddreißig Minuten kommst du oben an. So lange wie eine Pizzalieferung.', 'Nach 38 Minuten kommst du oben an. So lange wie eine Pizzalieferung.'),
    ('rand', 'Der Trick: Am Rand stehst du kurz still. Halt dich fest!', 'Der Trick: Am Rand stehst du kurz still. Halt dich fest!'),
    ('pendel', 'Sonst fällst du zurück. Und wieder. Hin und her wie ein Pendel, für immer.', 'Sonst fällst du zurück. Und wieder. Hin und her wie ein Pendel, für immer.'),
    ('pendel', 'Ich will aussteigen!', 'Ich will aussteigen!', 'oxi'),
    ('real', 'Nur: Bohren können wir so ein Loch nicht. Das tiefste Loch der Welt ist gerade mal zwölf Kilometer tief. Und im Erdkern ist es über fünftausend Grad heiß.', 'Nur: Bohren können wir so ein Loch nicht. Das tiefste Loch der Welt ist gerade mal 12 Kilometer tief. Und im Erdkern ist es über 5000 Grad heiss.'),
    ('end', 'Würdest du springen? Ja oder nein?', 'Würdest du springen? Ja oder nein?'),
]

VIDEOS["wasserspeicher"] = [
    ('hook', 'Diese Wolke hat hundertvierzig Billionen Mal so viel Wasser wie alle Ozeane.', 'Diese Wolke hat 140 Billionen Mal so viel Wasser wie alle Ozeane.'),
    ('hook', 'Aber trinken könntest du davon keinen einzigen Schluck.', 'Aber trinken könntest du davon keinen einzigen Schluck.'),
    ('ort', 'Die Wolke umgibt ein Schwarzes Loch. Zwanzig Milliarden Mal schwerer als die Sonne.', 'Die Wolke umgibt ein Schwarzes Loch. 20 Milliarden Mal schwerer als die Sonne.'),
    ('ort', 'Sein Name klingt wie ein Passwort: A P M null acht zwei sieben neun.', 'Sein Name klingt wie ein Passwort: APM 08279+5255.'),
    ('quasar', 'Es frisst Gas und strahlt dabei so viel Energie ab wie tausend Billionen Sonnen.', 'Es frisst Gas und strahlt dabei so viel Energie ab wie tausend Billionen Sonnen.'),
    ('quasar', 'Ich brauch eine Sonnenbrille!', 'Ich brauch eine Sonnenbrille!', 'oxi'),
    ('wolke', 'Dieser Wasserdampf reicht über Hunderte Lichtjahre.', 'Dieser Wasserdampf reicht über Hunderte Lichtjahre.'),
    ('tropfen', 'Schrumpf alle Ozeane der Erde auf einen einzigen Tropfen.', 'Schrumpf alle Ozeane der Erde auf einen einzigen Tropfen.'),
    ('tropfen', 'Dann füllt diese Wolke rund zweitausendachthundert Olympia-Schwimmbecken.', 'Dann füllt diese Wolke rund 2800 Olympia-Schwimmbecken.'),
    ('milch', 'Unsere ganze Milchstraße hat viertausend Mal weniger Wasserdampf.', 'Unsere ganze Milchstrasse hat 4000 Mal weniger Wasserdampf.'),
    ('schluck', 'Und warum kein Schluck? Der Dampf ist minus dreiundfünfzig Grad kalt.', 'Und warum kein Schluck? Der Dampf ist minus 53 Grad kalt.'),
    ('schluck', 'Und dreihundert Billionen Mal dünner als die Luft auf der Erde.', 'Und 300 Billionen Mal dünner als die Luft auf der Erde.'),
    ('schluck', 'Aber ich hab Durst!', 'Aber ich hab Durst!', 'oxi'),
    ('zeit', 'Und ihr Licht war zwölf Milliarden Jahre zu uns unterwegs.', 'Und ihr Licht war 12 Milliarden Jahre zu uns unterwegs.'),
    ('zeit', 'Wir sehen Wasser aus einer Zeit, als das Universum erst eins Komma sechs Milliarden Jahre alt war.', 'Wir sehen Wasser aus einer Zeit, als das Universum erst 1,6 Milliarden Jahre alt war.'),
    ('zeit', 'Wasser gab es also schon kurz nach dem Urknall.', 'Wasser gab es also schon kurz nach dem Urknall.'),
    ('zeit', 'Uraltes Wasser?! Das ist abgelaufen!', 'Uraltes Wasser?! Das ist abgelaufen!', 'oxi'),
    ('end', 'Würdest du uraltes Weltraumwasser trinken?', 'Würdest du uraltes Weltraumwasser trinken?'),
]

VIDEOS["mars-einheiten"] = [
    ('hook', 'Diese Sonde flog sechshundertneunundsechzig Millionen Kilometer und scheiterte an einer Umrechnung.', 'Diese Sonde flog 669 Millionen Kilometer und scheiterte an einer Umrechnung.'),
    ('hook', 'Preis des Fehlers: rund hundertfünfundzwanzig Millionen Dollar.', 'Preis des Fehlers: rund 125 Millionen Dollar.'),
    ('start', 'Dezember neunzehnhundertachtundneunzig: Der Mars Climate Orbiter startet. Neuneinhalb Monate Flug zum Mars.', 'Dezember 1998: Der Mars Climate Orbiter startet. 9,5 Monate Flug zum Mars.'),
    ('duesen', 'Weil sein Solarpanel nur auf einer Seite sitzt, muss er fast jeden Tag kleine Düsen zünden.', 'Weil sein Solarpanel nur auf einer Seite sitzt, muss er fast jeden Tag kleine Düsen zünden.'),
    ('teams', 'Wie stark die Stöße sind, berechnet ein Programm der Firma Lockheed Martin. Die Flugbahn steuern Ingenieure der NASA.', 'Wie stark die Stösse sind, berechnet ein Programm der Firma Lockheed Martin. Die Flugbahn steuern Ingenieure der NASA.'),
    ('teams', 'Klingt nach Teamwork!', 'Klingt nach Teamwork!', 'oxi'),
    ('einheit', 'Nur: Das Programm liefert die Werte in amerikanischen Pfund-Einheiten. Die NASA liest sie metrisch, in Newton.', 'Nur: Das Programm liefert die Werte in amerikanischen Pfund-Einheiten. Die NASA liest sie metrisch, in Newton.'),
    ('rezept', 'Als stünde im Rezept nur «zweihundert Zucker». Gramm oder Pfund? Keiner hakt nach.', 'Als stünde im Rezept nur «200 Zucker». Gramm oder Pfund? Keiner hakt nach.'),
    ('faktor', 'Jeder Düsenstoß war rund viereinhalbmal stärker, als die Navigation glaubte.', 'Jeder Düsenstoss war rund 4,5-mal stärker, als die Navigation glaubte.'),
    ('drift', 'Monatelang driftet die Sonde ganz langsam vom Kurs ab. Es gibt Hinweise, doch niemand findet die Ursache.', 'Monatelang driftet die Sonde ganz langsam vom Kurs ab. Es gibt Hinweise, doch niemand findet die Ursache.'),
    ('drift', 'Ähm… ist das schlimm?', 'Ähm… ist das schlimm?', 'oxi'),
    ('ankunft', 'Dreiundzwanzigster September neunzehnhundertneunundneunzig. Geplant sind hundertfünfzig Kilometer über dem Mars. Tatsächlich sind es nur rund sechzig.', '23. September 1999. Geplant sind 150 Kilometer über dem Mars. Tatsächlich sind es nur rund 60.'),
    ('verglueht', 'Unter rund fünfundachtzig Kilometern überlebt die Sonde nicht. Sie verschwindet hinter dem Mars und meldet sich nie wieder.', 'Unter rund 85 Kilometern überlebt die Sonde nicht. Sie verschwindet hinter dem Mars und meldet sich nie wieder.'),
    ('verglueht', 'Wegen Pfund?! Echt jetzt?!', 'Wegen Pfund?! Echt jetzt?!', 'oxi'),
    ('wort', 'Eine einzige Umrechnung hätte sie gerettet: mal vier Komma vier fünf.', 'Eine einzige Umrechnung hätte sie gerettet: mal 4,45.'),
    ('end', 'Metrisch oder amerikanisch: Was ist logischer?', 'Metrisch oder amerikanisch: Was ist logischer?'),
]

VIDEOS["mond-golf"] = [
    ('hook', 'Ein Astronaut schlug auf dem Mond Golf. Angeblich meilenweit.', 'Ein Astronaut schlug auf dem Mond Golf. Angeblich meilenweit.'),
    ('hook', 'Fünfzig Jahre später hat jemand nachgemessen.', '50 Jahre später hat jemand nachgemessen.'),
    ('socke', 'Alan Shepard, Kommandant von Apollo vierzehn, hat zwei Golfbälle in einer Socke dabei.', 'Alan Shepard, Kommandant von Apollo 14, hat zwei Golfbälle in einer Socke dabei.'),
    ('schlaeger', 'Sein Schläger: der Stiel eines Werkzeugs für Mondgestein, unten der Kopf eines Eisen sechs.', 'Sein Schläger: der Stiel eines Werkzeugs für Mondgestein, unten der Kopf eines Eisen 6.'),
    ('schlaeger', 'Ein Werkzeug als Golfschläger?!', 'Ein Werkzeug als Golfschläger?!', 'oxi'),
    ('anzug', 'Der Raumanzug ist so steif, dass er nur mit einer Hand schlagen kann. Seine Füße sieht er kaum.', 'Der Raumanzug ist so steif, dass er nur mit einer Hand schlagen kann. Seine Füsse sieht er kaum.'),
    ('schwerkraft', 'Dafür hilft der Mond: sechsmal weniger Schwerkraft und keine Luft, die bremst.', 'Dafür hilft der Mond: 6-mal weniger Schwerkraft und keine Luft, die bremst.'),
    ('schlag', 'Sechster Februar neunzehnhunderteinundsiebzig, live im Fernsehen. Der erste Ball landet in einem Krater daneben.', '6. Februar 1971, live im Fernsehen. Der erste Ball landet in einem Krater daneben.'),
    ('schlag', 'Oje… voll daneben!', 'Oje… voll daneben!', 'oxi'),
    ('meilen', 'Den zweiten trifft er besser. Der fliegt, sagt Shepard, meilen- und meilenweit.', 'Den zweiten trifft er besser. Der fliegt, sagt Shepard, meilen- und meilenweit.'),
    ('messung', 'Zweitausendeinundzwanzig wertet der Bildexperte Andy Saunders den alten Film und Fotos aus der Mondumlaufbahn aus.', '2021 wertet der Bildexperte Andy Saunders den alten Film und Fotos aus der Mondumlaufbahn aus.'),
    ('ergebnis', 'Ergebnis: Ball eins flog rund zweiundzwanzig Meter. Ball zwei rund siebenunddreißig.', 'Ergebnis: Ball 1 flog rund 22 Meter. Ball 2 rund 37.'),
    ('ergebnis', 'Meilenweit?! Echt jetzt?!', 'Meilenweit?! Echt jetzt?!', 'oxi'),
    ('becken', 'Das ist nicht einmal ein Olympia-Schwimmbecken lang. Mit einem Eisen sechs schafft ein Hobbygolfer auf der Erde weit über hundert Meter.', 'Das ist nicht einmal ein Olympia-Schwimmbecken lang. Mit einem Eisen 6 schafft ein Hobbygolfer auf der Erde weit über 100 Meter.'),
    ('museum', 'Der Schläger hängt heute in einem Golfmuseum in den USA. Die Bälle liegen noch immer auf dem Mond.', 'Der Schläger hängt heute in einem Golfmuseum in den USA. Die Bälle liegen noch immer auf dem Mond.'),
    ('end', 'Hättest du weiter als siebenunddreißig Meter geschlagen?', 'Hättest du weiter als 37 Meter geschlagen?'),
]

VIDEOS["filzstift"] = [
    ('hook', 'Auf dem Mond bricht der Schalter für den Heimflug ab.', 'Auf dem Mond bricht der Schalter für den Heimflug ab.'),
    ('hook', 'Und die Rettung steckt auch in deinem Etui.', 'Und die Rettung steckt auch in deinem Etui.'),
    ('fund', 'Juli neunzehnhundertneunundsechzig: Neil Armstrong und Buzz Aldrin kommen vom Mondspaziergang zurück.', 'Juli 1969: Neil Armstrong und Buzz Aldrin kommen vom Mondspaziergang zurück.'),
    ('fund', 'Da sieht Aldrin etwas Schwarzes im Staub, kleiner als eine Haselnuss.', 'Da sieht Aldrin etwas Schwarzes im Staub, kleiner als eine Haselnuss.'),
    ('fund', 'Äh… gehört der Knopf irgendwo hin?', 'Äh… gehört der Knopf irgendwo hin?', 'oxi'),
    ('schalter', 'Und wie! Er gehört zur Sicherung fürs Triebwerk. Ohne sie kein Start.', 'Und wie! Er gehört zur Sicherung fürs Triebwerk. Ohne sie kein Start.'),
    ('schalter', 'Vermutlich blieb in der engen Kabine einer mit dem Rucksack hängen.', 'Vermutlich blieb in der engen Kabine einer mit dem Rucksack hängen.'),
    ('nacht', 'Stundenlang sucht Houston nach einer Lösung. Und die zwei sollen schlafen.', 'Stundenlang sucht Houston nach einer Lösung. Und die zwei sollen schlafen.'),
    ('nacht', 'Schlafen?! Jetzt?!', 'Schlafen?! Jetzt?!', 'oxi'),
    ('loch', 'Am Morgen: noch immer keine Lösung. Der Rest steckt in einem kleinen Loch.', 'Am Morgen: noch immer keine Lösung. Der Rest steckt in einem kleinen Loch.'),
    ('loch', 'Finger rein? Lieber nicht, da ist Strom drauf. Etwas aus Metall? Noch schlechter.', 'Finger rein? Lieber nicht, da ist Strom drauf. Etwas aus Metall? Noch schlechter.'),
    ('stift', 'Dann greift Aldrin in seine Schultertasche und zieht einen Filzstift heraus.', 'Dann greift Aldrin in seine Schultertasche und zieht einen Filzstift heraus.'),
    ('stift', 'Einen Filzstift?! Im Ernst?!', 'Einen Filzstift?! Im Ernst?!', 'oxi'),
    ('stift', 'Vorne kein Metall, und er passt ins Loch. Aldrin drückt. Klick!', 'Vorne kein Metall, und er passt ins Loch. Aldrin drückt. Klick!'),
    ('start', 'Das Triebwerk zündet! Erst zum Mutterschiff, dann nach Hause.', 'Das Triebwerk zündet! Erst zum Mutterschiff, dann nach Hause.'),
    ('preis', 'Zweitausendsechsundzwanzig wird der Stift samt Knopf versteigert: für über achthundertfünfzigtausend Dollar. Dabei ist er eingetrocknet!', "2026 wird der Stift samt Knopf versteigert: für über 850'000 Dollar. Dabei ist er eingetrocknet!"),
    ('etui', 'Ich schau sofort in mein Etui!', 'Ich schau sofort in mein Etui!', 'oxi'),
]

VIDEOS["schnellstes-objekt-3d"] = [
    ('hook', 'Zürich bis New York in dreiunddreißig Sekunden.', 'Zürich bis New York in 33 Sekunden.'),
    ('hook', 'Das schafft ein Ding, das Menschen gebaut haben. Und das Tempo kommt nicht von ihrem Motor.', 'Das schafft ein Ding, das Menschen gebaut haben. Und das Tempo kommt nicht von ihrem Motor.'),
    ('sonde', 'Es ist die Parker Solar Prohb, eine Sonde der NASA.', 'Es ist die Parker Solar Probe, eine Sonde der NASA.'),
    ('sonde', 'Sie wiegt weniger als ein Kleinwagen.', 'Sie wiegt weniger als ein Kleinwagen.'),
    ('rekord', 'Am vierundzwanzigsten Dezember zweitausendvierundzwanzig raste sie an der Sonne vorbei.', 'Am 24. Dezember 2024 raste sie an der Sonne vorbei.'),
    ('rekord', 'Mit sechshundertzweiundneunzigtausend Kilometern pro Stunde.', "Mit 692'000 Kilometern pro Stunde."),
    ('vergleich', 'Von Zürich nach Bern in einer halben Sekunde.', 'Von Zürich nach Bern in einer halben Sekunde.'),
    ('vergleich', 'Einmal um die ganze Erde in dreieinhalb Minuten.', 'Einmal um die ganze Erde in 3,5 Minuten.'),
    ('vergleich', 'Und bis zum Mond in gut einer halben Stunde.', 'Und bis zum Mond in gut einer halben Stunde.'),
    ('vergleich', 'Ich will mitfahren!', 'Ich will mitfahren!', 'oxi'),
    ('hitze', 'Sie kam der Sonne näher als jede Sonde zuvor. Nur sechs Komma eins Millionen Kilometer.', 'Sie kam der Sonne näher als jede Sonde zuvor. Nur 6,1 Millionen Kilometer.'),
    ('hitze', 'Ihr Hitzeschild wird vorne fast tausend Grad heiß.', 'Ihr Hitzeschild wird vorne fast 1000 Grad heiss.'),
    ('hitze', 'Dahinter ist es so warm wie in deinem Wohnzimmer.', 'Dahinter ist es so warm wie in deinem Wohnzimmer.'),
    ('hitze', 'Äh… ich will doch nicht mitfahren!', 'Äh… ich will doch nicht mitfahren!', 'oxi'),
    ('fall', 'Aber woher kommt das ganze Tempo? Von der Sonne selbst.', 'Aber woher kommt das ganze Tempo? Von der Sonne selbst.'),
    ('fall', 'Die Sonde fällt auf sie zu, wie ein Stein in einen Brunnen.', 'Die Sonde fällt auf sie zu, wie ein Stein in einen Brunnen.'),
    ('fall', 'Je näher sie kommt, desto stärker zieht die Sonne. Und desto schneller wird sie.', 'Je näher sie kommt, desto stärker zieht die Sonne. Und desto schneller wird sie.'),
    ('fall', 'Ganz unten ist sie am schnellsten. Dann schwingt sie wieder hinaus.', 'Ganz unten ist sie am schnellsten. Dann schwingt sie wieder hinaus.'),
    ('ende', 'Moment… sie fällt also die ganze Zeit?!', 'Moment… sie fällt also die ganze Zeit?!', 'oxi'),
    ('ende', 'Genau, Oxi. Und verfehlt die Sonne jedes Mal.', 'Genau, Oxi. Und verfehlt die Sonne jedes Mal.'),
    ('ende', 'Ich nehm lieber das Flugzeug!', 'Ich nehm lieber das Flugzeug!', 'oxi'),
]
# ---- Neue Videos: je eine eigene Datei lines.d/<name>.py mit VIDEOS["<name>"] = [...] (keine Konflikte, wenn mehrere Agenten gleichzeitig arbeiten)
import glob as _g, os as _o
for _f in sorted(_g.glob(_o.path.join(_o.path.dirname(_o.path.abspath(__file__)), "lines.d", "*.py"))): exec(compile(open(_f, encoding="utf-8").read(), _f, "exec"))
VIDEOS["earthrise-3d"] = [     # Umbau von earthrise (22.12.2026); Helmut-Zeilen 1 und 3 sind die alten Aufnahmen
    ('hook', 'Dieses Weihnachtsfoto ging um die Welt.', 'Dieses Weihnachtsfoto ging um die Welt.'),
    ('hook', 'Und drei Astronauten hätten es fast verpasst!', 'Und drei Astronauten hätten es fast verpasst!'),
    ('apollo', 'Mit Apollo acht flogen drei Astronauten als erste Menschen zum Mond.', 'Mit Apollo 8 flogen drei Astronauten als erste Menschen zum Mond.'),
    ('apollo', 'Moment… habt ihr den Herd ausgemacht?!', 'Moment… habt ihr den Herd ausgemacht?!', 'oxi'),
    ('orbit', 'An Heiligabend kreisten sie um den Mond.', 'An Heiligabend kreisten sie um den Mond.'),
    ('orbit', 'Drei Runden lang sah keiner die Erde aufgehen: Die Fenster zeigten in die falsche Richtung!', 'Drei Runden lang sah keiner die Erde aufgehen. Die Fenster zeigten in die falsche Richtung!'),
    ('rise', 'Plötzlich tauchte die Erde über dem Mondhorizont auf.', 'Plötzlich tauchte die Erde über dem Mondhorizont auf.'),
    ('rise', 'Astronaut Bill Anders griff sofort zur Kamera.', 'Astronaut Bill Anders griff sofort zur Kamera.'),
    ('film', 'Klick! Aber der Film war nur schwarz-weiß.', 'Klick! Aber der Film war nur schwarz-weiss.'),
    ('film', 'Schwarz-weiß?! Aber ich bin doch bunt!', 'Schwarz-weiss?! Aber ich bin doch bunt!', 'oxi'),
    ('suche', 'Fast eine halbe Minute lang suchten sie hektisch einen Farbfilm.', 'Fast eine halbe Minute lang suchten sie hektisch einen Farbfilm.'),
    ('suche', 'Zu spät: Die Erde war weg!', 'Zu spät: Die Erde war weg!'),
    ('fund', 'Da rief Jim Lovell: Hier ist sie, im anderen Fenster!', 'Da rief Jim Lovell: Hier ist sie, im anderen Fenster!'),
    ('fund', 'Klick! In Farbe.', 'Klick! In Farbe.'),
    ('daumen', 'Lovell hob den Daumen ans Fenster, und die ganze Erde verschwand dahinter.', 'Lovell hob den Daumen ans Fenster, und die ganze Erde verschwand dahinter.'),
    ('daumen', 'Mit dreieinhalb Milliarden Menschen!', 'Mit dreieinhalb Milliarden Menschen!'),
    ('daumen', 'He, wer hat das Licht ausgemacht?', 'He, wer hat das Licht ausgemacht?', 'oxi'),
    ('schluss', 'Später sagte Anders: Wir flogen los, um den Mond zu erkunden.', 'Später sagte Anders: Wir flogen los, um den Mond zu erkunden.'),
    ('schluss', 'Und entdeckten die Erde.', 'Und entdeckten die Erde.'),
]
