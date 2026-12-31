"""Nachtwache: Wachturm aus Holz, Oxis Bett in zwei Schichten, Fahrrad mit Ruecklicht-Reflektor, grosser Reflektor, Lichtschalter, Wachtafel, Laterne, Muskelarm, Alien-Nachtwaechter (31.12.2026, Short sonne-planeten-3d)"""
ROLLEN['alien_wacht'] = dict(ROLLEN['alien'], hut='zipfel', schal='ffb52e')     # Alien mit Schlafmuetze und Schal
def _holz(c='a8703c', s=9): return _c(c, .7, .12, bump=.35, bscale=s)
@M('wachturm', (6.2, 5.6, 0, -1.35), 13, anim='still', px=1400)
def _(J):     # Plattform (Oberkante z = 0), Gelaender hinten und seitlich, lange Beine
    from random import Random; R_ = Random(5); A_, B_, D_ = _holz('b57a42'), _holz('9a6434'), _holz('74481f'); S_ = _c('d5dae8', .3, .7)
    for i in range(9): box((5.6+R_.uniform(-.08, .08), .27, .16), A_ if i % 2 else B_, None, (R_.uniform(-.03, .03), -1.15+.29*i, -.08), bev=.035)
    [sph(.035, S_, None, (s*2.45, -1.15+.29*i, .01), (1, 1, .5), seg=16) for i in range(9) for s in (-1, 1)]; box((5.5, .16, .30), D_, None, (0, -1.22, -.32), bev=.04)
    for x in (-2.6, -.87, .87, 2.6): cyl(.085, 1.15, D_, None, (x, 1.18, .52), bev=.03); sph(.12, B_, None, (x, 1.18, 1.12), seg=28)
    [box((5.35, .09, .13), A_, None, (0, 1.18, z), bev=.03) for z in (.45, .92)]
    for s in (-1, 1):
        cyl(.085, 1.15, D_, None, (s*2.6, -1.0, .52), bev=.03); sph(.12, B_, None, (s*2.6, -1.0, 1.12), seg=28); [box((.09, 2.2, .13), A_, None, (s*2.6, .08, z), bev=.03) for z in (.45, .92)]
        for y in (-1.0, 1.0): cyl(.15, 4.4, D_, None, (s*2.35, y, -2.4), bev=.03)
    for z in (-1.35, -2.9): box((4.7, .12, .18), B_, None, (0, -1.02, z), bev=.03)
    for a, z in ((1, -2.12), (-1, -2.12)): box((4.75, .10, .15), B_, None, (0, -1.10-.02*a, z), (0, a*rad(17), 0), bev=.03)
def _bett(vorn):
    H_, K_ = _holz('a8703c', 7), _c('fff6e6', .85, .05, bump=.1, bscale=6); B_ = _c('4a63e0', .85, .05, bump=.12, bscale=5); G_ = _c('ffd23f', .5, .3)
    if not vorn:
        outline([(-1.35, -.9), (1.35, -.9), (1.35, .75), (1.0, 1.05), (.5, 1.2), (0, 1.25), (-.5, 1.2), (-1.0, 1.05), (-1.35, .75)], .18, H_, None, (0, 1.6, .15), .06); [sph(.17, G_, None, (s*1.33, 1.6, 1.05), seg=32) for s in (-1, 1)]
        box((2.5, 3.2, .45), K_, None, (0, 0, -.45), bev=.14); o = sph(1, K_, None, (0, 1.15, .05), (1.02, .42, .34), (rad(22), 0, 0), 64); _noisy(o, .05, 1.6, 3); o = sph(.6, H_, None, (0, 1.62, .78), (1, .1, .3)); outline([(.20*(1 if i % 2 == 0 else .45)*sn(i*math.pi/5), .20*(1 if i % 2 == 0 else .45)*cs(i*math.pi/5)) for i in range(10)], .06, G_, None, (0, 1.48, 1.02), .02)
    else:
        o = box((2.62, 2.35, .62), B_, None, (0, -.52, -.28), bev=.24); _noisy(o, .05, 1.3, 2); o = sph(1, B_, None, (0, -.25, -.02), (.92, 1.15, .42), (0, 0, 0), 64); _noisy(o, .05, 1.8, 4); o = tube([(-1.24, .62, -.05), (-.7, .66, .16), (0, .68, .34), (.7, .66, .16), (1.24, .62, -.05)], .15, K_)
        for x, y, z in ((-.85, -.7, .10), (.85, -.7, .10), (-.45, -1.2, .17), (.45, -1.2, .17), (0, -.75, .42), (-.95, -.1, .13), (.95, -.1, .13)): outline([(.13*(1 if i % 2 == 0 else .45)*sn(i*math.pi/5), .13*(1 if i % 2 == 0 else .45)*cs(i*math.pi/5)) for i in range(10)], .05, G_, None, (x, y, z), .015, (rad(-62), 0, 0))
        outline([(-1.38, -.95), (1.38, -.95), (1.38, -.28), (.9, -.10), (0, -.02), (-.9, -.10), (-1.38, -.28)], .18, H_, None, (0, -1.78, -.02), .06); [(sph(.17, G_, None, (s*1.36, -1.78, -.18), seg=32), cyl(.12, .35, H_, None, (s*1.2, -1.75, -1.10), bev=.04)) for s in (-1, 1)]
M('oxibett_h', (3.5, 4.3, 0, .05), 24, anim='still', px=1000)(lambda J: _bett(False))
M('oxibett_v', (3.5, 4.3, 0, .05), 24, anim='still', px=1000)(lambda J: _bett(True))
@M('fahrrad', (4.7, 3.1, 0, .05), 5, anim='still', px=1100, yaw=0)
def _(J):     # faehrt nach links; Reflektor hinten am Schutzblech bei (1.98, 0, .10)
    K_ = _c('23263a', .6, .2); M_ = _c('d5dae8', .2, .8, metal=.8); T_ = _c('2fb6c8', .22, 1); L_ = _c('8a4f2a', .5, .4); W_ = _c('fff6e6', .35, .7)
    for x in (-1.32, 1.28):
        torus(.78, .075, K_, None, (x, 0, -.55), (rad(90), 0, 0)); torus(.70, .035, M_, None, (x, 0, -.55), (rad(90), 0, 0)); cyl(.09, .22, M_, None, (x, 0, -.55), (rad(90), 0, 0), bev=.02)
        for i in range(12): a = math.pi*i/12*2; tube([(x, .03*(-1)**i, -.55), (x+.35*cs(a), 0, -.55+.35*sn(a)), (x+.70*cs(a), 0, -.55+.70*sn(a))], .009, M_)
    R = lambda *p: tube([p[0], tuple((a+b)/2 for a, b in zip(*p)), p[1]], .065, T_); bb = (.10, 0, -.60); so = (.42, 0, .55); st = (-.92, 0, .55); hu = (1.28, 0, -.55); vo = (-1.32, 0, -.55)
    R(bb, so); R(bb, (-.96, 0, .38)); R(so, st); [tube([a, ((a[0]+b[0])/2, y, (a[2]+b[2])/2), b], .04, T_) for y in (-.08, .08) for a, b in ((bb, hu), ((.41, 0, .48), hu))]; tube([(-.90, 0, .72), (-.98, 0, .30), (-1.14, 0, -.15), vo], .055, T_)
    tube([(.42, 0, .5), (.46, 0, .68), (.50, 0, .86)], .045, M_); sph(1, L_, None, (.55, 0, .95), (.34, .15, .09)); sph(1, L_, None, (.72, 0, .97), (.18, .21, .10)); tube([(-.90, 0, .68), (-.86, 0, .92), (-.80, 0, 1.02)], .045, M_); tube([(-.80, 0, 1.02), (-1.05, -.10, 1.10), (-1.12, -.26, 1.0), (-.88, -.32, .95)], .04, M_); tube([(-1.0, -.31, .97), (-.86, -.32, .95), (-.70, -.33, .93)], .062, L_)
    for x, a0, a1 in ((1.28, -12, 120), (-1.32, 40, 150)): tube([(x+.90*cs(rad(a0+(a1-a0)*i/8)), 0, -.55+.90*sn(rad(a0+(a1-a0)*i/8))) for i in range(9)], .055, W_)
    torus(.19, .035, M_, None, (.10, -.10, -.60), (rad(90), 0, 0)); tube([(.10, -.14, -.60), (.02, -.16, -.76), (-.06, -.17, -.93)], .035, M_); box((.24, .16, .06), K_, None, (-.08, -.26, -.95), bev=.02)
    box((.10, .10, .22), M_, None, (2.10, 0, -.10), bev=.02); cyl(.17, .10, _c('ff2a2a', .08, 1, emit=.15), None, (2.18, -.04, -.02), (0, rad(90), rad(-38)), bev=.03); torus(.17, .03, M_, None, (2.19, -.05, -.02), (0, rad(90), rad(-38)))
@M('reflektor', (2.5, 2.5, 0, 0), 0, anim='still', px=900)
def _(J):     # grosser roter Rueckstrahler mit Waben
    K_ = _c('d5dae8', .18, .9, metal=.85); R_ = mat('f0202a', .06, coat=1, emit=.10); D_ = mat('a80f1c', .15, coat=1); r9 = (rad(90), 0, 0); cyl(1.08, .22, _c('2b2f45', .4, .6), None, (0, .10, 0), r9, bev=.05); cyl(.98, .10, D_, None, (0, -.02, 0), r9, bev=.02); torus(1.02, .085, K_, None, (0, -.05, 0), r9)
    s = .155
    for i in range(-7, 8):
        for j in range(-7, 8):
            x, z = s*1.5*i, s*3**.5*(j+.5*(i % 2))
            if math.hypot(x, z) > .87: continue
            bpy.ops.mesh.primitive_cone_add(radius1=s*.98, radius2=0, depth=.13, vertices=6); fin(bpy.context.object, R_, None, (x, -.12, z), (rad(90), rad(30), 0), smooth=False)
@M('lichtschalter', (2.3, 3.0, 0, 0), 4, anim='still_an', px=560, frames=20, step=1)
def _(J):     # Bild 0 = AN (oben gedrueckt), 19 = AUS
    W_ = _c('fbf8f0', .25, .9); G_ = _c('d9d4c6', .35, .7); box((1.7, .20, 2.4), W_, None, (0, .1, 0), bev=.10); box((1.16, .12, 1.74), G_, None, (0, -.02, 0), bev=.05); e = empty(None, (0, -.06, 0)); box((1.04, .30, 1.60), W_, e, (0, 0, 0), bev=.09); cyl(.10, .05, _c('ff5a2a', .3, .8, emit=.6), e, (0, -.16, .52), (rad(90), 0, 0), bev=.01); torus(.10, .022, _c('8a879a', .5), e, (0, -.16, -.52), (rad(90), 0, 0)); [cyl(.06, .04, G_, None, (0, -.01, z), (rad(90), 0, 0), bev=.01) for z in (-1.05, 1.05)]
    def f(u): k = min(1, u*20/12); k = k*k*(3-2*k); e.rotation_euler = (rad(11-22*k), 0, 0)
    return f
@M('wachtafel', (3.5, 4.4, 0, 0), 3, anim='still', px=900)
def _(J):     # Schiefertafel im Holzrahmen, leer (Text im Code)
    H_ = _holz('b57a42', 8); D_ = _holz('8a5a2c', 8); box((2.9, .12, 3.7), _c('26364a', .85, .05, bump=.15, bscale=9), None, (0, .05, 0), bev=.03)
    [box((.24, .26, 3.95), H_, None, (s*1.46, 0, 0), bev=.06) for s in (-1, 1)]; [box((3.2, .28, .24), D_, None, (0, 0, s*1.90), bev=.06) for s in (-1, 1)]; [sph(.06, _c('ffd23f', .3, .8), None, (a*1.46, -.15, s*1.90), (1, .6, 1), seg=24) for a in (-1, 1) for s in (-1, 1)]; cyl(.05, .30, _c('fff6e6', .8), None, (.75, -.20, -1.76), (0, rad(90), 0), bev=.01)
@M('nachtlaterne', (1.9, 3.0, 0, 0), 5, amp=5, px=560, frames=40)
def _(J):     # Sturmlaterne mit warmem Licht
    R_ = _c('ff7a26', .3, .9); D_ = _c('8a3a12', .4, .7); L_ = mat('ffd873', .3, emit=2.2); F_ = mat('fff3c0', .3, emit=7); G_ = _c('d5dae8', .2, .8, metal=.7)
    lathe([(0, -1.10), (.56, -1.10), (.60, -1.0), (.55, -.72), (.40, -.62), (0, -.60)], R_, None, sy=1); lathe([(.34, -.62), (.46, -.35), (.48, -.05), (.40, .28), (.30, .38), (0, .38)], mat('ffc34a', .08, coat=1, emit=1.7), None, sy=1); sph(1, F_, None, (0, 0, -.18), (.15, .15, .28)); sph(1, L_, None, (0, 0, -.20), (.24, .24, .36)) if 0 else None
    lathe([(0, .86), (.12, .84), (.16, .70), (.42, .50), (.46, .38), (0, .36)], R_, None, sy=1); torus(.47, .04, D_, None, (0, 0, .40)); torus(.56, .045, D_, None, (0, 0, -.98))
    [tube([(s*.42, 0, .42), (s*.60, 0, .20), (s*.62, 0, -.5), (s*.50, 0, -.80)], .035, G_) for s in (-1, 1)]; tube([(-.42, 0, .50), (-.50, 0, .95), (0, 0, 1.28), (.50, 0, .95), (.42, 0, .50)], .035, G_)
@M('muskelarm', (4.2, 5.2, .15, -.35), 4, anim='still_an', px=760, frames=30, step=1)
def _(J):     # rechter Arm: Schulter links unten; Bild 0 haengt schlaff, 29 angespannt mit dickem Muskel
    S_ = _c('e8a468', .4, .6); B_ = _c('fff6e6', .5, .4); X_ = _c('e8303f', .22, 1); a = tube([(0, 0, 0)]*3, .24, S_); b = tube([(0, 0, 0)]*3, .19, S_); M_ = sph(.32, S_, None, (0, 0, 0)); F_ = sph(.46, X_, None, (0, 0, 0), (1, .9, .95)); K = [sph(.19, X_, None, (0, 0, 0), (1, 1, 1.35), seg=32)]; T_ = torus(.24, .10, B_, None, (0, 0, 0), scale=(1, 1, 1.6))
    J_ = [sph(.245, S_, None, (0, 0, 0)), sph(.30, S_, None, (-1.3, 0, -.35))]
    def f(u):
        k = min(1, u*1.04); k = k*k*(3-2*k); s0 = Vector((-1.3, 0, -.35)); w1 = rad(-35+45*k); el = s0+Vector((cs(w1), 0, sn(w1)))*1.35; w2 = rad(-76+174*k); hd = el+Vector((cs(w2), 0, sn(w2)))*1.12
        setp(a, [s0, (s0+el)/2, el]); setp(b, [el, (el+hd)/2, hd]); J_[0].location = el; n = Vector((-sn(w1), 0, cs(w1))); M_.location = s0.lerp(el, .55)+n*(.05+.12*k); M_.scale = (1.55, .78, .62+.62*k); M_.rotation_euler = (0, -w1, 0); d = (hd-el).normalized(); F_.location = hd+d*.16; q = Vector((-d.z, 0, d.x))
        for i, o in enumerate(K): o.location = F_.location+d*.02+q*.36+Vector((0, -.22, 0)); o.rotation_euler = (0, math.pi/2-w2, 0)
        T_.location = el.lerp(hd, .80); T_.rotation_euler = (0, math.pi/2-w2, 0)
    return f
