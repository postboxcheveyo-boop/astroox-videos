# Langes Video 7: Wo überlebst du ohne Raumanzug am längsten?
# (scene, spoken text with ß, shown caption or None = spoken with ß -> ss)
# Spannungsaufbau: Einsatz «ohne Raumanzug, ein Ding darf mit» · Gegenstand: Oxis Luftballon, gezeigt in hook, unterwegs in titan, eingelöst in wolken.

CHAPTERS = [
    ("hook",    None,                 "Einstieg"),
    ("merkur",  "Merkur",             "Merkur"),
    ("mars",    "Mars",               "Mars"),
    ("venus",   "Venus: unten",       "Venus: unten"),
    ("jupiter", "Jupiter und Saturn", "Jupiter und Saturn"),
    ("uranus",  "Uranus und Neptun",  "Uranus und Neptun"),
    ("titan",   "Titan",              "Titan"),
    ("wolken",  "Der Gewinner",       "Der Gewinner"),
    ("fazit",   None,                 "Die Antwort"),
]

_L = [
    # ---------------------------------------------------------------- Einstieg (k1)
    ('hook', 'Kein Raumanzug. Kein Helm. Auf welchem Planeten hältst du am längsten durch?', None),
    ('hook', 'Oxi testet sie alle. Und er darf genau ein Ding mitnehmen. Er nimmt einen Luftballon.', None),
    ('hook', 'Klingt dumm. Merk ihn dir trotzdem.', None),
    ('teaser', 'Auf manchen Planeten wirst du ohnmächtig, bevor dein Schuh gebunden ist.', None),
    ('teaser', 'Aber an einem Ort da draußen ist es so warm wie an einem Sommertag. Und der Luftdruck reicht zum Leben.', None),
    ('teaser', 'Welcher ist es? Die Stoppuhr läuft.', None),
    # ---------------------------------------------------------------- Merkur (k1)
    ("merkur", "Erster Halt: Merkur. Am Tag wird der Boden bis zu vierhundertdreißig Grad heiß. In der Nacht fällt er auf minus hundertachtzig.", "Erster Halt: Merkur. Am Tag wird der Boden bis zu 430 Grad heiss. In der Nacht fällt er auf -180."),
    ("merkur", "Du würdest also verbrennen oder erfrieren? Nein. Dafür fehlt dir die Zeit.", None),
    ("merkur", "Merkur hat fast keine Luft. Und ohne Luftdruck ist schon nach zehn bis fünfzehn Sekunden Schluss.", "Merkur hat fast keine Luft. Und ohne Luftdruck ist schon nach 10 bis 15 Sekunden Schluss."),
    ("leblanc", "Woher man das weiß? Aus einem Unfall. In den Sechzigerjahren testet die NASA einen Raumanzug in einer Vakuumkammer. Plötzlich löst sich ein Schlauch.", "Woher man das weiss? Aus einem Unfall. In den Sechzigerjahren testet die NASA einen Raumanzug in einer Vakuumkammer. Plötzlich löst sich ein Schlauch."),
    ("leblanc", "Nach rund vierzehn Sekunden wird der Techniker ohnmächtig. Das Letzte, was er spürt: Die Spucke auf seiner Zunge fängt an zu kochen.", "Nach rund 14 Sekunden wird der Techniker ohnmächtig. Das Letzte, was er spürt: Die Spucke auf seiner Zunge fängt an zu kochen."),
    ("leblanc", "Sofort strömt wieder Luft in die Kammer. Er überlebt.", None),
    ("leblanc", "Und jetzt kommt die wichtigste Regel. Im Vakuum darfst du auf keinen Fall die Luft anhalten. Sie dehnt sich aus und zerreißt dir die Lunge.", "Und jetzt kommt die wichtigste Regel. Im Vakuum darfst du auf keinen Fall die Luft anhalten. Sie dehnt sich aus und zerreisst dir die Lunge."),
    ("leblanc", "Merk dir diese Regel. Denn drei Planeten weiter gilt genau das Gegenteil.", "Merk dir diese Regel. Denn 3 Planeten weiter gilt genau das Gegenteil."),
    # ---------------------------------------------------------------- Mars (k2)
    ("mars", "Der Mars sieht freundlicher aus. Rote Wüste, blauer Sonnenuntergang. Am Äquator wird der Boden mittags manchmal zwanzig Grad warm.", "Der Mars sieht freundlicher aus. Rote Wüste, blauer Sonnenuntergang. Am Äquator wird der Boden mittags manchmal 20 Grad warm."),
    ("mars", "Hier müsste es doch länger gehen. Stoppuhr an!", None),
    ("mars", "Zehn bis fünfzehn Sekunden. Genau wie auf dem Merkur.", "10 bis 15 Sekunden. Genau wie auf dem Merkur."),
    ('luft', 'Denn die Luft auf dem Mars ist ein Betrug. Sie ist da, aber ihr Druck ist über hundertmal kleiner als bei uns.', 'Denn die Luft auf dem Mars ist ein Betrug. Sie ist da, aber ihr Druck ist über 100-mal kleiner als bei uns.'),
    ('luft', 'So wenig hast du auf der Erde erst in etwa fünfunddreißig Kilometern Höhe. Dreimal so hoch, wie ein Flugzeug fliegt.', 'So wenig hast du auf der Erde erst in etwa 35 Kilometern Höhe. 3-mal so hoch, wie ein Flugzeug fliegt.'),
    ('luft', 'Dein größtes Problem ist also gar nicht die Temperatur. Es ist der Druck. Zu wenig davon, und du bist verloren. Und zu viel?', None),
    # ---------------------------------------------------------------- Venus unten (k2)
    ("venus", "Die Venus ist fast so groß wie die Erde. Und an ihrem Boden hast du Druck im Überfluss.", "Die Venus ist fast so gross wie die Erde. Und an ihrem Boden hast du Druck im Überfluss."),
    ("venus", "Er ist über neunzigmal so stark wie hier. So viel spürst du sonst nur in gut neunhundert Metern Tiefe im Meer.", "Er ist über 90-mal so stark wie hier. So viel spürst du sonst nur in gut 900 Metern Tiefe im Meer."),
    ("venus", "Dazu kommen rund vierhundertfünfundsechzig Grad. Viel heißer als jeder Backofen. Blei würde hier schmelzen.", "Dazu kommen rund 465 Grad. Viel heisser als jeder Backofen. Blei würde hier schmelzen."),
    ("sonde", "Selbst Maschinen geben hier schnell auf. Am längsten hielt die Sonde Venera dreizehn durch: zwei Stunden und sieben Minuten.", "Selbst Maschinen geben hier schnell auf. Am längsten hielt die Sonde Venera 13 durch: 2 Stunden und 7 Minuten."),
    ("sonde", "Und du? Ein paar Sekunden, höchstens. So heiß ist es auf keinem anderen Planeten.", "Und du? Ein paar Sekunden, höchstens. So heiss ist es auf keinem anderen Planeten."),
    ("sonde", "Letzter Platz für die Venus. Vorerst. Behalte sie im Auge!", None),
    # ---------------------------------------------------------------- Jupiter und Saturn (k3)
    ("jupiter", "Weiter zu den Riesen. Jupiter hat keinen Boden. Du fällst.", None),
    ("jupiter", "Wir starten dort, wo der Druck genau so stark ist wie bei dir zu Hause. Ja, diese Stelle gibt es. Mitten in den Wolken.", None),
    ("jupiter", "Und hier dreht sich die Regel um. Jetzt musst du die Luft anhalten!", None),
    ('atem', 'Denn rundherum ist fast nur Wasserstoff und Helium. Atmest du das ein, bekommt dein Gehirn keinen Sauerstoff mehr.', None),
    ('atem', 'Nach rund zwölf Sekunden bist du weg. Mit angehaltener Luft schaffst du höchstens etwa eine Minute. Wenn die Kälte dich lässt.', 'Nach rund 12 Sekunden bist du weg. Mit angehaltener Luft schaffst du höchstens etwa eine Minute. Wenn die Kälte dich lässt.'),
    ('atem', 'Denn es sind minus hundertzehn Grad. Und du rast mit über sechshundert Kilometern pro Stunde in die Tiefe.', 'Denn es sind -110 Grad. Und du rast mit über 600 Kilometern pro Stunde in die Tiefe.'),
    ('atem', 'Trotzdem: Der größte Planet schlägt den Mars. Hättest du darauf gewettet?', None),
    ('saturn', 'Auf Saturn hast du die schönste Aussicht im Sonnensystem. Die Ringe spannen sich quer über den ganzen Himmel.', None),
    ('saturn', 'Auch hier fällst du. Auch hier hilft nur Luft anhalten. Aber es sind schon minus hundertvierzig Grad.', 'Auch hier fällst du. Auch hier hilft nur Luft anhalten. Aber es sind schon -140 Grad.'),
    ('saturn', 'Und es wird noch kälter. Wie kalt muss es sein, bis sogar Luft flüssig wird?', None),
    # ---------------------------------------------------------------- Uranus und Neptun (k4)
    ('uranus', 'So kalt wie auf Uranus: minus hundertfünfundneunzig Grad. Die Luft aus deinem Zimmer würde hier in einen Eimer tropfen.', 'So kalt wie auf Uranus: -195 Grad. Die Luft aus deinem Zimmer würde hier in einen Eimer tropfen.'),
    ('uranus', 'Wenigstens riechst du nichts, solange du die Luft anhältst. Über den Wolken schwebt Schwefelwasserstoff. Der stinkt nach faulen Eiern.', None),
    ('uranus', 'Jetzt fehlt nur noch ein Planet. Und der hat den schlimmsten Wind von allen.', None),
    ('neptun', 'Auf Neptun rasen Winde mit über zweitausend Kilometern pro Stunde. Schneller als der Schall bei uns.', 'Auf Neptun rasen Winde mit über 2000 Kilometern pro Stunde. Schneller als der Schall bei uns.'),
    ('neptun', 'Das Verrückte: Du würdest davon kaum etwas merken. Der Wind trägt dich einfach mit. Wie ein Blatt in einem Fluss.', None),
    ('neptun', 'Stoppen würde dich die Kälte. Länger als etwa eine Minute geht es auch hier nicht.', None),
    ('bilanz', 'Sieben Planeten besucht. Und nirgends hast du mehr als etwa eine Minute.', '7 Planeten besucht. Und nirgends hast du mehr als etwa eine Minute.'),
    ('bilanz', 'Wo ist also das Sommerwetter? Oxi hat etwas übersehen. Zwei Dinge sogar. Das erste ist ein Mond.', None),
    # ---------------------------------------------------------------- Titan (k5)
    ("titan", "Titan kreist um den Saturn. Und er hat etwas, das kein anderer Mond hat: eine dicke Lufthülle.", None),
    ("titan", "Der Druck am Boden ist nur anderthalbmal so stark wie bei uns. Das spürst du auch in fünf Metern Wassertiefe.", "Der Druck am Boden ist nur anderthalbmal so stark wie bei uns. Das spürst du auch in 5 Metern Wassertiefe."),
    ("titan", "Zum ersten Mal stehst du auf festem Boden, und der Druck stimmt. Ganz ohne Druckanzug.", None),
    ("flug", "Und du bist so leicht, dass du mit Flügeln an den Armen losfliegen könntest. Mit deiner eigenen Kraft.", None),
    ("flug", "Zwei Dinge fehlen: Sauerstoff und eine Heizung. Draußen sind es minus hundertneunundsiebzig Grad.", "Zwei Dinge fehlen: Sauerstoff und eine Heizung. Draussen sind es -179 Grad."),
    ("flug", "Mit Atemmaske und einem dicken, geheizten Anzug könntest du hier spazieren gehen. Aber Oxi hat nur seinen Ballon.", None),
    ("flug", "Gibt es einen Ort, an dem du nicht einmal eine Heizung brauchst? Ja. Und wir waren schon dort.", None),
    # ---------------------------------------------------------------- Der Gewinner (k5/k6)
    ("wolken", "Zurück zur Venus. Zum Ofen. Zum letzten Platz.", None),
    ("wolken", "Nur landen wir diesmal nicht. Wir bleiben oben. Rund fünfundfünfzig Kilometer über dem Boden.", "Nur landen wir diesmal nicht. Wir bleiben oben. Rund 55 Kilometer über dem Boden."),
    ("wolken", "Die Temperatur hier: siebenundzwanzig Grad. Der Druck: etwa wie auf einem sehr hohen Berg. T-Shirt-Wetter, über der heißesten Hölle im Sonnensystem.", "Die Temperatur hier: 27 Grad. Der Druck: etwa wie auf einem sehr hohen Berg. T-Shirt-Wetter, über der heissesten Hölle im Sonnensystem."),
    ('ballon', 'Zwei Probleme gibt es noch. Du fällst. Und du kannst nicht atmen.', None),
    ('ballon', 'Und jetzt holt Oxi seinen Luftballon hervor.', None),
    ('ballon', 'Die Luft der Venus ist fast nur Kohlendioxid. Das ist rund anderthalbmal so schwer wie unsere Atemluft. Ganz normale Luft steigt hier also nach oben. Wie bei uns Helium.', None),
    ('ballon', 'Ein Ballon voller Atemluft würde dich tragen. Er müsste nur gut acht Meter groß sein. So hoch wie ein Haus.', 'Ein Ballon voller Atemluft würde dich tragen. Er müsste nur gut 8 Meter gross sein. So hoch wie ein Haus.'),
    ('ballon', 'Und aus demselben Ballon könntest du atmen. Ein Ding löst beide Probleme.', None),
    ('beweis', 'Ballone sind dort wirklich schon geflogen. Neunzehnhundertfünfundachtzig, aus zwei sowjetischen Sonden. Gefüllt mit Helium.', 'Ballone sind dort wirklich schon geflogen. 1985, aus zwei sowjetischen Sonden. Gefüllt mit Helium.'),
    ('beweis', 'Sechsundvierzig Stunden lang funkten sie aus den Wolken der Venus. Mit Atemluft und einem Menschen hat es noch niemand versucht. Und die Sache hat einen Haken: Diese Wolken sind nicht aus Wasser.', '46 Stunden lang funkten sie aus den Wolken der Venus. Mit Atemluft und einem Menschen hat es noch niemand versucht. Und die Sache hat einen Haken: Diese Wolken sind nicht aus Wasser.'),
    # ---------------------------------------------------------------- Fazit (k6)
    ('fazit', 'Also: Wo überlebst du ohne Raumanzug am längsten?', None),
    ('fazit', 'Ganz ohne Hilfe bleibt dir überall höchstens etwa eine Minute.', None),
    ('fazit', 'Aber mit einem Ballon voll Luft werden daraus Stunden. Vielleicht sogar Tage. Und zwar ausgerechnet auf der Venus.', None),
    ('fazit', 'Nur das T-Shirt reicht doch nicht. Die Wolken bestehen aus Schwefelsäure. Du brauchst eine Maske und Kleidung, die Säure aushält. Aber keinen Druckanzug.', None),
    ('fazit', 'Der beste Ort da draußen ist also eine Säurewolke. Der beste von allen ist der, an dem du gerade atmest.', None),
    ("ende", "Sind dir Planeten zu harmlos? Hier fällst du in ein Schwarzes Loch.", None),
    ("ende", "Und mit einem Abo bist du bei Oxis nächster Reise dabei.", None),
]
LINES = list(_L)

PAUSES = {
    "Klingt dumm. Merk ihn dir trotzdem.": 0.8,
    "Hier müsste es doch länger gehen. Stoppuhr an!": 1.0,
    "Letzter Platz für die Venus. Vorerst. Behalte sie im Auge!": 0.8,
    "Und jetzt holt Oxi seinen Luftballon hervor.": 0.9,
    "Also: Wo überlebst du ohne Raumanzug am längsten?": 1.0,
}


def _oxi(scene, text, shown=None):
    """Oxi's interjection as the last line of a scene (keeps the line numbers the scenes use)"""
    i = max(j for j, l in enumerate(LINES) if l[0] == scene)
    LINES.insert(i + 1, (scene, text, shown, "oxi"))
_oxi("hook", "Der ist klein, leicht und rot! Perfekt!")
_oxi("teaser", "Mal sehen, wer gewinnt!")
_oxi("leblanc", "Ausatmen! Ausatmen! Ausatmen!")
_oxi("luft", "Ich dachte, der ist nett!")
_oxi("sonde", "Autsch! Heiß, heiß, heiß!", "Autsch! Heiss, heiss, heiss!")
_oxi("atem", "Mmmh! Mmmh! Mmmmmh!")
_oxi("saturn", "Wow! Wenn du noch lebst: Daumen hoch!")
_oxi("neptun", "Ist der Wind kaputt?")
_oxi("flug", "Ich bin ein Vogel! Ein kalter Vogel!")
_oxi("ballon", "Von wegen dumm!")
_oxi("fazit", "Zu Hause ist es am schönsten!")


def shown(spoken, sh):
    return sh if sh is not None else spoken.replace("ß", "ss")
