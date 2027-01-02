"""Funkeln: Nachtgarten, buntes Gartenfernrohr (Rohr und Stativ getrennt), Oxis Rakete, Raketen-Cockpit mit breitem Fenster, Luftwuerfel (2.1.2027, Short funkeln-3d)"""
def _zq_gras(n, xr, yr, hz, seed, G):
    from random import Random; R = Random(seed)
    for _ in range(n): x, y = R.uniform(*xr), R.uniform(*yr); cone(.035, 0, R.uniform(.10, .22), G[R.randrange(len(G))], None, (x, y, hz(x, y)+.06), (rad(R.uniform(-18, 18)), rad(R.uniform(-18, 18)), 0), bev=0)
@M('funkelgarten', (8.0, 4.5, 0, 1.48), 9, anim='still', px=1800)
def _(J):
    """Garten bei Nacht, fuellt die Breite: Haus mit Licht, Lattenzaun, Buesche, Solarlampen, Blumen; Mitte frei"""
    from random import Random; R = Random(11)
    hz = lambda x, y: .10*noise.noise(Vector((x*.35, y*.3, 2)))-.012*x*x*.5
    G = [_c(c, .9, .03) for c in ('2f8a55', '277a52', '3a9a58')]; bpy.ops.mesh.primitive_grid_add(size=1, x_subdivisions=120, y_subdivisions=120); o = bpy.context.object
    for v in o.data.vertices: x, y = v.co.x*12, v.co.y*13+1.5; v.co = (x, y, hz(x, y))
    fin(o, _c('2a7d50', .95, .02, bump=.5, bscale=14)); _zq_gras(900, (-4.4, 4.4), (-4.6, 7.0), hz, 3, G)
    # Huegel und Baeume hinten
    for x, y, r, c in ((-4.0, 12, 5.2, '245a63'), (1.2, 13, 6.0, '1f4f5c'), (5.0, 12, 4.6, '27626a')): sph(r, _c(c, .95, .02), None, (x, y, -r+.95), (1.3, 1, 1), seg=64)
    Ta = _c('1d6a50', .8, .1, bump=.3, bscale=8)
    for x, y, s in ((-3.55, 7.2, 1.0), (.55, 8.0, .8), (1.25, 7.6, .62), (3.9, 7.4, 1.05)): [cone(.62*s*(1-.24*i), .06*s, .70*s, Ta, None, (x, y, .45*s+.42*s*i), bev=.03) for i in range(4)]; cyl(.09*s, .4*s, _c('6a4028', .8), None, (x, y, .1))
    # Haus
    e = empty(None, (-2.45, 5.6, .0)); e.rotation_euler.z = rad(14); W_, Da, L_, Ho, St = _c('f0dcc0', .7, .1), _c('d2503a', .6, .2, bump=.2, bscale=6), mat('ffcf6e', .4, emit=3.2), _c('7c4a2c', .6), _c('b0523e', .7)
    box((1.9, 1.5, 1.15), W_, e, (0, 0, .55), bev=.05); outline([(-1.18, 1.05), (0, 1.95), (1.18, 1.05), (1.18, 1.20), (0, 2.13), (-1.18, 1.20)][::-1], 1.85, Da, e, (0, 0, 0), .04); outline([(-.92, 1.10), (.92, 1.10), (0, 1.84)], 1.3, W_, e, (0, 0, 0), .02); box((.26, .26, .7), St, e, (.52, .2, 1.95), bev=.04)
    for x in (-.55, .58): box((.42, .06, .42), L_, e, (x, -.76, .66), bev=.03); box((.04, .07, .44), W_, e, (x, -.79, .66), bev=0); box((.44, .07, .04), W_, e, (x, -.79, .66), bev=0); box((.52, .12, .07), Ho, e, (x, -.80, .42), bev=.02)
    box((.34, .07, .72), _c('3f7fd6', .5, .4), e, (.02, -.76, .36), bev=.03); sph(.03, mat('ffcf4a', .2, metal=.8), e, (.13, -.83, .36)); cyl(.17, .05, L_, e, (0, -.67, 1.42), (rad(90), 0, 0), bev=.01)
    # Zaun
    Z = _c('f6f0ff', .6, .2)
    for i in range(27):
        x = -4.3+.33*i; y = 4.35
        if -2.55 < x < -1.75: continue
        z = hz(x, y); outline([(-.085, 0), (.085, 0), (.085, .62), (0, .76), (-.085, .62)], .06, Z, None, (x, y, z), .02)
    for x0, x1 in ((-4.5, -2.6), (-1.72, 4.5)): [box((x1-x0, .05, .08), Z, None, ((x0+x1)/2, y+.06, hz((x0+x1)/2, y)+q), bev=.02) for q in (.20, .48)]
    # Weg, Buesche, Blumen, Solarlampen
    P_ = _c('b9b2cc', .85, .05, bump=.2, bscale=10)
    for i in range(9): y = 4.5-.86*i; x = -2.15+.9*sn(i*.33)+.05*i; sph(.30, P_, None, (x, y, hz(x, y)), (1.15, .85, .13), (0, 0, i*1.3), seg=32)
    Bu = [_c('2f9a5c', .8, .1, bump=.5, bscale=9), _c('27865a', .8, .1, bump=.5, bscale=9)]
    for x, y, s in ((-3.7, 3.4, .55), (-3.25, 3.1, .38), (3.55, 3.5, .62), (3.0, 3.75, .42), (3.95, 2.7, .42)): [sph(s*q, Bu[i % 2], None, (x+s*dx, y-.1*i, hz(x, y)+s*(.45+dz)), (1, 1, .92)) for i, (dx, dz, q) in enumerate(((0, .22, .72), (-.5, 0, .55), (.5, .02, .56)))]
    F_ = [_c(c, .5, .4) for c in ('ff6fa8', 'ffd24a', 'ffffff', 'ff8a3c', 'b78aff')]
    for _ in range(64):
        x, y = R.choice((R.uniform(-4, -2.9), R.uniform(2.6, 4), R.uniform(-4, 4))), R.uniform(-4.0, 3.6); z = hz(x, y)+.20; m = F_[R.randrange(5)]; cyl(.012, .22, G[0], None, (x, y, z-.1), bev=0, v=8); [sph(.045, m, None, (x+.052*cs(a), y-.02, z+.052*sn(a)), (1, .6, 1), seg=12) for a in (0, 1.26, 2.51, 3.77, 5.03)]; sph(.035, F_[1], None, (x, y-.05, z), seg=12)
    for x, y in ((-1.35, 3.1), (-2.75, 1.6), (2.25, 3.0), (3.35, 1.2), (-3.35, -.6)): z = hz(x, y); cyl(.03, .42, _c('3a3560', .4), None, (x, y, z+.2), bev=.01); sph(.11, mat('ffd98a', .4, emit=4), None, (x, y, z+.48)); cone(.17, .03, .10, _c('3a3560', .4), None, (x, y, z+.61), bev=.02)
@M('funkelrohr', (4.3, 1.9, .05, 0), 0, anim='still', px=1300)
def _(J):
    """Fernrohr-Rohr waagrecht, Oeffnung rechts, Drehpunkt = Bildmitte; kommt auf funkelstativ"""
    X = (0, rad(90), 0); B, Y, W_, D, Gl = _c('1f8fc4', .28, .9), _c('ffc53a', .3, .8), _c('fdf6ea', .35, .7), _c('241c46', .35, .7), mat('9fe8ff', .08, coat=1, emit=.9)
    e = empty(None); e.rotation_euler = (rad(4), 0, rad(-10)); cyl(.52, 2.5, B, e, (.35, 0, 0), X, bev=.05); cyl(.62, .42, Y, e, (1.72, 0, 0), X, bev=.07); cyl(.53, .06, Gl, e, (1.92, 0, 0), X, bev=.01); [torus(.53, .05, Y, e, (x, 0, 0), X) for x in (-.85, .25, .95)]; cyl(.40, .5, W_, e, (-1.08, 0, 0), X, bev=.05); cyl(.27, .42, D, e, (-1.48, 0, 0), X, bev=.04); cyl(.33, .16, Y, e, (-1.74, 0, 0), X, bev=.05)
    for x in (-.45, .62, 1.25): s = empty(e, (x, -.52, .06)); outline([((.15 if i % 2 == 0 else .065)*sn(i*math.pi/5), (.15 if i % 2 == 0 else .065)*cs(i*math.pi/5)) for i in range(10)][::-1], .05, W_, s, (0, 0, 0), .015)
    cyl(.10, 1.15, D, e, (-.35, 0, .72), X, bev=.03); cyl(.13, .14, Y, e, (.22, 0, .72), X, bev=.03); [cyl(.04, .2, D, e, (x, 0, .58), bev=.01) for x in (-.65, -.05)]; cyl(.17, .2, Y, e, (0, -.55, -.1), (rad(90), 0, 0), bev=.04)
@M('funkelstativ', (2.9, 3.0, 0, -1.25), 4, anim='still', px=950)
def _(J):
    """Holzstativ, Drehpunkt des Rohrs liegt bei (0, 0) = 1,25 Einheiten ueber der Bildmitte"""
    Ho, D, Y = _c('b06a34', .55, .3, bump=.15, bscale=8), _c('241c46', .35, .7), _c('ffc53a', .3, .8)
    sph(.26, D, None, (0, .1, -.42)); cyl(.12, .5, Y, None, (0, .1, -.25), bev=.03)
    for a in (4.1, 5.4, 1.5): p = (1.12*cs(a), .85*sn(a), -2.55); tube([(0, .1, -.42), p], .085, Ho); sph(.11, Y, None, p); tube([(.55*cs(a), .1+.35*sn(a), -1.5), (0, .1, -1.35)], .035, D)
@M('oxirakete', (3.7, 5.5, 0, .1), 4, anim='still', px=1300)
def _(J):
    """Oxis Rakete, steht auf drei Beinen; Bullauge mit Mitte 0.62 Einheiten ueber der Bildmitte + .1, Radius .60"""
    W_, O, D, Gr, Gl = _c('fbf4ea', .25, .9), _c('ff7a26', .28, .9), _c('2b2350', .35, .7), _c('c9cedd', .3, .6), mat('2a4f9a', .06, coat=1, emit=.25)
    lathe([(0, 2.62), (.10, 2.56), (.42, 2.10), (.78, 1.50), (1.02, .80), (1.10, .10), (1.04, -.70), (.86, -1.45), (.70, -1.75), (0, -1.75)], W_, None, (0, 0, 0), 1.0, 96)
    lathe([(0, 2.66), (.11, 2.60), (.44, 2.13), (.66, 1.74), (.66, 1.70), (0, 1.70)], O, None, (0, 0, 0), 1.0, 96); sph(.11, mat('ff4a3a', .2, emit=2), None, (0, 0, 2.72))
    torus(1.075, .055, O, None, (0, 0, -.40)); torus(.90, .05, O, None, (0, 0, -1.32)); lathe([(0, -1.70), (.62, -1.70), (.78, -2.05), (.70, -2.08), (0, -2.0)], D, None, (0, 0, 0), 1.0, 64)
    torus(.66, .12, O, None, (0, -1.13, .72), (rad(90), 0, 0)); cyl(.64, .7, Gl, None, (0, -.80, .72), (rad(90), 0, 0), bev=.02); [sph(.045, Gr, None, (.66*cs(a), -1.25, .72+.66*sn(a)), seg=16) for a in [i*math.pi/4 for i in range(8)]]
    for s in (-1, 1): outline([(s*.92, -.55), (s*1.62, -1.62), (s*1.66, -2.42), (s*1.40, -2.46), (s*.80, -1.62)][::s], .20, O, None, (0, .05, 0), .07); sph(.15, D, None, (s*1.52, .05, -2.46), (1, 1, .6))
    outline([(-.11, -.62), (.11, -.62), (.13, -2.35), (-.13, -2.35)], .22, O, None, (0, -1.0, 0), .05)
    for z in (-.15, -.95): [sph(.035, Gr, None, (1.07*sn(a), -1.07*cs(a), z), seg=12) for a in [-1.2+.4*i for i in range(7)]]
@M('raketencockpit', (6.4, 11.4, 0, 0), 0, anim='still', px=2050)
def _(J):
    """Wand der Raketenkanzel von innen mit breitem Fensterloch (4.7 x 3.9, Mitte 2.0 ueber der Bildmitte), Pult, Knoepfe, Steuerrad, Sicherheitsgurte"""
    W_, O, D, Gr, V = _c('e9e2f4', .5, .3), _c('ff7a26', .35, .7), _c('2b2350', .4, .5), _c('a9a6c8', .4, .4), _c('6f5fb0', .5, .3); w, h, cz = 4.7, 3.9, 2.0; T = 6.2
    box((9, .4, T-cz-h/2+1), V, None, (0, 0, (T+1+cz+h/2)/2), bev=0); box((9, .4, cz-h/2+T+1), V, None, (0, 0, (cz-h/2-T-1)/2), bev=0); [box((2.4, .4, h+.1), V, None, (s*(w/2+1.2), 0, cz), bev=0) for s in (-1, 1)]
    def rr(w, h, r, n=12): return [(sx*(w/2-r)+r*cs(a0+math.pi/2*i/n), sz*(h/2-r)+r*sn(a0+math.pi/2*i/n)) for sx, sz, a0 in ((1, 1, 0), (-1, 1, math.pi/2), (-1, -1, math.pi), (1, -1, 1.5*math.pi)) for i in range(n+1)]
    a_, b_ = rr(w-.25, h-.25, .75), rr(w+.75, h+.75, 1.0); me = bpy.data.meshes.new('r'); n = len(a_); vs = [(x, y, z+cz) for y in (-.55, .2) for q in (a_, b_) for x, z in q]; fs = []
    for i in range(n): j = (i+1) % n; fs += [(i, j, n+j, n+i), (2*n+i, 3*n+i, 3*n+j, 2*n+j), (i, 2*n+i, 2*n+j, j), (n+i, n+j, 3*n+j, 3*n+i)]
    me.from_pydata(vs, [], fs); o = bpy.data.objects.new('r', me); C.objects.link(o); fin(o, O, bev=.10)
    p = rr(w+.25, h+.25, .9, 4); [sph(.075, Gr, None, (x, -.60, z+cz), (1, .5, 1), seg=18) for x, z in p[::2]]
    for z in (4.9, -.9, -3.1): box((9, .06, .05), D, None, (0, -.22, z), bev=0)
    for x in (-2.85, 2.85): box((.05, .06, 14), D, None, (x, -.22, 0), bev=0)
    box((9, 1.3, 1.5), W_, None, (0, -.5, -1.15), (rad(-16), 0, 0), bev=.12); box((9, 1.35, .16), O, None, (0, -.62, -.42), bev=.05)
    K = [mat(c, .25, coat=.8, emit=1.4) for c in ('ff4a4a', 'ffd23a', '4be07a', '4ab8ff')]
    for i in range(6): [cyl(.12, .12, K[(i+j) % 4], None, (s*(1.55+.32*(i % 3)+.06*j), -1.20-.10*(i//3), -.95-.36*(i//3)), (rad(74), 0, 0), bev=.03) for j, s in enumerate((-1, 1))]
    S_ = empty(None, (0, -1.55, -1.25)); torus(.72, .11, D, S_, (0, 0, 0), (rad(80), 0, 0)); [tube([(0, 0, 0), (.70*cs(a), 0, .70*sn(a))], .07, Gr, S_) for a in (rad(90), rad(210), rad(330))]; sph(.20, O, S_, (0, -.05, 0), (1, .7, 1))
@M('luftwuerfel', (2.5, 2.5, 0, 0), 14, anim='still', px=460)
def _(J):
    """Ein Wuerfel Luft: glasig hellblau mit Wirbel und Gesichtsflaeche frei"""
    m = mat('7fd0ff', .12, coat=1, emit=.18, alpha=.50); box((1.7, 1.7, 1.7), m, None, (0, 0, 0), (0, 0, rad(18)), bev=.22)
    Wi = mat('ffffff', .4, emit=.5); [tube([(r*cs(a)*.9, -1.02+.02*i, r*sn(a)*.55+dz) for i, (a, r) in enumerate(((k*.42, .12+.035*k) for k in range(15)))], .035, Wi) for dz in (.42,)]
