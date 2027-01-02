"""planeten k1 (2.1.2027): «du» (Testperson in Jeans und roten Turnschuhen), voller und leerer Raumanzug in gross, Ausruestungs-Regal, grosser offener Schuh, Gluecksrad,
Wand der Vakuumkammer mit Bullauge, Mund mit kochender Zunge, Lunge aus zwei Ballons, leeres Regelschild."""
ROLLEN['du'] = dict(skin='hell', hair='4a2c1c', style='kurz', top='18b8a6', leg='34507a', shoe='e8302c', out='pulli', h=1.06)
def _k1teile(an): d = dict(zip(an.__code__.co_freevars, [c.cell_contents for c in an.__closure__])); a = d.get('arms'); a and d.update(zip(a.__code__.co_freevars, [c.cell_contents for c in a.__closure__])); return d
def _k1fig(rolle, bew): globals()['A'] = bew; return human(dict(ROLLEN[rolle]), bew)
for _b in ('idle', 'shock', 'float', 'walk'):
    def _mk(b):
        @M(f'du_{b}', (2.6, 3.55, 0, .37), 5, anim='person', px=1040)
        def _(J): return _k1fig('du', b)
    _mk(_b)
@M('du_backen', (2.6, 3.55, 0, .37), 5, anim='still_an', px=1040, frames=40, step=2)
def _(J):     # haelt die Luft an: dicke rote Backen, Arme angelegt; zittert (Schleife)
    an = _k1fig('du', 'idle'); T_ = _k1teile(an); H = T_['H']; R_ = mat('ff8f86', .45, coat=.3, sss=.2); S_ = mat('f6b79a', .45, coat=.2, sss=.2); B = [sph(.235, S_, H, (s*.27, -.33, -.10), (1, .85, .92)) for s in (-1, 1)]; [sph(.105, R_, H, (s*.31, -.50, -.08), (1, .35, .8), (0, 0, s*rad(28))) for s in (-1, 1)]; mu = torus(.045, .022, mat('b8433f', .5), H, (0, -.50, -.12), (rad(90), 0, 0))
    def f(u): an(u*.0+.02); T_['smile'].hide_render = True; T_['MO'].hide_render = True; w = 2*math.pi*u; [setattr(b, 'scale', (1+.05*sn(3*w), .85+.04*sn(3*w), .92+.05*sn(3*w))) for b in B]; H.rotation_euler = (rad(-5), rad(1.4*sn(6*w)), 0); [setattr(e, 'scale', (1.15, 1, 1.25)) for e in T_['EY']]
    return f
@M('anzug_voll', (2.6, 3.55, 0, .37), 5, anim='person', px=1040)
def _(J): return _k1fig('astronaut_visier', 'idle')
@M('anzug_leer', (2.9, 4.2, 0, .25), 5, anim='still_an', px=1230, frames=40, step=2)
def _(J):     # leerer Anzug ohne Helm an einem gelben Haken, Arme und Beine baumeln (Schleife); Halsring mit dunkler Oeffnung
    an = _k1fig('astronaut_visier', 'idle'); T_ = _k1teile(an); b, H = T_['b'], T_['H']; Y_ = mat('ffc02e', .25, coat=.9, metal=.2); K_ = mat('2b2f45', .35, metal=.5); cyl(.25, .05, mat('10121f', .7), b, (0, 0, .405), bev=0); torus(.27, .05, mat('3f6fd8', .35, coat=.6), b, (0, 0, .45))
    tube([(-.33, .22, .30), (-.20, .24, .74), (0, .24, .88), (.20, .24, .74), (.33, .22, .30)], .045, Y_, b); tube([(0, .20, .76), (.13, .20, .84), (.15, .20, .99), (.02, .20, 1.10), (0, .20, 1.24)], .055, K_, b); box((.34, .26, .26), Y_, b, (0, .2, 1.36), bev=.06); [box((.06, .27, .27), K_, b, (x, .2, 1.36), (0, rad(28), 0), bev=.01) for x in (-.09, .07)]
    def f(u):
        an(.02); w = 2*math.pi*u; s, s2 = sn(w), sn(w-.9); H.scale = (.001,)*3; H.location = (0, .1, .2); b.location = (0, 0, 0); b.rotation_euler = (0, rad(5*s), rad(8*sn(w+.5)))
        for i, (q, sd) in enumerate(zip(T_['AR'], (-1, 1))): p = [(sd*.33, 0, .20), (sd*.43+.05*s2, -.02, -.10), (sd*.42+.12*s2, -.02, -.42)]; setp(q, p); T_['HA'][i].location = (p[2][0]+.02*s2, -.02, -.52)
        for i, sd in enumerate((-1, 1)): setp(T_['LG'][i], [(sd*.17, 0, -.5), (sd*.17+.06*s2, 0, -.76), (sd*.16+.13*s2, .02, -1.0)]); T_['FT'][i].location = (sd*.17+.15*s2, -.05, -1.10); T_['FT'][i].rotation_euler = (rad(28), 0, 0)
    return f
@M('ausruestung', (9.6, 5.9, 0, .12), 0, anim='still', px=1750)
def _(J):     # grosses Regal: 2 Boeden mit je 4 Faechern (Faecher-Mitte x = -3.3 -1.1 1.1 3.3, Boden bei z = .10 und -2.25), Schild oben
    V_ = _c('5b3a9e', .5, .4); V2 = _c('2b1d57', .7, .1); G_ = _c('ffb02e', .28, .9); W_ = _c('fff3dc', .4, .6); K_ = _c('20163f', .8, 0); box((9.1, .10, 4.6), K_, None, (0, .62, -.10), bev=0)
    for x in (-3.3, -1.1, 1.1, 3.3):
        for z in (1.12, -1.20): outline(rrect(1.98, 1.96, .22), .06, V2, None, (x, .50, z), .02)
    for x in (-4.45, -2.2, 0, 2.2, 4.45): box((.22 if abs(x) < 4 else .30, 1.1, 4.7), V_, None, (x, .05, -.10), bev=.05)
    for z in (.0, -2.36, 2.24): box((9.25, 1.25, .20), G_, None, (0, 0, z), bev=.06)
    outline(rrect(5.1, .92, .28), .30, G_, None, (0, -.30, 2.55), .09); outline(rrect(4.84, .68, .20), .10, V2, None, (0, -.48, 2.55), .03); text('AUSRÜSTUNG', .50, W_, None, (0, -.56, 2.55), .03); [sph(.075, _c('fff0a0', .2, emit=1.6), None, (s*(2.62+.0), -.50, 2.55)) for s in (-1, 1)]
    [box((.5, .9, .22), V_, None, (s*3.9, .1, -2.56), bev=.05) for s in (-1, 1)]
@M('schuh_offen', (4.9, 3.9, .05, .42), 16, anim='still_an', px=1300, frames=40, step=1)
def _(J):     # grosser roter Turnschuh, Spitze rechts vorn: 0 Schnuersenkel liegen lose, 39 fast eine Schleife (nie fertig gebunden)
    import numpy as np; R_ = _c('e8302c', .45, .5, bump=.15, bscale=20); R2 = _c('b81f24', .5, .4, bump=.15, bscale=20); W_ = _c('fbfaf6', .4, .6); L_ = _c('fff7e6', .55, .2, bump=.25, bscale=60); I_ = _c('5a1218', .8, 0); e = empty(ROOT); ROOT.rotation_euler = (0, 0, rad(-26))
    lathe([(0, -.14), (1, -.14), (1.03, 0), (1, .14), (0, .14)], W_, None, (0, 0, -.72), sy=1).scale = (1.62, .62, 1); lathe([(0, -.05), (1, -.05), (1, .05), (0, .05)], _c('e8302c', .4, .5), None, (0, 0, -.74), sy=1).scale = (1.655, .645, 1)
    def form(co, f): co[:] = f(co)
    def kug(m, f, seg=96):
        o = sph(1, m, None, seg=seg); me = o.data; n = len(me.vertices); co = np.empty(n*3); me.vertices.foreach_get('co', co); co = f(co.reshape(-1, 3)); me.vertices.foreach_set('co', co.ravel()); me.update(); return o
    def korpus(c):      # Ferse hoch, vorn flach
        x, y, z = c[:, 0], c[:, 1], c[:, 2]; X = x*1.52; h = np.interp(x, [-1, -.8, -.35, .05, .45, .8, 1], [1.02, 1.12, 1.10, .86, .60, .48, .42]); return np.stack([X, y*np.interp(x, [-1, 0, .6, 1], [.50, .50, .56, .50]), -.64+np.maximum(z, -.1)*h], 1)
    k_ = kug(R_, korpus); kug(W_, lambda c: np.stack([.98+c[:, 0]*.56, c[:, 1]*.55, -.66+np.maximum(c[:, 2], -.05)*.44], 1))
    sph(1, I_, None, (-.66, 0, .40), (.52, .33, .12), (0, rad(-8), 0)); torus(.47, .105, W_, None, (-.68, 0, .40), (0, rad(-8), 0), (1.12, .74, .9))
    z_ = outline([(-.28, -.1), (.28, -.1), (.30, .72), (.18, .92), (-.18, .92), (-.30, .72)], .10, R2, None, (-.06, 0, .12), .04); z_.rotation_euler = (rad(90-38), 0, rad(90))
    outline([(.10, .34), (-.30, -.06), (-.04, -.06), (-.16, -.40), (.28, .06), (.02, .06)], .07, _c('ffc02e', .3, .8), None, (-.52, -.50, -.14), .02)
    P_ = [(-.10+.25*i, .33-.17*i) for i in range(4)]       # Oesen-Reihen
    for s in (-1, 1): [torus(.055, .022, _c('c9cedb', .2, .8, metal=.7), None, (x, s*.33, z-.02), (rad(s*48), 0, 0)) for x, z in P_]
    for i in range(3): (x, z), (x2, z2) = P_[i+1], P_[i]; [tube([(x, s*.33, z+.02), ((x+x2)/2, 0, (z+z2)/2+.13+.02*s), (x2, -s*.33, z2+.02)], .052, L_) for s in (-1, 1)]
    (x0, z0) = P_[0]; o0 = (x0-.06, z0+.12)
    K = {-1: [[(x0, -.33, z0+.02), (x0+.10, -.62, z0-.06), (x0+.35, -.78, -.42), (x0+.80, -.98, -.80), (x0+1.25, -1.20, -.84), (x0+1.62, -1.02, -.84)],
              [(x0, -.33, z0+.02), (x0+.02, -.10, z0+.22), (x0+.06, .25, z0+.48), (x0+.12, .62, z0+.72), (x0+.18, .95, z0+.84), (x0+.22, 1.2, z0+.80)],
              [(x0, -.33, z0+.02), (x0+.02, -.02, z0+.20), (x0+.10, -.50, z0+.72), (x0+.05, -.95, z0+.62), (x0+.05, -.55, z0+.30), (x0+.22, -.85, z0-.25)]],
         1: [[(x0, .33, z0+.02), (x0-.05, .60, z0+.0), (x0+.10, .85, -.45), (x0-.25, 1.05, -.80), (x0-.60, 1.35, -.84), (x0-.95, 1.25, -.84)],
             [(x0, .33, z0+.02), (x0+.0, .10, z0+.24), (x0-.02, -.25, z0+.50), (x0-.02, -.62, z0+.74), (x0, -.95, z0+.84), (x0+.02, -1.2, z0+.78)],
             [(x0, .33, z0+.02), (x0+.0, .02, z0+.24), (x0-.05, .50, z0+.78), (x0-.05, .95, z0+.68), (x0+.0, .55, z0+.34), (x0+.12, .85, z0-.20)]]}
    T_ = {s: tube(K[s][0], .060, L_) for s in (-1, 1)}; E_ = {s: cyl(.072, .22, _c('e8302c', .3, .9), None, (0, 0, 0), bev=.02) for s in (-1, 1)}; rs = lambda x: (lambda q: q*q*(3-2*q))(max(0., min(1., x)))
    def f(u):
        b = u*40
        for s in (-1, 1):
            p = [Vector(a).lerp(Vector(b_), rs((b-4)/12)).lerp(Vector(c), rs((b-20)/17)) for a, b_, c in zip(*K[s])]; j = .05*sn(b*.9+s)*(.3 if b < 4 else 1); p[4].z += j; p[5].z += j*1.6; setp(T_[s], p); d = (p[5]-p[4]).normalized(); E_[s].location = p[5]+d*.10; E_[s].rotation_euler = d.to_track_quat('Z', 'Y').to_euler()
    return f
@M('gluecksrad', (4.5, 4.5, 0, 0), 0, anim='still', px=1180)
def _(J):     # Scheibe mit 8 Feldern (Feld 0 oben, im Uhrzeigersinn), Felder leer: Planeten in der Szene daraufsetzen (Radius 1.32); dreht sich in der Szene
    F_ = ('ff5a4a', 'ffb02e', '2fb8e8', '8a5be8', '36bf62', 'ff7ab0', '3f6fd8', 'ff8a24'); G_ = _c('ffc02e', .22, .9, metal=.35)
    for i, c in enumerate(F_):
        a = [rad(45*i-22.1+44.2*k/14) for k in range(15)]; outline([(0.02*sn(rad(45*i)), 0.02*cs(rad(45*i)))]+[(1.95*sn(q), 1.95*cs(q)) for q in a], .20, _c(c, .4, .5), None, (0, .05, 0), .02)
    torus(2.02, .14, G_, None, (0, 0, 0), (rad(90), 0, 0)); [sph(.075, _c('fff6dc', .2, 1, emit=.7), None, (2.02*sn(rad(22.5+45*i/2)), -.13, 2.02*cs(rad(22.5+45*i/2)))) for i in range(16)]; [box((.05, .12, 1.5), _c('fff3dc', .4, .5), None, (1.2*sn(rad(22.5+45*i)), -.05, 1.2*cs(rad(22.5+45*i))), (0, rad(22.5+45*i), 0), bev=.015) for i in range(8)]
    cyl(.50, .26, G_, None, (0, -.08, 0), (rad(90), 0, 0), bev=.07); outline([((.33 if i % 2 == 0 else .15)*sn(i*math.pi/5), (.33 if i % 2 == 0 else .15)*cs(i*math.pi/5)) for i in range(10)], .10, _c('ffffff', .3, .8), None, (0, -.24, 0), .03)
@M('gluecksrad_zeiger', (1.1, 1.3, 0, 0), 0, anim='still', px=420)
def _(J): outline([(-.42, .42), (.42, .42), (.10, -.48), (-.10, -.48)], .30, _c('e8302c', .22, 1), None, (0, 0, 0), .10); cyl(.15, .40, _c('ffc02e', .25, .9, metal=.4), None, (0, -.05, .20), (rad(90), 0, 0), bev=.04)
@M('vakuumkammer', (11.4, 6.5, 0, 0), 0, anim='still', px=2160)
def _(J):     # Wand einer grossen Vakuumkammer (fuellt das Querformat), echtes Loch als Bullauge: Mitte x 0, z .10, Radius 2.05
    S1, S2 = mat('8fa0bd', .42, metal=.35, coat=.35, bump=.06, bscale=7), mat('7f90ae', .42, metal=.35, coat=.35, bump=.06, bscale=7); D_ = mat('3a4462', .5, metal=.3); G_ = mat('d5dbe8', .22, metal=.75, coat=.4); Y_ = mat('ffc02e', .3, coat=.8); K_ = mat('20263c', .45, metal=.3); R_ = mat('e8453f', .28, coat=1); B_ = mat('3f6fd8', .35, coat=.7)
    def loch(o, r=2.05): bpy.ops.mesh.primitive_cylinder_add(radius=r, depth=5, vertices=160, location=(0, .5, .10), rotation=(rad(90), 0, 0)); c = bpy.context.object; c.hide_render = True; m_ = o.modifiers.new('l', 'BOOLEAN'); m_.object = c; m_.operation = 'DIFFERENCE'; m_.solver = 'EXACT'
    loch(box((12, .1, 7), D_, None, (0, .85, 0), bev=0))
    for i in range(5):
        for j in range(3):
            o = box((2.36, .24, 2.24), (S1, S2)[(i+j) % 2], None, (-4.8+2.4*i, .70, -2.3+2.3*j), bev=.05)
            if 1 <= i <= 3: loch(o)
            [sph(.055, G_, None, (-4.8+2.4*i+a*1.02, .57, -2.3+2.3*j+b*.96), (1, .5, 1)) for a in (-1, 1) for b in (-1, 1) if i in (0, 4) or j != 1 and abs(b+j-1) > 1.5]
    torus(2.30, .30, S2, None, (0, .45, .10), (rad(90), 0, 0)); torus(2.10, .10, G_, None, (0, .22, .10), (rad(90), 0, 0)); torus(2.58, .07, K_, None, (0, .42, .10), (rad(90), 0, 0)); [(cyl(.105, .16, G_, None, (2.34*cs(a), .12, .10+2.34*sn(a)), (rad(90), 0, 0), bev=.03, v=6)) for a in [i*math.pi/10+.1 for i in range(20)]]
    for s in (-1, 1): tube([(s*5.1, .45, 3.4), (s*5.1, .40, 1.2), (s*4.95, .38, .5), (s*4.6, .30, .2), (s*3.5, .3, .2), (s*2.5, .4, .2)] if s < 0 else [(5.15, .45, 3.4), (5.15, .40, -3.4)], .17, B_ if s < 0 else G_); 
    [torus(.19, .06, G_, None, (x, .33, z), r) for x, z, r in ((-5.1, 2.2, (0, 0, 0)), (-3.9, .2, (0, rad(90), 0)), (-3.0, .2, (0, rad(90), 0)), (5.15, 2.3, (0, 0, 0)), (5.15, -2.3, (0, 0, 0)))]
    E = empty(None, (-3.45, .05, .2)); torus(.52, .075, R_, E, (0, -.25, 0), (rad(90), 0, 0)); [box((1.0, .07, .09), R_, E, (0, -.25, 0), (0, rad(60*i), 0), bev=.03) for i in range(3)]; cyl(.13, .42, G_, E, (0, -.12, 0), (rad(90), 0, 0))
    box((12, .14, .40), K_, None, (0, .50, -3.02), bev=.02); [outline([(-.20, -.15), (.04, -.15), (.20, .15), (-.04, .15)], .05, Y_, None, (-5.7+.55*i, .42, -3.02), .01) for i in range(22)]
    outline(rrect(3.9, .56, .14), .14, K_, None, (0, .22, 2.92), .04); text('VAKUUMKAMMER', .36, mat('fff3dc', .4, emit=.25), None, (0, .12, 2.92), .02)
@M('zunge_kocht', (4.6, 3.7, 0, 0), 4, anim='still_an', px=1240, frames=40, step=2)
def _(J):     # grosser Comic-Mund: Zunge mit Spucke, Blaeschen wachsen und platzen (Schleife, harmlos)
    import numpy as np; from random import Random; L_ = mat('eaa886', .55, coat=.1, sss=.15); I_ = mat('5a0f1e', .7, coat=.1); Z_ = mat('ff7f8e', .30, coat=.9, sss=.25, bump=.10, bscale=34); T_ = mat('fffdf4', .2, coat=1); W_ = mat('bfeaff', .04, coat=1, alpha=.34, emit=.10); H_ = mat('ffffff', .1, emit=1.2)
    W = np.linspace(0, 2*math.pi, 80, endpoint=False); um = [(1.85*cs(a)*(1+.05*cs(2*a)), (1.18 if sn(a) > 0 else 1.45)*sn(a)) for a in W]; outline(um, .2, I_, None, (0, .75, 0), .02)
    o = tube([(x, .05, z) for x, z in um[::2]], .17, L_); o.data.splines[0].use_cyclic_u = True
    for i in range(-3, 4): x = i*.44; z = 1.06-.13*abs(i)**1.55*.55; box((.41, .26, .58-.045*abs(i)), T_, None, (x, .18, z-.24), (0, rad(-3*i), 0), bev=.10)
    def zu(p):      # Hoehe der Zunge
        x, y = p; return 0
    zg = sph(1, Z_, None, (0, .02, -.82), (1.34, .72, .86), (rad(-16), 0, 0), seg=96); tube([(0, -.66, -1.25), (0, -.74, -.86), (0, -.60, -.38), (0, -.34, -.08)], .020, mat('ee6a7c', .4, coat=.6))
    sph(1, mat('d8f4ff', .03, coat=1, alpha=.20), None, (0, -.02, -.78), (1.37, .76, .88), (rad(-16), 0, 0), seg=96)
    R = Random(7); BL = []
    for i in range(30):
        a, q = R.uniform(0, 6.283), R.uniform(.05, .92)**.5; x, z = 1.22*q*cs(a), .78*q*sn(a); d = 1-(x/1.34)**2-(z/.86)**2
        if d < .03: continue
        y = -.74*d**.5; c = Vector((x, y*.96-.06*z, -.82+z*.97-.16*abs(y)*.2)); e = empty(None, c); sph(.145, W_, e, seg=32); sph(.032, H_, e, (-.05, -.118, .06), seg=12); BL.append((e, c, R.random(), R.uniform(.6, 1.5), R.choice((1, 1, 2))))
    FL = [empty(None, (0, 0, 0)) for _ in range(7)]; PH = [(R.uniform(-1, 1), R.random(), R.uniform(.5, 1)) for _ in FL]; [(sph(.10, W_, e, seg=24), sph(.024, H_, e, (-.035, -.085, .04), seg=10)) for e in FL]
    def f(u):
        zg.scale = (1.34, .72, .86+.018*sn(4*math.pi*u))
        for e, c, ph, g, n in BL: q = (u*n+ph) % 1; s = g*(q**.55 if q < .88 else max(.001, 1-(q-.88)/.05)); e.scale = (max(.001, s),)*3; e.location = (c.x, c.y-.05*s, c.z+.05*q)
        for e, (x, ph, g) in zip(FL, PH): q = (u+ph) % 1; e.location = (x+.10*sn(7*q+ph*9), -.80, -.55+1.15*q); e.scale = (max(.001, g*min(1, q*6)*(1 if q < .9 else max(.001, 1-(q-.9)/.08))),)*3
    return f
@M('lungenballons', (4.5, 4.1, 0, -.05), 2, anim='still_an', px=1230, frames=40, step=2)
def _(J):     # Lunge aus zwei rosa Ballons an einer Luftroehre: 0 normal, 39 viel zu gross und fast durchsichtig gespannt
    import numpy as np; C0, C1 = [np.array(srgb(c)) for c in ('ff6f86', 'ffb3bd')]; M_ = mat('ff6f86', .18, coat=1, sss=.15); R_ = mat('f4e3d4', .4, coat=.5); A_ = mat('e9b9a8', .4, coat=.6); tube([(0, 0, 1.85), (0, 0, 1.45), (0, 0, 1.05)], .17, A_); [torus(.175, .045, R_, None, (0, 0, 1.78-.16*i)) for i in range(5)]; ST = [tube([(0, 0, 1.10), (s*.18, 0, .92), (s*.45, 0, .70)], .12, A_) for s in (-1, 1)]; LU = []
    for s in (-1, 1):
        o = sph(1, M_, None, seg=112); me = o.data; n = len(me.vertices); co = np.empty(n*3); me.vertices.foreach_get('co', co); co = co.reshape(-1, 3); x, y, z = co[:, 0]*s, co[:, 1], co[:, 2]; br = np.interp(z, [-1, -.6, 0, .6, 1], [1.02, 1.05, .92, .68, .55]); X = x*br; X = np.where(X < 0, X*.72, X); X -= .16*np.exp(-((z+.35)/.35)**2)*(x < 0)*abs(x)*(-1 if s > 0 else -.3); co = np.stack([X*s, y*.72*br, z*1.28-.10*np.clip(x, 0, 1)**2*(z < 0)], 1); me.vertices.foreach_set('co', co.ravel()); me.update(); e = empty(None, (s*.42, 0, .72)); o.parent = e; o.location = (s*.24, 0, -1.02); k = cone(.07, .13, .18, M_, e, (s*.0, 0, .03), (0, rad(-s*35), 0)); torus(.085, .03, mat('e0475f', .3, coat=.8), e, (0, 0, .09), (0, rad(-s*35), 0)); LU.append((e, s))
    b_ = M_.node_tree.nodes['Principled BSDF'].inputs
    def f(u):
        q = u*40/39; k = q*q*(3-2*q); w = .012*sn(q*46)*q
        for e, s in LU: e.scale = (.60+.52*k+w, .62+.42*k, .74+.30*k-w)
        b_['Base Color'].default_value = tuple(C0*(1-k)+C1*k); b_['Alpha'].default_value = 1-.22*k
    return f
@M('regelschild', (4.3, 3.9, 0, -.15), 0, anim='still', px=1100)
def _(J):     # leeres Warnschild am Pfosten mit Lampe; Schrift in der Szene darauf (Feld 3.3 x 1.5, Mitte z .55)
    Y_ = _c('ffc02e', .28, .9); K_ = _c('1d2036', .45, .5); W_ = _c('fffaf0', .45, .4); G_ = _c('b7bdcc', .28, .7, metal=.6); cyl(.11, 3.0, G_, None, (0, .25, -.95)); cyl(.55, .14, K_, None, (0, .25, -2.0), bev=.05); outline(rrect(4.0, 2.2, .34), .26, Y_, None, (0, 0, .55), .10)
    for s in (-1, 1): [outline([(-1.72+.43*i, -.10), (-1.50+.43*i, -.10), (-1.36+.43*i, .10), (-1.58+.43*i, .10)], .04, K_, None, (0, -.13, .55+s*.93), .01) for i in range(8)]
    outline(rrect(3.62, 1.56, .22), .08, W_, None, (0, -.13, .55), .03); [cyl(.06, .05, G_, None, (x, -.14, .55), (rad(90), 0, 0)) for x in (-1.90, 1.90)]
