"""Sonne geht aus: Planschbecken (Wasser und vereist), Badeente im Eisblock, Schlitten, Schwarzer Raucher, Tiefseeboden, Bakterie mit Gesicht, Eis-Steppdecke, Heizventil, Luftballon der einfriert (28.12.2026, Short sonne-aus-3d)"""
def _pool(eis):
    C1, C2 = _c('19b5e8', .22, 1), _c('ffd23e', .22, 1); W_ = _c('fff6e6', .25, .9)
    for i, (z, m) in enumerate(((-.62, C1), (-.30, C2), (.02, C1))): torus(1.60, .19, m, None, (0, 0, z), scale=(1, 1, .98)); torus(1.60, .025, W_, None, (0, 0, z+.16))
    cyl(1.62, .10, C1, None, (0, 0, -.74))
    for i in range(9):      # weisse Sterne auf dem gelben Ring
        a = 2*math.pi*i/9+.17; P_ = [(.10*(1 if j % 2 else .45)*sn(math.pi*j/5+math.pi), .10*(1 if j % 2 else .45)*cs(math.pi*j/5+math.pi)) for j in range(10)]; e = empty(None, (0, 0, -.30)); e.rotation_euler = (0, 0, a); outline(P_[::-1], .03, W_, e, (0, -1.79, 0), .01)
    if not eis: cyl(1.50, .06, _c('27b9ee', .06, 1, bump=.30, bscale=3.2, emit=.10), None, (0, 0, .11), bev=0, v=96); return
    cyl(1.50, .08, _c('cfeeff', .10, 1, bump=.10, bscale=6, emit=.10), None, (0, 0, .05), bev=0, v=96); from random import Random; R_ = Random(4); K = _c('ffffff', .5, .3, emit=.3)
    for i in range(9): a = R_.uniform(0, 6.28); r = R_.uniform(.2, 1.2); b = R_.uniform(0, 3.1); l = R_.uniform(.2, .5); x, y = r*cs(a), r*sn(a); tube([(x-l*cs(b), y-l*sn(b), .092), (x+.05, y, .094), (x+l*cs(b), y+l*sn(b)*.8, .092)], .011, K)
    S_ = _c('f6fbff', .75, .1, bump=.4, bscale=14)
    for i in range(26):
        a = 2*math.pi*i/26; q = .75+.45*abs(sn(i*2.7)); _noisy(sph(.24*q, S_, None, (1.61*cs(a), 1.61*sn(a), .17), (1.25, 1.25, .60), seg=32), .06, 3, i)
    I_ = mat('c4e9ff', .05, coat=1, alpha=.85, emit=.1)
    for i in range(22): a = math.pi+math.pi*(i+.5)/22; q = .55+.6*abs(sn(i*1.9)); cone(.055*q, .0, .50*q, I_, None, (1.80*cs(a), 1.80*sn(a), .02-.25*q), (rad(180), 0, 0), bev=0)
M('pool', (4.2, 2.7, 0, -.22), 24, anim='still', px=1100)(lambda J: _pool(False))
M('pool_eis', (4.2, 2.7, 0, -.22), 24, anim='still', px=1100)(lambda J: _pool(True))

@M('ente_eis', (2.7, 2.6, 0, .02), 12, amp=16, px=620, frames=40)
def _(J):
    REG['badeente'][0](J); E = mat('8fd6ff', .04, coat=1, alpha=.26, emit=.12); box((1.95, 1.45, 1.75), E, None, (.05, 0, .0), bev=.20); [box((d, .05, .05), mat('eaf8ff', .1, coat=1, alpha=.65), None, (x, -.74, z), (0, rad(52), 0), bev=.02) for x, z, d in ((-.62, .56, .5), (-.50, .44, .30), (.62, -.55, .42))]
    S_ = _c('f6fbff', .75, .1, bump=.4, bscale=14); [_noisy(sph(r, S_, None, (x, y, z), (1.25, 1, .5), seg=40), .08, 3, i) for i, (x, y, z, r) in enumerate(((-.55, -.1, .90, .34), (.62, -.05, .90, .37), (.05, .30, .92, .40), (.30, -.48, .88, .22), (-.25, -.50, .88, .22)))]

@M('schlitten', (3.9, 2.0, 0, 0), 10, amp=7, px=760, yaw=-18, frames=40)
def _(J):     # Holzschlitten, vorn = rechts
    H_ = _c('c98a4a', .5, .4, bump=.2, bscale=10); R_ = _c('e8453f', .3, .8); g = _c('d5dae8', .2, .8, metal=.8)
    for s in (-1, 1):
        tube([(-1.5, s*.48, -.62), (-.6, s*.48, -.66), (.7, s*.48, -.66), (1.25, s*.48, -.55), (1.58, s*.48, -.10), (1.50, s*.48, .30), (1.22, s*.48, .34)], .075, g); [tube([(x, s*.48, -.62), (x, s*.44, .12)], .06, H_) for x in (-1.0, 0, .9)]
    [box((2.75, .19, .09), H_ if i != 2 else R_, None, (-.05, -.46+.23*i, .17), bev=.03) for i in range(5)]; [box((.14, 1.1, .08), H_, None, (x, 0, .09), bev=.02) for x in (-1.0, 0, .9)]; cyl(.05, 1.0, R_, None, (1.42, 0, .32), (rad(90), 0, 0))

@M('raucher', (4.8, 4.2, 0, 0), 6, anim='still', px=1200)
def _(J):     # Schwarze Raucher: zackige, schiefe Kamine mit Terrassen und offenem Krater; Rauch kommt aus dem Code
    from random import Random; R_ = Random(6); D_ = _c('54404e', .85, .05, bump=.9, bscale=7); D2 = _c('3c2e3e', .9, .05, bump=.9, bscale=9); O_ = _c('b0683a', .8, .05, bump=.6, bscale=9); G_ = mat('ff9a2a', .4, emit=2.6); Y_ = _c('e8c25a', .8, .05, bump=.5, bscale=12); z0 = -1.95
    def kamin(x, y, h, r, sch, i):      # sch = Schieflage
        X = lambda q: x+sch*q+.10*sn(q*7+i); n = 11
        for j in range(n):      # aufeinandergetuermte, kantige Brocken, nach oben schmaler
            q = j/n; rr = r*(1.80-1.18*q)*(1.14 if j % 3 == 1 else .95); o = cyl(rr, h/n*1.55, D_ if (j+i) % 3 else D2, None, (X(q)+R_.uniform(-.05, .05), y, z0+h*q+.1), (rad(R_.uniform(-7, 7)), rad(R_.uniform(-9, 9)), R_.uniform(0, 3)), bev=.05, v=9); _noisy(o, .10, 2.4, i*20+j)
            if j % 3 == 1: a = R_.uniform(3.5, 5.9); _noisy(sph(rr*.36, O_ if j % 2 else Y_, None, (X(q)+rr*.95*cs(a), y+rr*.9*sn(a), z0+h*q+.16), (1.3, 1, .60), seg=28), .06, 4, j+9*i)
        xt, zt = X(1), z0+h; r1 = r*.70
        cyl(r1*.62, .10, G_, None, (xt, y, zt+.02), bev=.02)
        for k in range(9): a = 2*math.pi*k/9+R_.uniform(-.2, .2); l = R_.uniform(.22, .58); cone(.15*r/.4, .02, l, D_ if k % 2 else O_, None, (xt+r1*.80*cs(a), y+r1*.80*sn(a), zt-.05+l/2), (rad(-16*sn(a)), rad(16*cs(a)), 0), bev=.01)      # zackiger Kraterrand
        for j in range(3): a = rad(250+22*j+12*i); q = .22+.22*j; rr = r*(1.75-1.05*q)+.05; tube([(X(q)+rr*cs(a), y+rr*sn(a), z0+h*q), (X(q)+(rr+.01)*cs(a+.25), y+(rr+.01)*sn(a+.25), z0+h*(q+.05)), (X(q)+rr*cs(a+.05), y+rr*sn(a+.05), z0+h*(q+.11))], .024, G_)
    kamin(-.35, .1, 2.95, .50, .42, 1); kamin(-1.45, -.10, 1.75, .42, -.28, 2); kamin(1.05, -.15, 2.25, .46, .30, 3); kamin(.45, -.45, 1.05, .34, -.10, 4)
    for i in range(26): a = R_.uniform(0, 6.28); d = R_.uniform(.8, 2.05); _noisy(sph(R_.uniform(.14, .42), D2 if i % 3 else Y_, None, (d*cs(a), d*sn(a)*.55, -1.98), (1.3, 1, .6), seg=32), .12, 3, i+50)

@M('tiefseeboden', (5.4, 4.2, 0, -1.3), 9, anim='still', px=1500)
def _(J):
    from random import Random; R_ = Random(8); _kfeld('6a4a5e', 17); D_ = _c('4a3448', .9, .05, bump=.7, bscale=9); Y_ = _c('ffcf6a', .7, .1, bump=.5, bscale=16, emit=.12); G_ = mat('ff8a2a', .5, emit=2.2); hoehe = lambda x, y: max(0, 49-x*x-y*y)**.5-7
    for i in range(46): x, y, r = R_.uniform(-3, 3), R_.uniform(-3.4, 1.8), R_.uniform(.05, .26); _noisy(sph(r, D_, None, (x, y, hoehe(x, y)+r*.2), (1.3, 1, .7), seg=28), r*.35, 3, i)
    for i in range(24): x, y, r = R_.uniform(-3, 3), R_.uniform(-3.2, 1.5), R_.uniform(.10, .30); _noisy(sph(r, Y_, None, (x, y, hoehe(x, y)+.02), (1.4, 1, .16), seg=28), r*.25, 4, i+70)
    for i in range(7):
        x, y = R_.uniform(-2.5, 2.0), R_.uniform(-2.8, .6); P_ = []
        for j in range(6): P_.append((x, y, hoehe(x, y)+.055)); x += R_.uniform(.10, .26); y += R_.uniform(-.14, .14)
        tube(P_, .022, G_)

@M('bakterie', (3.5, 2.2, .35, 0), 4, anim='still_an', frames=40, px=520)
def _(J):     # froehliche Mikrobe: Kapsel mit Gesicht, Haerchen und Geissel; Farbe ueber tint
    B_ = mat('f4fff0', .18, coat=1, emit=.45, sss=.2); D_ = _c('20304f', .15, 1); X_ = mat('ffffff', .1, emit=.8); R_ = _c('ff9fb4', .6, .1); K = empty(None); sph(.62, B_, K, (.06, 0, 0), (1.52, 1, 1), seg=96)
    [(sph(.125, D_, K, (-.30+s*.24, -.57, .13), (.8, .5, 1.2)), sph(.042, X_, K, (-.34+s*.24, -.64, .19)), sph(.10, R_, K, (-.30+s*.42, -.50, -.10), (1.2, .5, .7))) for s in (-1, 1)]; tube([(-.42, -.60, -.10), (-.30, -.64, -.17), (-.18, -.60, -.10)], .032, D_, K)
    H = [tube([(0, 0, 0), (0, 0, .1), (0, 0, .2)], .035, B_, K) for _ in range(12)]; F = tube([(0, 0, 0)]*9, .055, B_, K)
    def an(u):
        w = 2*math.pi*u; K.rotation_euler = (0, rad(5*sn(w)), rad(7*cs(w))); K.location = (0, 0, .05*sn(w))
        for i, o in enumerate(H): s = 1 if i % 2 else -1; x = -.50+.23*(i//2); q = .62*math.sqrt(1-((x-.06)/.942)**2)-.04; b = .07*sn(2*w+i); setp(o, [(x, 0, s*q), (x+b, 0, s*(q+.11)), (x+2.2*b, 0, s*(q+.21))])
        setp(F, [(.98+.10*j, 0, .035*j*sn(2*w-.9*j)) for j in range(9)])
    return an

@M('steppdecke', (5.4, 2.6, 0, 0), 14, anim='still', px=1400)
def _(J):     # Eis als Steppdecke im Schnitt: gepolsterte Karos, oben Schnee, vorne Eiszapfen
    CO = [_c(c, .28, .8, emit=.10) for c in ('9fdcff', 'e8f7ff', '74c4f5', 'c6ecff')]; N_ = _c('ffffff', .5, .3, emit=.2); box((6.2, 2.0, .34), _c('86c8f2', .15, 1, emit=.08), None, (0, .2, .05), bev=.08)
    for i in range(9):
        for j in range(3): x, y = -2.72+.68*i, -.62+.62*j; k = (i+2*j+(i//3)) % 4; box((.70, .64, .34), CO[k], None, (x, y, .34), bev=.155); sph(.045, N_, None, (x, y-.02, .515)); [box((.17, .025, .012), N_, None, (x+.0, y, .512), (0, 0, rad(a)), bev=.004) for a in (0, 60, 120)] if k in (1, 3) else None
        x = -2.72+.68*i; box((.70, .32, .62), CO[(i+1) % 4], None, (x, -.86, .02), bev=.15); sph(.05, N_, None, (x, -1.02, .02))
    I_ = mat('d2ecff', .08, coat=1, emit=.12); [cone(.095*q, .0, .62*q, I_, None, (x, -.86, -.28-.28*q), (rad(180), 0, 0), bev=0) for x, q in [(-2.6+.33*i, .45+.6*abs(sn(i*2.3))) for i in range(17)]]

@M('heizventil', (2.7, 2.7, 0, 0), 0, anim='still_an', frames=39, px=700)
def _(J):     # Drehknopf einer Heizung von vorn: Bild 0 = Stufe 0, 38 = Stufe 5
    W_ = _c('f7f3ea', .3, .8); g = _c('c9cedb', .2, .8, metal=.7); O_ = mat('ff6a1a', .3, coat=.8, emit=.5); cyl(1.18, .20, _c('2b2f45', .4, .6), None, (0, .15, 0), (rad(90), 0, 0)); cyl(1.10, .22, W_, None, (0, .02, 0), (rad(90), 0, 0))
    K = empty(None); cyl(.60, .42, W_, K, (0, -.24, 0), (rad(90), 0, 0), bev=.10); [box((.10, .40, .12), g, K, (.57*sn(a), -.24, .57*cs(a)), (0, a, 0), bev=.03) for a in [2*math.pi*i/18 for i in range(18)]]; box((.12, .06, .44), O_, K, (0, -.47, .27), bev=.03)
    return lambda u: setattr(K, 'rotation_euler', (0, rad(-125+250*min(1, u*39/38)), 0))

@M('luftballon', (2.6, 3.6, 0, -.15), 4, anim='still_an', frames=39, px=760)
def _(J):     # Bild 0 prall, 38 zusammengefallen: die Luft darin ist gefroren und liegt als Schnee unten
    B_ = mat('ff4d4d', .15, coat=1, alpha=.55, emit=.10, sss=.1); R_ = _c('d8332f', .3, .8); S_ = _c('e4f6ff', .7, .1, bump=.4, bscale=14, emit=.2); K = empty(None); b = sph(1, B_, K, seg=96); me = b.data; n = len(me.vertices); C0 = [v.co.copy() for v in me.vertices]
    cone(.13, .03, .16, R_, None, (0, 0, -1.12)); tube([(0, 0, -1.18), (.06, 0, -1.4), (-.05, 0, -1.65), (.03, 0, -1.9)], .018, _c('fff6e6', .5)); Q = [_noisy(sph(.24, S_, None, (x*.75, y, z), (1.2, 1, .66), seg=36), .06, 3, i) for i, (x, y, z) in enumerate(((0, 0, -.86), (-.22, -.05, -.90), (.23, -.05, -.90), (.02, -.2, -.80)))]; q0 = [o.scale.copy() for o in Q]
    def an(u):
        k = min(1, u*39/38); e = k*k*(3-2*k)
        for i, v in enumerate(C0):
            r = math.hypot(v.x, v.y); a = math.atan2(v.y, v.x); z = v.z; t_ = (z+1)/2; f = 1-e*(.40+.18*sn(a*5+z*3)*(1-abs(z))+.10*sn(a*9-z*5)); taille = 1+.10*t_; zz = z*1.12*(1-.0*e)-e*(.95*t_**1.3)+(0 if z > -.9 else 0)
            me.vertices[i].co = (v.x*.98*f*taille+e*.20*t_*t_, v.y*.98*f*taille, zz+.02)
        me.update()
        for o, s in zip(Q, q0): h = max(.02, min(1, (e-.25)/.65)); o.scale = (s.x*h, s.y*h, s.z*h)
    return an
