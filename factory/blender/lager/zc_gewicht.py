"""Gewicht auf anderen Planeten: Hantel (gerade und durchgebogen), Holzbuehne zum Stemmen, Schwebedeck, Treppe, Astronautin huepft / traegt Leute huckepack / in den Knien, Waage schmilzt (27.12.2026, Short gewicht-3d)"""
def _hantel(biegt=0., yaw=20):
    B = empty(None); B.rotation_euler = (0, 0, rad(yaw)); S_ = _c('d5dae8', .14, 1, metal=.85); R_ = _c('e8303f', .28, .9); Y_ = _c('ffc62e', .25, .9); D = _c('23263a', .45, .5); W_ = _c('fff6e6', .3, .7)
    zz = lambda x: -biegt*(abs(x)/2.6)**2; n = 20; tube([(x, 0, zz(x)) for x in [-2.75+5.5*i/n for i in range(n+1)]], .075, S_, B)
    for x in (-.62, .62): tube([(x-.30+.1*i, 0, zz(x-.30+.1*i)) for i in range(7)], .092, D, B)
    for s in (-1, 1):
        g = -s*math.atan(2*biegt*1.9/2.6**2) if biegt else 0
        for x, r, d, m in ((1.42, .20, .16, S_), (1.62, .98, .26, R_), (1.92, .98, .26, R_), (2.17, .70, .18, Y_), (2.36, .19, .18, S_)):
            e = empty(B, (s*x, 0, zz(x))); e.rotation_euler = (0, -g, 0); cyl(r, d, m, e, (0, 0, 0), (0, rad(90), 0), bev=.05)
            if r > .5: [torus(r*q, .035, W_ if r > .9 else D, e, (k*d/2, 0, 0), (0, rad(90), 0)) for q in (.72,) for k in (-1, 1)]; [cyl(r*.34, .03, S_, e, (k*(d/2+.01), 0, 0), (0, rad(90), 0), bev=.01) for k in (-1, 1)]
M('hantel', (5.9, 2.5, 0, 0), 6, anim='still', px=1300)(lambda J: _hantel(0.))
M('hantel_biegt', (5.9, 3.1, 0, -.35), 6, anim='still', px=1300)(lambda J: _hantel(.62))

@M('hebebuehne', (7.4, 2.5, 0, -.1), 20, anim='still', px=1500)
def _(J):     # Holzbuehne der Gewichtheber mit zwei schwarzen Gummimatten
    B = empty(None); H_ = _c('e0a868', .45, .5, bump=.12, bscale=6); H2 = _c('cf9354', .45, .5, bump=.12, bscale=6); G = _c('2a2d42', .8, .1, bump=.4, bscale=60); O_ = _c('ff7a26', .3, .8)
    box((7.0, 3.4, .30), O_, B, (0, 0, -.18), bev=.10)
    for i in range(7): box((.44, 3.2, .12), H_ if i % 2 else H2, B, (-1.32+.44*i, 0, .0), bev=.015)
    [box((1.75, 3.2, .14), G, B, (s*2.45, 0, .0), bev=.04) for s in (-1, 1)]; [sph(.07, _c('ffd23e', .2, .8, metal=.5), B, (x, -1.72, -.18), (1, .5, 1)) for x in (-3.2, -1.6, 0, 1.6, 3.2)]

@M('schwebedeck', (7.7, 2.7, 0, -.06), 14, anim='still_an', px=1500, frames=24)
def _(J):     # schwebendes Deck mit Gelaender hinten und vier Propellern im Ring
    B = empty(None); W_ = _c('f1f2f8', .3, .8); D = _c('2b2f45', .5, .4); O_ = _c('ff7a26', .25, .9); T_ = _c('35b9d8', .2, .9); Y_ = _c('ffc62e', .3, .8); L_ = _c('7fe8ff', .2, .5, emit=1.6); PR = []
    lathe([(0, .02), (2.45, .02), (2.62, -.05), (2.62, -.30), (2.35, -.48), (0, -.60)], W_, B, sy=.72, n=96); cyl(1, .05, D, B, (0, 0, .02), bev=.02).scale = (2.36, 1.69, 1); torus(2.60, .055, O_, B, (0, 0, -.16), scale=(1, .72, 1))
    for i in range(28): a = 2*math.pi*(i+.5)/28; o = box((.30, .16, .02), Y_ if i % 2 else D, B, (2.47*cs(a), 1.77*sn(a), .03), (0, 0, a+math.pi/2), bev=.005)
    for i in range(9): a = math.pi*i/8; cyl(.045, .72, W_, B, (2.42*cs(a), 1.72*sn(a), .38))
    for z in (.42, .74): tube([(2.42*cs(math.pi*i/24), 1.72*sn(math.pi*i/24), z) for i in range(25)], .05, O_ if z > .5 else W_, B)
    for x, y in ((-3.05, -.55), (3.05, -.55), (-2.2, 1.5), (2.2, 1.5)):
        s = 1 if x > 0 else -1; tube([(x*.78, y*.8, -.3), (x*.92, y*.95, -.42), (x, y, -.45)], .10, D, B); torus(.60, .10, T_, B, (x, y, -.45), scale=(1, .8, 1.5)); torus(.60, .035, L_, B, (x, y, -.63), scale=(1, .8, 1)); sph(.12, D, B, (x, y, -.45)); e = empty(B, (x, y, -.42)); [box((1.0, .13, .03), W_, e, (0, 0, 0), (rad(12), 0, rad(a)), bev=.01) for a in (0, 60, 120)]; PR.append(e)
    [sph(.09, L_, B, (x, -1.86, -.22), (1, .5, 1)) for x in (-1.0, 0, 1.0)]
    def an(u): [setattr(e, 'rotation_euler', (0, 0, 2*math.pi*u*(1 if i % 2 else -1)*.5)) for i, e in enumerate(PR)]
    return an

@M('treppe', (6.6, 5.6, 0, .28), 10, anim='still', px=1500, yaw=-8)
def _(J):     # sechs Stufen nach rechts oben, Stufe i: Mitte x = -2.5+i, Oberkante z = -1.9+.72*i
    A = _c('d9dcea', .4, .5); O_ = _c('ff8a2e', .3, .8); D = _c('6a3a30', .7, .1, bump=.3, bscale=14); S_ = _c('c9cedb', .2, .8, metal=.6)
    for i in range(6): t = -1.9+.72*i; box((1.02, 1.7, t+2.45), A, None, (-2.5+i, 0, (t-2.45)/2), bev=.05); box((1.10, 1.8, .13), O_, None, (-2.5+i, 0, t-.05), bev=.04)
    tube([(-2.85, .82, -1.06), (0, .82, .99), (2.75, .82, 2.70)], .07, S_); [cyl(.05, 1.1, S_, None, (-2.5+i, .82, -1.35+.72*i)) for i in range(0, 6)]
    [box((.5, .03, .22), D, None, (-2.5+i, -.865, -2.2), bev=.02) for i in range(6)]

@M('astronautin_huepft', (3.4, 4.1, 0, .30), 5, anim='still_an', px=900, frames=48, step=2)
def _(J):     # wie astronaut_huepft: 0-6 in die Knie, 6-14 Absprung, 16-46 rudert schwebend (Schleife)
    g = _whfig.__globals__; alt = g['_whfig']; g['_whfig'] = lambda *a, **k: alt('astronautin')
    try: return REG['astronaut_huepft'][0](J)
    finally: g['_whfig'] = alt
def _gwknie(T_, d, sp=.10):     # in die Knie: d 0..1
    for k, s in enumerate((-1, 1)): p = [(s*.17, 0, -.5), (s*(.20+sp*1.6*d), -.06-.36*d, -.75+.30*d), (s*(.17+sp*d), 0, -.98+.46*d)]; setp(T_['LG'][k], p); T_['FT'][k].location = (p[2][0]+s*.01, -.07, p[2][2]-.07)
def _gwtief(J, reiter):
    an, T_ = _whfig('astronautin', 'sad'); b, H = T_['b'], T_['H']; b.parent = ROOT; X = []
    for i, (rolle, bew, gr) in enumerate(reiter): a2, T2 = _whfig(rolle, bew); X.append((a2, T2, gr))
    def f(u):
        w = 2*math.pi*u; zit = .012*sn(9*w); globals()['A'] = 'sad'; an(.1); d = .62+.05*sn(w); b.location = (zit, 0, -.46*d*1.04); b.rotation_euler = (rad(9), rad(1.5*sn(w)), 0); H.rotation_euler = (rad(4+2*sn(w)), rad(3*sn(w)), 0); _gwknie(T_, d)
        if reiter: T_['arms'](((-.33, 0, .22), (-.62, -.14, .02), (-.66, -.42, .16)), ((.33, 0, .22), (.62, -.14, .02), (.66, -.42, .16)))
        else: T_['arms'](((-.33, 0, .20), (-.52, -.16, -.12), (-.44, -.36, -.42)), ((.33, 0, .20), (.52, -.16, -.12), (.44, -.36, -.42)))
        [setattr(e, 'scale', (1, 1, .55)) for e in T_['EY']]
        zb = b.location.z
        for i, (a2, T2, gr) in enumerate(X):
            globals()['A'] = reiter[i][1]; a2(u); q = T2['b']; S_ = 1.06*gr
            if i == 0: q.scale = (S_,)*3; q.location = (.05+zit, .78, zb+1.52+.02*sn(2*w)); q.rotation_euler = (rad(4), rad(3*sn(w)), rad(4*sn(w))); an_z = q.location.z
            else: q.scale = (S_,)*3; q.location = (.02+zit*1.5, .95, zb+2.98+.03*sn(2*w+.5)); q.rotation_euler = (0, rad(5*sn(w+.6)), rad(6*sn(w)))
            for k, s in enumerate((-1, 1)): p = [(s*.17, -.05, -.5), (s*.46, -.40, -.60), (s*(.58 if i == 0 else .40), -.78 if i == 0 else -.62, -.86)]; setp(T2['LG'][k], p); T2['FT'][k].location = (p[2][0], p[2][1]-.06, p[2][2]-.08)
    return f
M('astronautin_schwer', (2.9, 3.4, 0, .15), 5, anim='still_an', px=760, step=2)(lambda J: _gwtief(J, []))
M('huckepack', (3.6, 5.9, 0, 1.38), 5, anim='still_an', px=1300, step=2)(lambda J: _gwtief(J, [('astronaut', 'cheer', 1.), ('kosmonaut', 'wave', .56)]))

@M('waage_schmilzt', (4.6, 2.6, 0, -.2), 16, anim='still_an', px=1000, frames=39)
def _(J):     # Digitalwaage: Bild 0 kalt, 14 rotgluehend, 38 leuchtende Pfuetze
    A = _c('35b9a4', .3, .8); P_ = _c('eefaf7', .35, .6); R_ = _c('f4f1ea', .3, .7); D = _c('0f1a22', .12, 1); K = _c('2b2f45', .7); L_ = _c('5a6078', .15, 1)
    box((2.7, 1.7, .34), A, None, (0, .1, -.1), bev=.14); box((2.3, 1.25, .08), P_, None, (0, .30, .12), bev=.05); box((1.5, .12, .52), R_, None, (0, -.86, -.12), (rad(-20), 0, 0), bev=.06); box((1.28, .05, .38), D, None, (0, -.925, -.10), (rad(-20), 0, 0), bev=.03); [cyl(.13, .10, K, None, (x, y, -.32)) for x in (-1.1, 1.1) for y in (-.5, .8)]
    g = _qglut((A, P_, R_, K, L_)); f = _qschmelz(-.37, .55, L_, 1.35, 1.7, .55)
    def an(u): g(min(1, u/.62)); f(_qm(u, .34, .97))
    return an
