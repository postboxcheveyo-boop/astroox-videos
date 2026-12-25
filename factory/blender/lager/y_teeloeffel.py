"""Teeloeffel: grosser Loeffel (Neutronensternstoff, leer, Zucker), Kran, Presse (Gestell und Stempel), Stadtinsel (dreht sich), Kaffeetasse gross, Zuckerwuerfel (25.12.2026, Short teeloeffel-3d)"""
import random as _rn
def _loeffel(was):
    B = empty(None); S_ = _c('d5dae8', .13, 1, metal=.85)
    bpy.ops.mesh.primitive_uv_sphere_add(radius=1, segments=80, ring_count=40); o = bpy.context.object; me = o.data
    import bmesh; bm = bmesh.new(); bm.from_mesh(me); bmesh.ops.delete(bm, geom=[v for v in bm.verts if v.co.z > .02], context='VERTS'); bm.to_mesh(me); bm.free()
    fin(o, S_, B, (-1.55, 0, 0), scale=(1.05, .78, .46)); q = o.modifiers.new('s', 'SOLIDIFY'); q.thickness = .055; q.offset = 1
    a = [(math.cos(t)*1.06-1.55, math.sin(t)*.79, .01) for t in [2*math.pi*i/20 for i in range(20)]]; r_ = tube(a+[a[0]], .035, S_, B)
    K_ = [(-.62, .0, .22), (-.42, .06, .15), (-.1, .15, .105), (.4, .25, .085), (1.0, .29, .085), (1.6, .26, .11), (2.05, .19, .155), (2.35, .13, .18)]; v = []; f = []      # Stiel: eine glatte, geschwungene Leiste
    for x, z, w in K_:
        for k in range(16): a_ = 2*math.pi*k/16; v.append((x, w*cs(a_), z+.055*sn(a_)))
    for i in range(len(K_)-1):
        for k in range(16): f.append((i*16+k, i*16+(k+1) % 16, (i+1)*16+(k+1) % 16, (i+1)*16+k))
    me = bpy.data.meshes.new('st'); me.from_pydata(v, [], f); o = bpy.data.objects.new('st', me); C.objects.link(o); fin(o, S_, B); q = o.modifiers.new('ss', 'SUBSURF'); q.levels = q.render_levels = 3
    sph(1, S_, B, (2.42, 0, .11), (.30, .23, .055), seg=32); sph(1, _c('ff9a2e', .2, 1), B, (2.42, -.02, .16), (.12, .09, .03), seg=24)
    R = _rn.Random(5)
    if was == 'stern':
        g = [_c(h, .25, .6, emit=e) for h, e in (('9fdcff', .75), ('d8f3ff', 1.1), ('6fb6ff', .6), ('b79bff', .55))]
        for lage in range(7):
            f = 1-lage/7; z = .02+lage*.115; n = max(1, int(44*f*f))
            for i in range(n): w = 2.399*i+lage; d = math.sqrt((i+.5)/n)*.92*f**.8; sph(.135, R.choice(g), B, (-1.55+d*1.02*cs(w), d*.72*sn(w), z+.02*R.random()), seg=16)
        sph(1, _c('bfe8ff', .4, .2, emit=.9), B, (-1.55, 0, .02), (.70, .50, .34), seg=32)
    if was == 'zucker':
        z_ = _c('ffffff', .55, .2, bump=.5, bscale=60)
        for x, y, z, a in ((-1.95, -.1, .12, 10), (-1.45, -.28, .14, 40), (-1.12, .1, .13, 75), (-1.62, .25, .2, 22), (-1.58, -.05, .50, 55)): box((.42, .42, .42), z_, B, (x, y, z), (rad(6), rad(4), rad(a)), bev=.05)
for n_ in ('stern', 'leer', 'zucker'): M('loeffel_'+n_, (5.3, 1.9, .05, .22), 24, anim='still', px=1500)(lambda J, w=n_: _loeffel(w))

@M('kran', (6.6, 7.0, 1.05, 3.05), 6, anim='still', px=1300)
def _(J):
    B = empty(None); B.rotation_euler = (0, 0, rad(-10)); O_ = _c('ffb21e', .2, 1); K = _c('23263a', .5, .3); G = _c('9fd8ff', .08, 1, emit=.15); S_ = _c('c9cedb', .2, .8, metal=.6); R_ = _c('ec3b36', .2, 1); W_ = _c('fff4e4', .3, .8)
    for y in (-.85, .85):
        box((3.5, .55, .78), K, B, (0, y, .40), bev=.36); [cyl(.26, .60, S_, B, (x, y, .40), (rad(90), 0, 0), bev=.03) for x in (-1.25, -.62, 0, .62, 1.25)]; [cyl(.10, .64, R_, B, (x, y, .40), (rad(90), 0, 0), bev=.02) for x in (-1.25, -.62, 0, .62, 1.25)]
    box((2.4, 1.3, .3), K, B, (0, 0, .85), bev=.06); cyl(.62, .3, S_, B, (0, 0, 1.05))
    box((2.7, 1.55, .95), O_, B, (-.35, 0, 1.62), bev=.16); [box((.62, 1.62, .34), _c('3a3f5c', .45, .4), B, (-1.62, 0, z), bev=.07) for z in (1.32, 1.68, 2.04)]; box((2.0, .06, .13), W_, B, (-.2, -.79, 1.48), bev=.02)
    box((.95, .72, 1.15), O_, B, (.92, -.50, 1.92), bev=.13); box((.66, .10, .62), G, B, (.92, -.85, 2.08), bev=.06); box((.10, .50, .62), G, B, (1.40, -.50, 2.08), bev=.05); sph(.10, _c('ff8a1e', .15, 1, emit=1.3), B, (.7, -.50, 2.56), (1, 1, 1.1))
    a, b = Vector((.55, .15, 1.85)), Vector((3.55, .15, 6.05)); d = (b-a).normalized(); n = Vector((-d.z, 0, d.x)); N = 9      # Gittermast
    q = lambda t, s, y: tuple(a+(b-a)*t+n*s*(.30*(1-.55*abs(2*t-.9))+.05)+Vector((0, y, 0)))
    st = lambda p1, p2, r, m: tube([p1, tuple((Vector(p1)+Vector(p2))/2), p2], r, m, B)
    for s in (-1, 1):
        for y in (-.24, .24): [st(q(i/N, s, y), q((i+1)/N, s, y), .055, R_) for i in range(N)]
    for i in range(N):
        for y in (-.24, .24): st(q(i/N, -1 if i % 2 else 1, y), q((i+1)/N, 1 if i % 2 else -1, y), .034, W_)
        st(q(i/N, 1, -.24), q(i/N, 1, .24), .034, W_)
    cyl(.24, .5, S_, B, tuple(b+Vector((.02, 0, .02))), (rad(90), 0, 0), bev=.05); cyl(.10, .56, R_, B, tuple(b+Vector((.02, 0, .02))), (rad(90), 0, 0), bev=.03)
    [tube([(-.9, .15, 3.0), (1.3, y/2+.08, 4.62), tuple(b+Vector((-.1, y-.15, .15)))], .022, _c('e8ecf6', .3, .5), B) for y in (-.05, .35)]; tube([(-1.2, .15, 2.1), (-1.05, .15, 2.6), (-.9, .15, 3.0)], .07, O_, B)

def _presse(teil):
    B = empty(None); O_ = _c('ffb21e', .2, 1); K = _c('23263a', .45, .4); S_ = _c('d5dae8', .13, 1, metal=.8); T_ = _c('3a78d8', .22, 1)
    if teil == 'stempel':
        cyl(.34, 3.0, S_, B, (0, 0, 2.05), bev=.02); box((2.5, 1.5, .34), T_, B, (0, 0, .42), bev=.08); box((2.7, 1.6, .22), S_, B, (0, 0, .14), bev=.04)
        for i in range(7): o = box((.17, .04, .40), K if i % 2 else O_, B, (-1.02+i*.34, -.755, .42), (0, rad(24), 0), bev=.01)
    else:
        box((4.2, 1.9, .55), T_, B, (0, 0, -2.45), bev=.12); box((2.9, 1.6, .22), S_, B, (0, 0, -2.08), bev=.04); [cyl(.22, 4.4, S_, B, (s*1.72, .2, 0), bev=.02) for s in (-1, 1)]; [cyl(.32, .22, O_, B, (s*1.72, .2, z), bev=.05) for s in (-1, 1) for z in (-2.08, 1.95)]
        box((4.3, 1.7, .85), T_, B, (0, 0, 2.45), bev=.16); cyl(.56, .7, O_, B, (0, 0, 2.0), bev=.06)
        for i in range(12): box((.16, .04, .30), K if i % 2 else O_, B, (-1.87+i*.34, -.86, 2.45), (0, rad(24), 0), bev=.01)
        for i in range(12): box((.16, .04, .26), K if i % 2 else O_, B, (-1.87+i*.34, -.96, -2.45), (0, rad(24), 0), bev=.01)
_PR = (4.8, 6.2, 0, .1)
M('presse_gestell', _PR, 8, anim='still', px=1200)(lambda J: _presse('gestell'))
M('presse_stempel', (4.8, 6.2, 0, 1.2), 8, anim='still', px=1200)(lambda J: _presse('stempel'))

@M('stadtinsel', (7.4, 5.3, 0, .42), 27, anim='spin', px=1150, frames=48)
def _(J):
    R = _rn.Random(11); G_ = _c('63b85a', .7, .1, bump=.2, bscale=9); cyl(3.4, .34, G_, None, (0, 0, -.17), bev=.10, v=96); lathe([(3.36, -.30), (3.1, -.62), (2.3, -1.0), (1.2, -1.28), (0, -1.4)], _c('8a5a3c', .8, .05, bump=.4, bscale=4), None, (0, 0, 0), 1)
    W_ = _c('3f9df0', .08, 1); [tube([(-3.25, -1.0, .0), (-1.6, -.75, .0), (0, -1.55, .0), (1.5, -1.15, .0), (3.3, -1.02, .0)], .19, W_)]; A_ = _c('565b74', .7, .1)
    [box((.16, 6.0 if abs(x) < 1 else 4.6, .03), A_, None, (x, 0, .02), bev=.005) for x in (-1.7, -.55, .6, 1.75)]; [box((5.9 if abs(y) < 1 else 5.0, .16, .03), A_, None, (0, y, .025), bev=.005) for y in (-.25, .85, 1.9)]
    F_ = [_c(h, .35, .7) for h in ('3f6fd8', 'ff7a3a', 'f4efe6', 'ffc53a', 'e8524a', '58c0c8', '9a72e0')]; L_ = _c('ffe9a0', .3, .3, emit=.7); D_ = _c('d8503a', .5, .3)
    for x in (-2.5, -1.13, .03, 1.18, 2.45):
        for y in (-2.2, -.68+0, .30, 1.38, 2.35):
            if math.hypot(x, y) > 2.95 or y == -.68: continue
            z = (2.1-.50*math.hypot(x, y-.4))*R.uniform(.75, 1.25)
            if z < .75:      # Haeuschen
                for dx in (-.24, .24): s = R.uniform(.32, .40); box((s, s, .34), R.choice(F_), None, (x+dx, y, .19), bev=.03); cone(s*.80, .02, .28, D_, None, (x+dx, y, .49)).rotation_euler = (0, 0, rad(45))
                continue
            w = R.uniform(.55, .72); m = R.choice(F_); box((w, w, z), m, None, (x, y, z/2+.02), bev=.04); box((w*.6, w*.6, .14), m, None, (x, y, z+.08), bev=.02)
            for k in range(int(z/.26)):
                for j in (-1, 0, 1):
                    if R.random() < .8: [box(dm, L_, None, (x+px_, y+py_, .22+k*.26), bev=0) for dm, px_, py_ in (((w*.18, .02, .13), j*w*.28, -w/2), ((w*.18, .02, .13), j*w*.28, w/2), ((.02, w*.18, .13), -w/2, j*w*.28), ((.02, w*.18, .13), w/2, j*w*.28))]
    for x, y in ((-2.45, -1.55), (-1.15, -2.72), (1.15, -2.72), (2.45, -1.6), (.0, -2.9), (-2.75, .75), (2.8, .8), (.62, -1.95), (-.58, -2.1), (-1.8, 2.45), (1.8, 2.45), (.62, 2.75), (-.6, 2.75)): s = R.uniform(.30, .40); box((s, s, .34), R.choice(F_), None, (x, y, .19), bev=.03); cone(s*.80, .02, .28, D_, None, (x, y, .49)).rotation_euler = (0, 0, rad(45))
    for _i in range(34):
        w = R.uniform(0, 6.28); d = R.uniform(2.75, 3.2); x, y = d*cs(w), d*sn(w)
        if abs(y+1.05) < .35: continue
        cyl(.035, .16, _c('6a4226'), None, (x, y, .08), bev=0); sph(.15, _c('3f9a4a', .7, .1), None, (x, y, .28), (1, 1, 1.25), seg=20)

@M('kaffeetasse', (4.6, 3.6, .12, -.05), 24, anim='still', px=1300)
def _(J):
    W_ = _c('fbf7f0', .15, 1); Y_ = _c('ffc62e', .2, 1); lathe([(0, -1.28), (.9, -1.28), (1.6, -1.20), (2.05, -1.0), (2.02, -.95), (1.5, -1.10), (0, -1.14)], Y_, None, (0, 0, 0), 1)
    lathe([(0, -1.10), (.62, -1.10), (.74, -1.0), (1.05, -.55), (1.25, .15), (1.32, .95), (1.25, .95), (1.16, .2), (.9, -.6), (0, -.8)], W_, None, (0, 0, 0), 1); cyl(1.24, .05, _c('5a3018', .12, 1), None, (0, 0, .62), bev=0); torus(1.05, .03, _c('8a5430', .3, .8), None, (0, 0, .65)); torus(1.285, .045, Y_, None, (0, 0, .95))
    torus(.52, .13, W_, None, (1.55, 0, .02), (rad(90), 0, 0), (1, 1.1, 1))
    pts = []
    for i in range(10): a = math.pi/2+i*math.pi/5; r = .40 if i % 2 == 0 else .19; pts.append((r*cs(a), r*sn(a)))
    outline(pts, .10, Y_, None, (0, -1.27, .02), .035, (rad(-14), 0, 0))
@M('zuckerwuerfel', (2.3, 2.3, 0, 0), 18, anim='sway', px=560, amp=9, frames=60)
def _(J): box((1.35, 1.35, 1.35), _c('ffffff', .5, .25, bump=.55, bscale=26, sss=.1), None, (0, 0, 0), (0, 0, rad(32)), bev=.13)
