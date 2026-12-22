"""Parker Solar Probe und Rekord-Vergleiche (22.12.2026, Short schnellstes-objekt-3d)"""
def _parker(glut):     # Hitzeschild oben (+z zeigt zur Sonne): im Video einfach drehen
    F = _farben(); K = mat('3a3d4c', .5, coat=.3); si = _c('c9cedb', .25, .6, metal=.6)
    TOP = mat('ff8a2a', .5, emit=1.25, coat=0) if glut else _c('fbfaf5', .6, .2)
    lathe([(0, .10), (.80, .10), (1.12, .085), (1.18, .04), (1.18, -.05), (1.10, -.09), (0, -.09)], K, None, (0, 0, 1.25), sy=1); lathe([(0, .135), (.78, .135), (1.06, .12), (1.12, .085), (0, .06)], TOP, None, (0, 0, 1.25), sy=1)
    if glut: torus(1.15, .045, mat('ff4a10', .5, emit=1.0, coat=0), None, (0, 0, 1.29))
    P6 = [(cs(i*math.pi/3), sn(i*math.pi/3)) for i in range(6)]
    [tube([(x*.80, y*.80, 1.16), (x*.62, y*.62, .72), (x*.46, y*.46, .28)], .028, si) for x, y in P6]; [tube([(P6[i][0]*.80, P6[i][1]*.80, 1.16), (P6[(i+1) % 6][0]*.46, P6[(i+1) % 6][1]*.46, .28)], .016, si) for i in range(6)]
    [box((.40, .03, .60), K, None, (x*.70, y*.70, .74), (rad(-14)*y, rad(14)*x, math.atan2(y, x)+math.pi/2), bev=.01) for x, y in [(cs(i*math.pi/2+.8), sn(i*math.pi/2+.8)) for i in range(4)]]
    o = cyl(.52, .92, F['go'], None, (0, 0, -.18), (0, 0, rad(30)), bev=.03, v=6); o.data.polygons.foreach_set('use_smooth', [False]*6+[False]*(len(o.data.polygons)-6)); cyl(.55, .07, F['W'], None, (0, 0, .28), (0, 0, rad(30)), v=6); cyl(.55, .07, F['W'], None, (0, 0, -.64), (0, 0, rad(30)), v=6)
    box((.34, .05, .40), F['W'], None, (0, -.47, -.12), bev=.03); cyl(.10, .06, F['B'], None, (0, -.51, -.06), (rad(90), 0, 0)); cyl(.09, .16, K, None, (.30, -.44, .10), (rad(90), 0, 0)); box((.16, .12, .16), F['O'], None, (-.30, -.42, .12), bev=.03)
    for s in (-1, 1): e = _panel(None, (s*.86, -.05, -.30), .46, 1.05, F, (0, rad(s*-16), 0), n=2, k=5); tube([(s*.45, 0, .06), (s*.72, -.02, .10)], .045, si)
    [tube([(sx*.52, sy*.3, .55), (sx*1.15, sy*.4, .15), (sx*1.72, sy*.5, -.28)], .020, si) for sx in (-1, 1) for sy in (1,)]; tube([(0, .1, -.66), (0, .1, -1.2), (0, .1, -1.72)], .028, si); [box((.12, .12, .12), F['W'], None, (0, .1, z), bev=.02) for z in (-1.15, -1.7)]; _dish(None, (.10, -.40, -.42), .20, F, (rad(80), 0, rad(16)))
@M('parker', (3.9, 3.6, 0, -.12), 17, amp=16, px=820)
def _(J): _parker(False)
@M('parker_glut', (3.9, 3.6, 0, -.12), 17, amp=12, px=820)
def _(J): _parker(True)
@M('grossmuenster', (2.5, 4.2, 0, .32), 6, amp=7, yaw=-22, px=700)
def _(J):     # Zuerich: Kirche mit zwei Tuermen und runden Hauben
    W_ = _c('d9cba8', .75, .08, bump=.25, bscale=14); D_ = _c('6d7a86', .5, .3); K_ = _c('3a3346', .5); G_ = _c('ffc02e', .3, .6, metal=.4, emit=.1)
    for s in (-1, 1):
        x = s*.46; box((.62, .62, 2.15), W_, None, (x, -.05, -.35), bev=.03); box((.70, .70, .09), W_, None, (x, -.05, .36), bev=.02); box((.70, .70, .09), W_, None, (x, -.05, .76), bev=.02)
        [outline([(-.07, 0), (.07, 0), (.07, .24), (0, .33), (-.07, .24)], .05, K_, None, (x+dx, -.375, z), .015) for dx in (-.14, .14) for z in (-.02, .41, -.55)]; o = cyl(.33, .42, W_, None, (x, -.05, 1.0), (0, 0, rad(22.5)), bev=.02, v=8); lathe([(0, .62), (.05, .52), (.20, .40), (.33, .20), (.36, 0), (0, -.02)], D_, None, (x, -.05, 1.20), sy=1); cyl(.02, .3, G_, None, (x, -.05, 1.90), bev=0); sph(.055, G_, None, (x, -.05, 1.84))
    box((.45, .5, 1.15), W_, None, (0, .0, -.88), bev=.02); outline([(-.19, 0), (.19, 0), (.19, .42), (0, .62), (-.19, .42)], .06, _c('7a4526'), None, (0, -.27, -1.44), .02); box((1.5, .9, 1.1), W_, None, (0, .75, -.9), bev=.03); outline([(-.85, 0), (.85, 0), (0, .55)], .95, _c('a8584a', .65), None, (0, .75, -.35), .03)
@M('freiheit', (2.2, 4.7, 0, .05), 4, amp=9, yaw=8, px=700)
def _(J):     # New York: freundliche Freiheitsstatue (stark vereinfacht)
    G_ = _c('6fc4a6', .55, .25, bump=.12, bscale=8); S_ = _c('cdbb98', .7, .1, bump=.2); K_ = _c('241a22', .15, 1); go = _c('ffc02e', .25, .7, metal=.5, emit=.15)
    box((1.35, 1.2, .22), S_, None, (0, 0, -1.95), bev=.04); o = cone(.72, .52, .85, S_, None, (0, 0, -1.42)); box((1.0, .9, .12), S_, None, (0, 0, -.97), bev=.03)
    lathe([(0, 0), (.50, 0), (.47, .25), (.40, .75), (.38, 1.10), (.36, 1.28), (.16, 1.44), (0, 1.46)], G_, None, (0, 0, -.93), sy=.85); [tube([(x, -.40+.1*abs(x), -.88), (x*.85, -.34+.1*abs(x), -.3), (x*.55, -.25, .28)], .035, G_) for x in (-.32, -.16, .02, .18, .33)]
    sph(.36, G_, None, (0, -.04, .74)); torus(.32, .05, G_, None, (0, -.02, .92), (rad(-10), 0, 0)); [cone(.045, .004, .34, G_, None, (cs(a)*.44, -.06, .98+sn(a)*.36), (0, math.pi/2-a, 0), bev=0) for a in [rad(12+26*i) for i in range(7)]]
    [sph(.045, K_, None, (s*.13, -.375, .76), (.9, .5, 1.25)) for s in (-1, 1)]; tube([(-.07, -.385, .64), (0, -.395, .615), (.07, -.385, .64)], .014, K_)
    tube([(.26, -.05, .26), (.56, -.05, .75), (.60, -.05, 1.25)], .10, G_); sph(.11, G_, None, (.60, -.05, 1.30)); cone(.05, .12, .3, go, None, (.60, -.05, 1.48)); cyl(.15, .05, go, None, (.60, -.05, 1.64)); E = empty(None, (.60, -.05, 1.66)); lathe([(0, 0), (.11, .05), (.12, .16), (.05, .34), (0, .44)], mat('ffb01e', .5, emit=1.0, coat=0), E, sy=1)
    tube([(-.24, 0, .30), (-.46, -.14, .02), (-.34, -.34, -.06)], .10, G_); box((.34, .09, .50), G_, None, (-.36, -.38, .10), (rad(-8), rad(-10), 0), bev=.02)
@M('baer', (2.3, 2.5, 0, .12), 6, anim='still_an')
def _(J):     # Berner Baer
    m_, b_, H_ = _tier('7a4a2e', koerper=(.48, .66, .50)); F_ = _c('d9ab7c', .6); sph(.19, F_, H_, (0, -.36, -.12), (1.05, .8, .8)); sph(.065, _c('241a22', .1, 1), H_, (0, -.52, -.05), (1.25, .7, .8)); [(sph(.15, m_, H_, (s*.30, .02, .34), (1, .6, 1)), sph(.085, F_, H_, (s*.30, -.06, .34), (1, .5, 1))) for s in (-1, 1)]; sph(.3, F_, b_, (0, -.22, -.08), (.95, .8, 1.1)); _beine(m_, b_, r_=.14); torus(.31, .05, _c('e8453f'), b_, (0, -.24, .30), (rad(20), 0, 0)); return _tieran(b_, H_, None, .03)
@M('brunnen_schacht', (3.0, 6.9, 0, 0), 5, anim='still', px=1150)
def _(J):     # Brunnen, vorne aufgeschnitten: man sieht in den tiefen Schacht
    A = ['9a93a8', '8a8398', 'aaa3b4', '7d768c']; MS = [_c(c, .8, .08, bump=.5, bscale=7) for c in A]; IN = _c('4a4460', .9, .02, bump=.5, bscale=6); H_ = _c('8a5a34', .7, .15, bump=.3); D_ = _c('d8543a', .6, .2, bump=.4, bscale=12)
    for j in range(17):     # Ringe aus Steinen, nur hintere Haelfte
        z = 1.35-.27*j; n = 9
        for i in range(n): a = rad(2+176*(i+.5*(j % 2))/n) if i+.5*(j % 2) < n else None; a is not None and box((.33, .24, .245), MS[(i*7+j*5) % 4], None, (.98*cs(a), .98*sn(a), z), (0, 0, a+math.pi/2), bev=.05)
    for s in (-1, 1): [box((.36, .34, .245), MS[(j*3+s) % 4], None, (s*1.02, -.02, 1.35-.27*j), bev=.05) for j in range(17)]
    [box((.33, .24, .25), MS[(i*5+j) % 4], None, (.98*cs(a), .98*sn(a), 1.36-.27*j), (0, 0, a+math.pi/2), bev=.05) for j in range(2) for i in range(9) for a in [rad(-8-20.5*i)]]
    [box((.13, .13, 1.75), H_, None, (s*.92, 0, 2.25), bev=.03) for s in (-1, 1)]; outline([(-1.30, 0), (1.30, 0), (0, .55)], 1.2, D_, None, (0, 0, 2.72), .05); cyl(.07, 1.9, H_, None, (0, 0, 2.45), (0, rad(90), 0)); cyl(.12, .5, _c('d9c08a', .8), None, (0, 0, 2.45), (0, rad(90), 0))
@M('wohnzimmer', (4.3, 3.1, 0, .42), 13, anim='still', px=1080)
def _(J):     # gemuetliches Zimmer auf rundem Teppich
    cyl(1.95, .12, _c('b98a5a', .5, .4), None, (0, 0, -.72)); torus(1.95, .05, _c('fff6e8', .4), None, (0, 0, -.68)); cyl(1.45, .06, _c('e07a5a', .95, .02, bump=.5, bscale=30), None, (0, -.1, -.64)); torus(1.2, .03, _c('fff0d8', .9), None, (0, -.1, -.60))
    S_ = _c('3f9d94', .85, .05, bump=.25, bscale=30); box((2.0, .80, .38), S_, None, (0, .45, -.30), bev=.12); box((2.0, .30, .85), S_, None, (0, .82, .10), bev=.13); [box((.30, .88, .62), S_, None, (s*1.05, .42, -.16), bev=.13) for s in (-1, 1)]; [box((.80, .68, .20), _c('56b8ae', .85, .05), None, (s*.43, .38, -.05), bev=.09) for s in (-1, 1)]; [box((.42, .14, .42), _c(c, .8, .05), None, (s*.62, .56, .22), (rad(-14), rad(s*12), 0), bev=.08) for s, c in ((-1, 'ffb84a'), (1, 'ff7a5a'))]
    cyl(.24, .04, _c('3a3346', .4), None, (1.58, .55, -.64)); cyl(.03, 1.75, _c('3a3346', .4), None, (1.58, .55, .22)); cone(.38, .24, .42, mat('ffe2a0', .6, emit=1.1, coat=0), None, (1.58, .55, 1.20)); cyl(.32, .30, _c('c9764a', .7), None, (-1.55, .55, -.50)); [tube([(-1.55, .55, -.35), (-1.55+.26*cs(a), .55+.2*sn(a), .15), (-1.55+.52*cs(a), .55+.4*sn(a), .42-.1*(i % 2))], .055, _c('3f9e52', .6)) for i, a in enumerate([k*.9 for k in range(7)])]
    cyl(.42, .06, _c('f4ead6', .4, .5), None, (.1, -.55, -.32)); cyl(.05, .3, _c('8a5a34'), None, (.1, -.55, -.48)); cyl(.11, .17, _c('ff7a26', .3, .7), None, (.1, -.55, -.20)); torus(.06, .02, _c('ff7a26', .3, .7), None, (.23, -.55, -.20), (rad(90), 0, 0))
@M('schild_quer', (6.4, 1.3, 0, 0), 7, anim='still', px=1300)
def _(J):     # Hitzeschild als breite Trennwand: oben gluehend, unten dunkel
    box((6.0, 1.4, .34), _c('3a3d4c', .6, .2, bump=.5, bscale=16), None, (0, 0, -.12), bev=.08); box((5.9, 1.36, .16), mat('ff6a18', .5, emit=1.0, coat=0), None, (0, 0, .10), bev=.06); box((5.6, 1.1, .08), mat('ffd070', .5, emit=1.3, coat=0), None, (0, 0, .18), bev=.03)
@M('tacho', (3.0, 3.0, 0, 0), 0, anim='still', px=1000)
def _(J):
    torus(1.32, .13, _c('c9cedb', .2, .8, metal=.8), None, rot=(rad(90), 0, 0)); cyl(1.32, .16, _c('1c1e34', .5, .5), None, (0, .06, 0), (rad(90), 0, 0))
    for i in range(29):
        a = rad(225-270*i/28); g = i % 4 == 0; q = i/28; c = 'ff4a3a' if q > .82 else 'ff9a2a' if q > .55 else 'fff2dc'; box((.05 if g else .028, .04, .22 if g else .12), mat(c, .4, emit=.5), None, (cs(a)*1.05, -.06, sn(a)*1.05), (0, math.pi/2-a, 0), bev=.01)
@M('tacho_nadel', (3.0, 3.0, 0, 0), 0, anim='still', px=1000)
def _(J): outline([(-.055, -.22), (.055, -.22), (.02, .95), (-.02, .95)], .07, mat('ff3a2a', .3, emit=.35, coat=.6), None, (0, -.14, 0), .012); cyl(.15, .14, _c('e8a52c', .3, .8, metal=.7), None, (0, -.16, 0), (rad(90), 0, 0))
@M('triebwerk', (2.4, 3.0, 0, 0), 8, amp=16, px=640)
def _(J):     # Raketenmotor mit Glocke
    F = _farben(); lathe([(.20, .15), (.24, .02), (.40, -.30), (.62, -.75), (.76, -1.18), (.70, -1.20), (.55, -.75), (.32, -.28), (.14, .05)], _c('8d93a8', .3, .5, metal=.7), None, sy=1); [torus(r, .025, F['O'] if i == 3 else F['G'], None, (0, 0, z)) for i, (r, z) in enumerate(((.33, -.12), (.47, -.42), (.61, -.72), (.75, -1.14)))]
    cyl(.34, .5, F['go'], None, (0, 0, .42)); cyl(.42, .10, F['G'], None, (0, 0, .70)); sph(.24, F['W'], None, (-.45, 0, .55)); sph(.20, F['O'], None, (.44, 0, .50)); [tube([(s*.45, -.05, .35), (s*.58, -.12, .0), (s*.36, -.12, -.18)], .05, F['G']) for s in (-1, 1)]; box((.9, .6, .10), F['D'], None, (0, 0, .80), bev=.03); [tube([(x, 0, .82), (x*.6, 0, 1.18)], .05, F['G']) for x in (-.35, .35)]
@M('wippe_brett', (4.2, 1.0, 0, 0), 10, anim='still', px=1100)
def _(J): box((3.9, .75, .14), _c('ffb84a', .5, .4, bump=.1), None, bev=.05); [box((.75, .77, .05), _c('fff6e8', .5), None, (s*1.5, 0, .07), bev=.02) for s in (-1, 1)]
@M('wippe_fuss', (1.6, 1.4, 0, 0), 8, anim='still', px=460)
def _(J): outline([(-.60, -.5), (.60, -.5), (.10, .5), (-.10, .5)], .7, _c('e8453f', .35, .7), None, bev=.06); cyl(.12, .8, _c('c9cedb', .3, metal=.7), None, (0, 0, .46), (rad(90), 0, 0))
