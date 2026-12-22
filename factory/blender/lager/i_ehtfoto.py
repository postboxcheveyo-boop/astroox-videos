"""Erstes Foto eines Schwarzen Lochs (22.12.2026, Short ehtfoto-3d): Donut, Festplatte, Palette, Radioteleskop, Riesenschuessel, Suedpolstation, Polstab, Skiflugzeug, Kabine mit Vorhang, Monitor, Sofortbild"""
@M('donut', (2.75, 2.75, 0, 0), 0, amp=12, px=900)
def _(J):     # Loch zeigt zur Kamera
    from random import Random; R = Random(4); T_ = _c('dc9a4e', .6, .15, bump=.12, bscale=9, sss=.1); G_ = _c('ff6fa8', .16, 1); r = (rad(90), 0, 0); torus(.80, .44, T_, None, (0, .06, 0), r)
    o = torus(.80, .455, G_, None, (0, -.02, 0), r); me = o.data
    import bmesh; bm = bmesh.new(); bm.from_mesh(me); bmesh.ops.subdivide_edges(bm, edges=bm.edges, cuts=2, use_grid_fill=True); w_ = lambda a: .62+.13*sn(5*a+.6)+.09*sn(9*a+2)
    for v in bm.verts:     # Guss laeuft in Wellen aus
        a = math.atan2(v.co.y, v.co.x); q = math.hypot(v.co.x, v.co.y)-.80; h = math.atan2(v.co.z, abs(q)+1e-6); k = h-w_(a)
        if k < 0: s = max(0, 1+k/.10); f = lerp_(.80, 1.0, s); v.co.x = cs(a)*(.80+q*f); v.co.y = sn(a)*(.80+q*f); v.co.z *= f
        else: f = 1+.030*math.exp(-k/.10); v.co.x = cs(a)*(.80+q*f); v.co.y = sn(a)*(.80+q*f); v.co.z *= f
    bm.to_mesh(me); bm.free(); me.polygons.foreach_set('use_smooth', [True]*len(me.polygons)); F_ = [_c(c, .3, .7, emit=.08) for c in ('ffffff', 'ffd23e', '35b4ff', '6fd86a', 'ff7a26', 'a86aff')]
    for i in range(62):
        a = 2*math.pi*(i*.61803); h = R.uniform(.98, 2.16); x, z, y = cs(a)*(.80+.475*cs(h)), sn(a)*(.80+.475*cs(h)), -.02-.475*sn(h); e = empty(None, (x, y, z)); e.rotation_euler = Vector((cs(a)*cs(h), -sn(h), sn(a)*cs(h))).to_track_quat('Z', 'Y').to_euler(); f = empty(e); f.rotation_euler = (0, 0, R.uniform(0, 3.1)); o = cyl(.032, .17, F_[i % 6], f, (0, 0, .008), (rad(90), 0, 0), bev=.028, v=14)
def lerp_(a, b, k): return a+(b-a)*k
@M('festplatte', (2.3, 2.9, 0, 0), 0, amp=16, px=640)
def _(J):     # geoeffnete Festplatte: Scheibe dreht nicht, Lesearm
    S_ = _c('aab2c6', .3, .6, metal=.6); K_ = _c('23263a', .4, .5); P_ = mat('e9eefc', .07, metal=.95, coat=1); outline(rrect(1.8, 2.45, .16), .46, S_, None, (0, .1, 0), .06); outline(rrect(1.62, 2.26, .12), .10, K_, None, (0, -.13, 0), .03)
    cyl(.72, .05, P_, None, (0, -.21, .32), (rad(90), 0, 0), bev=.01, v=96); cyl(.20, .10, S_, None, (0, -.23, .32), (rad(90), 0, 0), bev=.03); [cyl(.03, .02, K_, None, (cs(a)*.12, -.29, .32+sn(a)*.12), (rad(90), 0, 0), bev=0) for a in (.3, 1.87, 3.44, 5.0)]
    O_ = _c('ff7a26', .3, .8); cyl(.17, .14, O_, None, (.52, -.24, -.78), (rad(90), 0, 0), bev=.03); outline([(.40, -.78), (.64, -.78), (.20, .18), (.12, .16)], .05, O_, None, (0, -.28, 0), .015); outline([(-.70, -.62), (.12, -.62), (.22, -1.02), (-.70, -1.02)], .05, _c('2f9e6a', .4, .5), None, (0, -.20, 0), .02); [box((.13, .03, .09), K_, None, (-.55+.2*i, -.24, -.82), bev=.01) for i in range(3)]; [cyl(.05, .05, S_, None, (x, -.20, z), (rad(90), 0, 0), bev=.01) for x in (-.72, .72) for z in (-1.06, 1.06)]; box((.10, .03, .06), mat('4ade80', .3, emit=2), None, (.62, -.21, 1.02), bev=.01)
@M('palette', (3.7, 3.7, 0, .15), 12, anim='still', yaw=-26, px=900)
def _(J):     # Holzpalette voll Festplatten-Kisten
    H_ = _c('c98f52', .75, .05, bump=.3, bscale=10); H2 = _c('a8703a', .8, .05, bump=.3, bscale=10); [box((2.5, .34, .09), H_, None, (0, -.82+.41*i, -1.0), bev=.02) for i in range(5)]; [box((.26, 1.95, .24), H2, None, (x, 0, -1.18), bev=.02) for x in (-1.08, 0, 1.08)]
    S_ = _c('aab2c6', .3, .6, metal=.6); K_ = _c('2b2f45', .4, .5); L_ = _c('fff6e8', .6, .1); G_ = mat('4ade80', .3, emit=2); O_ = mat('ff7a26', .3, emit=1.3)
    for k in range(5):
        for i in range(3):
            for j in range(2):
                x, y, z = -.78+.78*i, -.45+.9*j, -.74+.44*k; box((.74, .86, .41), S_ if (i+j+k) % 2 else K_, None, (x, y, z), bev=.035)
                if j == 0: box((.42, .03, .18), L_, None, (x-.08, y-.435, z), bev=.01); box((.07, .03, .07), G_ if (i+k) % 3 else O_, None, (x+.25, y-.435, z), bev=.01)
                if i == 2: box((.03, .42, .18), L_, None, (x+.375, y, z), bev=.01)
    B_ = _c('ff7a26', .5, .3); [(box((.12, 1.82, .04), B_, None, (x, 0, 1.25), bev=.01), box((.12, .04, 2.2), B_, None, (x, -.905, .15), bev=.01)) for x in (-.78, .78)]
def _radio(par, farbe='f4f1ea'):
    W = _c(farbe, .35, .6); D = _c('6b7089', .4, .4, metal=.4); O = _c('ff7a26', .35, .7); cyl(.80, .22, _c('b9bed0', .6, .2), par, (0, 0, -1.42), bev=.05); cone(.50, .34, .62, W, par, (0, 0, -1.04)); [box((.16, .46, .95), W, par, (s*.52, 0, -.42), bev=.05) for s in (-1, 1)]; box((1.2, .46, .18), W, par, (0, 0, -.80), bev=.05); cyl(.13, 1.24, O, par, (0, 0, -.12), (0, rad(90), 0))
    e = empty(par, (0, -.02, .0)); lathe([(0, .10), (.45, .15), (.95, .36), (1.30, .68), (1.35, .69), (1.33, .60), (.98, .26), (.45, .04), (0, 0)], W, e, sy=1); torus(1.33, .035, D, e, (0, 0, .66)); [tube([(cs(a)*.52, sn(a)*.52, .17), (cs(a)*.92, sn(a)*.92, .335), (cs(a)*1.28, sn(a)*1.28, .655)], .010, D, e) for a in [i*math.pi/8 for i in range(16)]]; [torus(r_, .009, D, e, (0, 0, z)) for r_, z in ((.62, .215), (.97, .385))]
    [tube([(cs(a)*.95, sn(a)*.95, .38), (cs(a)*.55, sn(a)*.55, .85), (cs(a)*.12, sn(a)*.12, 1.18)], .032, D, e) for a in (.5, 2.07, 3.64, 5.21)]; cyl(.17, .20, O, e, (0, 0, 1.20), bev=.04); cone(.42, .30, .34, D, e, (0, 0, -.08)); return e
@M('radioteleskop', (3.3, 3.5, 0, .10), 7, anim='person', px=760)
def _(J):     # schwenkt langsam und schaut nach rechts oben
    e = _radio(None)
    def an(u): w = 2*math.pi*u; ROOT.rotation_euler = (0, 0, rad(-20+5*sn(w))); e.rotation_euler = (rad(38+3*sn(w)), rad(34), 0)
    return an
@M('riesenschuessel', (3.4, 3.4, 0, .1), 0, anim='still', px=1100)
def _(J):     # Drahtschuessel, in der die Erde liegen kann; oeffnet nach rechts oben zur Kamera
    D = mat('ffd9a0', .3, metal=.3, coat=.6, emit=.35); O = mat('ff7a26', .3, emit=.5); e = empty(None); e.rotation_euler = (rad(62), rad(26), 0); pr = lambda q: (1.42*q, .62*q*q-.45)
    [torus(pr(q)[0], .016 if q < 1 else .045, D if q < 1 else O, e, (0, 0, pr(q)[1])) for q in (.25, .5, .75, 1.)]; [tube([(cs(a)*pr(q)[0], sn(a)*pr(q)[0], pr(q)[1]) for q in (.04, .5, 1.)], .014, D, e) for a in [i*math.pi/12 for i in range(24)]]
@M('suedpolstation', (5.2, 3.3, 0, .15), 9, anim='still', yaw=-14, px=1200)
def _(J):     # Station auf Stelzen, Teleskop daneben, Schnee
    B_ = _c('5b6f9a', .4, .5); B2 = _c('46587f', .45, .4); S_ = _c('c9cedb', .3, .6, metal=.5); W = _c('ffffff', .8, .05, bump=.3, bscale=6); F_ = mat('ffd98a', .3, emit=1.6)
    box((2.7, .95, .62), B_, None, (-.75, 0, .20), bev=.10); box((2.3, .85, .44), B2, None, (-.75, 0, .70), bev=.08); box((2.4, .9, .07), W, None, (-.75, 0, .95), bev=.03); [box((.20, .05, .20), F_, None, (-1.85+.31*i, -.48, .24), bev=.02) for i in range(8)]; [box((.17, .05, .15), F_, None, (-1.65+.36*i, -.43, .70), bev=.02) for i in range(6)]
    [cyl(.055, .62, S_, None, (-1.9+.58*i, y, -.38), bev=0) for i in range(5) for y in (-.32, .32)]; [box((.30, .05, .05), S_, None, (.62, -.40, -.62+.12*i), bev=.01) for i in range(6)]
    e = empty(None, (1.62, -.1, .20)); e.scale = (.62,)*3; d_ = _radio(e); d_.rotation_euler = (rad(35), rad(-30), 0); o = sph(1.0, W, None, (0, 0, -1.02), (2.5, 1.35, .42), seg=96)
    for v in o.data.vertices: v.co.z += .10*noise.noise(v.co*3.1)
    [(cyl(.018, .75, S_, None, (x, -.95, -.35), bev=0), outline([(0, 0), (.30, 0), (.30, .19), (0, .19)], .03, _c(c, .5, .3), None, (x, -.95, -.18), .01)) for x, c in ((-2.1, 'e8453f'), (-1.55, '35a4ff'), (.25, '4fc36a'))]
@M('polstab', (1.3, 2.8, 0, .05), 4, amp=10, px=560)
def _(J):     # Zeremonie-Pol: rot-weisser Stab mit Spiegelkugel
    cyl(.13, 1.6, _c('ffffff', .3, .7), None, (0, 0, -.35), bev=.02); R_ = _c('e8353f', .3, .7); [tube([(.135*cs(b), .135*sn(b), -1.12+.11*k+.30*j) for k, b in enumerate([i*math.pi/4 for i in range(9)])], .045, R_) for j in range(3)]; sph(.44, mat('dfe6ff', .04, metal=1., coat=1), None, (0, 0, .78)); cyl(.17, .07, _c('ffc02e', .25, .7, metal=.5), None, (0, 0, .42)); sph(.6, _c('ffffff', .8, .05, bump=.3, bscale=6), None, (0, 0, -1.18), (.95, .8, .28))
@M('skiflugzeug', (4.6, 2.5, 0, .05), 10, amp=7, yaw=26, px=900)
def _(J):     # Transportflugzeug mit hohen Fluegeln, Propellern und Kufen; Nase links
    W_ = _c('dfe4f0', .3, .8); O_ = _c('ff7a26', .3, .8); K_ = _c('2b2f45', .4, .5); S_ = _c('8d93a8', .3, .6, metal=.4); o = sph(.50, W_, None, (-.1, 0, 0), (3.7, 1, 1)); [box((.62, 1.9, .10), W_, None, (-.25, s*1.10, .50), (rad(s*3), 0, 0), bev=.045) for s in (-1, 1)]; outline([(1.15, .22), (1.55, .22), (1.98, 1.12), (1.62, 1.12)], .10, O_, None, (0, 0, 0), .03); [box((.42, .85, .07), O_, None, (1.72, s*.46, .34), bev=.03) for s in (-1, 1)]
    for y in (-1.45, -.80, .80, 1.45): cyl(.13, .62, S_, None, (-.50, y, .42), (0, rad(90), 0), bev=.05); cone(.08, .01, .16, O_, None, (-.88, y, .42), (0, rad(-90), 0)); [box((.03, .09, .42), K_, None, (-.84, y+sn(a)*.20, .42+cs(a)*.20), (-a, 0, 0), bev=.01) for a in (.4, 2.49, 4.58)]
    [sph(.09, _c('27456e', .1, 1), None, (-1.50+.15*i, -.27-.05*i, .20), (1, .5, .9)) for i in range(3)]; [sph(.055, _c('27456e', .1, 1), None, (-.75+.28*i, -.485, .10), (1, .4, 1)) for i in range(6)]; [(box((1.05, .17, .05), O_, None, (-.35, s*.36, -.76), bev=.02), tube([(-.35, s*.30, -.40), (-.35, s*.36, -.60), (-.35, s*.36, -.74)], .045, S_)) for s in (-1, 1)]; box((.62, .17, .05), O_, None, (-1.45, 0, -.72), bev=.02); tube([(-1.45, 0, -.35), (-1.45, 0, -.55), (-1.45, 0, -.70)], .045, S_); torus(.503, .045, O_, None, (.75, 0, 0), (0, rad(90), 0), (.88, .88, 1))
@M('kabine', (2.5, 2.9, 0, 0), 0, anim='still', px=760)
def _(J):     # Arbeitskabine, vorne offen (Oeffnung 1.96 x 2.1 um z -.12)
    A_ = _c('6a52c8', .5, .4); I_ = _c('2c2358', .8, .1); G_ = _c('ffc02e', .25, .7, metal=.5); box((2.1, .10, 2.3), I_, None, (0, .55, -.1), bev=.02); [box((.16, 1.1, 2.55), A_, None, (s*1.10, 0, -.12), bev=.05) for s in (-1, 1)]; box((2.36, 1.15, .30), A_, None, (0, 0, 1.17), bev=.07); box((2.36, 1.15, .16), A_, None, (0, 0, -1.32), bev=.05); cyl(.035, 2.1, G_, None, (0, -.52, .98), (0, rad(90), 0)); box((.9, .06, .05), mat('ffe9b0', .4, emit=2.5), None, (0, .1, .99), bev=.02)
@M('vorhang', (1.15, 2.4, 0, 0), 0, anim='still', px=700)
def _(J):     # halber Vorhang mit Falten
    n, m = 160, 24; V_ = []; F_ = []
    for j in range(m+1):
        z = 1.1-2.15*j/m
        for i in range(n+1): x = -.5+i/n; V_.append((x*(1+.03*sn(j*.3)), .085*sn(x*2*math.pi*5.5)*(1+.35*j/m)+.02*sn(x*31+j*.4), z+.012*cs(x*2*math.pi*5.5)*(j == m)))
    F_ = [(j*(n+1)+i, j*(n+1)+i+1, (j+1)*(n+1)+i+1, (j+1)*(n+1)+i) for j in range(m) for i in range(n)]; me = bpy.data.meshes.new('v'); me.from_pydata(V_, [], F_); o = bpy.data.objects.new('v', me); C.objects.link(o); fin(o, _c('e0304a', .75, .08, bump=.1, bscale=40), None); s = o.modifiers.new('s', 'SOLIDIFY'); s.thickness = .03; box((1.0, .30, .07), _c('ffc02e', .4, .5), None, (0, 0, -1.0), bev=.03)
@M('monitor', (2.7, 2.4, 0, -.05), 4, anim='still', px=900)
def _(J):     # Bildschirm-Oeffnung 2.16 x 1.34 um (0, .30): live fuellen
    K_ = _c('e6e9f2', .3, .7); outline(rrect(2.44, 1.62, .14), .16, K_, None, (0, 0, .30), .05); outline(rrect(2.16, 1.34, .06), .10, _c('0b0d18', .3, .6), None, (0, -.08, .30), .02); box((.26, .14, .50), K_, None, (0, .06, -.68), bev=.04); cyl(.58, .09, K_, None, (0, 0, -.96), bev=.03); box((.08, .04, .04), mat('4ade80', .3, emit=2), None, (1.02, -.10, -.45), bev=.01)
@M('sofortbild', (2.75, 3.2, 0, 0), 0, anim='still', px=1100)
def _(J): outline(rrect(2.5, 2.95, .09), .10, _c('fffaf0', .5, .3), None, (0, 0, 0), .03); outline(rrect(2.18, 2.18, .04), .03, _c('100c14', .25, .8), None, (0, -.05, .23), .01)      # Bildflaeche 2.18 x 2.18 um z .23: live fuellen
