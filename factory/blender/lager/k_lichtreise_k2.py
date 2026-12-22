"""Lichtreise Teil k2 (22.12.2026): Marsebene, Juno, Cassini, Fussballplatz im All, Sonnen-Schalter, Zeit-Fernrohr, Eisbrocken der Saturnringe, Anzeigetafel."""
@M('marsebene', (5.4, 4.2, 0, -1.6), 9, anim='still', px=1500)
def _(J): _tboden(17, False, 'b4532a')
@M('juno', (6.5, 5.6, 0, -.1), 24, anim='still_an', px=900, step=2)
def _(J):
    """Raumsonde Juno: drei lange Solarfluegel, dreht sich langsam"""
    F = _farben(); e = empty(None); e.rotation_euler = (rad(14), 0, 0); r = empty(e); cyl(.52, .55, F['go'], r, (0, 0, 0), bev=.05, v=6); cyl(.56, .07, F['D'], r, (0, 0, .30), v=6); _dish(r, (0, 0, .36), .50, F); cyl(.12, .25, F['G'], r, (0, 0, -.38))
    for i in range(3):
        a = 2*math.pi*i/3; q = empty(r); q.rotation_euler.z = a
        for j in range(3): box((.62, .52, .045), F['G'], q, (.92+.68*j, 0, .02), bev=.015); [box((.17, .22, .05), F['S'], q, (.92+.68*j+dx, dy, .035), bev=.008) for dx in (-.195, 0, .195) for dy in (-.12, .12)]
        tube([(.4, 0, 0), (.65, 0, .02)], .035, F['G'], q)
        if i == 0: box((.5, .12, .05), F['O'], q, (2.90, 0, .02), bev=.02)
    def an(u): r.rotation_euler.z = 2*math.pi*u/3+.35
    return an
@M('cassini', (4.6, 4.6, -.1, -.05), 8, amp=16, px=820, step=2)
def _(J):
    """Raumsonde Cassini: grosse weisse Antenne, goldener Rumpf, Huygens-Scheibe, langer Ausleger"""
    F = _farben(); e = empty(None); e.rotation_euler = (0, rad(24), 0); _dish(e, (0, 0, .78), 1.12, F); cyl(.46, .34, F['W'], e, (0, 0, .58), v=12); cyl(.42, 1.15, F['go'], e, (0, 0, -.14), v=12, bev=.05); torus(.44, .045, F['D'], e, (0, 0, .30)); torus(.44, .045, F['D'], e, (0, 0, -.52)); cyl(.52, .32, F['D'], e, (0, 0, -.86), v=12, bev=.05); [cone(.20, .10, .28, F['G'], e, (s*.24, 0, -1.14)) for s in (-1, 1)]
    o = lathe([(0, .16), (.30, .13), (.52, .02), (.56, -.05), (.40, -.10), (0, -.12)], F['go'], e, (.52, -.30, -.22), sy=1); o.rotation_euler = (rad(70), 0, rad(52)); torus(.55, .03, F['O'], e, (.55, -.33, -.22), (rad(70), 0, rad(52)))
    tube([(-.4, 0, -.2), (-1.2, -.05, -.30), (-2.15, -.1, -.42)], .032, F['G'], e); [box((.13, .13, .16), F['W'], e, (x, -.07, z), bev=.03) for x, z in ((-1.35, -.32), (-2.15, -.42))]; box((.42, .30, .36), F['W'], e, (-.52, -.30, .02), bev=.05); [cyl(.085, .16, F['K'], e, (-.62+.2*i, -.50, .02), (rad(90), 0, 0), bev=.02) for i in range(2)]; [cyl(.10, .62, F['K'], e, (.15*sn(a)*3.9, .18*cs(a)*3, -.92), (rad(62), 0, a), bev=.03) for a in (2.4, 3.9)]
@M('sternenstadion', (9.6, 6.1, 0, .80), 24, anim='still', px=1900)
def _(J):
    """Fussballplatz als Insel im All, zwei Tore, Tribuene, Flutlicht"""
    G1, G2, W_, D, S_, L_ = _c('46a84f', .9, .05, bump=.25, bscale=24), _c('3a9646', .9, .05, bump=.25, bscale=24), _c('ffffff', .5, .2), _c('3a2a5e', .6, .2), _c('5a4690', .6, .2), mat('fff3c8', .3, emit=5)
    box((8.6, 4.4, .36), D, None, (0, 0, -.30), bev=.16); [box((.8, 4.0, .08), G1 if i % 2 else G2, None, (-3.6+.8*i, -.05, -.10), bev=.0) for i in range(10)]
    for q in (-1, 1): box((7.4, .05, .02), W_, None, (0, -.05+q*1.75, -.05), bev=0); box((.05, 3.55, .02), W_, None, (q*3.7, -.05, -.05), bev=0); box((.05, 1.9, .02), W_, None, (q*2.7, -.05, -.05), bev=0); [box((1.0, .05, .02), W_, None, (q*3.2, -.05+p*.95, -.05), bev=0) for p in (-1, 1)]
    box((.05, 3.55, .02), W_, None, (0, -.05, -.05), bev=0); torus(.62, .028, W_, None, (0, -.05, -.05), scale=(1, 1, .3)); cyl(.07, .02, W_, None, (0, -.05, -.045), bev=0)
    for q in (-1, 1):      # Tore mit Netz
        x = q*3.72; [cyl(.045, .95, W_, None, (x, -.05+p*.70, .40), bev=.01) for p in (-1, 1)]; cyl(.045, 1.48, W_, None, (x, -.05, .87), (rad(90), 0, 0), bev=.01); N = _c('dfe6ff', .8, .05)
        [tube([(x, -.05-.70+.14*i, .87), (x+q*.30, -.05-.70+.14*i, .60), (x+q*.46, -.05-.70+.14*i, -.05)], .008, N) for i in range(11)]; [tube([(x+q*d_, -.75, z), (x+q*d_, .65, z)], .008, N) for d_, z in ((.12, .78), (.24, .67), (.33, .52), (.38, .36), (.42, .20), (.45, .06))]
    R_ = __import__('random').Random(4); FB = [_c(c, .5, .3) for c in ('ff7a26', '35a4ff', 'ffd23e', 'e8453f', 'f4f1ea', '9a6bff')]; H_ = _c('f0b58c', .6, .2)      # Tribuene mit Zuschauern
    for k in range(3):
        box((6.4, .42, .30+.34*k), S_, None, (0, 2.10+.40*k, .02+.17*k), bev=.04)
        for i in range(20): x = -2.95+.31*i+R_.uniform(-.05, .05); z = .30+.34*k; sph(.125, R_.choice(FB), None, (x, 2.02+.40*k, z), (1, .8, 1.15), seg=16); sph(.095, H_, None, (x, 2.00+.40*k, z+.20), seg=16)
    for q in (-1, 1): cyl(.06, 2.5, _c('b4b9cc', .3, .6), None, (q*3.85, 2.3, 1.05)); box((.85, .12, .48), D, None, (q*3.80, 2.2, 2.42), (rad(14), 0, 0), bev=.05); [sph(.085, L_, None, (q*3.80-.28+.187*i, 2.10, 2.32+.2*j), (1, .5, 1), seg=16) for i in range(4) for j in range(2)]
@M('sonnenschalter', (2.6, 3.4, 0, 0), 4, anim='still_an', frames=20, px=820, step=1, yaw=0)
def _(J):
    """Lichtschalter fuer die Sonne: frame 0 = an, 19 = aus"""
    W_, G, O, K = _c('f6f2ec', .3, .8), _c('b4b9cc', .3, .6), _c('ffb728', .2, .9, emit=.35), _c('2b2350', .5, .3); box((2.2, .22, 3.0), W_, None, (0, .1, 0), bev=.16); box((2.34, .12, 3.14), G, None, (0, .2, 0), bev=.16); box((.92, .12, 1.45), K, None, (0, -.02, -.28), bev=.05); [cyl(.09, .06, G, None, (0, -.03, z), (rad(90), 0, 0), bev=.02) for z in (-1.24,)]
    cyl(.20, .08, O, None, (0, -.05, 1.05), (rad(90), 0, 0), bev=.03); [box((.055, .06, .13), O, None, (.32*sn(a), -.05, 1.05+.32*cs(a)), (0, a, 0), bev=.02) for a in [i*math.pi/4 for i in range(8)]]
    e = empty(None, (0, .05, -.28)); box((.62, .55, .62), _c('ff7a26', .25, .9), e, (0, -.34, .0), bev=.14); box((.62, .10, 1.1), _c('ff7a26', .25, .9), e, (0, -.10, 0), bev=.05)
    def an(u): k = u*20/19; k = k*k*(3-2*k); e.rotation_euler.x = rad(-30+60*k)
    return an
@M('zeitfernrohr', (5.4, 3.7, .1, -.15), 8, anim='still_an', px=1050, step=2)
def _(J):
    """Fernrohr als Zeitmaschine: Uhr am Rohr laeuft rueckwaerts, Zahnraeder drehen"""
    W_, O, D, Go, Gl, Ho = _c('f4f1ea', .3, .7), _c('ff7a26', .3, .8), _c('2b2350', .4, .5), mat('e8a52c', .22, metal=.8, coat=.5), mat('7fe0ff', .1, coat=1, emit=1.6), _c('a86a3c', .6, .2)
    e = empty(None, (0, 0, .25)); e.rotation_euler.y = rad(-20); X = (0, rad(90), 0); cyl(.62, 1.9, W_, e, (.95, 0, 0), X, bev=.06); cyl(.48, 1.5, W_, e, (-.65, 0, 0), X, bev=.05); cyl(.32, .7, D, e, (-1.65, 0, 0), X, bev=.05); cyl(.40, .16, O, e, (-2.02, 0, 0), X, bev=.05); [torus(r_, .07, O, e, (x, 0, 0), X) for r_, x in ((.63, .05), (.50, -1.35))]; cyl(.74, .30, O, e, (1.98, 0, 0), X, bev=.07); cyl(.60, .05, Gl, e, (2.13, 0, 0), X, bev=.01); [torus(.63, .03, Go, e, (x, 0, 0), X) for x in (.45, 1.55)]
    c = empty(e, (1.0, -.66, .0)); cyl(.47, .12, Go, c, (0, 0, 0), (rad(90), 0, 0), bev=.03); cyl(.40, .04, _c('fffaf0', .6, .3), c, (0, -.06, 0), (rad(90), 0, 0), bev=.01); [box((.035, .02, .09), D, c, (.32*sn(a), -.09, .32*cs(a)), (0, a, 0), bev=0) for a in [i*math.pi/6 for i in range(12)]]; Z1, Z2 = empty(c, (0, -.11, 0)), empty(c, (0, -.13, 0)); box((.05, .02, .30), D, Z1, (0, 0, .13), bev=.01); box((.07, .02, .20), O, Z2, (0, 0, .08), bev=.01); sph(.05, Go, c, (0, -.13, 0))
    def rad_(r_, n, loc): g = empty(e, loc); cyl(r_, .10, Go, g, (0, 0, 0), (rad(90), 0, 0), bev=.02); cyl(r_*.35, .13, D, g, (0, 0, 0), (rad(90), 0, 0), bev=.02); [box((.09, .10, .11), Go, g, (r_*1.08*sn(a), 0, r_*1.08*cs(a)), (0, a, 0), bev=.015) for a in [2*math.pi*i/n for i in range(n)]]; return g
    g1, g2 = rad_(.27, 10, (-.45, -.55, .06)), rad_(.18, 8, (-.93, -.55, -.08))
    for a in (.5, 2.6, 4.4): tube([(0, 0, .0), (.9*cs(a), .7*sn(a), -1.85)], .065, Ho); sph(.09, O, None, (.9*cs(a), .7*sn(a), -1.85))
    sph(.24, D, None, (0, 0, .02)); sph(.09, mat('ff4a3a', .2, emit=2), e, (-.35, -.05, .52))
    def an(u): Z1.rotation_euler.y = -2*math.pi*2*u; Z2.rotation_euler.y = -2*math.pi*u; g1.rotation_euler.y = -2*math.pi*u*.4; g2.rotation_euler.y = 2*math.pi*u*.5; e.rotation_euler.y = rad(-20+1.6*sn(2*math.pi*u))
    return an
@M('ringeis', (2.3, 2.3, 0, 0), 0, anim='spin', tilt=22, px=420, step=2)
def _(J):
    bpy.ops.mesh.primitive_ico_sphere_add(radius=.85, subdivisions=5); o = bpy.context.object
    for v in o.data.vertices: n = v.co.normalized(); v.co = n*(.80+.24*noise.noise(n*1.5+Vector((3, 1, 0)))+.10*noise.noise(n*4)); 
    for d_, k in ((Vector((.6, -.7, .4)), .58), (Vector((-.8, -.3, .5)), .62), (Vector((.1, .8, -.6)), .60), (Vector((-.3, -.6, -.8)), .60), (Vector((.9, .3, .1)), .64)):      # flache Bruchflaechen
        d_ = d_.normalized()
        for v in o.data.vertices: q = v.co.dot(d_)-k; q > 0 and setattr(v, 'co', v.co-d_*q*.92)
    fin(o, mat('d9eefc', .22, coat=.9, bump=.5, bscale=7)); [sph(.05, _c('b9a48c', .8, .1), None, Vector((sn(i*2.4), cs(i*2.4)*.8, sn(i*1.3))).normalized()*.66, (1, 1, .6), seg=12) for i in range(9)]
@M('anzeigetafel', (3.6, 2.3, 0, 0), 3, anim='still', px=1000)
def _(J):
    D, O, K, L_ = _c('2b2350', .4, .6), _c('ff7a26', .3, .8), _c('0c0920', .5, .3), mat('ffe9a8', .3, emit=3.2); box((3.2, .35, 1.9), D, None, (0, 0, 0), bev=.12); box((3.34, .22, 2.04), O, None, (0, .1, 0), bev=.14); box((2.9, .08, 1.56), K, None, (0, -.17, 0), bev=.05); [sph(.045, L_, None, (-1.5+.2*i, -.19, z), seg=16) for i in range(16) for z in (.86, -.86)]
