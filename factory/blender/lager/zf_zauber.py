"""Die Sonne wird weggezaubert: Zaubertuch, Laser-Messanlage (Schwerkraftwellen) von oben, Zielbogen, Siegerpodest mit zwei ersten Plaetzen, Gelehrter um 1690 (29.12.2026, Short sonne-820-3d)"""
ROLLEN['newton'] = dict(skin='hell', hair='7a5638', style='allonge', top='8a2f3e', leg='3b2f3a', shoe='241c1c', out='anzug', tie='fff6e6', schal='fff6e6', h=1.10)     # Gelehrter um 1690 (allgemeine Figur, kein Portraet)
@M('zaubertuch', (4.6, 4.8, 0, .1), 8, anim='still_an', frames=40, step=2, px=900)
def _(J):     # Bild 0 schwebt, 14 liegt ueber einer Kugel (Radius 1), 22-38 faellt leer zusammen
    import numpy as np; n, m = 180, 44; S_ = 2.75; K_ = _c('6a35d8', .55, .3); G_ = mat('ffd23e', .4, emit=.35); G_.node_tree.nodes['Principled BSDF'].inputs['Metallic'].default_value = .1; W_ = _c('ffcf3a', .35, .6)
    def pt(s, a, u):
        q = min(1, u/.36); q = q*q*(3-2*q); c = 0 if u < .56 else min(1, (u-.56)/.40); c = c*c*(3-2*c); th = min(s, 1.70)/1.03; L = max(0, s-1.70)
        rh = 1.05*sn(min(th, 1.62)); zh = 1.05*cs(min(th, 1.62))-L; fo = min(1, max(0, (s-1.0)/1.4)); rh *= 1+fo*(.13*sn(9*a+.6)+.05*sn(17*a+2))*1.0; zh += .06*fo*sn(5*a+1)
        rf = s*.80; zf = 1.75+.16*sn(3*a+s*2+u*9)*s/2.7-.10*s; r_, z = rf+(rh-rf)*q, zf+(zh-zf)*q
        r_ *= 1-c*(.62-.30*s/S_)*(1-.0*c); r_ *= 1+.55*c*fo*sn(7*a+1); z = z*(1-.45*c)-1.15*c-.25*c*(1-s/S_); return r_*cs(a), r_*sn(a), z
    def netz(ss_, mt, lift=0., aa=None):
        A_ = aa or [2*math.pi*i/n for i in range(n)]; me = bpy.data.meshes.new('t'); k = len(A_); ge = aa is None; me.from_pydata([(0, 0, 0)]*(len(ss_)*k), [], [(j*k+i, j*k+(i+1) % k, (j+1)*k+(i+1) % k, (j+1)*k+i) for j in range(len(ss_)-1) for i in range(k if ge else k-1)]); o = bpy.data.objects.new('t', me); C.objects.link(o); fin(o, mt, None); q = o.modifiers.new('s', 'SOLIDIFY'); q.thickness = .035+lift; q.offset = 0; return o, ss_, A_
    T = [netz([S_*j/m for j in range(m+1)], K_), netz([S_-.16, S_-.08, S_], W_, .03)]
    ST = []      # aufgenaehte Sterne, folgen dem Tuch
    for j, (s0, k0) in enumerate(((.55, 4), (1.15, 7), (1.85, 9), (2.35, 11))):
        for i in range(k0): ST.append((s0, 2*math.pi*(i+.5*(j % 2))/k0+.2, .13 if j % 2 else .17))
    me = bpy.data.meshes.new('st'); F_ = [[j*11]+[j*11+1+i, j*11+1+(i+1) % 10] for j in range(len(ST)) for i in range(10)]; me.from_pydata([(0, 0, 0)]*(11*len(ST)), [], F_); so = bpy.data.objects.new('st', me); C.objects.link(so); fin(so, G_, None, smooth=False)
    def f(u):
        for o, s_, A_ in T: o.data.vertices.foreach_set('co', np.array([pt(s, a, u) for s in s_ for a in A_], np.float32).ravel()); o.data.update()
        V_ = []
        for s, a, r_ in ST:
            P_ = [(0, 0)]+[(r_*(1 if i % 2 == 0 else .45)*sn(i*math.pi/5), r_*(1 if i % 2 == 0 else .45)*cs(i*math.pi/5)) for i in range(10)]
            p, q, w_ = Vector(pt(s, a, u)), Vector(pt(s+.02, a, u)), Vector(pt(s, a+.02, u)); N_ = (w_-p).cross(q-p); N_ = N_.normalized()*.045 if N_.length > 1e-9 else Vector((0, 0, .045)); N_ = N_ if N_.dot(p-Vector((0, 0, p.z-.6))) > 0 else -N_
            V_ += [tuple(Vector(pt(max(.02, s-dy), a+dx/max(.35, s*.75), u))+N_) for dx, dy in P_]
        so.data.vertices.foreach_set('co', np.array(V_, np.float32).ravel()); so.data.update()
    return f
@M('messanlage', (6.6, 4.5, 0, .1), 34, anim='still', px=1300)
def _(J):     # zwei lange, rechtwinklige Roehren mit Endstationen auf einer Steppeninsel
    from random import Random; R_ = Random(3); G_ = _c('c9a86a', .9, .02, bump=.5, bscale=7); E_ = _c('8a6238', .9, .02, bump=.7, bscale=6); W_ = _c('eef1f8', .35, .6); B_ = _c('3f7fe0', .3, .8); D_ = _c('2b2f45', .4, .6); O_ = _c('ff8a3a', .35, .7)
    _noisy(cyl(3.05, .34, G_, None, (0, 0, -.18), bev=.08, v=120), .05, 2.0, 2); _noisy(cone(1.6, 2.9, .9, E_, None, (0, 0, -.78)), .16, 1.8, 5)
    e = empty(None, (0, -1.55, .02)); e.rotation_euler = (0, 0, rad(45))      # Ecke vorn, Arme nach hinten links und rechts
    for r9, L, d in (((0, rad(90), 0), 3.0, (1, 0)), ((rad(90), 0, 0), 3.0, (0, 1))):
        cyl(.13, L, W_, e, (d[0]*L/2, d[1]*L/2, .12), r9, bev=.01); [torus(.135, .022, B_, e, (d[0]*(.5+.4*i), d[1]*(.5+.4*i), .12), r9) for i in range(6)]; box((.52, .52, .36), W_, e, (d[0]*L, d[1]*L, .20), bev=.05); box((.58, .58, .07), B_, e, (d[0]*L, d[1]*L, .40), bev=.03); box((.16 if d[0] else L, L if d[0] else .16, .01), _c('8d8f98', .8), e, (d[0]*L/2, d[1]*L/2, .0), bev=0) if 0 else None
    box((.95, .95, .50), W_, e, (0, 0, .25), bev=.06); box((1.03, 1.03, .09), B_, e, (0, 0, .53), bev=.03); box((.50, .50, .26), W_, e, (0, 0, .68), bev=.05); box((.56, .56, .06), O_, e, (0, 0, .83), bev=.02); [box((.20, .03, .16), D_, e, (x, -.485, .26), bev=.01) for x in (-.27, 0, .27)]; [box((.03, .20, .16), D_, e, (-.485, x, .26), bev=.01) for x in (-.27, 0, .27)]
    for i in range(34):
        a, d = R_.uniform(0, 6.28), R_.uniform(1.0, 2.8); x, y = d*cs(a), d*sn(a)
        if abs(abs(x)-(y+1.55)) < .5 or (abs(x) < .8 and y < -.8): continue
        _noisy(sph(R_.uniform(.07, .15), _c('6f9a4a' if i % 3 else 'a88a4a', .85, .05), None, (x, y, .05), (1.2, 1.2, .8), seg=20), .04, 5, i)
@M('zielbogen', (5.2, 4.6, 0, 0), 6, anim='still', px=1100)
def _(J):     # Zielbogen, Tafel leer (Text im Code)
    R_ = _c('e8383a', .25, .9); W_ = _c('fbf8f0', .35, .6); K_ = _c('1f1d30', .35, .6); G_ = _c('ffc62e', .25, .9)
    for s in (-1, 1):
        cyl(.20, 3.6, R_, None, (s*2.05, 0, -.30), bev=.04); [torus(.205, .05, W_, None, (s*2.05, 0, -1.7+.62*i), scale=(1, 1, 1.8)) for i in range(5)]; cyl(.46, .24, K_, None, (s*2.05, 0, -2.05), bev=.07); sph(.27, G_, None, (s*2.05, 0, 1.66))
    box((4.3, .26, .98), R_, None, (0, -.05, 1.02), bev=.12); box((4.02, .10, .72), W_, None, (0, -.17, 1.02), bev=.06)
    for i in range(20):
        for j in range(2): box((.205, .06, .205), K_ if (i+j) % 2 else W_, None, (-1.95+.205*i, -.06, .42-.205*j), bev=.004)
@M('podest_zwei', (5.0, 2.7, 0, 0), 10, anim='still', px=1000)
def _(J):     # Siegerpodest: zwei gleich hohe Stufen, Zahlen im Code
    R_ = _c('4a63e0', .3, .8); G_ = _c('ffc62e', .22, .9); W_ = _c('fbf8f0', .35, .6)
    for s in (-1, 1): box((1.98, 1.3, 1.5), R_, None, (s*1.0, 0, -.25), bev=.09); box((2.02, 1.36, .20), G_, None, (s*1.0, 0, .55), bev=.06); cyl(.46, .06, W_, None, (s*1.0, -.67, -.30), (rad(90), 0, 0), bev=.02); torus(.46, .05, G_, None, (s*1.0, -.68, -.30), (rad(90), 0, 0))
    box((4.4, 1.6, .18), _c('2b2f52', .4, .6), None, (0, 0, -1.05), bev=.05)
