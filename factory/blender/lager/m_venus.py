"""Venus-Landung (23.12.2026, Short venus-landung): genaue Venera-Sonde, Plattenboden, Wolkenmeer, Backofen, schmelzender Bleisoldat, zerdrueckte Dose,
Finger mit Nagel, schwerer Mann, Liegestuhl, Kokosdrink, Saeuretropfen, Regenmantel, Atemmaske, Ballonhaus (innen + Huelle), Rennwagen."""
def _vnsonde():
    """Venera 13 (vereinfacht): Landering mit Zaehnen, Druckkugel, Bremsscheibe, Wendelantenne, Kameras als Augen, Bohrarm. Gibt die Leuchtstoffe zurueck."""
    F = _farben(); E_ = _c('dcd6c4', .32, .7, metal=.25); G = F['G']; D = F['D']; O = F['O']
    torus(.92, .15, G, None, (0, 0, -1.30)); torus(.92, .05, O, None, (0, 0, -1.13))
    for i in range(20): a = 2*math.pi*i/20; box((.05, .20, .24), D, None, (1.02*cs(a), 1.02*sn(a), -1.40), (0, 0, a+math.pi/2), bev=.01)
    for i in range(12): a = 2*math.pi*(i+.5)/12; tube([(cs(a)*.52, sn(a)*.52, -.62), (cs(a)*.74, sn(a)*.74, -.95), (cs(a)*.90, sn(a)*.90, -1.24)], .032, G)
    sph(.70, E_, None, (0, 0, -.30), seg=72); torus(.705, .05, D, None, (0, 0, -.30)); torus(.50, .03, G, None, (0, 0, .20)); torus(.50, .03, G, None, (0, 0, -.80))
    cyl(.36, .62, E_, None, (0, 0, .58)); torus(.37, .03, D, None, (0, 0, .36)); [tube([(cs(a)*.36, sn(a)*.36, .45), (cs(a)*.62, sn(a)*.62, .72), (cs(a)*.88, sn(a)*.88, .86)], .026, G) for a in [i*math.pi/4+.2 for i in range(8)]]
    cyl(1.08, .07, G, None, (0, 0, .92), bev=.03); torus(1.08, .055, O, None, (0, 0, .92)); [box((.98, .035, .03), D, None, (cs(a)*.55, sn(a)*.55, .965), (0, 0, a), bev=.005) for a in [i*math.pi/4 for i in range(8)]]
    cyl(.20, .34, D, None, (0, 0, 1.12)); W_ = [(.13*cs(q), .13*sn(q), 1.30+.034*q) for q in [i*math.pi/3 for i in range(31)]]; tube(W_, .022, F['go']); cyl(.03, 1.05, G, None, (0, 0, 1.80)); sph(.055, O, None, (0, 0, 2.36))
    L = []
    for s in (-1, 1):
        r_ = (rad(90), 0, rad(-s*30)); cyl(.17, .20, D, None, (s*.34, -.60, -.26), r_, bev=.03); torus(.17, .03, G, None, (s*.375, -.685, -.26), r_); b = _c('48c8ff', .08, 1, emit=1.0); L.append(b); sph(.125, b, None, (s*.375, -.70, -.26), (1, .45, 1), (0, 0, rad(-s*30))); sph(.03, _c('ffffff', .2, .5, emit=1), None, (s*.375-.04, -.765, -.21))
        q = _c('fff2b8', .1, 1, emit=2.2); L.append(q); cyl(.085, .10, D, None, (s*.62, -.42, -.02), (rad(90), 0, rad(-s*50))); cyl(.068, .03, q, None, (s*.665, -.465, -.02), (rad(90), 0, rad(-s*50)))
    tube([(.55, -.40, -.62), (.95, -.62, -.70), (1.24, -.78, -1.05), (1.26, -.80, -1.42)], .035, O); cyl(.07, .16, D, None, (1.26, -.80, -1.42)); cyl(.12, .42, _c('b7bccb', .35, .5), None, (-.60, -.42, -.72), (0, rad(20), 0)); box((.22, .03, .13), F['R'], None, (0, -.70, -.02), (rad(-22), 0, 0), bev=.015)
    return L
@M('venera13', (3.3, 4.2, .1, .45), 9, amp=16, px=940)
def _(J): _vnsonde()
@M('venera13_licht', (3.3, 4.2, .1, .45), 9, anim='still_an', px=940, frames=2)
def _(J):     # steht still; Bild 0 = Lichter an, Bild 1 = aus
    L = _vnsonde(); S0 = [m.node_tree.nodes['Principled BSDF'].inputs for m in L]; an0 = [i['Emission Strength'].default_value for i in S0]; c0 = [tuple(i['Base Color'].default_value) for i in S0]
    def f(u):
        for i, e, c in zip(S0, an0, c0): i['Emission Strength'].default_value = e if u < .4 else 0; i['Base Color'].default_value = c if u < .4 else srgb('23283c')
    return f
@M('venusboden', (5.4, 4.2, 0, -1.6), 11, anim='still', px=1500)
def _(J):     # flache, rissige Basaltplatten bis zum Horizont (nach den Venera-Bildern), fuellt das Bild wie moonfloor
    import numpy as np; from random import Random; R_ = Random(4); RR = 7.0; nx, nt = 900, 900; X = np.linspace(-.44, .44, nx); T_ = np.linspace(-.12, 1.05, nt); V_ = []
    def ho(v):
        q = v*7.5+Vector((3.1, 1.7, 0)); q += .30*noise.noise_vector(v*9); d, p = noise.voronoi(q); k = d[1]-d[0]; zel = noise.cell(p[0]*3.3+Vector((7, 1, 2))); q2 = q*2.6; d2, p2 = noise.voronoi(q2); k2 = d2[1]-d2[0]
        return .07*zel*min(1, k/.10)-.05*max(0, 1-k/.07)-.016*max(0, 1-k2/.06)*(zel > .35)+.05*noise.noise(v*3)+.008*noise.noise(v*40)
    for t in T_:
        for x in X: q = (1-x*x)**.5; d = Vector((x, -sn(t)*q, cs(t)*q)); r = RR+ho(d); V_.append((d.x*r, d.y*r, d.z*r))
    I = np.arange(nx*nt).reshape(nt, nx); f = np.stack([I[:-1, :-1], I[1:, :-1], I[1:, 1:], I[:-1, 1:]], -1).reshape(-1, 4); me = bpy.data.meshes.new('b'); me.from_pydata(V_, [], f.tolist()); o = bpy.data.objects.new('b', me); C.objects.link(o); fin(o, _c('b06a2c', .85, .10, bump=.45, bscale=22), None, (0, 0, -RR))
    K_ = [_c(c, .8, .1, bump=.4, bscale=14) for c in ('9a5a26', '84491f', 'bd7a3a')]
    for i in range(120):
        x, t = R_.uniform(-.40, .40), R_.uniform(.02, .60); q = (1-x*x)**.5; d = Vector((x, -sn(t)*q, cs(t)*q)); r_ = R_.choice((.02, .03, .04, .06))*(1+t); p = d*(RR+ho(d)+r_*.2)-Vector((0, 0, RR)); bpy.ops.mesh.primitive_ico_sphere_add(radius=r_, subdivisions=1); fin(bpy.context.object, K_[i % 3], None, tuple(p), (R_.random()*3, R_.random()*3, 0), (1.4, 1.1, .55), bev=r_*.15, smooth=False)
@M('wolkenmeer', (5.4, 2.3, 0, -.35), 8, anim='still', px=1500)
def _(J):     # dichte gelbliche Wolkendecke, fuellt die ganze Breite; mehrere uebereinander versetzt zeichnen
    from random import Random; R_ = Random(11); W_ = [_c(c, .9, .02, sss=.10) for c in ('fff0c4', 'ffe6ac', 'fff6da')]
    for i in range(150):
        x = R_.uniform(-3.2, 3.2); y = R_.uniform(-1.2, 1.4); r = R_.uniform(.22, .46); z = .16+.24*noise.noise(Vector((x*.9, y*.5, 2)))-.25*max(0, -y)-r*.55+R_.uniform(0, .10); sph(r, W_[i % 3], None, (x, y, z), (1.1, 1, .88), seg=32)
    box((7, 1.6, 2.2), W_[1], None, (0, -.55, -1.55), bev=.3)
@M('kuechenofen', (3.1, 3.5, .05, .02), 7, anim='still', px=820, yaw=-14)
def _(J):
    W_ = _c('f1ede4', .3, .8); D = _c('2b2f45', .3, .8); G = _c('c9cedb', .25, .8, metal=.6); box((2.2, 1.6, 2.6), W_, None, (0, 0, 0), bev=.10); box((2.26, 1.66, .10), D, None, (0, 0, 1.32), bev=.03); box((2.0, .06, .42), D, None, (0, -.80, 1.02), bev=.03); box((.62, .04, .24), _c('16202c', .2, 1), None, (0, -.835, 1.02), bev=.02)
    for x in (-.78, -.50, .50, .78): cyl(.10, .10, _c('ff7a26', .3, .8), None, (x, -.87, 1.02), (rad(90), 0, 0)); box((.022, .03, .10), W_, None, (x, -.93, 1.05), bev=.004)
    box((1.96, .10, 1.72), D, None, (0, -.82, -.12), bev=.06); box((1.52, .06, 1.08), mat('ffa030', .2, coat=1, emit=1.7), None, (0, -.87, -.20), bev=.06); [box((1.50, .03, .03), _c('5a3018', .5), None, (0, -.91, z), bev=.005) for z in (-.42, -.02)]; tube([(-.72, -.86, .56), (-.70, -1.02, .56), (0, -1.03, .56), (.70, -1.02, .56), (.72, -.86, .56)], .045, G)
    lathe([(0, -.12), (.30, -.12), (.40, .05), (.38, .08), (.26, -.05), (0, -.05)], _c('e8453f', .4, .6), None, (0, -.92, -.36), sy=.25); sph(.30, _c('e0a050', .6, .3, bump=.3), None, (0, -.92, -.26), (1, .25, .62)); box((2.0, .05, .24), D, None, (0, -.79, -1.14), bev=.02)
def _vnbacken(muster=lambda o: True):
    """alle Netze mit Modifikatoren in Weltkoordinaten ablegen -> Liste (objekt, koordinaten), Eltern geloest"""
    import numpy as np; bpy.context.view_layer.update(); dg = bpy.context.evaluated_depsgraph_get(); L = []
    for o in [o for o in C.objects if o.type in ('MESH', 'CURVE')]:
        me = bpy.data.meshes.new_from_object(o.evaluated_get(dg)); me.transform(o.matrix_world); q = bpy.data.objects.new('x', me); C.objects.link(q); q.parent = ROOT; n = len(me.vertices); co = np.empty(n*3); me.vertices.foreach_get('co', co); me.polygons.foreach_set('use_smooth', [True]*len(me.polygons)); L.append((q, co.reshape(-1, 3).copy())); bpy.data.objects.remove(o)
    return L
def _vnsetz(q, co): q.data.vertices.foreach_set('co', co.ravel()); q.data.update()
@M('bleisoldat', (3.4, 3.5, 0, .20), 8, anim='still_an', px=760, frames=39)
def _(J):     # Spielzeugsoldat aus Blei; Bild 0 steht, Bild 38 ist eine Pfuetze
    import numpy as np; P_ = mat('a3abbd', .26, metal=.30, coat=.8); Q_ = mat('7f879b', .30, metal=.30, coat=.7); H_ = mat('c3cad8', .24, metal=.30, coat=.8)
    cyl(.72, .14, Q_, None, (0, 0, -1.28), bev=.04); [(cyl(.15, .72, Q_, None, (s*.19, 0, -.86)), sph(.18, Q_, None, (s*.19, -.08, -1.16), (1, 1.5, .6))) for s in (-1, 1)]; lathe([(0, -.55), (.44, -.55), (.36, -.2), (.34, .1), (.40, .34), (.20, .48), (0, .5)], P_, None); box((.80, .62, .10), Q_, None, (0, 0, -.14), bev=.02); box((.14, .06, .12), H_, None, (0, -.32, -.14), bev=.01)
    [tube([(s*.30-s*.22, -.33, .36), (0, -.36, .10), (-s*.20, -.33, -.10)], .035, H_) for s in (-1, 1)]; sph(.30, H_, None, (0, -.02, .74)); [sph(.035, _c('20242f', .3), None, (s*.11, -.305, .77)) for s in (-1, 1)]; sph(.045, H_, None, (0, -.33, .70)); lathe([(0, .86), (.32, .84), (.36, 1.05), (.35, 1.40), (.24, 1.62), (0, 1.68)], Q_, None); tube([(-.24, -.24, .90), (0, -.34, .62), (.24, -.24, .90)], .02, Q_); [sph(.13, H_, None, (s*.40, 0, .30), (1.1, 1, .7)) for s in (-1, 1)]
    tube([(-.42, 0, .26), (-.52, -.05, -.05), (-.46, -.12, -.34)], .10, P_); tube([(.42, 0, .26), (.56, -.10, .0), (.44, -.36, .02)], .10, P_); cyl(.035, 1.9, Q_, None, (.42, -.42, .32)); box((.10, .14, .55), Q_, None, (.42, -.42, -.45), bev=.02); cone(.03, .0, .30, H_, None, (.42, -.42, 1.42))
    B = _vnbacken(); pf = sph(1, P_, None, (0, 0, -1.33), seg=64); z0, H0 = -1.35, 3.05; pco = np.array([v.co[:] for v in pf.data.vertices]); win = np.arctan2(pco[:, 1], pco[:, 0]); rand = 1+.13*np.sin(3*win+.6)+.08*np.sin(5*win)
    def f(u):
        m = min(1, max(0, (u-.03)/.92)); m = m*m*(3-2*m)
        for q, co in B:
            h = (co[:, 2]-z0)/H0; c = co.copy(); sack = 1-.985*m**1.25*(1-.10*h); br = 1+m*(1.5*(1-h)**2+.35*np.sin(math.pi*h)); c[:, 0] = co[:, 0]*br+m*(1-m)*2.2*h**2*.8+.10*m*np.sin(h*9+co[:, 1]*3); c[:, 1] = co[:, 1]*(1+m*.9*(1-h)); c[:, 2] = z0+(co[:, 2]-z0)*sack; _vnsetz(q, c)
        r = .30+1.20*m; c = pco.copy(); c[:, 0] *= r*rand; c[:, 1] *= r*rand*.9; c[:, 2] *= .02+.085*m; _vnsetz(pf, c)
    return f
@M('dose', (2.1, 2.7, 0, 0), 8, anim='still_an', px=620, frames=30)
def _(J):     # Getraenkedose; Bild 0 heil, Bild 29 vom Luftdruck zerquetscht
    import numpy as np; A_ = mat('d5dae6', .22, metal=.8, coat=.5); O_ = _c('ff5a2a', .25, 1, metal=.2); n = 160; v = []; fa = []; zs = np.linspace(-1.02, 1.02, 90)
    for z in zs: r = .62-.10*max(0, (abs(z)-.86)/.16)**1.5; v += [(r*cs(2*math.pi*k/n), r*sn(2*math.pi*k/n), z) for k in range(n)]
    for i in range(89): fa += [(i*n+k, i*n+(k+1) % n, (i+1)*n+(k+1) % n, (i+1)*n+k) for k in range(n)]
    me = bpy.data.meshes.new('d'); me.from_pydata(v, [], fa); o = bpy.data.objects.new('d', me); C.objects.link(o); fin(o, O_); co = np.array(v); D_ = [cyl(.55, .05, A_, None, (0, 0, s*1.02), bev=.02) for s in (-1, 1)]; torus(.53, .03, A_, D_[1], (0, 0, .03)); torus(.10, .02, A_, D_[1], (0, -.12, .04), scale=(1, 1.5, 1))
    a = np.arctan2(co[:, 1], co[:, 0]); z = co[:, 2]; N_ = np.array([noise.noise(Vector((cs(q)*1.6, sn(q)*1.6, w*1.9))) for q, w in zip(a, z)]); Kn = np.abs(np.array([noise.noise(Vector((cs(q)*2.8+5, sn(q)*2.8, w*3.4))) for q, w in zip(a, z)]))
    def f(u):
        k = min(1, u/.93); k = 1-(1-k)**3; mitte = np.cos(z*math.pi/2.08)**.7; c = co.copy(); q = 1-k*mitte*(.46+.55*N_-.55*Kn); c[:, 0] = co[:, 0]*q+k*.16*np.sin(z*2.4); c[:, 1] = co[:, 1]*q; c[:, 2] = z*(1-.30*k); _vnsetz(o, c)
        for d, s in zip(D_, (-1, 1)): d.location = (k*.16*sn(s*2.45), 0, s*1.02*(1-.30*k)); d.rotation_euler = (0, rad(9*k*s), 0)
    return f
@M('finger', (5.4, 2.6, 0, .05), 52, anim='still', px=1500)
def _(J):     # Zeigefinger liegend, Spitze links, Nagel nach oben (Mitte des Nagels bei x = -1.35)
    H_ = mat('f3bd98', .55, coat=.12, sss=.15, bump=.10, bscale=30); N_ = mat('ffd9cf', .16, coat=1, sss=.05); R_ = _c('fff6ee', .25, .9)
    lathe([(0, -2.05), (.30, -1.99), (.52, -1.80), (.64, -1.45), (.68, -1.0), (.67, -.3), (.73, .15), (.70, .6), (.72, 1.6), (.80, 2.6), (.84, 3.6)], H_, None, sy=.86).rotation_euler = (0, rad(90), 0)
    n = sph(1, N_, None, (-1.34, 0, .47), (.60, .50, .19), (0, rad(-4), 0), seg=72); sph(1, H_, None, (-.80, 0, .40), (.26, .38, .185), seg=48); sph(1, R_, None, (-1.80, 0, .44), (.20, .38, .14), seg=48)
    [tube([(x, -.40, .50), (x+.03, 0, .665), (x, .40, .50)], .020, mat('dc9c78', .7, coat=0)) for x in (.02, .16, .30)]
@M('schwerer_mann', (2.5, 3.2, 0, .27), 5, anim='person', px=620)
def _(J):     # gemuetlicher, schwerer Mann mit Bauch und Schnauz, steht
    an = human(dict(ROLLEN['bauer'], out='hemd', hut=None, tie=None, top='d8453a', leg='34507a', shoe='4a3324', bart='schnauz', h=1.1), 'idle'); b = [o for o in C.objects if o.parent == ROOT and o.type == 'EMPTY'][0]; T_ = _c('d8453a', .62, .08, bump=.18, bscale=26); sph(.52, T_, b, (0, -.08, -.20), (1.02, .95, .92)); cyl(.50, .10, _c('3a2a20', .4, .5), b, (0, -.05, -.54), bev=.03).scale = (1, .90, 1); box((.16, .05, .13), _c('ffc62e', .25, .8, metal=.6), b, (0, -.51, -.54), bev=.02); [sph(.026, _c('fff6e8', .3), b, (0, -.585+.05*abs(z+.18)*2, z), (1, .5, 1)) for z in (-.34, -.18, -.02)]
    return an
@M('liegestuhl', (3.6, 2.9, 0, 0), 12, anim='still', px=860, yaw=34)
def _(J):
    H_ = _c('c98a48', .45, .5, bump=.12); A_ = _c('ff5a4a', .8, .05); B_ = _c('fff4dc', .8, .05)
    for y in (-.55, .55): tube([(-1.35, y, 1.05), (-.35, y, -.05), (.85, y, -1.05)], .055, H_).data.splines[0].bezier_points[1].handle_left_type = 'VECTOR'; tube([(1.35, y, -.15), (.2, y, -.52), (-1.0, y, -1.05)], .055, H_)
    [cyl(.05, 1.2, H_, None, p, (rad(90), 0, 0)) for p in ((-1.35, 0, 1.05), (1.35, 0, -.15), (.85, 0, -1.05), (-1.0, 0, -1.05))]; P_ = [(-1.35, 1.05), (-1.02, .45), (-.62, -.12), (-.15, -.46), (.35, -.46), (.85, -.30), (1.35, -.15)]
    for i in range(7): y = -.45+.15*i; q = tube([(x, y, z) for x, z in P_], .012, A_ if i % 2 == 0 else B_); q.data.bevel_depth = .076; q.scale = (1, 1, 1)
    sph(.24, B_, None, (-1.10, 0, .78), (.6, 1.7, .9), (0, rad(-30), 0))
@M('kokosdrink', (2.0, 2.6, 0, .2), 14, amp=12, px=560)
def _(J):
    K_ = _c('7a4a2a', .85, .05, bump=.8, bscale=16); W_ = _c('fffaf0', .5, .4); lathe([(0, -.80), (.35, -.74), (.62, -.45), (.70, -.05), (.62, .28), (.58, .30), (.60, .0), (0, -.1)], K_, None, sy=1); torus(.585, .05, W_, None, (0, 0, .28)); cyl(.56, .04, mat('ffe9a8', .15, coat=1), None, (0, 0, .20)); tube([(.15, 0, .1), (.32, -.05, .75), (.42, -.05, 1.05), (.75, -.05, 1.18)], .05, _c('ff4a5e', .3, .8))
    cyl(.022, 1.0, _c('d9a35c', .5), None, (-.30, -.05, .65), (0, rad(-16), 0)); q = empty(None, (-.44, -.05, 1.12)); q.rotation_euler = (0, rad(-16), 0); [cone(.46, .02, .22, _c('2fc4b2', .6, .2), q, (0, 0, 0), bev=0)]; [tube([(0, 0, .11), (.24*cs(a), .24*sn(a), .005), (.46*cs(a), .46*sn(a), -.105)], .014, _c('ffd23e', .5), q) for a in [i*math.pi/4 for i in range(8)]]; cyl(.26, .06, _c('ff9a2e', .4, .6), None, (.50, -.30, .38), (rad(70), 0, rad(20)))
@M('saeuretropfen', (1.7, 2.2, 0, .1), 4, amp=18, px=460)
def _(J):     # boeser kleiner Saeuretropfen
    S_ = mat('b8e02c', .10, coat=1, emit=.22); K = _c('1d2414', .1, 1); W_ = _c('ffffff', .2, .6); lathe([(0, 1.08), (.05, .98), (.16, .70), (.36, .32), (.56, -.02), (.64, -.32), (.56, -.62), (.34, -.80), (0, -.86)], S_, None, sy=1)
    for s in (-1, 1): sph(.13, W_, None, (s*.21, -.575, -.22), (1, .45, 1.1)); sph(.070, K, None, (s*.19, -.635, -.23), (1, .45, 1.1)); tube([(s*.36, -.56, -.01), (s*.22, -.62, -.07), (s*.07, -.64, -.15)], .032, K)
    outline([(-.20, -.42), (.20, -.42), (.14, -.55), (0, -.59), (-.14, -.55)], .05, K, None, (0, -.585, 0), .015, (rad(8), 0, 0)); [outline([(x-.05, -.425), (x+.05, -.425), (x, -.50)], .05, W_, None, (0, -.605, 0), .008, (rad(8), 0, 0)) for x in (-.11, 0, .11)]
@M('regenmantel', (2.8, 3.2, 0, 0), 5, amp=14, px=640)
def _(J):
    Y_ = _c('ffcf24', .22, .9); D_ = _c('e0a80c', .35, .6); K = _c('2b2f45', .3, .8); lathe([(0, -1.25), (.92, -1.25), (.88, -1.15), (.66, -.2), (.60, .40), (.40, .66), (.2, .72), (0, .72)], Y_, None, sy=.62); torus(.90, .045, D_, None, (0, 0, -1.22), scale=(1, .62, 1))
    for s in (-1, 1): tube([(s*.42, 0, .50), (s*.86, -.03, .10), (s*1.05, -.06, -.40)], .22, Y_); torus(.215, .05, D_, None, (s*1.05, -.06, -.42), (0, rad(-12*s), 0)); outline(rrect(.40, .34, .06), .07, D_, None, (s*.40, -.53, -.62), .02, (rad(-9), 0, rad(18*s)))
    capmesh(.52, lambda v: v.y < -.18 and (v.x/.36)**2+(v.z/.40)**2 < 1, Y_, None, (0, .04, .98), (1, .95, 1.05), thick=.06); sph(.44, _c('6a4a10', .8), None, (0, .10, .98)); torus(.37, .045, D_, None, (0, -.37, .98), (rad(90), 0, 0), (1, 1.08, 1)); box((.05, .05, 1.7), D_, None, (0, -.47, -.42), (rad(9), 0, 0), bev=.01); [cyl(.065, .06, K, None, (.10, -.435-.075*(.4-z), z), (rad(98), 0, 0)) for z in (.35, .0, -.35, -.70)]
@M('atemmaske', (3.5, 2.9, -.05, 0), 6, amp=14, px=640)
def _(J):     # Sauerstoffflasche mit Schlauch und Maske
    B_ = _c('2f8fff', .25, 1); W_ = _c('f4f1ea', .3, .8); G = _c('c9cedb', .25, .7, metal=.7); K = _c('2b2f45', .4, .5); lathe([(0, -1.15), (.40, -1.12), (.46, -1.0), (.46, .35), (.34, .62), (.14, .74), (0, .75)], B_, None, (.78, 0, 0), sy=1); [torus(.465, .045, W_, None, (.78, 0, z)) for z in (-.75, .10)]; cyl(.11, .22, G, None, (.78, 0, .84)); cyl(.20, .08, _c('e8453f', .3, .8), None, (.78, 0, 1.0), v=8)
    t_, _d = text('O2', .42, W_, None, (.78, -.475, -.32), .02); tube([(.68, -.1, .86), (.30, -.3, 1.15), (-.25, -.55, .95), (-.72, -.78, .62), (-.84, -.60, .24)], .065, K)
    q = empty(None, (-.72, -.05, .0)); lathe([(.50, -.30), (.54, -.24), (.46, -.02), (.30, .26), (.16, .36), (0, .38)], mat('8fe0ff', .06, coat=1, alpha=.62, emit=.12), q, sy=1.12); torus(.52, .075, W_, q, (0, 0, -.27), scale=(1, 1.12, 1)); cyl(.15, .20, K, q, (0, 0, .42)); q.rotation_euler = (rad(68), 0, rad(-14)); [tube([(-.72+s*.50, .10, .0), (-.72+s*.62, .45, .28), (-.72, .75, .40)], .04, _c('ff7a26', .6)) for s in (-1, 1)]
@M('ballonhaus', (4.2, 4.4, 0, -.05), 7, anim='still', px=1240)
def _(J):     # Wohnung im Ballon: Boden, Sofa, Lampe, Pflanze, Bild; davor kommt Oxi, darueber ballonhuelle
    H_ = _c('c98a48', .45, .5, bump=.12); T_ = _c('1fa8a0', .75, .1, bump=.2, bscale=30); T2 = _c('2fc4b8', .75, .1); W_ = _c('fff4dc', .6, .3); G_ = _c('3fae5a', .5, .4); cyl(1.72, .14, H_, None, (0, 0, -1.02), bev=.05); torus(1.72, .06, W_, None, (0, 0, -.99)); cyl(1.05, .03, _c('ff7a5a', .9, 0, bump=.4, bscale=40), None, (0, -.35, -.94), bev=.01); torus(.80, .03, W_, None, (0, -.35, -.925))
    s_ = empty(None, (-.52, .62, -.62)); box((1.55, .72, .36), T_, s_, (0, 0, 0), bev=.10); box((1.55, .26, .86), T_, s_, (0, .34, .30), bev=.12); [box((.26, .78, .60), T_, s_, (s*.80, -.02, .10), bev=.11) for s in (-1, 1)]; [box((.66, .62, .18), T2, s_, (s*.34, -.06, .24), bev=.08) for s in (-1, 1)]; box((.42, .16, .42), _c('ffc62e', .8, .1), s_, (-.48, .12, .50), (rad(-14), rad(12), 0), bev=.09)
    cyl(.22, .06, W_, None, (1.18, .70, -.92)); cyl(.03, 1.6, _c('c9cedb', .3, .6, metal=.6), None, (1.18, .70, -.15)); cone(.34, .18, .36, mat('ffd98a', .6, coat=.1, emit=1.3), None, (1.18, .70, .70))
    lathe([(0, -.22), (.17, -.22), (.23, .15), (.19, .17), (0, .13)], _c('e8653f', .6, .3), None, (.62, .85, -.73), sy=1); [tube([(.62, .85, -.60), (.62+.16*cs(a), .85+.1*sn(a), -.20), (.62+.40*cs(a), .85+.22*sn(a), .06+.12*sn(a*2))], .035, G_) for a in [i*2*math.pi/7 for i in range(7)]]; [sph(.17, G_, None, (.62+.42*cs(a), .85+.22*sn(a), .06+.12*sn(a*2)), (1.3, .5, .55), (0, rad(-30*cs(a)), 0)) for a in [i*2*math.pi/7 for i in range(7)]]
@M('ballonhuelle', (4.2, 4.4, 0, -.05), 7, anim='still', px=1240)
def _(J):     # durchsichtige Huelle mit goldenen Naehten, Ventil oben, Ring unten; genau passend auf ballonhaus
    sph(1.98, mat('eaf8ff', .03, coat=1, alpha=.10, emit=.35), None, (0, 0, .02), seg=96); N_ = mat('ffffff', .3, coat=.5, alpha=.55, emit=.35); go = _c('ffb52e', .25, .9, metal=.3, emit=.1); R_ = 1.985
    for a0 in (-math.pi/2, -math.pi/2-1.05, -math.pi/2+1.05): tube([(R_*cs(q)*cs(a0), R_*cs(q)*sn(a0), .02+R_*sn(q)) for q in [-math.pi/2+i*math.pi/12 for i in range(13)]], .011, N_)
    G_ = mat('ffffff', .2, coat=1, alpha=.75, emit=1.2); K_ = lambda az, el: (R_*cs(rad(el))*sn(rad(az)), -R_*cs(rad(el))*cs(rad(az)), .02+R_*sn(rad(el)))
    o = tube([K_(-52+2*i, 20+7*i) for i in range(6)], .050, G_); [setattr(b, 'radius', max(.15, sn(math.pi*(i+.5)/6))) for i, b in enumerate(o.data.splines[0].bezier_points)]; sph(.05, G_, None, K_(-53, 10)); o = tube([K_(48-1.5*i, -34+6*i) for i in range(4)], .034, G_); [setattr(b, 'radius', max(.2, sn(math.pi*(i+.5)/4))) for i, b in enumerate(o.data.splines[0].bezier_points)]
    torus(1.985, .022, mat('d8f2ff', .2, coat=1, alpha=.8, emit=.4), None, (0, 0, .02), (rad(83), 0, 0)); cyl(.26, .14, go, None, (0, 0, 2.03)); torus(.20, .05, _c('ff5a2a', .3, .8), None, (0, 0, -2.02)); cyl(.34, .12, _c('ff5a2a', .3, .8), None, (0, 0, -1.98))
@M('rennwagen', (4.6, 1.9, 0, .1), 9, anim='still_an', px=900, frames=12)
def _(J):     # Rennauto, Nase rechts, Raeder drehen
    R_ = _c('e8303a', .18, 1); W_ = _c('fff6ea', .25, .9); K = _c('1d2030', .5, .3); e = empty(None); e.rotation_euler = (0, 0, rad(-16)); lathe([(0, -1.95), (.10, -1.93), (.20, -1.4), (.36, -.5), (.46, .3), (.44, 1.0), (.28, 1.6), (0, 1.62)], R_, e, (0, 0, .02), sy=.80).rotation_euler = (0, rad(-90), 0); box((1.7, 1.1, .16), R_, e, (-.35, 0, -.24), bev=.07); lathe([(0, -.5), (.16, -.4), (.24, 0), (.18, .6), (0, .9)], W_, e, (-.70, 0, .42), sy=.8).rotation_euler = (0, rad(-90), 0)
    sph(.20, _c('ffc62e', .15, 1), e, (.10, 0, .50)); sph(.15, K, e, (.17, 0, .50), (1.1, 1.02, .5)); box((.34, 1.5, .06), W_, e, (1.86, 0, -.26), bev=.02); box((.34, 1.25, .06), W_, e, (-1.72, 0, .66), bev=.02); [box((.36, .05, .50), R_, e, (-1.72, s*.62, .46), bev=.02) for s in (-1, 1)]; X = []
    for x, r in ((1.22, .36), (-1.24, .42)):
        for s in (-1, 1): q = empty(e, (x, s*.72, -.14)); cyl(r, .30, K, q, (0, 0, 0), (rad(90), 0, 0), bev=.07); cyl(r*.5, .32, W_, q, (0, 0, 0), (rad(90), 0, 0), bev=.02); [box((r*.80, .335, .06), _c('e8a52c', .3), q, (0, 0, 0), (0, rad(60*i), 0), bev=.01) for i in range(3)]; X.append(q)
    def f(u): [setattr(q, 'rotation_euler', (0, 2*math.pi*u/3, 0)) for q in X]
    return f
