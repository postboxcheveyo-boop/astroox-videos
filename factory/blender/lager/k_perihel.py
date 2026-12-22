"""Perihel und Jahreszeiten: Winterlandschaft, Schlafzimmer mit Wecker, australischer Strand, Geschenk (22.12.2026, Short perihel-3d)"""
def _kfeld(col, seed, wasser=False):      # Landschaft bis zum Horizont, fuellt das Bild wie moonfloor
    import numpy as np; RR = 7.0; bpy.ops.mesh.primitive_uv_sphere_add(radius=RR, segments=560, ring_count=280); o = bpy.context.object; me = o.data; n = len(me.vertices); co = np.empty(n*3); me.vertices.foreach_get('co', co); co = co.reshape(-1, 3); u_ = co/RR; h = np.zeros(n)
    for i in np.nonzero(co[:, 2] > 2)[0]: v = Vector(u_[i]); h[i] = .16*noise.noise(v*4+Vector((seed, 0, 0)))+.035*noise.noise(v*15)+.006*noise.noise(v*60)
    co += u_*h[:, None]; me.vertices.foreach_set('co', co.ravel()); me.update(); fin(o, mat(col, .85, coat=.05, bump=.22, bscale=30), None, (0, 0, -RR))
def _ktanne(x, y, z, s_):
    e = empty(None, (x, y, z)); e.scale = (s_,)*3; cyl(.05, .25, _c('6a4a34'), e, (0, 0, .1)); [(cone(r_, .02, .42, _c('2f7a55', .8, .05), e, (0, 0, z_)), cone(r_*.72, .0, .26, _c('ffffff', .8, .05), e, (0, 0, z_+.12))) for r_, z_ in ((.32, .36), (.25, .60), (.17, .82))]
@M('schneefeld', (5.4, 4.2, 0, -1.3), 9, anim='still', px=1500)
def _(J):
    _kfeld('eef5ff', 3)
    for x, y, s_ in ((-2.3, 1.2, .95), (-1.95, 2.0, .75), (-1.6, 2.6, .6), (2.35, 1.4, 1.0), (1.95, 2.2, .7), (2.6, 2.4, .8), (-2.6, 2.2, .8)): _ktanne(x, y, (49-x*x-y*y)**.5-7.05, s_)
@M('strand', (5.4, 4.2, 0, -1.3), 9, anim='still', px=1500)
def _(J):
    _kfeld('f6cf86', 11); W_ = mat('18b4dc', .08, coat=1, bump=.35, bscale=5); ufer = lambda x: -.35+.22*sn(x*1.3+.6)+.06*sn(x*4.3+1); v = []; f = []; n = 120; m = 30
    for j in range(m+1):
        for i in range(n+1): x = -4+8*i/n; y = ufer(x)+3.6*j/m; v.append((x, y, max(0, 7.13**2-x*x-y*y)**.5-7))
    for j in range(m):
        for i in range(n): a = j*(n+1)+i; f.append((a, a+1, a+n+2, a+n+1))
    me = bpy.data.meshes.new('w'); me.from_pydata(v, [], f); o = bpy.data.objects.new('w', me); C.objects.link(o); fin(o, W_)
    for d_, r_, a_ in ((0, .055, 0), (.42, .022, .8), (.85, .018, 1.7)): tube([(x, ufer(x+a_)+d_, max(0, 7.13**2-x*x-(ufer(x+a_)+d_)**2)**.5-7) for x in [-3.6+.3*i for i in range(25)]], r_, _c('ffffff', .6, .1))
    [sph(.05, _c(c, .5, .3), None, (x, y, (7.12**2-x*x-y*y)**.5-7), (1.3, 1, .5)) for x, y, c in ((-1.2, -1.5, 'ff9a8a'), (1.5, -1.9, 'fff3dc'), (.4, -2.3, 'ff9a8a'), (-.5, -1.2, 'fff3dc'))]
@M('sonnenschirm', (3.6, 3.3, .1, .1), 6, amp=8, px=600)
def _(J):
    e = empty(None, (.1, 0, 0)); e.rotation_euler = (0, rad(9), 0); cyl(.045, 2.9, _c('f4f1ea', .4), e, (0, 0, -.1)); sph(.08, _c('ffc531'), e, (0, 0, 1.42))
    for i in range(10):
        v = []; f = []; a0 = i*2*math.pi/10
        for j in range(9):
            for k in range(7): a = a0+(k/6)*2*math.pi/10; r_ = 1.45*j/8; z = 1.32-.62*(j/8)**1.8-.05*(j/8)*sn(math.pi*k/6); v.append((r_*cs(a), r_*sn(a), z))
        for j in range(8):
            for k in range(6): q = j*7+k; f.append((q, q+1, q+8, q+7))
        me = bpy.data.meshes.new('s'); me.from_pydata(v, [], f); o = bpy.data.objects.new('s', me); C.objects.link(o); fin(o, _c('ff4f5e' if i % 2 else 'fff6e6', .6, .2), e); q = o.modifiers.new('d', 'SOLIDIFY'); q.thickness = .035
def _kx(z): P_ = ((-1.4, -.35), (-.6, -.22), (.3, .02), (1.15, .18)); return next(a[1]+(b[1]-a[1])*(z-a[0])/(b[0]-a[0]) for a, b in zip(P_, P_[1:]) if z <= b[0])
@M('palme', (3.0, 3.8, .1, .35), 6, anim='still_an', px=640)
def _(J):
    S_ = _c('a8703c', .75, .1, bump=.4, bscale=6); P_ = [(-.35, 0, -1.4), (-.22, 0, -.6), (.02, 0, .3), (.18, 0, 1.15)]; tube(P_, .13, S_); [torus(.135, .03, _c('8a5628', .8, 0), None, (_kx(z), 0, z)) for z in [-1.32+.31*q for q in range(8)]]; [sph(.11, _c('7a4a24', .5, .4), None, (.18+.13*cs(a), .13*sn(a), 1.05)) for a in (.5, 2.4, 4.6)]; W_ = []
    for i in range(9):
        a = i*2*math.pi/9+.2; e = empty(None, (.18, 0, 1.18)); e.rotation_euler = (0, 0, a); v = []; f = []; n = 14
        for j in range(n+1): q = j/n; x = 1.25*q; z = .42*q-.95*q*q; b_ = .20*sn(math.pi*min(1, q*.92+.08))*(1 if j % 2 else .72); v += [(x, -b_, z-.10*b_*4), (x, 0, z+.03), (x, b_, z-.10*b_*4)]
        for j in range(n): q = 3*j; f += [(q, q+3, q+4, q+1), (q+1, q+4, q+5, q+2)]
        me = bpy.data.meshes.new('b'); me.from_pydata(v, [], f); o = bpy.data.objects.new('b', me); C.objects.link(o); fin(o, _c('38a85a' if i % 2 else '2c9450', .5, .3), e); q = o.modifiers.new('d', 'SOLIDIFY'); q.thickness = .03; W_.append((e, i))
    def an(u): [setattr(e, 'rotation_euler', (0, rad(4*sn(2*math.pi*u+i)), i*2*math.pi/9+.2)) for e, i in W_]
    return an
@M('kaenguru', (3.1, 3.9, .12, .28), 4, anim='still_an', px=640)
def _(J):      # huepft auf der Stelle, traegt Sonnenbrille
    F_ = _c('c9793f', .75, .1, bump=.25, bscale=18); B_ = _c('f3d2a4', .75, .1); D_ = _c('2a1d1a', .2, 1); b = empty(None); T_ = empty(b)
    sph(.52, F_, b, (0, 0, -.35), (.92, .9, 1.25)); sph(.40, B_, b, (0, -.20, -.36), (.80, .75, 1.12)); sph(.34, F_, b, (0, 0, .25), (.85, .85, 1.1)); cyl(.17, .4, F_, b, (0, -.02, .58)); torus(.23, .035, F_, b, (0, -.42, -.28), (rad(74), 0, 0), (1.15, 1, .8)); sph(.21, _c('6a3f26', .9, 0), b, (0, -.36, -.33), (1.1, .5, .6))
    H = empty(b, (0, -.05, .92)); sph(.34, F_, H, (0, 0, 0), (.92, 1, .92)); sph(.22, B_, H, (0, -.30, -.10), (.95, 1.05, .78)); sph(.07, D_, H, (0, -.52, -.03), (1.2, .7, .8)); tube([(-.08, -.50, -.17), (0, -.525, -.20), (.08, -.50, -.17)], .013, D_, H)
    for s in (-1, 1): e = empty(H, (s*.17, .05, .28)); e.rotation_euler = (0, rad(s*16), 0); sph(.13, F_, e, (0, 0, .24), (.72, .45, 2.1)); sph(.085, _c('f0a890', .8, 0), e, (0, -.045, .24), (.65, .3, 2.1)); sph(.135, D_, H, (s*.155, -.265, .08), (1.05, .45, .85))
    box((.16, .05, .045), D_, H, (0, -.325, .10), bev=.015); [tube([(s*.27, -.24, .11), (s*.34, -.05, .10), (s*.31, .12, .08)], .02, D_, H) for s in (-1, 1)]
    AR = [tube([(0, 0, 0)]*3, .075, F_, b) for _ in range(2)]; HA = [sph(.095, F_, b) for _ in range(2)]; LG = [tube([(0, 0, 0)]*3, .13, F_, ROOT) for _ in range(2)]; FT = [sph(.17, F_, ROOT, (0, 0, 0), (.80, 2.1, .62)) for _ in range(2)]; OS = [sph(.30, F_, b, (s*.34, .02, -.62), (.75, 1.0, 1.05)) for s in (-1, 1)]; SW = tube([(0, 0, 0)]*4, .13, F_, ROOT); SP = sph(.135, F_, ROOT)
    def an(u):
        q = abs(sn(2*math.pi*u)); z = .42*q; k = 1-.10*(1-q)**4; b.location = (0, 0, z-.06*(1-q)**4); b.scale = (1/k**.5, 1/k**.5, k); b.rotation_euler = (rad(6-10*q), 0, rad(10*sn(2*math.pi*u))); H.rotation_euler = (rad(-6+9*q), 0, rad(6*sn(2*math.pi*u+.6)))
        for i, s in enumerate((-1, 1)): w = .10*sn(4*math.pi*u+i); setp(AR[i], [(s*.27, -.05, .28), (s*.40, -.26, .06), (s*.24, -.46, .10+w)]); HA[i].location = (s*.24, -.48, .11+w); y_ = .10*q; setp(LG[i], [(s*.36, .02, -.72+z), (s*.40, .16-.05*q, -1.02+z*.75), (s*.38, -.02+y_, -1.32+z*.62)]); FT[i].location = (s*.38, -.18+y_, -1.40+z*.60); FT[i].rotation_euler = (rad(-34*q), 0, rad(s*-6))
        setp(SW, [(0, .35, -.72+z), (.35, .55, -1.0+z*.7), (.85, .45, -1.12+z*.55+.10*q), (1.28, .30, -.92+z*.4+.25*q)]); SP.location = (1.28, .30, -.92+z*.4+.25*q)
    return an
@M('glace', (1.5, 2.6, 0, .05), 0, amp=16, px=480)
def _(J): cone(.0, .40, 1.25, _c('d99a4e', .7, .1, bump=.0), None, (0, 0, -.60), bev=.0); [tube([(.40*sn(a)*.98, -.40*cs(a)*.98, .0), (.02*sn(a+1.1), -.02*cs(a+1.1), -1.2)], .016, _c('a86a2c', .7, 0)) for a in [i*math.pi/6 for i in range(12)]]; [tube([(.40*sn(a)*.98, -.40*cs(a)*.98, .0), (.02*sn(a-1.1), -.02*cs(a-1.1), -1.2)], .016, _c('a86a2c', .7, 0)) for a in [i*math.pi/6 for i in range(12)]]; [sph(r_, _c(c, .5, .3, bump=.35, bscale=9), None, (x, y, z)) for r_, c, x, y, z in ((.40, 'ff8fb0', -.05, 0, .26), (.35, 'fff1cf', .06, -.02, .70), (.09, 'e8303f', .04, -.06, 1.10))]; tube([(-.30, -.27, .12), (-.31, -.30, -.12), (-.30, -.27, -.20)], .06, _c('ff8fb0', .5, .3))
@M('wecker', (2.7, 1.9, 0, .02), 7, anim='still_an', px=640)
def _(J):      # frame 0..29 = 3:32, 30..59 = 3:33
    G_ = _c('ff6a3a', .3, .8); outline(rrect(2.3, 1.15, .34), .75, G_, None, (0, 0, 0), .14); outline(rrect(1.96, .80, .18), .06, _c('0c0a1c', .12, 1), None, (0, -.38, 0), .02); box((.8, .3, .14), _c('fff1dc', .4), None, (0, 0, .64), bev=.05); [box((.22, .5, .12), _c('2b2f45'), None, (x, 0, -.62), bev=.03) for x in (-.75, .75)]
    L_ = mat('5dffd0', .4, emit=2.2, coat=0); K = dict(a=(0, .25, 1, 0), b=(.15, .125, 0, 1), c=(.15, -.125, 0, 1), d=(0, -.25, 1, 0), e=(-.15, -.125, 0, 1), f=(-.15, .125, 0, 1), g=(0, 0, 1, 0)); Z_ = {'2': 'abged', '3': 'abgcd'}; T_ = []
    def zif(z, x): return [box((.22 if q[2] else .06, .02, .06 if q[2] else .20), L_, None, (x+q[0], -.42, q[1]), bev=.01) for q in [K[s] for s in Z_[z]]]
    zif('3', -.62); zif('3', .16); A_ = zif('2', .62); B_ = zif('3', .62); [box((.07, .02, .07), L_, None, (-.24, -.42, z), bev=.01) for z in (-.11, .11)]
    def an(u): v = u >= .5; [setattr(o, 'hide_render', v) for o in A_]; [setattr(o, 'hide_render', not v) for o in B_]
    return an
@M('bett', (4.2, 2.9, .05, .1), 13, anim='still_an', px=900)
def _(J):      # jemand schlaeft, die Decke hebt und senkt sich
    H_ = _c('9a6236', .55, .4, bump=.12, bscale=5); D_ = _c('4f6fd8', .85, .05, bump=.35, bscale=7); W_ = _c('fbfaf6', .85, .05, bump=.2, bscale=6); box((3.5, 1.7, .34), H_, None, (0, 0, -.72), bev=.06); box((.18, 1.8, 1.55), H_, None, (-1.75, 0, -.25), bev=.09); box((.16, 1.8, .85), H_, None, (1.75, 0, -.60), bev=.08); [cyl(.09, .3, H_, None, (x, y, -1.0)) for x in (-1.6, 1.6) for y in (-.7, .7)]; box((3.3, 1.6, .34), W_, None, (0, 0, -.42), bev=.12); box((.80, 1.25, .30), W_, None, (-1.22, 0, -.12), (0, rad(-14), 0), bev=.14)
    S_ = mat('f2b48c', .5, coat=.1, sss=.12); K_ = empty(None, (-1.05, -.05, .20)); K_.rotation_euler = (0, rad(-62), 0); sph(.40, S_, K_, (0, 0, 0), (1, .95, .98)); h_ = mat('5a3420', .55, coat=.25, bump=.25, bscale=14); sph(.42, h_, K_, (0, .10, .10), (1.02, .95, .98)); [tube([(s*.15-.06, -.375, .04), (s*.15, -.39, .0), (s*.15+.06, -.375, .04)], .017, _c('241a22'), K_) for s in (-1, 1)]; sph(.05, S_, K_, (0, -.40, -.04)); MU = sph(.05, mat('4d1220', .5, coat=0), K_, (0, -.375, -.16), (1, .4, 1)); B = empty(None, (.35, 0, -.15)); sph(.62, D_, B, (0, 0, 0), (2.05, 1.38, .60)); sph(.30, D_, B, (1.05, -.15, .12), (.9, 1.2, .9)); outline(rrect(2.75, .52, .2), 1.78, D_, None, (.38, 0, -.42), .1); outline(rrect(.34, .36, .14), 1.80, _c('dfe7ff', .85, .05), None, (-.86, 0, -.30), .08)
    def an(u): q = .5-.5*cs(2*math.pi*u); B.scale = (1, 1, 1+.14*q); MU.scale = (.8+.5*q, .4, .6+.9*q)
    return an
@M('nachttisch', (1.7, 1.9, 0, -.08), 10, anim='still', px=460)
def _(J): H_ = _c('9a6236', .55, .4, bump=.12, bscale=5); box((1.35, 1.0, 1.1), H_, None, (0, 0, -.12), bev=.07); [(box((1.1, .06, .40), _c('b87a46', .5, .4), None, (0, -.50, z), bev=.04), sph(.06, _c('ffd23e', .3), None, (0, -.57, z))) for z in (.12, -.36)]; [cyl(.06, .2, H_, None, (x, -.35, -.72)) for x in (-.5, .5)]
@M('geschenk_box', (2.1, 1.8, 0, -.15), 12, anim='sway', amp=6, px=520)
def _(J): R_ = _c('7a4ad8', .4, .6); G_ = _c('ffc531', .3, .8, emit=.12); box((1.5, 1.4, 1.15), R_, None, (0, 0, -.2), bev=.06); box((.28, 1.46, 1.17), G_, None, (0, 0, -.2), bev=.03); box((1.56, .28, 1.17), G_, None, (0, 0, -.2), bev=.03); box((1.30, 1.2, .02), _c('241046', .8, 0), None, (0, 0, .385), bev=.0)
@M('geschenk_deckel', (2.2, 1.6, 0, .15), 12, anim='sway', amp=6, px=520)
def _(J): R_ = _c('9a68f0', .4, .6); G_ = _c('ffc531', .3, .8, emit=.12); box((1.68, 1.58, .32), R_, None, (0, 0, -.1), bev=.07); box((.30, 1.62, .34), G_, None, (0, 0, -.1), bev=.03); box((1.72, .30, .34), G_, None, (0, 0, -.1), bev=.03); [torus(.25, .085, G_, None, (s*.28, 0, .28), (rad(90), rad(s*-28), 0), (1.15, .8, 1)) for s in (-1, 1)]; sph(.13, G_, None, (0, 0, .15)); [tube([(0, -.05, .12), (s*.3, -.28, .16), (s*.5, -.5, .09)], .06, G_) for s in (-1, 1)]
@M('achse_stab', (.4, 5.0, 0, 0), 0, anim='still', px=1100)
def _(J): cyl(.055, 4.6, _c('ffd23e', .25, .9, emit=.25), None, (0, 0, 0)); [sph(.12, _c('ff5a3a', .3, .9), None, (0, 0, z)) for z in (-2.3, 2.3)]
