"""Lichtreise Teil k3 (23.12.2026): grosse Voyager (auch winkend), goldene Schallplatte, Dosentelefon, Schulglocke, Pausenbrot, Schnecke, Titan-Rakete 1977, Schweizer Relief mit Springbrunnen, Turm aus 49 Jahrbuechern."""
def _voy(J, wink=False):
    F = _farben(); W_, D, G, go, O = _c('f6f3ec', .28, .8), _c('262a40', .4, .5, metal=.3), mat('b9bfd2', .3, metal=.6), F['go'], F['O']; Go = mat('ffc02e', .16, metal=.85, coat=1, emit=.05); e = empty(None); e.rotation_euler = (rad(16), rad(-13), rad(8))
    cyl(.62, .40, D, e, (0, 0, -.12), v=10, bev=.03)
    for i in range(10):      # zehn Kammern, abwechselnd Goldfolie, Lamellen
        a = 2*math.pi*(i+.5)/10; q = empty(e, (.60*cs(a), .60*sn(a), -.12)); q.rotation_euler.z = a+math.pi/2; box((.33, .05, .32), go if i % 2 else _c('3a4062', .4, .5), q, (0, 0, 0), bev=.02); [box((.27, .03, .03), G, q, (0, -.03, -.09+.06*k), bev=.005) for k in range(4) if not i % 2]
    d = empty(e, (0, 0, .20)); R = 1.32; lathe([(0, 0), (R*.3, .02*R), (R*.7, .15*R), (R, .34*R), (R*1.02, .35*R), (R, .38*R), (R*.66, .20*R), (R*.25, .055*R), (0, .04*R)], W_, d, sy=1, n=96); torus(R*1.0, .022, G, d, (0, 0, .365*R)); torus(R*.60, .010, G, d, (0, 0, .185*R)); cyl(.30, .20, W_, d, (0, 0, .02), bev=.03)
    [tube([(cs(a)*R*.72, sn(a)*R*.72, .24*R), (cs(a)*R*.36, sn(a)*R*.36, .50*R), (0, 0, .66*R)], .022, G, d) for a in (.5, 2.6, 4.7)]; cyl(.21, .07, W_, d, (0, 0, .69*R), bev=.02); cone(.13, .07, .20, O, d, (0, 0, .60*R)); cyl(.15, .02, D, d, (0, 0, .73*R), bev=0)
    g = empty(e, (.19, -.665, -.12)); g.rotation_euler = (0, 0, rad(16)); cyl(.155, .03, Go, g, (0, 0, 0), (rad(90), 0, 0), bev=.008); [torus(q, .005, mat('b77a14', .3, metal=.8), g, (0, -.018, 0), (rad(90), 0, 0)) for q in (.06, .09, .12)]      # die Schallplatte
    tube([(-.55, 0, -.15), (-1.1, -.04, -.33), (-1.55, -.08, -.46)], .032, G, e); [(cyl(.135, .36, _c('30344c', .35, .5), e, (-1.72-.40*i, -.10, -.51-.115*i), (0, rad(-106), 0), bev=.02), [box((.30, .30, .02), _c('454b6c', .35, .4), e, (-1.72-.40*i, -.10, -.51-.115*i), (k*math.pi/4, rad(16)*-1, 0), bev=.004) for k in range(4)]) for i in range(3)]      # drei Atombatterien
    for dy in (-.06, .06): tube([(.55, dy, -.15), (1.25, dy*.7, -.30), (2.05, 0, -.46)], .022, G, e)
    [tube([(.7+.28*i, -.055, -.18-.065*i), (.84+.28*i, .055, -.22-.065*i)], .012, G, e) for i in range(5)]; b = empty(e, (2.12, 0, -.44)); box((.34, .26, .30), W_, b, bev=.04); [cyl(.075-.018*i, .26, D, b, (-.09+.17*i, -.22, .05), (rad(90), 0, 0), bev=.015) for i in range(2)]; [cyl(.05, .02, mat('6fd8ff', .1, emit=.7), b, (-.09, -.355, .05), (rad(90), 0, 0), bev=0)]; box((.15, .22, .15), go, b, (.05, 0, -.23), bev=.02); cyl(.09, .18, go, e, (1.35, -.02, -.20), bev=.02)
    [tube([(s*.1, .1, -.3), (s*.75, .25, -1.05), (s*1.35, .4, -1.78)], .013, G, e) for s in (-.55, 1)]; sph(.045, mat('ff4030', .2, emit=2.5), e, (0, 0, .20+.75*R))
    m = empty(e, (.25, .2, .02)); m.rotation_euler.y = rad(47) if not wink else rad(30); L = 2.35 if not wink else 1.9; [tube([(.035*cs(a), .035*sn(a), 0), (.03*cs(a), .03*sn(a), L)], .009, G, m) for a in (0, 2.1, 4.2)]; [torus(.036, .007, O, m, (0, 0, .15+.2*i)) for i in range(int(L/.2)-0)]; box((.10, .10, .16), W_, m, (0, 0, L), bev=.02); box((.08, .08, .1), O, m, (0, 0, L*.55), bev=.02)      # Magnetfeld-Ausleger
    return e, m
@M('voyager_gross', (5.4, 4.2, -.05, .10), 10, amp=13, frames=48, px=1300, step=2)
def _(J): _voy(J)
@M('voyager_winkt', (5.4, 4.2, -.05, .10), 10, anim='still_an', frames=24, px=900, step=2)
def _(J):
    e, m = _voy(J, True)
    def an(u): m.rotation_euler.y = rad(34+26*sn(2*math.pi*u)); e.rotation_euler = (rad(16+2*sn(2*math.pi*u)), rad(-13-4*sn(2*math.pi*u)), rad(8))
    return an
@M('goldplatte', (3.1, 3.1, 0, 0), 0, anim='still_an', frames=48, px=900, step=2)
def _(J):
    """goldene Schallplatte: schwenkt im Licht, eigene Gravur (Rillen, Pulsar-Strahlen, Wellen)"""
    G1, G2, G3 = mat('ffb928', .2, metal=.3, coat=1, emit=.22), mat('d8860e', .3, metal=.3, coat=.6, emit=.12), mat('fff0b8', .2, metal=.2, coat=1, emit=.45); e = empty(None); r90 = (rad(90), 0, 0)
    cyl(1.42, .09, G1, e, (0, 0, 0), r90, bev=.03, v=160); [torus(q, .008, G2, e, (0, -.048, 0), r90) for q in (1.33, 1.28, 1.23, 1.18, 1.13, 1.08, 1.03)]; torus(.40, .022, G3, e, (0, -.05, 0), r90); cyl(.37, .02, G2, e, (0, -.05, 0), r90, bev=.005); cyl(.07, .06, mat('2b2350', .5), e, (0, -.05, 0), r90, bev=.0)
    for i, (a, l) in enumerate(((.2, .52), (.75, .30), (1.2, .46), (1.75, .25), (2.3, .50), (2.9, .33), (3.4, .48), (4.0, .28), (4.6, .53), (5.2, .36), (5.75, .44))): box((l, .025, .018), G3, e, ((.46+l/2)*cs(a), -.055, (.46+l/2)*sn(a)), (0, -a, 0), bev=.004)
    def an(u): ROOT.rotation_euler = (rad(7*cs(2*math.pi*u)), 0, rad(26*sn(2*math.pi*u)))
    return an
@M('dosentelefon', (1.7, 1.9, 0, 0), 6, anim='sway', amp=6, frames=24, px=560, step=2)
def _(J):
    """Blechdose liegt quer, Oeffnung nach links, Schnur kommt rechts aus dem Boden (Mitte)"""
    S_, Ri, In, Et, W_ = mat('c9d0e2', .22, metal=.75, coat=.6), mat('eef2ff', .2, metal=.6, coat=.8), _c('2b2f45', .6, .1), _c('e8453f', .35, .7), _c('fffaf0', .4, .4); e = empty(None); e.rotation_euler = (0, 0, rad(-26)); X = (0, rad(90), 0)
    cyl(.55, 1.15, S_, e, (0, 0, 0), X, bev=.03); [torus(.555, .03, Ri, e, (x, 0, 0), X) for x in (-.57, .57)]; [torus(.553, .012, Ri, e, (x, 0, 0), X) for x in (-.44, .44)]; cyl(.567, .72, Et, e, (0, 0, 0), X, bev=.0); cyl(.57, .20, W_, e, (0, 0, 0), X, bev=0); cyl(.49, .02, In, e, (-.578, 0, 0), X, bev=0); sph(.06, _c('ffd98a', .7, .1), e, (.62, 0, 0))
@M('schulglocke', (2.6, 3.0, 0, -.1), 0, anim='still_an', frames=24, px=700, step=1)
def _(J):
    """Glocke am Holzbalken, laeutet"""
    G, G2, H_, D = mat('ffb928', .16, metal=.3, coat=1, emit=.18), mat('c98a14', .3, metal=.7), _c('a8683a', .6, .2, bump=.25, bscale=6), _c('2b2f45', .4, .5); box((2.2, .36, .26), H_, None, (0, 0, 1.12), bev=.06); [cyl(.05, .40, D, None, (x, -.05, 1.12), (rad(90), 0, 0), bev=.01) for x in (-.9, .9)]; e = empty(None, (0, 0, .98)); k = empty(e, (0, 0, -.35))
    torus(.13, .05, D, e, (0, 0, -.06), (rad(90), 0, 0)); lathe([(0, -.16), (.22, -.18), (.38, -.30), (.46, -.60), (.54, -1.02), (.74, -1.34), (.80, -1.42), (.76, -1.46), (.62, -1.36), (.40, -1.0), (0, -.4)], G, e, sy=1, n=96); [torus(q, .02, G2, e, (0, 0, z)) for q, z in ((.47, -.64), (.575, -1.08))]; tube([(0, 0, 0), (0, 0, -1.12)], .03, D, k); sph(.15, D, k, (0, 0, -1.17)); tube([(0, 0, -1.28), (.03, 0, -1.6)], .018, _c('e8453f', .7, .1), k); sph(.06, _c('e8453f', .5), k, (.03, 0, -1.62))
    def an(u): e.rotation_euler.y = rad(26*sn(2*math.pi*u)); k.rotation_euler.y = rad(-34*sn(2*math.pi*u-.5))
    return an
@M('pausenbrot', (2.7, 2.2, 0, .05), 24, amp=14, frames=48, px=620, step=2)
def _(J):
    """Pausenbrot auf Papier mit Apfel"""
    B1, B2, K_, S_, T_, P_ = _c('b8743a', .7, .1, bump=.3, bscale=14), _c('f2d9a4', .85, .05, bump=.4, bscale=18), _c('ffcf3a', .35, .5), _c('5fbf4a', .5, .4), _c('e2423a', .3, .8), _c('f4f8ff', .8, .05); box((2.2, 1.5, .03), P_, None, (0, 0, -.62), (0, 0, rad(14)), bev=.005); bx = lambda s: rrect(1.35*s, 1.05*s, .30, 10)
    e = empty(None, (-.28, 0, -.50)); fl = (rad(-90), 0, 0); [(outline(bx(1.), .17, B1, e, (0, 0, z), .05, fl), outline(bx(.90), .18, B2, e, (0, 0, z+.004), .03, fl)) for z in (.02, .46)]; outline(bx(1.06), .05, K_, e, (0, 0, .30), .02, (rad(-90), 0, rad(5))); outline([(q*(.70+.05*sn(9*a))*cs(a)*1.05, q*(.55+.05*sn(9*a))*sn(a)) for q in (1.02,) for a in [2*math.pi*i/60 for i in range(60)]], .06, S_, e, (0, 0, .15), .02, fl); [cyl(.23, .07, T_, e, (x, y, .22), bev=.015) for x, y in ((-.42, -.28), (.05, -.34), (.45, -.25), (.5, .2), (-.5, .2))]
    A = _c('e2362e', .2, 1); lathe([(0, .30), (.10, .34), (.26, .36), (.40, .20), (.42, -.02), (.32, -.28), (.16, -.38), (0, -.34)], A, None, (.86, -.28, -.22), sy=1); tube([(.86, -.28, .08), (.88, -.28, .22), (.95, -.28, .32)], .025, _c('6a4226')); outline([(0, 0), (.14, .10), (.32, .05), (.17, -.05)], .03, S_, None, (.91, -.28, .20), .01)
@M('schnecke', (2.5, 1.9, 0, .02), 8, anim='still_an', frames=36, px=620, step=2)
def _(J):
    """Schnecke kriecht nach rechts"""
    K, H1, H2, W_, D = _c('ffb45e', .45, .6, sss=.1), _c('d9572e', .3, .9), _c('ffd98a', .4, .6), _c('ffffff', .2, 1), _c('20142c', .2, 1); b = [sph(.30-.022*i, K, None, (.55-.24*i, 0, -.60), (1.25, .8, .62)) for i in range(8)]; n = tube([(.50, 0, -.55), (.80, 0, -.40), (.92, 0, -.02)], .20, K); c = empty(None, (.95, 0, .10)); sph(.27, K, c, (0, 0, 0), (1.05, .95, 1)); 
    for y in (-.11, .11): tube([(.03, y, .20), (.08, y*1.3, .38), (.12, y*1.5, .52)], .04, K, c); sph(.105, W_, c, (.12, y*1.5, .56)); sph(.055, D, c, (.18, y*1.5-.055, .57))
    tube([(.12, -.23, -.06), (.17, -.215, -.11), (.23, -.17, -.09)], .018, D, c); sph(.05, _c('ff7a7a', .5), c, (.03, -.235, -.05), (1, .4, 1)); s = empty(None, (-.18, 0, .02)); s.rotation_euler.y = rad(-8)
    sph(.62, H1, s, (0, 0, 0), (1, .62, 1)); q = [((.56*(1-i/46))*cs(i*.42+1.2), -.36-.09*(i/46), (.56*(1-i/46))*sn(i*.42+1.2)) for i in range(44)]; tube(q, .045, H2, s); tube([(x, -y, z) for x, y, z in q], .045, H2, s)
    def an(u): w = 2*math.pi*u; [setattr(o.location, 'x', .55-.24*i+.035*sn(w-i*.7)) for i, o in enumerate(b)]; s.rotation_euler.y = rad(-8+3*sn(w)); s.location.z = .02+.025*cs(w); c.location.x = .95+.04*sn(w); c.rotation_euler.y = rad(4*sn(w))
    return an
@M('titanrakete', (1.8, 5.9, 0, -.43), 4, anim='still_an', frames=20, px=1150, step=2)
def _(J):
    """dreistufige Startrakete der 1970er mit zwei Feststoff-Boostern, Feuer"""
    W_, G, D, O, S_ = _c('f4f1ea', .35, .6), _c('c4cada', .3, .6, metal=.3), _c('262a40', .4, .5), _c('ff7a26', .35, .7), _c('dfe4f2', .3, .6, metal=.2); cyl(.27, 2.35, G, None, (0, 0, -.15), bev=.02); cyl(.275, .10, D, None, (0, 0, .35), bev=.01); cyl(.275, .10, D, None, (0, 0, -.95), bev=.01); cyl(.27, .55, W_, None, (0, 0, 1.18), bev=.02); lathe([(.27, 1.42), (.37, 1.56), (.37, 1.98), (.30, 2.14), (.12, 2.30), (0, 2.34)], W_, sy=1); cyl(.374, .07, O, None, (0, 0, 1.62), bev=.01); text('USA', .17, _c('c8302e'), None, (0, -.375, 1.80), .008)
    for s in (-1, 1): cyl(.205, 1.95, W_, None, (s*.475, 0, -.62), bev=.02); lathe([(.205, .34), (.16, .52), (.05, .66), (0, .68)], O, None, (s*.475, 0, 0), sy=1); [cyl(.208, .035, D, None, (s*.475, 0, z), bev=.005) for z in (.05, -.45, -.95, -1.4)]; cone(.17, .10, .16, D, None, (s*.475, 0, -1.67))
    f = [_flame(None, (s*.475, 0, -1.74), .20, 1.45) for s in (-1, 1)]
    def an(u): [e.__setattr__('scale', (1/q**.4, 1/q**.4, q)) for e, q in zip(f, (1+.10*sn(2*math.pi*u*3), 1+.10*sn(2*math.pi*u*3+2)))]
    return an
_CH = [(5.96,46.13),(6.09,46.25),(6.06,46.42),(6.11,46.58),(6.43,46.76),(6.44,46.94),(6.70,47.06),(7.00,47.30),(6.88,47.36),(7.0,47.46),(7.18,47.49),(7.39,47.43),(7.51,47.50),(7.59,47.58),(7.90,47.57),(8.20,47.62),(8.42,47.57),(8.58,47.60),(8.41,47.68),(8.56,47.80),(8.74,47.73),(8.88,47.66),(9.18,47.66),(9.50,47.54),(9.62,47.45),(9.67,47.38),(9.53,47.27),(9.48,47.06),(9.65,47.06),(9.87,47.01),(10.11,46.84),(10.23,46.87),(10.39,47.0),(10.48,46.93),(10.38,46.68),(10.46,46.54),(10.25,46.59),(10.05,46.54),(10.10,46.42),(10.16,46.26),(10.05,46.24),(9.95,46.38),(9.71,46.29),(9.52,46.32),(9.45,46.50),(9.28,46.49),(9.25,46.23),(9.02,46.05),(9.08,45.90),(9.04,45.82),(8.92,45.86),(8.79,45.99),(8.81,46.10),(8.60,46.13),(8.46,46.25),(8.44,46.46),(8.29,46.40),(8.09,46.26),(8.15,46.14),(7.87,45.92),(7.54,45.97),(7.10,45.86),(7.02,45.93),(6.86,46.08),(6.80,46.16),(6.85,46.27),(6.80,46.39),(6.52,46.46),(6.32,46.39),(6.23,46.31),(6.30,46.25),(6.22,46.20),(6.13,46.14)]
_ch = lambda lo, la: ((lo-8.23)*.6845*1.7, (la-46.8)*1.7)
@M('schweiz_relief', (5.9, 4.0, 0, .10), 44, anim='still', px=1800)
def _(J):
    """Schweiz als Spielzeug-Relief. Bildpunkt eines Orts: chort(lon, lat) in scenes/lichtreise_k3.py"""
    fl = (rad(-90), 0, 0); G1, G2, Bl, R_, Sn, St, Wa = _c('6cc067', .7, .15, bump=.25, bscale=7), _c('d8402f', .4, .6), mat('3ba4ff', .12, coat=1, emit=.12), _c('a08a78', .8, .05, bump=.5, bscale=9), _c('ffffff', .6, .2), _c('8a94b8', .8, .05, bump=.5, bscale=9), _c('2f8a4a', .8, .05)
    P_ = [_ch(*q) for q in _CH]; outline(P_, .30, G2, None, (0, 0, -.12), .04, fl); outline(P_, .16, G1, None, (0, 0, .08), .03, fl); see = lambda q, z=.175: outline([_ch(*p) for p in q], .03, Bl, None, (0, 0, z), .008, fl)
    see([(6.15,46.21),(6.21,46.30),(6.30,46.41),(6.52,46.50),(6.72,46.50),(6.90,46.42),(6.86,46.39),(6.66,46.42),(6.50,46.44),(6.34,46.37),(6.24,46.28)]); see([(8.54,47.36),(8.60,47.32),(8.70,47.25),(8.80,47.21),(8.78,47.19),(8.66,47.22),(8.57,47.28),(8.52,47.33)]); see([(6.66,46.80),(6.80,46.92),(7.00,47.00),(6.98,46.95),(6.84,46.86)]); see([(8.30,47.03),(8.40,47.02),(8.55,46.99),(8.61,46.92),(8.57,46.93),(8.45,46.97),(8.34,46.98)]); see([(7.64,46.74),(7.72,46.70),(7.85,46.70),(8.00,46.74),(7.98,46.72),(7.86,46.67),(7.68,46.68)]); see([(9.18,47.655),(9.40,47.57),(9.49,47.51),(9.40,47.51),(9.20,47.61)])
    r = __import__('random').Random(3)
    def berg(lo, la, h, b, sch=True):
        x, y = _ch(lo, la); n = 7; o = cone(b, .01, h, St if sch else R_, None, (x, y, .15+h/2), (0, 0, r.uniform(0, 1)), bev=0); o.data.polygons.foreach_set('use_smooth', [False]*len(o.data.polygons)); sch and setattr(cone(b*.60, .0, h*.50, Sn, None, (x, y, .17+h*.77), (0, 0, 0), bev=0), 'hide_render', False)
    for lo, la, h in ((7.0,46.02,.36),(7.30,46.0,.42),(7.62,45.99,.66),(7.86,45.98,.60),(7.45,46.36,.34),(7.72,46.50,.40),(7.98,46.54,.62),(8.14,46.56,.52),(8.42,46.62,.40),(8.70,46.60,.38),(8.92,46.68,.40),(9.10,46.62,.34),(9.45,46.66,.38),(9.70,46.60,.40),(9.90,46.42,.52),(10.10,46.72,.38),(9.95,46.80,.36),(8.95,46.86,.42),(9.25,46.92,.34),(8.70,46.35,.32),(9.35,47.24,.34),(7.05,46.40,.26),(9.7,46.85,.34)): berg(lo+r.uniform(-.03, .03), la+r.uniform(-.02, .02), h*.92, .17+h*.10)
    [berg(lo, la, .13, .15, False) for lo, la in ((6.25,46.60),(6.45,46.78),(6.72,47.02),(6.95,47.12),(7.18,47.24),(7.45,47.28),(7.75,47.37),(7.98,47.43))]; [cone(.045, 0, .13, Wa, None, (*_ch(r.uniform(7.0, 9.1), r.uniform(46.75, 47.5)), .22), bev=0) for _ in range(34)]
@M('springbrunnen', (1.2, 2.6, 0, .1), 6, anim='still_an', frames=20, px=640, step=2)
def _(J):
    """hohe Wasserfontaene im See"""
    B_, W_ = mat('3ba4ff', .1, coat=1, emit=.2), mat('eaf7ff', .3, coat=.6, emit=.55); lathe([(0, -1.0), (.52, -1.0), (.55, -1.06), (0, -1.12)], B_, sy=.7); lathe([(.05, -1.0), (.04, 0), (.07, .8), (.05, 1.15), (0, 1.22)], W_, sy=1); r = __import__('random').Random(2); T_ = [(sph(r.uniform(.035, .10), W_, None, (0, 0, 0), seg=14), r.random(), r.uniform(-.10, .40)) for _ in range(90)]
    def an(u):
        for o, p, w in T_: q = (p+u) % 1; o.location = (w*q**.7, -.05, 1.12-2.05*q*q); o.scale = (1-.4*q,)*3
    return an
@M('jahrbuecher', (2.6, 5.4, 0, 0), 9, anim='still', px=1500, yaw=-16)
def _(J):
    """Turm aus genau 49 Jahrbuechern"""
    r = __import__('random').Random(7); C_ = [_c(c, .45, .5) for c in ('e8453f', '35a4ff', 'ffc02e', '5fbf4a', '9a6bff', 'ff7a26', '27b7a8', 'f06aa8')]; P_ = _c('fff6e2', .8, .05); h = .104
    for i in range(49):
        z = -2.55+h*i; q = empty(None, (.05*sn(i*.35)+r.uniform(-.05, .05), 0, z)); q.rotation_euler.z = rad(r.uniform(-9, 9)); c = C_[(i*3+i//8) % 8]; box((1.62, 1.12, .072), P_, q, (.03, 0, 0), bev=.005); [box((1.68, 1.18, .015), c, q, (0, 0, d), bev=.004) for d in (-.043, .043)]; box((.03, 1.18, .10), c, q, (-.84, 0, 0), bev=.01); box((1.68, .012, .03), c, q, (0, -.585, 0), bev=.003)
