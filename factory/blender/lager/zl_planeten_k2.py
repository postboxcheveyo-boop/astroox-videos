"""planeten k2 (2.1.2027): freundliche Mars-Maske am Stiel, grosse Druckuhr mit Farbzonen + Zeiger, Forschungs-U-Boot, Luftstein (ein «Luftdruck» als Block)."""
@M('marsmaske', (3.3, 3.7, .25, -.12), 3, amp=12, px=820)
def _(J):     # lachende Theatermaske mit offenen Augen und offenem Mund, Griff seitlich; dahinter versteckt sich der Mars (seine Augen schauen durch)
    import numpy as np
    C_ = _c('fff1d6', .45, .5); G = _c('ffb62e', .25, .9, metal=.35); R_ = _c('ff8f86', .5, .3); H_ = _c('7a3fb0', .35, .8); K = _c('3a1a4a', .6, .2)
    W = np.linspace(0, 2*math.pi, 90, endpoint=False); um = [(1.18*cs(a)*(1-.16*max(0, -sn(a))**2), (1.12 if sn(a) > 0 else 1.52)*sn(a)+.06) for a in W]
    auge = lambda s: [(s*.47+.27*cs(a), .30+(.24*sn(a) if sn(a) > 0 else .07*sn(a))) for a in W[::3]]
    X = np.linspace(-.60, .60, 17); mund = [(x, -.34+.10*(x/.6)**2) for x in X]+[(x, -.34+.10-.62*(1-(x/.6)**2)**.55) for x in X[::-1][1:-1]]
    def platte(L, tief, m, y, bev):
        cu = bpy.data.curves.new('m', 'CURVE'); cu.dimensions = '2D'; cu.fill_mode = 'BOTH'; cu.extrude = tief/2; cu.bevel_depth = bev; cu.bevel_resolution = 5
        for p in L:
            sp = cu.splines.new('POLY'); sp.points.add(len(p)-1); sp.use_cyclic_u = True
            for q, (x, z) in zip(sp.points, p): q.co = (x, z, 0, 1)
        o = bpy.data.objects.new('m', cu); C.objects.link(o); cu.materials.append(m); o.parent = ROOT; o.location = (0, y, 0); o.rotation_euler = (rad(90), 0, 0); return o
    platte([um, auge(-1), auge(1), mund], .10, C_, 0, .05)
    def rand(p, r, m, y): o = tube([(x, y, z) for x, z in p]+[(p[0][0], y, p[0][1])], r, m); return o
    rand(um[::2], .075, G, -.05); [rand(auge(s)[::2], .035, G, -.11) for s in (-1, 1)]; rand(mund, .04, G, -.11)
    for s in (-1, 1): sph(.20, R_, None, (s*.80, -.09, -.16), (1, .35, .72)); tube([(s*.25, -.12, .70), (s*.50, -.14, .80), (s*.74, -.12, .72)], .055, G)
    tube([(0, -.10, .20), (.03, -.24, -.02), (-.02, -.20, -.12)], .06, C_); tube([(.95, .10, -.72), (1.45, .08, -1.35), (1.72, .06, -1.72)], .085, H_); sph(.14, G, None, (1.75, .06, -1.76))
@M('druckuhr', (3.0, 3.35, 0, .15), 0, anim='still', px=1000)
def _(J):     # Zeiger: druckuhr_zeiger, gleiche Bildmitte + .15 Einheiten tiefer; -120 = nichts, 0 = Erde, +120 = viel zu viel
    import numpy as np
    G = _c('c9a24a', .25, .8, metal=.7); K = _c('2b2f45', .4, .6); cyl(1.40, .34, G, None, (0, .06, 0), (rad(90), 0, 0), bev=.09); torus(1.30, .06, _c('8a6420', .3, .7, metal=.6), None, (0, -.10, 0), (rad(90), 0, 0)); cyl(1.24, .06, _c('fffaf0', .5), None, (0, -.13, 0), (rad(90), 0, 0), bev=.01)
    def bogen(a0, a1, r0, r1, m):
        A = np.radians(np.linspace(a0, a1, 40)); outline([(r1*sn(a), r1*cs(a)) for a in A]+[(r0*sn(a), r0*cs(a)) for a in A[::-1]], .035, m, None, (0, -.17, 0), .008)
    bogen(-122, -38, .84, 1.12, _c('e8413c', .35, .7)); bogen(-36, 36, .84, 1.12, _c('36bf62', .35, .7)); bogen(38, 122, .84, 1.12, _c('e8413c', .35, .7))
    for i in range(25):
        a = rad(-120+10*i); L = i % 3 == 0; box((.045 if L else .026, .03, .17 if L else .09), K, None, ((.73 if L else .76)*sn(a), -.175, (.73 if L else .76)*cs(a)), (0, a, 0), bev=.004)
    cyl(.16, .24, G, None, (0, .06, 1.50)); cyl(.24, .12, _c('e8413c', .3, .9), None, (0, .06, 1.64), bev=.04); text('DRUCK', .25, K, None, (0, -.17, -.66), .02)
@M('druckuhr_zeiger', (3.0, 3.0, 0, 0), 0, anim='still', px=1000)
def _(J):     # zeigt nach oben, Drehpunkt = Bildmitte
    R_ = _c('ff3b30', .25, .9, emit=.12); K = _c('2b2f45', .35, .8); outline([(-.055, -.30), (.055, -.30), (.05, .0), (.022, .92), (0, .98), (-.022, .92), (-.05, 0)], .06, R_, None, (0, -.28, 0), .016); cyl(.14, .14, K, None, (0, -.30, 0), (rad(90), 0, 0), bev=.03); cyl(.05, .04, _c('e9ecf5', .2, .8, metal=.7), None, (0, -.385, 0), (rad(90), 0, 0), bev=.01)
@M('tauchboot', (5.2, 3.5, .05, .15), 6, anim='still_an', px=1240, frames=12, yaw=0)
def _(J):     # Forschungs-Tauchboot, faehrt nach rechts; Glaskuppel vorn (offen fuer Oxi ist sie nicht), Propeller dreht (12 Bilder = eine Drittel-Drehung)
    W_ = _c('f6f2ea', .22, 1); O_ = _c('ff8a24', .25, 1); K = _c('2b2f45', .35, .7); G = _c('b7bdcc', .28, .7, metal=.7); L = mat('fff0b0', .1, coat=1, emit=3.); V = mat('7fd4ff', .05, coat=1, alpha=.30, emit=.10)
    lathe([(0, -1.95), (.16, -1.90), (.42, -1.60), (.74, -1.0), (.90, -.3), (.94, .3), (.92, .75), (.88, .86), (0, .86)], O_, None, sy=.92).rotation_euler = (0, rad(90), 0); sph(.60, _c('1e2a4a', .5), None, (.95, 0, 0), (.9, .9, .9))
    sph(.90, V, None, (.92, 0, 0), (1, .95, 1)); torus(.90, .09, W_, None, (.84, 0, 0), (0, rad(90), 0)); torus(.93, .05, W_, None, (.05, 0, 0), (0, rad(90), 0), (1, .95, 1)); torus(.80, .05, W_, None, (-.85, 0, 0), (0, rad(90), 0), (1, .95, 1))
    lathe([(0, 0), (.42, 0), (.40, .42), (.34, .52), (0, .54)], W_, None, (.0, 0, .80), sy=.8); cyl(.24, .08, O_, None, (0, 0, 1.36)); tube([(-.25, 0, 1.2), (-.28, 0, 1.75), (-.05, 0, 1.78)], .035, G); sph(.06, mat('ff4030', .2, emit=3.), None, (-.05, 0, 1.78))
    for x in (-.45, .32): torus(.19, .05, W_, None, (x, -.87, .12), (rad(90), 0, 0)); sph(.18, mat("9fe4ff", .08, coat=1, emit=.9), None, (x, -.86, .12), (1, .3, 1))
    for y in (-.62, .62): tube([(-1.15, y, -1.12), (.0, y, -1.16), (1.05, y, -1.12), (1.35, y, -.96)], .085, K); [tube([(x, y*.75, -.70), (x, y, -1.12)], .05, G) for x in (-.7, .55)]
    for y in (-.5, .5): cyl(.17, .26, K, None, (1.10, y, .84), (0, rad(90), 0)); cyl(.14, .04, L, None, (1.24, y, .84), (0, rad(90), 0)); tube([(.85, y*.8, .55), (.98, y, .74)], .04, G)
    [box((.50, .06, .46), W_, None, (-1.62, 0, s*.62), (0, rad(s*16), 0), bev=.03) for s in (-1, 1)]; [box((.44, .42, .06), W_, None, (-1.62, s*.55, 0), (0, 0, rad(-s*16)), bev=.03) for s in (-1, 1)]; torus(.52, .06, K, None, (-2.05, 0, 0), (0, rad(90), 0)); E = empty(None, (-2.05, 0, 0)); sph(.13, G, E)
    for i in range(3): a = 2*math.pi*i/3; q = empty(E); q.rotation_euler = (a, 0, 0); box((.05, .20, .40), G, q, (0, 0, .25), (0, 0, rad(38)), bev=.02)
    tube([(1.0, -.42, -.72), (1.45, -.55, -.92), (1.78, -.55, -.66), (1.98, -.55, -.74)], .055, G); [tube([(1.98, -.55, -.74), (2.14, -.55, -.74+s*.13), (2.26, -.55, -.74+s*.05)], .035, K) for s in (-1, 1)]
    ROOT.rotation_euler = (0, 0, rad(-20))
    def f(u): E.rotation_euler = (2*math.pi/3*u, 0, 0)
    return f
@M('luftstein', (2.35, 2.15, 0, 0), 9, anim='still', px=560, yaw=-16)
def _(J):     # Block = einmal der Luftdruck der Erde: hellblauer Stein mit Wolke
    B_ = _c('4aa8ff', .22, 1); box((1.7, 1.1, 1.35), B_, None, (0, 0, 0), bev=.16); W_ = _c('ffffff', .5, .5); [sph(r, W_, None, (x, -.56, z), (1, .28, 1)) for x, z, r in ((-.36, -.10, .22), (-.06, .08, .30), (.28, -.02, .25), (.48, -.14, .16), (.05, -.16, .22))]
