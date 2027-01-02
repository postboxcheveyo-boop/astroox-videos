"""Erde als Zug: Eisenbahnwagen fuer die Erdkugel, Notbremse (ganz / abgebrochen), Griff, Abfahrtstafel, Zugabteil mit offenem Fenster, Hammerwerfer, Hammer, Fahrkarte, Lochzange, Haltestelle im All, Wanderbuendel (2.1.2027, Short sonne-flug-3d)"""
@M('erdwagen', (4.6, 2.3, 0, .02), 6, anim='still_an', px=1300, frames=12, step=1)
def _(J):     # Kugel mit Radius 1.6 steht darin, Mitte (0, 1.72); nur untere Kante verdeckt. Raeder drehen nach rechts
    R_ = _c('e8383a', .25, 1); D_ = _c('a81f2c', .35, .7); K_ = _c('2b2f45', .4, .5); M_ = _c('d5dae8', .2, .8, metal=.8); G_ = _c('ffc62e', .22, .9); W_ = _c('fff3dc', .4, .6); L_ = mat('fff0b0', .2, emit=5)
    box((3.9, 1.3, .26), R_, None, (0, 0, -.02), bev=.08); box((3.94, 1.32, .07), W_, None, (0, 0, -.02), bev=.02); box((3.5, 1.0, .16), K_, None, (0, 0, -.22), bev=.04)
    for y, m in ((-.52, R_), (.52, D_)):
        P_ = [(x, 1.72-math.sqrt(1.56**2-x*x)) for x in [-1.18+2.36*i/24 for i in range(25)]]; outline([(-1.30, .08)]+[(-1.30, P_[0][1]+.02)]+P_+[(1.30, P_[-1][1]+.02), (1.30, .08)], .20, m, None, (0, y, 0), .05)
        if y < 0: [sph(.065, G_, None, (s*x, y-.12, z), (1, .6, 1), seg=24) for s in (-1, 1) for x, z in ((1.17, .24), (.84, .18))]
    for s in (-1, 1): cyl(.07, .36, M_, None, (s*2.08, -.36, -.06), (0, rad(90), 0)); cyl(.16, .08, K_, None, (s*2.22, -.36, -.06), (0, rad(90), 0), bev=.03)
    cyl(.17, .14, K_, None, (1.72, -.66, .28), (rad(90), 0, 0), bev=.03); sph(.13, L_, None, (1.72, -.74, .28), (1, .5, 1)); cyl(.05, .25, K_, None, (1.72, -.58, .14))
    W2 = []
    for x in (-1.28, 1.28):
        for y in (-.62, .62):
            e = empty(None, (x, y, -.58)); W2.append(e); r9 = (rad(90), 0, 0); torus(.37, .075, M_, e, (0, 0, 0), r9); cyl(.31, .05, K_, e, (0, .03, 0), r9, bev=.01); cyl(.11, .14, G_, e, (0, -.04, 0), r9, bev=.03)
            [box((.07, .07, .66), R_, e, (0, -.02, 0), (0, i*math.pi/4, 0), bev=.02) for i in range(4)]
        box((.95, .12, .18), D_, None, (x, -.74, -.36), bev=.05)
    def f(u):
        for e in W2: e.rotation_euler = (0, u*math.pi/4, 0)
    return f
def _griff(e, R_, W_):     # T-Griff, Stange nach unten, Bruchstelle unten bei -.62
    cyl(.15, 1.15, R_, e, (0, 0, .30), (0, rad(90), 0), bev=.06); [cyl(.165, .14, W_, e, (s*.34, 0, .30), (0, rad(90), 0), bev=.04) for s in (-1, 1)]; cyl(.085, .85, _c('d5dae8', .2, .8, metal=.8), e, (0, 0, -.18), bev=.01); [cone(.05, .005, .16, _c('8d93a8', .4, .3, metal=.6), e, (x, y, -.66), (rad(180), rad(14*x*20), 0)) for x, y in ((-.045, -.03), (.045, -.02), (0, .03))]
@M('notbremse', (2.2, 3.6, 0, 0), 5, anim='still_an', px=900, frames=2, step=1)
def _(J):     # Bild 0 = mit Griff, 1 = abgebrochen (Stummel)
    R_ = _c('ff2d3d', .2, 1, emit=.08); W_ = _c('fff6e6', .35, .7); K_ = _c('2b2f45', .4, .5); Y_ = _c('ffd21f', .3, .8); M_ = _c('d5dae8', .2, .8, metal=.8)
    cyl(.13, 1.7, K_, None, (0, .1, -1.0), bev=.03); cyl(.55, .14, K_, None, (0, .1, -1.72), bev=.05); box((1.5, .5, 1.3), Y_, None, (0, .05, -.05), bev=.10); box((1.26, .2, 1.06), R_, None, (0, -.16, -.05), bev=.07)
    [outline([(-.75+.5*i, 0), (-.60+.5*i, 0), (-.50+.5*i, .13), (-.65+.5*i, .13)], .03, K_, None, (.05, -.215, z), .005) for i in range(3) for z in (.52, -.75)]; box((.30, .06, .62), K_, None, (0, -.27, .02), bev=.04); text('NOTBREMSE', .17, W_, None, (0, -.29, -.49), .012)
    e = empty(None, (0, -.36, .62)); _griff(e, R_, W_); st = empty(None, (0, -.34, .18)); cyl(.085, .22, M_, st, (0, 0, 0), bev=.01); [cone(.05, .005, .18, M_, st, (x, y, .17), (0, rad(x*260), 0)) for x, y in ((-.045, -.03), (.045, -.02), (0, .03))]
    def f(u): e.scale = (1, 1, 1) if u < .4 else (.001,)*3; st.scale = (.001,)*3 if u < .4 else (1, 1, 1)
    return f
@M('bremsgriff', (1.7, 1.7, 0, -.12), 5, anim='still', px=520)
def _(J): e = empty(None); _griff(e, _c('ff2d3d', .2, 1, emit=.08), _c('fff6e6', .35, .7))
@M('abfahrtstafel', (5.2, 4.3, 0, .28), 3, anim='still', px=1400)
def _(J):     # leeres Gehaeuse; Innenfeld x -2.25..2.25, z -1.45..1.10 (Klappen im Code), Uhr oben
    M_ = _c('c9cedb', .25, .7, metal=.6); D_ = _c('14182b', .6, .2); B_ = _c('2457c8', .3, .8); W_ = _c('fff6e6', .3, .8); K_ = _c('2b2f45', .4, .5); R_ = _c('ff3a3a', .3, .8)
    box((4.95, .5, 3.35), B_, None, (0, .2, -.10), bev=.14); box((4.62, .1, 2.72), D_, None, (0, -.06, -.17), bev=.04); [box((4.80, .16, .10), M_, None, (0, -.08, z), bev=.03) for z in (1.22, -1.56)]; [box((.10, .16, 2.86), M_, None, (s*2.36, -.08, -.17), bev=.03) for s in (-1, 1)]; [sph(.05, M_, None, (s*2.36, -.17, z), (1, .6, 1), seg=20) for s in (-1, 1) for z in (1.22, -1.56)]
    [cyl(.07, .9, K_, None, (s*1.9, .25, 1.95), bev=.02) for s in (-1, 1)]; r9 = (rad(90), 0, 0); cyl(.62, .30, K_, None, (0, .05, 1.72), r9, bev=.06); cyl(.54, .06, W_, None, (0, -.13, 1.72), r9, bev=.01)
    [box((.045, .03, .11), K_, None, (.43*sn(a), -.17, 1.72+.43*cs(a)), (0, a, 0), bev=.005) for a in [i*math.pi/6 for i in range(12)]]; box((.06, .03, .34), K_, None, (.08, -.18, 1.83), (0, rad(30), 0), bev=.01); box((.045, .03, .46), K_, None, (-.16, -.19, 1.87), (0, rad(-48), 0), bev=.01); box((.022, .03, .50), R_, None, (.03, -.20, 1.53), (0, rad(8), 0), bev=.005); sph(.05, R_, None, (0, -.20, 1.72), (1, .5, 1), seg=20)
@M('zugabteil', (4.4, 6.6, 0, 0), 0, anim='still', px=1750)
def _(J):     # fuellt das Bild; Fenster offen (durchsichtig): x -1.55..1.55, z .10..2.35. Tischkante z = -.52
    W_ = _c('2f8f9a', .55, .4, bump=.04, bscale=20); H_ = _holz('b57a42', 6); D_ = _holz('8a5a2c', 7); M_ = _c('d5dae8', .2, .8, metal=.7); R_ = _c('d8383f', .8, .1, bump=.15, bscale=14); R2 = _c('b02634', .8, .1, bump=.15, bscale=14); V_ = _c('ffb52e', .8, .1, bump=.1, bscale=10); G_ = _c('ffd23f', .25, .8, metal=.4); C_ = _c('fff3dc', .6, .2)
    for d, l in (((4.6, .2, 1.5), (0, .3, 3.1)), ((4.6, .2, 3.6), (0, .3, -1.7)), ((.9, .2, 2.5), (-2.0, .3, 1.2)), ((.9, .2, 2.5), (2.0, .3, 1.2))): box(d, W_, None, l, bev=0)
    P_ = [(x, z+1.225) for x, z in rrect(3.16, 2.31, .30)]; tube([(x, .12, z) for x, z in P_]+[(P_[0][0], .12, P_[0][1])], .085, M_); tube([(x*.965, .18, (z-1.225)*.955+1.225) for x, z in P_]+[(P_[0][0]*.965, .18, (P_[0][1]-1.225)*.955+1.225)], .05, _c('2b2f45', .5, .3))
    cyl(.05, 4.2, G_, None, (0, -.05, 2.62), (0, rad(90), 0), bev=.01)
    for s in (-1, 1): [tube([(s*(1.60+.13*i), -.08-.05*(i % 2), 2.56), (s*(1.60+.13*i), -.10-.05*(i % 2), 1.9), (s*(1.72+.085*i), -.10, 1.15), (s*(1.66+.12*i), -.08-.05*(i % 2), .0)], .10, V_) for i in range(5)]; torus(.24, .05, G_, None, (s*1.90, -.10, 1.15), (0, 0, 0), (1, .7, 1))
    box((4.6, .14, .16), D_, None, (0, .12, -.02), bev=.04); box((2.5, .9, .12), H_, None, (0, -.30, -.58), bev=.05); box((.16, .5, 1.5), D_, None, (0, -.05, -1.3), bev=.04)
    box((4.6, .14, .12), D_, None, (0, .12, -2.9), bev=.03); box((4.6, .16, .5), D_, None, (0, .14, -3.2), bev=.02)
    for s in (-1, 1): o = box((1.05, .5, 1.75), R_, None, (s*1.95, -.45, -1.05), bev=.22); o = box((1.3, 1.1, .5), R2, None, (s*1.75, -.75, -2.05), bev=.20); box((1.2, .9, .6), D_, None, (s*1.80, -.55, -2.7), bev=.06); o = sph(1, C_, None, (s*1.95, -.74, -.38), (.40, .08, .22)); [sph(.045, G_, None, (s*(1.95+.28*a), -.72, -1.05+.38*b_), seg=20) for a in (-1, 0, 1) for b_ in (-1, 0)]
    [tube([(-2.2, -.15, z), (0, -.15, z), (2.2, -.15, z)], .035, G_) for z in (2.98, 3.14)]
def _hammer(e):     # Griff bei 0, Kugel bei x = 1.55
    M_ = _c('d5dae8', .2, .8, metal=.8); tube([(0, -.14, 0), (0, 0, .0), (0, .14, 0)], .045, _c('ff7a26', .3, .8), e); tube([(0, -.13, 0), (.14, 0, 0), (0, .13, 0)], .028, M_, e); tube([(.12, 0, 0), (.7, 0, 0), (1.32, 0, 0)], .024, M_, e); sph(.27, _c('3a4058', .22, 1, metal=.5), e, (1.58, 0, 0)); sph(.05, M_, e, (1.32, 0, 0), seg=20)
@M('hammerkugel', (2.4, .9, .9, 0), 0, anim='still', px=700)
def _(J): _hammer(empty(None))
@M('hammerwerfer', (5.4, 3.9, 0, .25), 16, anim='still_an', px=1150, frames=24, step=1)
def _(J):     # dreht sich mit dem Hammer, von oben gesehen gegen den Uhrzeigersinn; Bild 0: Hammer zeigt zur Kamera
    globals()['A'] = 'idle'; an = human(dict(ROLLEN['sportler']), 'idle'); T_ = _tteile(an); b = T_['b']; h = empty(ROOT, (0, -.66, .16)); h.rotation_euler = (0, rad(-5), rad(-90)); _hammer(h)
    def f(u):
        an(.1); b.location = (0, .10, 0); b.rotation_euler = (rad(13), 0, 0); T_['H'].rotation_euler = (rad(-10), 0, 0); T_['arms'](((-.30, 0, .22), (-.28, -.30, .20), (-.07, -.60, .14)), ((.30, 0, .22), (.28, -.30, .20), (.07, -.60, .14))); ROOT.rotation_euler = (0, 0, 2*math.pi*u)
    return f
@M('fahrkarte', (3.0, 1.8, 0, 0), 4, amp=9, px=620)
def _(J):
    C_ = _c('ffe6b0', .75, .1, bump=.1, bscale=12); R_ = _c('e8383a', .6, .2); K_ = _c('3a2440', .7, .1); P_ = [(-1.3, -.72), (1.3, -.72)]+[(1.3+(-.09 if i % 2 else 0), -.72+1.44*i/10) for i in range(1, 10)]+[(1.3, .72), (-1.3, .72)]+[(-1.3+(.09 if i % 2 else 0), .72-1.44*i/10) for i in range(1, 10)]
    outline(P_, .07, C_, None, (0, 0, 0), .012); box((2.3, .03, .28), R_, None, (0, -.045, .42), bev=.01); text('FAHRKARTE', .22, _c('fffaf0', .5), None, (0, -.065, .345), .008); text('1 x MOND', .34, K_, None, (-.18, -.05, -.18), .008); [box((.9, .02, .03), K_, None, (-.5, -.045, -.42-.11*i), bev=0) for i in range(2)]
@M('lochzange', (3.2, 2.4, .1, 0), 4, anim='still_an', px=760, frames=12, step=1)
def _(J):     # Maul links; Bild 0 offen, 11 zu
    M_ = _c('d5dae8', .18, .9, metal=.85); R_ = _c('ff7a26', .3, .9); E = []
    for s in (-1, 1):
        e = empty(None, (-.35, -.05*s, 0)); E.append((e, s)); outline([(x, s*z) for x, z in (((-1.0, .10), (-1.0, .30), (-.55, .42), (-.10, .24), (.14, .02), (.10, -.16), (-.12, -.06), (-.45, .12))[::s])], .16, M_, e, bev=.04); o = tube([(.05, 0, -s*.08), (.6, 0, -s*.42), (1.15, 0, -s*.58), (1.75, 0, -s*.50)], .14, R_, e); cyl(.06, .16, M_, e, (-.86, 0, s*.06), bev=.01)
    cyl(.13, .34, _c('2b2f45', .3, .7), None, (-.35, 0, 0), (rad(90), 0, 0), bev=.04)
    def f(u):
        k = min(1, u*12/11); k = k*k*(3-2*k)
        for e, s in E: e.rotation_euler = (0, s*rad(17-16*k), 0)
    return f
@M('haltestelle', (4.9, 4.5, 0, .1), 9, anim='still', px=1200)
def _(J):     # Bushaltestelle auf einem Felsbrocken: Schild links, Dach mit Bank rechts
    S_ = _c('8a5a6a', .85, .05, bump=.5, bscale=3); o = sph(1, S_, None, (0, .1, -1.68), (2.2, 1.2, .56), seg=96); _noisy(o, .22, 1.1, 3); o = cyl(1.95, .16, _c('b9a2b4', .8, .1, bump=.2, bscale=8), None, (0, 0, -1.06), bev=.06); o.scale = (1, .55, 1)
    K_ = _c('2b2f45', .4, .5); M_ = _c('d5dae8', .2, .8, metal=.7); G_ = _c('12924a', .3, .8); Y_ = _c('ffd21f', .3, .9); W_ = _c('fff6e6', .4, .6); H_ = _holz('b57a42', 7); r9 = (rad(90), 0, 0)
    cyl(.06, 2.9, M_, None, (-1.35, -.25, .35), bev=.02); cyl(.50, .08, G_, None, (-1.35, -.34, 1.62), r9, bev=.02); cyl(.43, .05, Y_, None, (-1.35, -.38, 1.62), r9, bev=.01); [box((.11, .05, .50), G_, None, (-1.35+s*.15, -.42, 1.62), bev=.02) for s in (-1, 1)]; box((.28, .05, .11), G_, None, (-1.35, -.42, 1.62), bev=.02)
    box((1.28, .07, .36), W_, None, (-1.35, -.34, .92), bev=.05); text('PROXIMA', .22, K_, None, (-1.35, -.39, .84), .010)
    [cyl(.06, 2.1, M_, None, (x, y, 0), bev=.02) for x in (.05, 1.75) for y in (.35,)]; box((2.15, 1.0, .10), Y_, None, (.90, .05, 1.08), (rad(9), 0, 0), bev=.04); box((1.72, .04, 1.5), _c('6fc3e8', .1, 1), None, (.90, .40, .20), bev=.02); box((1.5, .42, .09), H_, None, (.90, .05, -.55), bev=.03); [box((.08, .36, .45), K_, None, (.90+s*.6, .05, -.80), bev=.02) for s in (-1, 1)]
@M('wanderbuendel', (3.0, 3.0, 0, 0), 4, amp=5, px=700)
def _(J):     # Stock schraeg von links unten nach rechts oben, rotes Buendel mit weissen Punkten
    R_ = _c('e8383a', .85, .05, bump=.12, bscale=8); W_ = _c('fff6e6', .85, .05); H_ = _holz('a8703c', 7); tube([(-1.3, .1, -1.2), (-.2, .06, -.15), (.95, .0, .95)], .065, H_); o = sph(.60, R_, None, (.72, -.05, .22), (1, .9, .95), seg=72); _noisy(o, .07, 1.5, 5); sph(.16, R_, None, (.86, -.03, .86), (1, 1, .8)); [tube([(.86, -.04, .88), (.86+s*.22, -.10, 1.10), (.86+s*.48, -.12, 1.02+.1*s)], .10, R_) for s in (-1, 1)]
    for a, b_ in ((-50, 10), (-15, 35), (20, 5), (50, 32), (-25, -28), (15, -40), (0, 68), (52, -22)): x, y, z = sn(rad(a))*cs(rad(b_)), -cs(rad(a))*cs(rad(b_)), sn(rad(b_)); sph(.085, W_, None, (.72+.60*x, -.05+.55*y, .22+.58*z), (1, .5, 1) if abs(a) < 35 else (.6, .9, 1), seg=20)
