"""Nachthimmel-Raetsel (26.12.2026, Short schwarz-3d): Waldstaemme (Eiche, Birke), Waldboden, Rabe, Gruseldichter, Dichterpult mit Kerze und Schaedel,
Spezialbrille fuer Mikrowellen, uraltes Licht mit Bart"""
def _sstamm(col, moos, seed, birke=False):
    import numpy as np; from random import Random; R_ = Random(seed); n, m_ = 260, 520; V_ = []; e = empty(None)
    for j in range(m_):
        z = -3.75+8.3*j/(m_-1); q = max(0, (-2.7-z)/1.05); r0 = (.50 if birke else .74)*(1+.05*sn(z*1.3+seed))-.012*(z+3.7)+.55*q**2.2
        for i in range(n):
            a = 2*math.pi*i/(n-1); d = Vector((cs(a), sn(a), 0)); wz = .5+.5*cs(a*5+seed); g = noise.noise(Vector((cs(a)*4.2, sn(a)*4.2, z*.55+seed)))
            if birke: k = .010*noise.noise(Vector((cs(a)*3, sn(a)*3, z*5)))
            else: f = abs(sn(a*13+2.6*noise.noise(Vector((cs(a)*1.5, sn(a)*1.5, z*.8+seed)))*1.6)); k = .055*(f**.45-.7)+.05*g+.015*noise.noise(Vector((cs(a)*9, sn(a)*9, z*3)))
            r = r0*(1+k)+.42*q**1.6*wz**2; V_.append((r*cs(a), r*sn(a), z-.10*q*wz))
    o = _ugitter(V_, n, m_, _c(col, .85, .06, bump=.45, bscale=22), e)
    if birke:
        K_ = _c('2a2430', .8, .05, bump=.3)
        for i in range(46):
            a = R_.uniform(rad(190), rad(350)); z = R_.uniform(-3.0, 4.3); r = .495-.012*(z+3.7); w = R_.uniform(.05, .20); P_ = [((r+.004)*cs(a+q), (r+.004)*sn(a+q), z+R_.uniform(-.01, .01)) for q in (-w*1.6, 0, w*1.6)]; t = tube(P_, R_.uniform(.018, .045), K_, e); t.data.splines[0].bezier_points[0].radius = t.data.splines[0].bezier_points[2].radius = .15
    else:
        for x, z, s in ((-.28, .9, 1), (.24, -1.0, .8)): [torus(.17*s*k, .035*s, _c('3f2a1e', .8), e, (x, -.70+.02*k, z), (rad(90), 0, 0), (1, 1.35, 1)) for k in (.55, 1)]; sph(.09*s, _c('1f1418', .8), e, (x, -.69, z), (1, .4, 1.5))
    for i in range(34):     # Moos am Fuss
        a = R_.uniform(rad(180), rad(360)); z = -3.72+1.35*R_.random()**2.2; q = max(0, (-2.7-z)/1.05); r = (.50 if birke else .74)+.62*q**2.0; _noisy(sph(R_.uniform(.08, .19), _c(R_.choice(moos), .95, .02, bump=.8, bscale=30), e, (r*.97*cs(a), r*.97*sn(a), z), (1, 1, .62), seg=24), .05, 9, i)
    for s, z, l in ((1, 2.6, 1.0), (-1, 3.4, .9)) if not birke else ((1, 3.1, .8),):
        r = .45 if birke else .62; tube([(s*r*.5, -.1, z), (s*(r+.35*l), -.2, z+.35), (s*(r+.75*l), -.25, z+.95)], .085, _c(col, .85, .06, bump=.45, bscale=22), e)
@M('waldstamm_a', (3.3, 7.6, 0, -.15), 5, anim='still', px=1700)
def _(J): _sstamm('7a5138', ('5f9a3a', '7ab848', '4d8534'), 3)
@M('waldstamm_b', (2.9, 7.6, 0, -.15), 5, anim='still', px=1700)
def _(J): _sstamm('efe9e2', ('6fae40', '86c250'), 11, True)
@M('waldboden', (5.4, 4.4, 0, -1.35), 14, anim='still', px=1500)
def _(J):     # Waldboden mit Laub, Farn, Pilzen; fuellt das Bild wie marsduene
    import numpy as np; from random import Random; R_ = Random(5); nx, ny = 420, 360; E_ = empty(None, (0, 0, -2.6)); V_ = []; tief = 15.
    H_ = lambda x, t: (lambda d: (.55*noise.noise(Vector((x*d*.6, t*16*.35, 2)))+.10*noise.noise(Vector((x*d*2.2, t*30, 4)))+.03*noise.noise(Vector((x*d*7, t*80, 6))))/d**.8)(1/(1-.93*t))
    for j in range(ny):
        t = j/(ny-1)
        for x in np.linspace(-3.0, 3.0, nx): V_.append((x, -6.4+(tief+1.8)*t, H_(x, t)))
    _ugitter(V_, nx, ny, _c('4f7a35', .95, .02, bump=.8, bscale=16), E_); C_ = [_c(c, .8, .1) for c in ('c8742e', 'e09a3a', 'a5522a', '8a6a2e', 'd8b04a')]; ort_ = lambda x, t, h=0.: (x, -6.4+(tief+1.8)*t, H_(x, t)+h)
    for i in range(620):     # Laub
        t = R_.random()**.8*.94; d = 1/(1-.93*t); s = .075/d**.75; o = sph(1, C_[i % 5], E_, ort_(R_.uniform(-2.9, 2.9), t, s*.25), (s*1.25, s*.72, s*.14), (R_.uniform(-.5, .5), R_.uniform(-.5, .5), R_.uniform(0, 6)), seg=10)
    G_ = [_c(c, .7, .15) for c in ('3f9a3e', '58b548', '2f7f3a')]
    for i in range(74):     # Farnbueschel
        t = R_.uniform(.12, .92); x = R_.uniform(-2.9, 2.9); d = 1/(1-.93*t); s = R_.uniform(.30, .48)/d**.72
        if t < .5 and abs(x) < .8: continue
        for k in range(7): a = k*math.pi*2/7+i; o = tube([(0, 0, 0), (cs(a)*s*.5, sn(a)*s*.4, s*.62), (cs(a)*s*1.05, sn(a)*s*.8, s*.42)], s*.085, G_[(i+k) % 3], E_); o.location = ort_(x, t); o.data.splines[0].bezier_points[2].radius = .1
    for x, t, s in ((-1.75, .20, .30), (-1.45, .16, .20), (1.65, .24, .26), (1.95, .19, .18), (.95, .52, .22), (-.85, .58, .20), (2.2, .40, .24)):     # Fliegenpilze
        p = ort_(x, t); d = 1; cyl(s*.24, s*1.1, _c('fff2df', .6), E_, (p[0], p[1], p[2]+s*.45), bev=.02); o = sph(s*.72, _c('e8353f', .22, .9), E_, (p[0], p[1], p[2]+s*1.0), (1, 1, .62), seg=32); [sph(s*.10, _c('ffffff', .6), E_, (p[0]+s*.62*cs(a)*q, p[1]-s*.62*abs(sn(a))*q, p[2]+s*1.0+s*.43*(1-q*q*.8)), (1, 1, .5), seg=12) for a, q in ((.3, .8), (1.2, .85), (2.1, .82), (2.9, .75), (1.6, .3))]
@M('rabe', (3.7, 2.9, .16, .05), 4, anim='still_an', px=820, step=2)
def _(J):     # Rabe, schaut nach links, plustert sich; Bild 24-36 kraechzt er (Schnabel offen)
    B_ = _c('1c1a2c', .30, .7, bump=.18, bscale=16); F_ = _c('2a2848', .25, .9); F2 = _c('353a6a', .25, .9); K_ = _c('3a3a48', .28, .9); Be = _c('4a4654', .5, .3); W_ = mat('ffffff', .1, emit=.8, coat=1); G_ = _c('ffc531', .2, 1); D_ = _c('0c0a14', .1, 1); R1 = _c('d8455a', .5)
    b = empty(None, (.12, 0, 0)); L = empty(b); sph(.62, B_, L, (.12, 0, -.12), (1.25, .92, .98), (0, rad(24), 0), seg=64); [_noisy(sph(.13, B_, L, (-.42+.10*sn(i*2.1), -.30+.10*cs(i*1.7), .24-.11*i), (1, .8, 1.5), seg=20), .03, 9, i) for i in range(5)]
    for s in (-1, 1):
        w = empty(L, (.18, s*.52, .02)); w.rotation_euler = (0, rad(26), rad(s*4)); sph(.44, F_, w, (0, 0, 0), (1.35, .26, .80), seg=48); [sph(.30, (F_, F2)[i % 2], w, (.22+.20*i, -s*.0+s*.05, -.10-.045*i), (1.5, .20, .34), (0, rad(6*i), 0), seg=32) for i in range(4)]
        tube([(.02+s*.02, s*.20, -.60), (-.02, s*.22, -.98)], .045, Be, b); [tube([(-.02, s*.22, -.96), (-.02+q*.24, s*.22+r_*.12, -1.05)], .034, Be, b) for q, r_ in ((-1, -1), (-1.1, 0), (-1, 1), (.8, 0))]
    t = empty(L, (.72, 0, -.36)); [box((.80, .15, .05), (F_, F2)[i % 2], t, (.30, -.16+.107*i, .012*i), (0, rad(20), rad(-(i-1.5)*6)), bev=.02) for i in range(4)]
    h = empty(L, (-.46, 0, .56)); sph(.42, B_, h, (0, 0, 0), (1.05, .94, .96), seg=64); [_noisy(sph(.085, B_, h, (.10+.10*i, -.05+.05*(i % 2), .37-.05*i), (1.5, .8, .8), (0, rad(20+12*i), 0), seg=16), .03, 9, i) for i in range(4)]
    o_ = empty(h, (-.34, 0, .02)); cone(.165, .02, .62, K_, o_, (-.26, 0, .02), (0, rad(-96), 0), bev=.03).scale = (.95, .85, 1); u_ = empty(h, (-.34, 0, -.06)); cone(.115, .01, .48, K_, u_, (-.20, 0, -.03), (0, rad(-88), 0), bev=.02).scale = (.6, .8, 1); sph(.10, R1, h, (-.36, 0, -.05), (1, .7, .5))
    A_ = [sph(.128, G_, h, (-.17, s*.315, .10), (.9, .42, 1), seg=32) for s in (-1, 1)]; [sph(.075, D_, h, (-.195, s*.362, .10), (.9, .4, 1), seg=24) for s in (-1, 1)]; [sph(.026, W_, h, (-.225, s*.392, .135), seg=14) for s in (-1, 1)]
    def an(u):
        w = 2*math.pi*u; q = max(0, min(1, (u-.38)/.05))*max(0, min(1, (.64-u)/.05)); k = q*(.75+.25*sn(w*6)); b.rotation_euler = (0, 0, rad(30)); L.rotation_euler = (0, rad(2.5*sn(w)-9*q), 0); L.scale = (1, 1+.02*sn(2*w)+.03*q, 1+.02*sn(2*w)); h.rotation_euler = (rad(5*sn(w)), rad(4*sn(2*w)+8*q), rad(7*sn(w))); o_.rotation_euler = (0, rad(13*k), 0); u_.rotation_euler = (0, rad(-21*k), 0); t.rotation_euler = (0, rad(7*sn(3*w)*q), 0)
    return an
ROLLEN['dichter'] = dict(skin='f2d3c0', hair='2a2026', style='scheitel', top='2b2440', leg='2b2440', shoe='14121c', out='anzug', tie='8a2f55', schal='8a2f55', h=1.12)     # Gruseldichter (allgemeine Figur, kein Portraet)
@M('dichterpult', (5.4, 4.2, 0, .22), 9, anim='still_an', px=1150, step=2)
def _(J):     # Schreibtisch bei Nacht: Kerze flackert, Tintenfass mit Feder, Schaedel auf Buechern, Manuskript
    from random import Random; R_ = Random(2); H_ = _c('6b3a26', .35, .7, bump=.25, bscale=9); H2 = _c('4f2a1e', .4, .5); G_ = _c('d8a531', .22, .8, metal=.7); e = empty(None); box((5.0, 1.7, .20), H_, e, (0, 0, -.62), bev=.06); box((4.6, 1.4, .50), H2, e, (0, .05, -.95), bev=.04); [(box((1.25, .05, .32), H_, e, (x, -.68, -.95), bev=.03), sph(.06, G_, e, (x, -.74, -.95))) for x in (-1.45, 0, 1.45)]; [lathe([(0, -1.9), (.10, -1.9), (.12, -1.6), (.08, -1.4), (.15, -1.2), (0, -1.1)], H2, e, (x, -.5, 0), 1) for x in (-2.1, 2.1)]
    for i, (c, w, r) in enumerate((('8a2f3c', 1.35, 5), ('2f5f6a', 1.20, -6), ('5a4a86', 1.05, 9))): q = empty(e, (-1.55, .05, -.40+.22*i)); q.rotation_euler = (0, 0, rad(r)); box((w, .90, .20), _c(c, .5, .3), q, bev=.04); box((w-.08, .06, .14), _c('f3e4c4', .8), q, (.02, -.43, 0), bev=.01); [box((.05, .92, .21), G_, q, (x, -.005, 0), bev=.01) for x in (-w*.36, w*.36)]
    k = empty(e, (-1.55, .02, .52)); W_ = _c('f1e6d2', .55, .3); D_ = _c('1a141c', .8); sph(.40, W_, k, (0, .04, .10), (1, 1.05, .92), seg=64); box((.42, .34, .26), W_, k, (0, -.16, -.24), bev=.10); [sph(.115, D_, k, (s*.155, -.34, .06), (1, .5, 1.1), seg=32) for s in (-1, 1)]; cone(.055, .01, .10, D_, k, (0, -.375, -.09), (rad(0), 0, 0)); [box((.055, .05, .10), _c('fffaf0', .4), k, (-.135+.068*i, -.335, -.27), bev=.015) for i in range(5)]
    lathe([(0, -.52), (.26, -.52), (.29, -.48), (.29, -.26), (.13, -.16), (.13, -.10), (.17, -.08), (0, -.08)], mat('2a3f8a', .08, coat=1), e, (.62, -.25, 0), 1); f_ = empty(e, (.62, -.25, -.12)); f_.rotation_euler = (0, rad(24), 0); tube([(0, 0, 0), (.02, 0, .7), (.10, 0, 1.45)], .022, _c('f6efe2', .5), f_); outline([(.02, .45), (.20, .62), (.26, .95), (.20, 1.35), (.10, 1.58), (-.02, 1.35), (-.12, .95), (-.10, .62)], .035, _c('ff9ab8', .7, .1), f_, (0, .01, 0), .012)
    q = empty(e, (-.30, -.28, -.505)); q.rotation_euler = (0, 0, rad(-7)); box((1.0, .82, .03), _c('f6e8c8', .9), q, bev=.008); [box((.72*R_.uniform(.7, 1), .028, .008), _c('5a4636', .8), q, (-.05, .26-.10*i, .02), bev=0) for i in range(6)]
    c = empty(e, (1.62, -.05, -.52)); lathe([(0, 0), (.42, 0), (.46, .05), (.40, .09), (.16, .10), (.16, .22), (0, .22)], G_, c, (0, 0, 0), 1); torus(.13, .03, G_, c, (.50, 0, .12), (rad(90), 0, 0)); lathe([(0, .16), (.155, .16), (.15, .95), (.12, 1.0), (0, .98)], _c('fff0d8', .5, .3, sss=.2), c, (0, 0, 0), 1); [tube([(x, y, .98), (x*1.08, y*1.08, .98-l)], .04, _c('fff0d8', .5, .3), c) for x, y, l in ((-.13, -.07, .35), (.06, -.145, .5), (.14, -.05, .22))]; tube([(0, 0, .95), (.01, 0, 1.08)], .014, D_, c)
    fl = empty(c, (0, 0, 1.05)); lathe([(0, 0), (.07, .05), (.105, .15), (.07, .30), (.025, .44), (0, .50)], mat('ffb23a', .5, emit=5), fl, (0, 0, 0), 1); lathe([(0, .03), (.04, .07), (.055, .14), (.03, .24), (0, .28)], mat('fff3c0', .5, emit=8), fl, (0, -.07, 0), 1)
    def an(u): w = 2*math.pi*u; fl.scale = (1+.08*sn(3*w), 1, 1+.12*sn(4*w+1)+.05*sn(7*w)); fl.rotation_euler = (rad(4*sn(2*w)), rad(7*sn(3*w)), 0); f_.rotation_euler = (0, rad(24+1.5*sn(w)), 0)
    return an
def _sbrille(par, s=1.):     # Spezialbrille: zwei Messingglaeser, Zahnraeder, kleine Antenne
    G_ = _c('e0a030', .20, .9, metal=.75); D_ = _c('5a3320', .55, .3, bump=.2); C_ = _c('c96a3a', .25, .8, metal=.6); T = []
    for q in (-1, 1):
        g = empty(par, (q*.62*s, 0, 0)); T.append(g); torus(.46*s, .12*s, G_, g, (0, 0, 0), (rad(90), 0, 0)); cyl(.48*s, .34*s, D_, g, (0, .16*s, 0), (rad(90), 0, 0), bev=.03*s); cyl(.40*s, .06*s, mat('ff6a1e', .05, coat=1, emit=.45), g, (0, -.03*s, 0), (rad(90), 0, 0), bev=.02*s); torus(.30*s, .016*s, mat('ffd98a', .1, emit=.6), g, (0, -.065*s, 0), (rad(90), 0, 0)); torus(.17*s, .014*s, mat('ffd98a', .1, emit=.6), g, (0, -.065*s, 0), (rad(90), 0, 0)); sph(.07*s, mat('ffffff', .1, emit=1), g, (-.17*s, -.07*s, .19*s), (1.4, .3, .8), (0, rad(-40), 0), seg=20)
        [cyl(.036*s, .05*s, C_, g, (.46*s*cs(a), -.12*s, .46*s*sn(a)), (rad(90), 0, 0), bev=.008*s) for a in [i*math.pi/4+.39 for i in range(8)]]
    tube([(-.18*s, .02, .05*s), (0, -.06*s, .12*s), (.18*s, .02, .05*s)], .075*s, C_, par); return G_, D_, C_
@M('mwbrille', (3.4, 2.7, 0, .28), 3, anim='sway', amp=13, px=1000, step=2)
def _(J):
    e = empty(None); G_, D_, C_ = _sbrille(e); [tube([(q*1.10, .12, 0), (q*1.35, .35, .02), (q*1.30, .75, .04)], .10, D_, e) for q in (-1, 1)]; tube([(.80, .05, .52), (.86, .05, .80), (.95, .03, 1.13)], .035, G_, e); d = empty(e, (.95, .02, 1.12)); d.rotation_euler = (rad(20), rad(24), 0); lathe([(0, 0), (.12, .015), (.24, .07), (.31, .15), (.29, .16), (.22, .09), (.10, .04), (0, .03)], G_, d, (0, 0, 0), 1); tube([(0, 0, .02), (0, 0, .24)], .014, C_, d); sph(.045, mat('ff5a2a', .2, emit=1.2), d, (0, 0, .27), seg=20)
@M('lichtopa', (3.2, 3.3, .08, .06), 4, anim='still_an', px=860, step=2)
def _(J):     # das aelteste Licht: leuchtende Kugel mit langem Bart, Brille, Gehstock
    from random import Random; R_ = Random(9); B_ = mat('ffc23a', .25, coat=.8, emit=.55, sss=.2); D_ = mat('241a22', .2, coat=1); Wt = mat('ffffff', .2, coat=.6, emit=.3); H_ = mat('f7f5f0', .85, coat=.05, emit=.08, bump=.5, bscale=16); G_ = mat('b8742a', .2, metal=.7, coat=.8); S_ = _c('7a4526', .4, .7, bump=.3, bscale=14); P_ = _c('6a4ad0', .8, .1)
    e = empty(None, (0, 0, .10)); sph(.80, B_, e, (0, 0, 0), seg=96); EY = [sph(.085, D_, e, (s*.24, -.765, .10), (.85, .5, 1.2)) for s in (-1, 1)]; [sph(.027, Wt, e, (s*.24-.025, -.815, .145)) for s in (-1, 1)]; [torus(.19, .024, G_, e, (s*.24, -.82, .09), (rad(90), 0, 0)) for s in (-1, 1)]; tube([(-.06, -.84, .11), (0, -.86, .14), (.06, -.84, .11)], .02, G_, e); [tube([(s*.43, -.80, .11), (s*.70, -.45, .15), (s*.80, -.1, .16)], .018, G_, e) for s in (-1, 1)]
    [[sph(.066, H_, e, (s*(.14+.085*i), -.77+.035*i, .37+.03*(1-abs(i-1.2))), (1.25, .7, .75), seg=20) for i in range(4)] for s in (-1, 1)]; [sph(R_.uniform(.10, .15), H_, e, (s*(.74+.03*sn(i)), -.10+.13*i, .10+.13*i), seg=20) for s in (-1, 1) for i in range(4)]
    for z, w_, r in ((-.16, .44, .13), (-.30, .50, .16), (-.46, .48, .17), (-.62, .42, .17), (-.78, .33, .16), (-.94, .23, .14), (-1.08, .11, .12), (-1.18, 0, .09)):
        n = max(1, int(w_/.09)); [sph(r*R_.uniform(.85, 1.1), H_, e, (x, -.70-.08*(1-abs(x)/.55)+.02*R_.random(), z+.12*(abs(x)/.5)**2), (1, .75, 1.1), seg=20) for x in ([0] if n == 1 else [w_*(2*i/(n-1)-1) for i in range(n)])]
    [sph(.12, H_, e, (s*.14, -.88, -.12), (1.5, .7, .7), (0, rad(18*s), 0)) for s in (-1, 1)]; sph(.065, mat('ff8f3a', .2, coat=1), e, (0, -.90, -.03), (1.1, .8, .8))
    [(tube([(s*.26, 0, -.66), (s*.28, -.02, -1.02)], .09, B_, None), sph(.17, P_, None, (s*.30, -.10, -1.16), (1, 1.6, .62))) for s in (-1, 1)]; k = empty(None, (1.14, -.42, -.30)); tube([(0, 0, -.92), (0, 0, .34), (-.02, 0, .50), (-.12, 0, .58), (-.24, 0, .54), (-.27, 0, .42)], .055, S_, k); cyl(.075, .10, D_, k, (0, 0, -.90)); ar = tube([(.70, -.05, -.10), (.98, -.22, -.20), (1.12, -.40, -.02)], .085, B_); sph(.13, B_, k, (-.02, -.02, .34)); tube([(-.72, -.05, -.10), (-1.0, -.16, -.40), (-.74, -.34, -.60)], .085, B_, e); sph(.125, B_, e, (-.72, -.36, -.62))
    def f(u):
        w = 2*math.pi*u; e.rotation_euler = (rad(5+4*sn(w)), rad(3*sn(w)), rad(4*sn(w))); e.location = (0, 0, .10+.02*sn(2*w)); h = .10*max(0, sn(2*w)); k.location = (1.14, -.42, -.30+h); k.rotation_euler = (0, rad(4*sn(2*w)), 0); setp(ar, [(.70, -.05, -.08), (.98, -.22, -.22+h*.4), (1.10, -.42, h)]); bl = .12 if .45 < u < .50 else 1; [setattr(x, 'scale', (.85, .5, 1.2*bl)) for x in EY]
    return f
