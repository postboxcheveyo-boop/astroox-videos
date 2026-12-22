"""Apollo 8 / Earthrise (22.12.2026): Besatzung im weissen Bordanzug ohne Helm, Kabinenwand mit Fenster, Filmrollen, Bilderrahmen, Herd, Daumen, Taschenlampe, Fotokamera mit Teleobjektiv"""
CREW = dict(bill=dict(hair='3a2417', style='kurz', skin='hell', h=1.06), jim=dict(hair='8a5a30', style='scheitel', skin='hell', h=1.10), frank=dict(hair='d8b26a', style='kurz', skin='alt', h=1.04))
def _tele(p, s=1.):     # kastenfoermige Mittelformat-Kamera, Objektiv nach -Y
    K_ = _c('23263a', .4, .6); S_ = _c('c9cedb', .25, .7, metal=.5); e = empty(p); e.scale = (s,)*3; box((.8, .8, .8), K_, e, (0, 0, 0), bev=.07); [box((.84, .10, .84), S_, e, (0, y, 0), bev=.03) for y in (-.38, .30)]; box((.8, .42, .8), S_, e, (0, .62, 0), bev=.06); cyl(.34, .5, K_, e, (0, -.62, 0), (rad(90), 0, 0), bev=.03); cyl(.40, .55, K_, e, (0, -1.1, 0), (rad(90), 0, 0), bev=.04); torus(.40, .035, S_, e, (0, -.86, 0), (rad(90), 0, 0)); torus(.385, .05, S_, e, (0, -1.38, 0), (rad(90), 0, 0)); cyl(.33, .03, _c('3f63e8', .03, 1, emit=.25), e, (0, -1.375, 0), (rad(90), 0, 0), bev=0); sph(.07, _c('ffffff', emit=.8), e, (-.13, -1.40, .13), (1, .3, .7)); box((.34, .5, .10), K_, e, (0, .05, .45), bev=.03); cyl(.09, .12, _c('ff7a26'), e, (.28, -.44, .30), (rad(90), 0, 0)); return e
def _crew(who, A, cam=False):
    R = dict(top='f1f2f6', leg='f1f2f6', shoe='8d93a8', out='hemd') | CREW[who]; f = human(R, A); b = ROOT.children[0]; G = _c('8d93a8', .4, .5)
    torus(.372, .035, G, b, (0, 0, -.42), scale=(1, .86, 1)); torus(.19, .05, _c('3f6fd8', .4), b, (0, 0, .40), scale=(1, .9, .8)); cyl(.075, .03, _c('2f5fc8', .3, .8), b, (.17, -.325, .16), (rad(84), 0, rad(14))); sph(.028, _c('ffffff', emit=.3), b, (.17, -.345, .16), (1, .5, 1)); outline([(-.09, .035), (.09, .035), (.09, -.035), (-.09, -.035)], .03, _c('e8453f', .4), b, (-.17, -.335, .16), .01, (rad(-6), 0, rad(-14)))
    if not cam: return f
    c = _tele(b, .40); H_ = [o for o in b.children if o.type == 'EMPTY'][0]; c.location = (.05, -.86, .98); tb = [o for o in b.children if o.type == 'CURVE' and len(o.data.splines[0].bezier_points) == 3 and abs(o.data.bevel_depth-.095) < 1e-4]; hn = [o for o in b.children if o.type == 'MESH' and abs(max(v.co.x for v in o.data.vertices)-.115) < 1e-3]
    def an(u):
        f(u); w = 2*math.pi*u; z = .012*sn(2*w); b.rotation_euler = (0, rad(2*sn(w)), rad(27+3*sn(w))); c.location = (.17, -.66, .93+z); c.rotation_euler = (0, 0, rad(3)); H_.rotation_euler = (rad(-2), 0, rad(3))
        for o, h, s in zip(tb[-2:], hn[-2:], (-1, 1)): setp(o, ((s*.33, 0, .22), (s*.62, -.34, .40), (.17+s*.24, -.72, .80+z))); h.location = (.17+s*.24, -.76, .82+z)
    return an
for w_, a_ in [('bill', a) for a in ('wave', 'shock', 'sad', 'think', 'cheer', 'float')] + [('jim', a) for a in ('wave', 'float', 'point', 'cheer', 'idle')] + [('frank', a) for a in ('wave', 'float', 'talk', 'shock')]:
    M(f'{w_}_{a_}', (2.6, 3.55, 0, .37), 5, anim='person')(lambda J, w_=w_, a_=a_: _crew(w_, a_))
M('bill_kamera', (2.6, 3.55, 0, .37), 5, anim='person')(lambda J: _crew('bill', 'idle', True))
@M('telekamera', (2.6, 2.2, 0, 0), 8, amp=14, yaw=34)
def _(J): _tele(None, .95).location = (0, .3, 0)
def _lochplatte(aussen, loch, depth, m, loc=(0, 0, 0), bev=.05):     # Platte mit Loch: zwei Konturen, die innere wird ausgestanzt
    cu = bpy.data.curves.new('o', 'CURVE'); cu.dimensions = '2D'; cu.fill_mode = 'BOTH'; cu.extrude = max(0, depth/2-bev); cu.bevel_depth = bev; cu.bevel_resolution = 5
    for pts in (aussen, loch):
        sp = cu.splines.new('POLY'); sp.points.add(len(pts)-1); sp.use_cyclic_u = True
        for p, (x, z) in zip(sp.points, pts): p.co = (x, z, 0, 1)
    o = bpy.data.objects.new('o', cu); C.objects.link(o); cu.materials.append(m); o.parent = ROOT; o.location = loc; o.rotation_euler = (rad(90), 0, 0); return o
def _wand(form):
    W = mat('66708f', .55, metal=.1, coat=.2, bump=.05); L = mat('9aa5c8', .35, metal=.4, coat=.4); D = mat('3e4664', .5, metal=.2); K_ = mat('20253c', .5, coat=.3)
    fo = (lambda q: rrect(3.5*q, 2.75*q, .75*q)) if form == 'eckig' else (lambda q: [(1.52*q*cs(a), 1.52*q*sn(a)) for a in [2*math.pi*i/90 for i in range(90)]]); up = lambda P_: [(x, z+1.5) for x, z in P_]
    _lochplatte([(-3.2, 5.4), (3.2, 5.4), (3.2, -5.4), (-3.2, -5.4)], up(fo(1.12)), .3, W, (0, .3, 0)); _lochplatte(up(fo(1.24)), up(fo(1.04)), .34, L, (0, .12, 0), .07); _lochplatte(up(fo(1.08)), up(fo(1.0)), .5, K_, (0, .25, 0), .03)
    [cyl(.075, .08, D, None, (x*1.13, -.10, z*1.13+1.5), (rad(90), 0, 0), bev=.02) for x, z in (fo(1.0)[::6] if form != 'eckig' else fo(1.0)[4::15]+[(0, 1.42), (0, -1.42), (1.8, 0), (-1.8, 0)])]
    [box((.08, .10, 11), L, None, (x, .12, 0), bev=.03) for x in (-2.45, 2.45)]; [box((6.4, .10, .08), L, None, (0, .12, z), bev=.03) for z in (4.0, -.72, -3.4)]
    box((1.6, .16, .62), D, None, (-1.35, .08, -1.32), bev=.06); [(cyl(.10, .08, mat(c_, .3, emit=.8), None, (x, -.02, -1.32), (rad(90), 0, 0), bev=.02)) for x, c_ in ((-1.8, 'ff5a4a'), (-1.35, 'ffd23e'), (-.9, '4ade80'))]; box((1.6, .16, .62), D, None, (1.35, .08, -1.32), bev=.06); [box((.10, .16, .30), L, None, (x, -.05, -1.32+.03*s), (rad(20*s), 0, 0), bev=.03) for x, s in ((.9, 1), (1.2, -1), (1.5, 1), (1.8, -1))]
@M('fensterwand', (5.5, 9.75, 0, 0), 0, anim='still', px=1920)
def _(J): _wand('eckig')
@M('fensterwand_rund', (5.5, 9.75, 0, 0), 0, anim='still', px=1920)
def _(J): _wand('rund')
def _film(J, farbe):
    K_ = _c('1c1e2c', .35, .8); G = _c('c9cedb', .25, .8, metal=.6); cyl(.62, 1.35, _c('ffc531', .35, .7) if farbe else _c('8d93a0', .4, .6), None, (-.35, 0, 0), bev=.03); [cyl(.66, .10, K_, None, (-.35, 0, z), bev=.03) for z in (-.70, .70)]; cyl(.17, .30, K_, None, (-.35, 0, .86), bev=.03); box((.32, .30, 1.3), K_, None, (.22, -.22, 0), bev=.06)
    if farbe: [cyl(.632, .17, _c(c_, .35, .7), None, (-.35, 0, .40-.19*i), bev=.01) for i, c_ in enumerate(('ff4a5a', 'ff9a2a', '4fd36a', '35a4ff', '9a5cff'))]
    else: [cyl(.632, .20, _c(c_, .4, .5), None, (-.35, 0, .36-.24*i), bev=.01) for i, c_ in enumerate(('f4f4f8', '5a5e6c', '15161c', 'd0d2da'))]
    st = _c('7a4526' if farbe else '3a3d4a', .25, .9); box((1.15, .03, 1.08), st, None, (.90, -.26, 0), bev=.01); [box((.10, .05, .10), _c('fff2dc', .5, .1), None, (.45+.19*i, -.26, s*.44), bev=.01) for i in range(6) for s in (-1, 1)]
@M('film_farbe', (2.9, 2.3, .15, .05), 8, amp=20)
def _(J): _film(J, True)
@M('film_sw', (2.9, 2.3, .15, .05), 8, amp=20)
def _(J): _film(J, False)
@M('rahmen_weihnacht', (4.6, 4.3, 0, .1), 0, anim='still', px=1080)
def _(J):     # goldener Rahmen mit Tannenzweigen, Kugeln, Masche; Oeffnung 3.4 x 2.7 um (0, 0)
    G = mat('ffbe3c', .22, metal=.45, coat=1, emit=.08); G2 = mat('d88a1c', .3, metal=.5, coat=.6); _lochplatte(rrect(4.14, 3.44, .22), rrect(3.40, 2.70, .06), .34, G, (0, 0, 0), .09); _lochplatte(rrect(3.62, 2.92, .10), rrect(3.40, 2.70, .05), .42, G2, (0, -.02, 0), .03)
    from random import Random; r_ = Random(3); GR = [_c('2f8a4e', .7, .1), _c('3fa862', .7, .1), _c('216b3c', .7, .1)]
    for i in range(150):
        u = r_.uniform(-1, 1); x = u*1.95; z = 1.74-.10*abs(u)+r_.uniform(-.10, .14); a = u*62+r_.uniform(-50, 50); e = empty(None, (x, -.22-r_.uniform(0, .12), z)); e.rotation_euler = (rad(r_.uniform(10, 60)), rad(a), 0); cone(.045, .008, .42, GR[i % 3], e, (0, 0, .14), bev=0)
    for x, z, c_, q in ((-1.55, 1.62, 'e8323f', .19), (-.92, 1.80, 'ffd23e', .15), (.92, 1.80, '35a4ff', .16), (1.55, 1.62, 'e8323f', .19), (-1.98, 1.36, '35a4ff', .14), (1.98, 1.36, 'ffd23e', .14)): sph(q, _c(c_, .12, 1, metal=.2), None, (x, -.42, z)); cyl(.05, .07, G2, None, (x, -.42, z+q))
    B = _c('e8323f', .4, .5); [sph(.27, B, None, (s*.30, -.44, 1.84), (1.25, .45, .75), (0, rad(-s*18), 0)) for s in (-1, 1)]; sph(.13, B, None, (0, -.55, 1.80)); [box((.17, .07, .62), B, None, (s*.18, -.46, 1.45), (0, rad(-s*20), 0), bev=.03) for s in (-1, 1)]
@M('herd', (2.5, 3.3, 0, .25), 12, anim='person')
def _(J):     # Kuechenherd, Topf kocht ueber
    W = _c('f4f1ea', .3, .8); D = _c('23263a', .3, .8); G = _c('c9cedb', .25, .7, metal=.5); R_ = mat('ff4a20', .4, emit=1.3); box((1.7, 1.2, 1.5), W, None, (0, 0, -.45), bev=.07); box((1.78, 1.28, .10), D, None, (0, 0, .34), bev=.03); box((1.3, .06, .78), D, None, (0, -.60, -.62), bev=.05); box((1.08, .05, .55), mat('ff9a3a', .3, emit=.9), None, (0, -.625, -.62), bev=.04); cyl(.045, 1.1, G, None, (0, -.70, -.14), (0, rad(90), 0)); [cyl(.085, .10, _c('ff7a26', .3), None, (x, -.63, .13), (rad(90), 0, 0)) for x in (-.55, -.2, .2, .55)]; box((1.7, .12, .5), W, None, (0, .56, .58), bev=.05)
    torus(.44, .05, R_, None, (0, -.05, .41)); T = empty(None, (0, -.05, .42)); cyl(.52, .55, _c('35a4ff', .2, 1), T, (0, 0, .30), bev=.06); torus(.52, .045, G, T, (0, 0, .57)); [torus(.12, .04, G, T, (s*.60, 0, .40), (rad(90), 0, 0)) for s in (-1, 1)]; L = empty(T, (0, 0, .62)); cyl(.53, .07, _c('7cc4ff', .2, 1), L, bev=.03); sph(.09, _c('ff7a26'), L, (0, 0, .09)); S_ = [sph(.13, _c('e6e8f2', .9, 0, bump=.3), None, seg=24) for _ in range(9)]
    def an(u):
        w = 2*math.pi*u; ROOT.rotation_euler = (0, 0, rad(-14+4*sn(w))); T.rotation_euler = (0, rad(2.5*sn(6*w)), 0); L.location = (0, 0, .64+.07*abs(sn(5*w))); L.rotation_euler = (0, rad(9*sn(5*w)), 0)
        for i, o in enumerate(S_): v = (u*2+i/9) % 1; q = 1.5*(.5+v)*math.sin(math.pi*min(1, v*1.02+.02))**.6; o.location = (.16*sn(i*2.4)*(1+1.2*v)+.10*sn(w+v*5), 0, 1.12+.85*v); o.scale = (q, q, q)
    return an
@M('daumen_hand', (2.9, 3.3, 0, -.12), 4, amp=6, px=900)
def _(J):     # blosse Hand mit Armbanduhr: Daumen verjuengt sich, Gelenkfalten, klarer Nagel, getrennte Finger
    s_ = mat('f2bd98', .55, coat=.08, sss=.12); f_ = mat('c98a68', .7, coat=0); nail = mat('fff1ea', .18, coat=1); nt = mat('ffffff', .3, coat=.6); K_ = _c('23263a', .4, .6); S_ = _c('c9cedb', .2, .8, metal=.6)
    def fin_(pts, r, rr): o = tube(pts, r, s_); [setattr(b, 'radius', q) for b, q in zip(o.data.splines[0].bezier_points, rr)]; return o
    sph(.66, s_, None, (.12, .08, -.40), (1.10, .70, .92)); fin_([(-.10, -.02, -.55), (-.38, -.10, -.12), (-.46, -.12, .32), (-.52, -.10, .74), (-.60, -.08, 1.02)], .34, (1.15, 1.05, .92, .80, .58)); sph(.20, s_, None, (-.605, -.08, 1.03), (.98, .95, .9))
    e = empty(None, (-.565, -.335, .88)); e.rotation_euler = (rad(-4), rad(-13), 0); outline(rrect(.29, .40, .13), .07, nail, e, (0, 0, 0), .03); outline(rrect(.27, .09, .045), .075, nt, e, (0, -.006, .165), .02)
    [tube([(-.66+.03*k, -.33, .44+.075*k), (-.47, -.425, .47+.075*k), (-.28+.02*k, -.35, .47+.075*k)], .013, f_) for k in (0, 1)]
    for i in range(4):
        z = -.02-.29*i; q = 1-.05*i; fin_([(.78, .10, z), (.70, -.34, z), (.28, -.56, z-.01), (-.12, -.50, z-.03), (-.20, -.34, z-.04)], .15*q, (1, 1.04, 1, .96, .80)); tube([(.36, -.705, z+.09), (.37, -.72, z), (.36, -.705, z-.10)], .011, f_)
    cyl(.40, .5, s_, None, (.10, .06, -1.12), bev=.05); torus(.42, .10, K_, None, (.10, .06, -1.16), scale=(1, .95, 1)); cyl(.24, .12, S_, None, (.10, -.44, -1.16), (rad(90), 0, 0), bev=.03); cyl(.19, .03, _c('1c1e2c', .2, 1), None, (.10, -.51, -1.16), (rad(90), 0, 0), bev=0); box((.02, .02, .13), nt, None, (.10, -.53, -1.11), bev=0); box((.10, .02, .02), nt, None, (.14, -.53, -1.16), bev=0); cyl(.58, .55, mat('f1f2f6', .6, coat=.12, bump=.22, bscale=7), None, (.10, .06, -1.62), bev=.08)
@M('taschenlampe', (2.6, 1.2, 0, 0), 6, amp=10)
def _(J): O_ = _c('ff7a26', .3, .8); r = (0, rad(90), 0); cyl(.24, 1.25, O_, None, (-.35, 0, 0), r, bev=.05); [torus(.245, .02, _c('23263a'), None, (x, 0, 0), r) for x in (-.75, -.6, -.45)]; cone(.24, .44, .45, _c('23263a', .3, .8), None, (.48, 0, 0), r); cyl(.45, .14, _c('c9cedb', .25, .7, metal=.5), None, (.74, 0, 0), r, bev=.03); cyl(.38, .05, mat('fff3b0', .2, emit=2.2), None, (.81, 0, 0), r); box((.22, .10, .10), _c('e8453f'), None, (-.10, -.05, .25), bev=.03)
