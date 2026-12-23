"""Apollo 13 und der Bastelfilter (23.12.2026, Short apollo13-filter): Raumschiff mit angedockter Mondfaehre, Filter im Schnitt, Bastelbau, Steckspiel, Socken, Handtuch, CO2"""
CREW.update(jack=dict(hair='2b1a12', style='scheitel', skin='hell', h=1.10), fred=dict(hair='d9953f', style='kurz', skin='hell', h=1.07))
for w_, a_ in [('jack', a) for a in ('shock', 'cheer', 'float', 'talk')] + [('fred', a) for a in ('sad', 'cheer', 'float')] + [('jim', 'sad'), ('jim', 'shock')]:
    M(f'{w_}_{a_}', (2.6, 3.55, 0, .37), 5, anim='person')(lambda J, w_=w_, a_=a_: _crew(w_, a_))
def _a3farbe(m, h): m.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value = h if not isinstance(h, str) else srgb(h)
def _a3mix(a, b, k): A_, B_ = srgb(a), srgb(b); return tuple(A_[i]+(B_[i]-A_[i])*k for i in range(3))+(1,)
def _a3s(a, b, x): x = max(0., min(1., (x-a)/(b-a))); return x*x*(3-2*x)
# ------------------------------------------------ Raumschiff mit Mondfaehre
def _a3stapel(kaputt):
    b_lander({}); e = empty(None); [setattr(o, 'parent', e) for o in list(ROOT.children) if o is not e]; e.rotation_euler = (0, rad(90), 0); e.scale = (.62,)*3; e.location = (-2.14, 0, 0); b_csm({})
    if kaputt:
        D = _c('14121c', .9, 0); R_ = _c('3a2a2a', .8, .1, bump=.8, bscale=12); box((1.02, .14, .50), D, None, (.44, -.62, 0), bev=.03); [box((d_, .16, .05), R_, None, (.44, -.64, s*.27), (0, rad(4*s), 0), bev=.015) for d_, s in ((1.06, 1), (1.02, -1))]
        sph(.17, _c('c9cedb', .25, .7, metal=.6), None, (.16, -.66, .02)); _noisy(sph(.19, _c('2a2020', .9, 0, bump=1., bscale=9), None, (.62, -.66, -.02)), .09, 3, 4); sph(.09, _c('ff7a26', .4, emit=1.6), None, (.63, -.80, -.02), (1.2, .4, .8))
        [outline([(0, 0), (.20, .05), (.12, .22)], .03, _c('d9dce8', .3, metal=.6), None, (x, -.74, z), .008, (rad(20), rad(r_), 0)) for x, z, r_ in ((-.10, .22, 0), (.80, .20, 60), (.86, -.24, 150), (.12, -.30, 200))]
@M('a13_stapel', (5.3, 2.5, -.62, 0), 8, amp=10, px=1000)
def _(J): _a3stapel(False)
@M('a13_stapel_defekt', (5.3, 2.5, -.62, 0), 8, amp=10, px=1000)
def _(J): _a3stapel(True)
# ------------------------------------------------ Kohlendioxid
@M('co2', (1.9, 1.3, 0, 0), 0, anim='still_an', px=300, frames=40)
def _(J):     # Teilchen: dunkler Kohlenstoff, zwei rote Sauerstoff-Kugeln, muerrisch
    e = empty(None); R_ = _c('ff3d3d', .22, 1, emit=.10); K_ = _c('3a3048', .3, .9); sph(.40, K_, e); [sph(.32, R_, e, (s*.56, 0, 0)) for s in (-1, 1)]; W = _c('ffffff', .3); [(sph(.095, W, e, (s*.14, -.36, .06), (1, .5, 1)), sph(.05, _c('16121e'), e, (s*.13, -.405, .05), (1, .5, 1)), tube([(s*.24, -.40, .20), (s*.05, -.42, .13)], .024, R_, e)) for s in (-1, 1)]; tube([(-.09, -.38, -.17), (0, -.395, -.13), (.09, -.38, -.17)], .02, W, e)
    def an(u): w = 2*math.pi*u; e.rotation_euler = (rad(6*sn(w)), rad(18*sn(w+1)), rad(20*sn(w)))
    return an
@M('co2_anzeige', (2.7, 2.7, 0, 0), 0, anim='still', px=700)
def _(J):     # Zeiger separat: co2_zeiger, gleiche Mitte, rot -105 (gut) bis 105 (Gefahr)
    cyl(1.25, .3, _c('8d93a8', .35, .6, metal=.4), None, (0, .05, 0), (rad(90), 0, 0), bev=.08); cyl(1.08, .06, _c('fffaf0', .5), None, (0, -.12, 0), (rad(90), 0, 0), bev=.01)
    for i in range(30):
        a = rad(-105+7*i+3.5); k = i/29; col = _a3mix('2fbf5f', 'ffc531', min(1, k*2)) if k < .5 else _a3mix('ffc531', 'f0302c', k*2-1); m_ = _c('ffffff', .35, .6); _a3farbe(m_, col); box((.125, .04, .24), m_, None, (.86*sn(a), -.17, .86*cs(a)), (0, a, 0), bev=.005)
    t, w_ = text('CO', .36, _c('2b2f45', .5), None, (-.07, -.17, -.62), .02); text('2', .22, _c('2b2f45', .5), None, (w_/2+.02, -.17, -.70), .02)
@M('co2_zeiger', (2.7, 2.7, 0, 0), 0, anim='still', px=700)
def _(J): outline([(-.065, -.16), (.065, -.16), (.018, .80), (-.018, .80)], .06, _c('23263a', .3, .9), None, (0, -.24, 0), .012); cyl(.13, .12, _c('ff7a26', .3, .9), None, (0, -.26, 0), (rad(90), 0, 0))
# ------------------------------------------------ Filter
G0, G1 = '35c99a', 'b8322c'
@M('filter_saugt', (2.3, 2.3, 0, 0), 14, anim='still_an', px=760, frames=40)
def _(J):     # runder Filter der Faehre: Bild 0 frisch (gruen) bis 39 voll (rot); Einzug oben
    e = empty(None); e.rotation_euler = (0, 0, rad(-18)); W = _c('e4e8f2', .35, .6); gm = _c(G0, .7, .1, bump=.9, bscale=26); cyl(.74, 1.15, gm, e, (0, 0, -.05), bev=.02); [torus(.76, .075, W, e, (0, 0, z)) for z in (-.62, .50)]; [box((.09, .06, 1.1), W, e, (.765*cs(a), .765*sn(a), -.05), (0, 0, a+rad(90)), bev=.02) for a in [i*math.pi/4 for i in range(8)]]; cyl(.76, .10, W, e, (0, 0, -.68)); torus(.52, .06, W, e, (0, 0, .54)); cyl(.50, .05, gm, e, (0, 0, .54), bev=.01)
    def an(u): _a3farbe(gm, _a3mix(G0, G1, min(1, u*1.03)))
    return an
@M('filter_schnitt', (3.0, 3.2, 0, 0), 0, anim='still', px=960)
def _(J):     # eckiger Filter aufgeschnitten: links und rechts Filterstoff, in der Mitte der leere Kanal mit dem Loch unten; 300 px je Einheit
    W = _c('e4e8f2', .4, .5); D = _c('232a45', .7, .05); gm = _c(G0, .75, .05, bump=1., bscale=16); box((2.6, .08, 2.3), D, None, (0, .55, 0), bev=.02); [box((.16, 1.0, 2.5), W, None, (s*1.32, .1, 0), bev=.05) for s in (-1, 1)]; [_noisy(box((.90, .7, 1.75), gm, None, (s*.76, .15, 0), bev=.06), .02, 5, 3+s) for s in (-1, 1)]
    import random; r = random.Random(3)
    for i in range(150): s = r.choice((-1, 1)); sph(r.uniform(.045, .075), _c(r.choice(('35c99a', '2ab086', '5fe0b4')), .6, .3), None, (s*(.76+r.uniform(-.40, .40)), -.21, r.uniform(-.83, .83)), seg=12)
    [box((.05, .75, 1.80), W, None, (s*.285, .13, 0), bev=.015) for s in (-1, 1)]; [box((.09, .9, .13), W, None, (s*(.46+.19*i), .1, -1.02), bev=.03) for s in (-1, 1) for i in range(5)]; [box((.07, .9, .2), _c('ff7a26', .35, .8), None, (s*.30, .08, -1.02), bev=.02) for s in (-1, 1)]; [box((.05, .9, .07), W, None, (s*(.5+.2*i), .1, z), bev=.01) for s in (-1, 1) for i in range(4) for z in (.95,)]
def _a3filter(e, hoehe=1.3):     # eckiger Filter wie filter_eckig, gruene Fenster vorn und rechts
    W = _c('e4e8f2', .4, .5); gm = _c(G0, .7, .1, bump=.9, bscale=26); R_ = _c('8d93a8', .4); box((1.5, 1.5, hoehe), W, e, bev=.07); box((1.16, .05, hoehe-.36), gm, e, (0, -.755, 0), bev=.02); box((.05, 1.16, hoehe-.36), gm, e, (.755, 0, 0), bev=.02); [box((1.56, 1.56, .10), R_, e, (0, 0, s*(hoehe/2-.06)), bev=.03) for s in (-1, 1)]
@M('filter_loch', (3.0, 3.0, 0, 0), 0, anim='still_an', px=860, frames=40)
def _(J):     # Filter kippt: Bild 0 von vorn, 39 = Boden mit dem Loch zur Kamera
    e = empty(None); f = empty(e); _a3filter(f); cyl(.36, .08, _c('0c0a14', .95, 0), f, (0, 0, -.65), bev=.01); torus(.38, .07, _c('ff7a26', .3, .9, emit=.25), f, (0, 0, -.68)); [cyl(.045, .05, _c('8d93a8', .3, metal=.6), f, (x, y, -.68)) for x in (-.6, .6) for y in (-.6, .6)]; [cyl(.048, .03, _c('2a3150', .9, 0), f, (-.56+.16*i, -.56+.16*j, -.66), bev=0, v=16) for i in range(8) for j in range(8) if .50 < math.hypot(-.56+.16*i, -.56+.16*j) and not (i in (0, 7) and j in (0, 7))]
    def an(u): k = _a3s(0, .95, u); e.rotation_euler = (rad(16-88*k), 0, 0); f.rotation_euler = (0, 0, rad(-26+20*k))
    return an
@M('bastelbau', (3.7, 3.5, .25, .22), 14, anim='still_an', px=960, frames=60)
def _(J):     # der Notfilter entsteht: 0-13 Sack, 12-25 Kartonbogen, 24-40 roter Schlauch, 36-59 Klebeband
    e = empty(None); e.rotation_euler = (0, 0, rad(-24)); _a3filter(e, 1.15)
    K_ = empty(e); n = 9; km = _c('d9a766', .75, .05, bump=.25, bscale=20)
    for i in range(n): a = math.pi*(i+.5)/n; box((.30, 1.15, .035), km, K_, (.70*cs(a), 0, .575+.40*sn(a)), (0, rad(90)-a, 0), bev=.008)
    S_ = empty(e); sm = mat('d8ecff', .10, coat=1, alpha=.30); o = box((1.66, 1.66, 1.7), sm, S_, (0, 0, .22), bev=.18); o.modifiers.new('u', 'SUBSURF').render_levels = 2; [tube([(x, -.84, -.55), (x*.8, -.86, .3), (x*.5, -.72, .98)], .012, _c('ffffff', .3, .6, emit=.25), S_) for x in (-.62, -.2, .3, .66)]
    H_ = empty(e); rm = _c('e23a30', .45, .4); P0 = [(.10, -.15, .92), (.25, -.35, 1.45), (.85, -.55, 1.55), (1.25, -.7, 1.0), (1.45, -.8, .1), (1.75, -.9, -.6)]; tube(P0, .17, rm, H_)
    import mathutils
    for i in range(len(P0)-1):
        a, b_ = Vector(P0[i]), Vector(P0[i+1])
    cu = H_.children[0]; dg = bpy.context.evaluated_depsgraph_get(); sp = cu.data.splines[0].bezier_points; bpy.context.view_layer.update(); Q = []
    for i in range(len(sp)-1): Q += list(mathutils.geometry.interpolate_bezier(sp[i].co, sp[i].handle_right, sp[i+1].handle_left, sp[i+1].co, 7))[:-1]
    for i in range(1, len(Q)-1): d = (Q[i+1]-Q[i-1]).normalized(); t_ = torus(.172, .026, _c('a8241e', .4, .5), H_, Q[i]); t_.rotation_euler = d.to_track_quat('Z', 'Y').to_euler()
    T_ = []; tm = _c('b4bacb', .28, .8, metal=.25)
    for z, dl in ((-.34, 0), (.20, 1)): b_ = empty(e, (0, 0, z)); [box(d_, tm, b_, l_, bev=.012) for d_, l_ in (((1.74, .035, .24), (0, -.855, 0)), ((1.74, .035, .24), (0, .855, 0)), ((.035, 1.74, .24), (.855, 0, 0)), ((.035, 1.74, .24), (-.855, 0, 0)))]; T_.append((b_, .60+.10*dl))
    for x, dl in ((-.45, 2), (.50, 3)): b_ = empty(e, (x, -.88, .12)); b_.rotation_euler = (0, rad(5 if x < 0 else -6), 0); box((.20, .03, 1.45), tm, b_, bev=.012); T_.append((b_, .60+.10*dl))
    b_ = empty(e, (.10, -.17, 1.06)); torus(.20, .07, tm, b_); torus(.24, .06, tm, b_, (0, 0, -.10)); T_.append((b_, .92))
    def an(u):
        k = _a3s(0, .22, u); S_.location = (0, 0, 1.5*(1-k)); S_.scale = (max(.001, _a3s(0, .10, u)),)*3; k = _a3s(.20, .42, u); K_.location = (0, 0, 1.2*(1-k)); K_.scale = (max(.001, _a3s(.20, .28, u)),)*3; k = _a3s(.40, .64, u); H_.location = (2.2*(1-k), 0, .9*(1-k)); H_.scale = (max(.001, _a3s(.40, .45, u)),)*3
        for b_, t0 in T_: k = _a3s(t0, t0+.07, u); b_.scale = (max(.001, 1+.7*(1-k)),)*3 if k > 0 else (.001,)*3
    return an
# ------------------------------------------------ Bastelsachen
@M('anzugschlauch', (2.7, 2.2, 0, 0), 10, amp=16, px=640)
def _(J):     # roter Luftschlauch mit Rippen und Metallanschluss
    P_ = [(-1.05, 0, -.55), (-.75, -.1, .35), (0, -.2, .62), (.62, -.1, .15), (.35, .1, -.45), (-.1, .1, -.25), (.1, 0, .2), (.75, 0, .55), (1.1, 0, .75)]; o = tube(P_, .16, _c('e23a30', .45, .4)); import mathutils; sp = o.data.splines[0].bezier_points; bpy.context.view_layer.update(); Q = []
    for i in range(len(sp)-1): Q += list(mathutils.geometry.interpolate_bezier(sp[i].co, sp[i].handle_right, sp[i+1].handle_left, sp[i+1].co, 9))[:-1]
    for i in range(1, len(Q)-1): t_ = torus(.162, .026, _c('a8241e', .4, .5), None, Q[i]); t_.rotation_euler = (Q[i+1]-Q[i-1]).normalized().to_track_quat('Z', 'Y').to_euler()
    for a, b_ in ((Q[0], Q[1]), (Q[-1], Q[-2])): c_ = cyl(.21, .26, _c('c9cedb', .25, .7, metal=.7), None, a); c_.rotation_euler = (a-b_).to_track_quat('Z', 'Y').to_euler()
@M('checkkarte', (2.2, 2.6, 0, 0), 4, amp=18, px=620)
def _(J):     # Karton einer Checkliste, Ringloecher oben
    box((1.7, .06, 2.1), _c('e8bd80', .75, .05, bump=.2, bscale=20), bev=.05); box((1.42, .02, .30), _c('c8553a', .5), None, (0, -.04, .55), bev=.01); text('CHECKLISTE', .17, _c('ffffff', .5), None, (0, -.06, .55), .008); [torus(.075, .022, _c('c9cedb', .3, metal=.7), None, (x, -.04, .88), (rad(90), 0, 0)) for x in (-.5, 0, .5)]
    for i in range(5): z = .22-.24*i; outline(rrect(.13, .13, .02), .02, _c('fffaf0', .5), None, (-.58, -.04, z), .005); box((.95-.18*(i % 2), .02, .05), _c('7a5236', .6, 0), None, (.02-.09*(i % 2), -.04, z), bev=0); i < 3 and tube([(-.64, -.06, z), (-.59, -.06, z-.05), (-.49, -.06, z+.08)], .018, _c('2fa35a', .5))
@M('basteltisch', (4.6, 2.9, 0, -.05), 14, amp=5, px=1000)
def _(J):     # Houston: Tisch mit genau dem Material, das an Bord ist
    H_ = _c('b87a45', .5, .4, bump=.15, bscale=5); box((4.1, 1.7, .16), H_, None, (0, 0, -.35), bev=.05); [box((.18, .18, 1.0), _c('8a5a34', .5), None, (x, y, -.88), bev=.03) for x in (-1.85, 1.85) for y in (-.68, .68)]
    f = empty(None, (-1.35, .1, .16)); f.scale = (.56,)*3; f.rotation_euler = (0, 0, rad(-20)); _a3filter(f); m_ = mat('d8ecff', .12, coat=1, alpha=.55); _noisy(sph(.42, m_, None, (-.45, .25, .02), (1, .8, .85)), .10, 3, 5)
    t = empty(None, (.42, -.40, -.12)); t.scale = (.42,)*3; lathe([(.42, -.3), (.80, -.3), (.82, -.28), (.82, .28), (.80, .3), (.42, .3), (.40, .28), (.40, -.28), (.42, -.3)], _c('aab0c4', .3, .6), t, sy=1)
    k = empty(None, (-.30, -.52, -.24)); k.rotation_euler = (0, 0, rad(14)); box((.85, .55, .04), _c('e8bd80', .75, .05), k, bev=.01); [box((.6, .04, .01), _c('7a5236', .6, 0), k, (0, .14-.13*i, .025), bev=0) for i in range(3)]
    tube([(.85, .55, -.12), (1.2, .7, .10), (1.75, .5, -.10), (1.6, .15, -.12), (1.15, .25, -.10), (1.3, .5, .14), (1.8, .75, .25)], .11, _c('e23a30', .45, .4)); tube([(1.00, -.62, .10), (1.12, -.62, -.12), (1.62, -.64, -.14)], .14, _c('f4f1ea', .85, .05, bump=.5, bscale=30)); sph(.14, _c('e8453f', .85, .05), None, (1.66, -.64, -.14)); cyl(.145, .1, _c('e8453f', .85, .05), None, (.98, -.62, .16), (0, rad(-28), 0))
def _a3blatt(nr):
    box((1.7, .05, 2.2), _c('fffaf0', .7, .05), bev=.03); K_ = _c('2b4fa8', .5, .1); cyl(.24, .04, _c('ff7a26', .4), None, (-.52, -.04, .75), (rad(90), 0, 0), bev=.01); text(str(nr), .32, _c('ffffff', .4), None, (-.52, -.07, .75), .01); [box((.75, .02, .06), _c('b9c4de', .6, 0), None, (.28, -.03, .84-.17*i), bev=0) for i in range(2)]
    L = lambda p: tube([(x, -.05, z) for x, z in p], .03, K_)
    [L([a, b_]) for a, b_ in (((-.4, -.65), (.4, -.65)), ((.4, -.65), (.4, .05)), ((.4, .05), (-.4, .05)), ((-.4, .05), (-.4, -.65)))]
    if nr == 1: [L(p) for p in ([(0, .50), (0, .16)], [(-.12, .28), (0, .14)], [(.12, .28), (0, .14)])]
    if nr == 2: L([(-.4, .05), (-.28, .32), (0, .42), (.28, .32), (.4, .05)]); [L([(-.4, z), (.4, z)]) for z in (-.2, -.42)]
    if nr == 3: L([(-.4, .05), (-.28, .32), (0, .42), (.28, .32), (.4, .05)]); L([(.05, .42), (.2, .60), (.55, .45), (.62, -.1), (.55, -.7)])
for n_ in (1, 2, 3): M(f'blatt_{n_}', (2.1, 2.6, 0, 0), 0, amp=16, px=460)(lambda J, n_=n_: _a3blatt(n_))
# ------------------------------------------------ Steckspiel
@M('steckspiel', (3.4, 3.2, 0, 0), 4, anim='still', px=860)
def _(J):     # Holzbrett mit rundem Loch
    H_ = _c('d99a55', .5, .5, bump=.12, bscale=4); L = [(.66*cs(a), .66*sn(a)+.12) for a in [2*math.pi*i/60 for i in range(60)]]; _lochplatte(rrect(2.7, 2.5, .3), L, .34, H_, (0, 0, 0), .06); _lochplatte([(.80*cs(a), .80*sn(a)+.12) for a in [2*math.pi*i/60 for i in range(60)]], L, .10, _c('3f8fe8', .35, .8), (0, -.20, 0), .03); box((1.7, .06, 1.7), _c('1c1622', .9, 0), None, (0, .26, .1), bev=.02); box((3.0, 1.0, .24), H_, None, (0, 0, -1.34), bev=.08); [sph(.09, _c(c_, .3, .9), None, (x, -.2, z), (1, .5, 1)) for x, z, c_ in ((-1.1, 1.0, 'e8453f'), (1.1, 1.0, 'ffc531'), (-1.1, -.95, '3fae6a'), (1.1, -.95, '7a4ad8'))]
@M('holzwuerfel', (2.2, 2.2, 0, 0), 12, amp=16, yaw=-22, px=560)
def _(J): R_ = _c('f0452f', .35, .8, bump=.08, bscale=4); box((1.3, 1.3, 1.3), R_, bev=.12); [outline([(.36*(1 if i % 2 == 0 else .48)*sn(i*math.pi/5), .36*(1 if i % 2 == 0 else .48)*cs(i*math.pi/5)) for i in range(10)], .06, _c('ffd23e', .3, .9), None, l_, .015, (0, 0, r_)) for l_, r_ in (((0, -.66, 0), 0), ((.66, 0, 0), rad(90)))]
# ------------------------------------------------ Socken und Handtuch
def _a3sockenteile(par, col, s_=1.):
    W = _c('f6f3ec', .85, .05, bump=.6, bscale=30); C_ = _c(col, .85, .05, bump=.6, bscale=30); a = tube([(0, 0, 0)]*4, .30*s_, W, par); b_ = tube([(0, 0, 0)]*2, .325*s_, C_, par); f = sph(.31*s_, C_, par); h = sph(.27*s_, C_, par); r = [torus(.302*s_, .028*s_, C_, par) for _ in range(2)]; return a, b_, f, h, r
@M('socke_gross', (2.6, 3.0, .15, 0), 0, anim='still_an', px=900, frames=40)
def _(J):     # grosse Ringelsocke, wackelt mit der Spitze
    a, b_, f, h, r = _a3sockenteile(None, 'e8453f', 1.25)
    def an(u):
        w = sn(2*math.pi*u); z = -.62+.16*w; setp(a, [(-.35, 0, 1.05), (-.36, 0, .15), (-.18, 0, -.62), (.78, 0, z)]); setp(b_, [(-.35, 0, 1.30), (-.35, 0, .92)]); f.location = (.86, 0, z+.01); h.location = (-.30, .0, -.60); h.scale = (1.12, 1.12, 1.05); [setattr(q, 'location', (-.355, 0, zz)) for q, zz in zip(r, (.55, .22))]
    return an
def _a3fuesse(col):
    T_ = _c('f1f2f6', .62, .08, bump=.15, bscale=26); L = []
    for s in (-1, 1): e = empty(None, (s*.42, 0, 0)); tube([(0, 0, 1.6), (0, 0, .55)], .34, T_, e); torus(.33, .07, T_, e, (0, 0, .55)); L.append((s, e, _a3sockenteile(e, col, .82)))
    def an(u):
        for s, e, (a, b_, f, h, r) in L: w = sn(2*math.pi*(u*2+(.25 if s > 0 else 0))); z = -.62+.10*w; x = s*.16; setp(a, [(0, 0, .5), (0, 0, 0), (0, .02, -.52), (x, -.52, z)]); setp(b_, [(0, 0, .46), (0, 0, .30)]); f.location = (x, -.58, z); h.location = (0, .04, -.55); [setattr(q, 'location', (0, 0, zz)) for q, zz in zip(r, (.12, -.08))]; e.rotation_euler = (rad(4*sn(2*math.pi*u)), rad(3*w), 0)
    return an
for n_, c_ in (('rot', 'e8453f'), ('blau', '2f8fe8'), ('gelb', 'f5a81c')): M(f'fuesse_{n_}', (2.2, 2.9, 0, .30), 12, anim='still_an', px=620, frames=40)(lambda J, c_=c_: _a3fuesse(c_))
@M('handtuch', (2.5, 2.6, 0, 0), 0, anim='still_an', px=760, frames=40)
def _(J):     # weht leicht; eine Ecke ist abgeschnitten
    N_, K_ = 50, 50; v = [(0, 0, 0)]*(N_*K_); f = [(i*K_+j, i*K_+j+1, (i+1)*K_+j+1, (i+1)*K_+j) for i in range(N_-1) for j in range(K_-1) if not (i > 34 and j > 31)]; me = bpy.data.meshes.new('h'); me.from_pydata(v, [], f); o = bpy.data.objects.new('h', me); C.objects.link(o); T_ = _c('7fd0f2', .9, .02, bump=.9, bscale=60); W = _c('ffffff', .9, .02, bump=.9, bscale=60); fin(o, T_, None); o.data.materials.append(W); q = o.modifiers.new('s', 'SOLIDIFY'); q.thickness = .07; q = o.modifiers.new('u', 'SUBSURF'); q.levels = q.render_levels = 1
    for p in o.data.polygons: i = p.vertices[0]//K_; p.material_index = 1 if i in (5, 6, 7, 10, 38, 41, 42, 43) else 0
    def an(u):
        w = 2*math.pi*u
        for i in range(N_):
            for j in range(K_): x, z = j/(K_-1)-.5, i/(N_-1); me.vertices[i*K_+j].co = (1.9*x*(1-.10*sn(3.1*z)), .16*sn(9*x+2.2*z+w)*(.3+z)+.05*sn(17*x-w), 1.0-2.05*z+.05*sn(6*x+w)*z)
        me.update()
    return an
@M('handtuch_pfropf', (1.7, 1.5, 0, 0), 0, amp=12, px=420)
def _(J): _noisy(sph(.55, _c('7fd0f2', .9, .02, bump=.9, bscale=40), None, (0, 0, 0), (1, .8, .85), seg=64), .20, 2.6, 5); [tube([(-.42, -.26, .12-.2*i), (0, -.52, .22-.2*i), (.42, -.28, .10-.2*i)], .045, _c('ffffff', .9, .02)) for i in range(2)]
@M('socke_pfropf', (1.7, 1.5, 0, 0), 0, amp=12, px=420)
def _(J): _noisy(sph(.55, _c('f6f3ec', .85, .05, bump=.8, bscale=30), None, (0, 0, 0), (1, .8, .85), seg=64), .20, 2.6, 9); [tube([(-.44, -.24, .16-.26*i), (0, -.52, .26-.26*i), (.44, -.26, .14-.26*i)], .075, _c('e8453f', .85, .05, bump=.6, bscale=30)) for i in range(2)]
@M('meerboden', (5.4, 4.2, 0, -1.3), 9, anim='still', px=1500)
def _(J):     # offenes Meer bis zum Horizont, fuellt das Bild wie moonfloor
    import numpy as np; RR = 7.0; bpy.ops.mesh.primitive_uv_sphere_add(radius=RR, segments=720, ring_count=360); o = bpy.context.object; me = o.data; n = len(me.vertices); co = np.empty(n*3); me.vertices.foreach_get('co', co); co = co.reshape(-1, 3); u_ = co/RR; h = np.zeros(n)
    for i in np.nonzero(co[:, 2] > 2)[0]: v = Vector(u_[i]); h[i] = .07*noise.noise(Vector((v.x*9, v.y*22, 1)))+.035*noise.noise(Vector((v.x*24, v.y*52, 5)))
    co += u_*h[:, None]; me.vertices.foreach_set('co', co.ravel()); me.update(); fin(o, _c('1f7fc4', .12, 1, bump=.15, bscale=24), None, (0, 0, -RR))
