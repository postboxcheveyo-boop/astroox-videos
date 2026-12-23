"""Apollo 12 und der Blitz (23.12.2026, Short apollo12-blitz): Kippschalter, Schalterwand, Warntafel, Sicherungen, Pult in Houston, Zahlensalat, Abbruch-Knopf, Eiffelturm, Fallschirmpaket, Stecker, Startplatz"""
ROLLEN['aaron'] = dict(skin='hell', hair='b0672c', style='kurz', top='f6f6f8', leg='4a5570', shoe='241c1c', out='hemd', tie='e8453f', kopfhoerer=1, h=1.06)
ROLLEN['flugdir'] = dict(skin='hell', hair='23202b', style='scheitel', top='e9edf6', leg='2f3448', shoe='241c1c', out='hemd', tie='2a8f7a', kopfhoerer=1, h=1.12)
CREW.update(pete=dict(hair='e0b45c', style='kurz', skin='hell', h=1.02), alan=dict(hair='5a3a22', style='scheitel', skin='hell', h=1.10), dick=dict(hair='1f1a20', style='kurz', skin='hell', h=1.07))
for w_, a_ in [('pete', a) for a in ('shock', 'cheer', 'idle', 'wave')] + [('alan', a) for a in ('shock', 'cheer', 'point', 'wave')] + [('dick', a) for a in ('shock', 'cheer', 'wave')]:
    M(f'{w_}_{a_}', (2.6, 3.55, 0, .37), 5, anim='person')(lambda J, w_=w_, a_=a_: _crew(w_, a_))
def _parme(f, pose):     # eigene Armhaltung ueber eine fertige Bewegung legen: pose(s, u) -> 3 Punkte
    b = ROOT.children[0]; tb = [o for o in b.children if o.type == 'CURVE' and len(o.data.splines[0].bezier_points) == 3 and abs(o.data.bevel_depth-.095) < 1e-4]; hn = [o for o in b.children if o.type == 'MESH' and abs(max(v.co.x for v in o.data.vertices)-.115) < 1e-3]
    def an(u):
        f(u)
        for o, h, s in zip(tb[-2:], hn[-2:], (-1, 1)): q = pose(s, u); setp(o, q); d = (Vector(q[2])-Vector(q[1])).normalized(); h.location = Vector(q[2])+d*.06
    return an
@M('flugdir_pst', (2.6, 3.55, 0, .37), 5, anim='person')
def _(J): return _parme(human(ROLLEN['flugdir'], 'shock'), lambda s, u: ((s*.33, 0, .22), (s*.50, -.34, .24), (s*.13, -.60, .60+.012*sn(4*math.pi*u))))     # haelt sich den Mund zu
@M('pete_ratlos', (2.6, 3.55, 0, .37), 5, anim='person')
def _(J): return _parme(_crew('pete', 'think'), lambda s, u: ((s*.33, 0, .26), (s*.54, -.16, .0+.05*sn(4*math.pi*u)), (s*.84, -.34, .16+.07*sn(4*math.pi*u))))     # zuckt mit den Schultern
# ------------------------------------------------ Schalter
def _schrauben(m, w, h, y=-.1): [(cyl(.09, .06, m, None, (sx*w, y, sz*h), (rad(90), 0, 0), bev=.015), box((.13, .02, .025), _c('3a3f55'), None, (sx*w, y-.035, sz*h), (0, rad(35+40*sx*sz), 0), bev=0)) for sx in (-1, 1) for sz in (-1, 1)]
@M('kippschalter', (3.1, 4.1, 0, 0), 7, anim='still_an', px=1000, frames=40, step=2)
def _(J):     # Bild 0 = NORMAL (oben), 38 = AUX (unten)
    P_ = _c('77809c', .45, .5); W = _c('fffaf0', .5); G = _c('d3d7e4', .18, .8, metal=.8); K = _c('1c1f30', .5); outline(rrect(2.7, 3.7, .28), .24, P_, None, (0, .05, 0), .05); outline(rrect(2.36, 3.36, .2), .06, _c('59617d', .55, .3), None, (0, -.09, 0), .02); _schrauben(G, 1.05, 1.55, -.13)
    text('SCE', .52, W, None, (0, -.13, 1.40), .02); text('NORMAL', .30, W, None, (0, -.13, 1.0), .015); outline(rrect(1.24, .48, .14), .07, _c('ffb52e', .35, .7), None, (0, -.13, -1.40), .02); text('AUX', .38, K, None, (0, -.18, -1.40), .015)
    cyl(.46, .10, G, None, (0, -.16, -.12), (rad(90), 0, 0), v=6, bev=.02); cyl(.33, .22, G, None, (0, -.24, -.12), (rad(90), 0, 0), bev=.03); [torus(.33, .018, _c('8d93a8', .3, metal=.7), None, (0, -.22-.05*i, -.12), (rad(90), 0, 0)) for i in range(3)]
    e = empty(None, (0, -.26, -.12)); lathe([(0, 0), (.10, .0), (.11, .3), (.19, .92), (.20, 1.02), (.14, 1.14), (0, 1.17)], G, e, sy=1); sph(.215, _c('ff4a3a', .25, .9), e, (0, 0, 1.0), (1, 1, .95))
    def an(u): q = min(1, u*40/38); q = q*q*(3-2*q); e.rotation_euler = (rad(90-46+88*q), 0, 0)
    return an
SWN, SWZ = 8, 9
@M('schalterwand', (5.0, 5.8, 0, 0), 5, anim='still', px=1600)
def _(J):     # Wand voller Schalter, fuellt das Bild; Schalter (Spalte i, Reihe j) liegt bei x = -2.1+.6*i, z = 2.4-.6*j
    import random; r = random.Random(5); P_ = _c('5d6683', .5, .35); W = _c('e9ecf5', .5); G = _c('d3d7e4', .2, .8, metal=.8); K = _c('23273c', .55); box((5.4, .2, 6.2), P_, None, (0, .1, 0), bev=0)
    for j in range(SWZ):
        for i in range(SWN):
            x, z = -2.1+.6*i, 2.4-.6*j; outline(rrect(.50, .52, .06), .03, K, None, (x, -.01, z), .008); a = r.random(); box((r.uniform(.18, .34), .01, .035), W, None, (x, -.04, z+.20), bev=0); box((r.uniform(.12, .28), .01, .035), W, None, (x, -.04, z-.21), bev=0)
            if (i, j) != (4, 4) and a < .16: cyl(.12, .10, K, None, (x, -.07, z), (rad(90), 0, 0), bev=.02); cyl(.10, .12, _c('9aa2bd', .3, .6), None, (x, -.10, z), (rad(90), 0, 0), bev=.03); box((.03, .02, .12), W, None, (x, -.17, z+.03), (0, rad(r.uniform(-60, 60)), 0), bev=0)
            elif (i, j) != (4, 4) and a < .27: outline(rrect(.32, .18, .04), .06, _c(r.choice(['2f9f5f', 'd8a02c', '3a78c9']), .3, .8, emit=.15), None, (x, -.05, z), .015)
            else:
                cyl(.095, .05, G, None, (x, -.05, z), (rad(90), 0, 0), v=6, bev=.008); e = empty(None, (x, -.06, z)); up = (i, j) == (4, 4) or r.random() < .7; e.rotation_euler = (rad(90-(48 if up else -48)), 0, 0); lathe([(0, 0), (.028, 0), (.05, .22), (.045, .27), (0, .29)], G, e, sy=1, n=24)
                if r.random() < .35 and (i, j) != (4, 4): [tube([(x+s*.19, -.02, z-.10), (x+s*.19, -.22, z), (x+s*.19, -.02, z+.10)], .016, G) for s in (-1, 1)]
    [box((5.4, .02, .03), _c('d9deec', .5), None, (0, -.01, z), bev=0) for z in (1.5+.0, -.3, -2.1)]
# ------------------------------------------------ Warntafel (aus / an), 3 Spalten x 5 Reihen: x = -1.2+1.2*i, z = 1.24-.62*j
WT = ['FC 1', 'FC 2', 'FC 3', 'MAIN BUS A', 'MAIN BUS B', 'AC BUS 1', 'AC BUS 2', 'ISS', 'CMC', 'CRYO', 'SPS', 'SUIT', 'O2 FLOW', 'BMAG', 'C/M RCS']
def _warn(an_):
    outline(rrect(4.1, 3.7, .24), .34, _c('8088a4', .4, .6), None, (0, .08, 0), .07); outline(rrect(3.78, 3.38, .14), .06, _c('191c2c', .6, .2), None, (0, -.10, 0), .02)
    for k, t_ in enumerate(WT):
        i, j = k % 3, k//3; col = 'ff3b2e' if j < 2 or t_ == 'ISS' else 'ffa81f'; outline(rrect(1.08, .50, .07), .12, _c(col, .3, .7, emit=.55) if an_ else _c('3a3f58', .4, .6), None, (-1.2+1.2*i, -.16, 1.24-.62*j), .025); text(t_, .165, _c('2a0a08' if an_ else '7c84a3', .5), None, (-1.2+1.2*i, -.235, 1.24-.62*j), .006, bevel=0)
@M('warntafel_aus', (4.4, 4.0, 0, 0), 4, anim='still', px=1000)
def _(J): _warn(False)
@M('warntafel_an', (4.4, 4.0, 0, 0), 4, anim='still', px=1000)
def _(J): _warn(True)
# ------------------------------------------------ Sicherungen: Bild 0 alle drin, 12 / 24 / 36 = 1, 2, 3 draussen
@M('sicherungskasten', (3.9, 3.3, 0, 0), 8, anim='still_an', px=1000, frames=40, step=2)
def _(J):
    W = _c('eef0f6', .35, .7); K = _c('2b2f45', .5, .5); outline(rrect(3.6, 3.0, .2), .36, _c('c3c9da', .4, .6), None, (0, .12, 0), .06); outline(rrect(3.24, 2.3, .1), .06, _c('474e68', .6, .2), None, (0, -.08, -.06), .02); text('STROM', .28, K, None, (0, -.08, 1.24), .012); L_ = []
    for i in range(3):
        x = -1.03+1.03*i; box((.90, .42, 1.96), W, None, (x, -.22, -.06), bev=.06); box((.44, .06, .98), K, None, (x, -.43, .04), bev=.02); text(str(i+1), .30, K, None, (x, -.45, -.76), .01); g = outline(rrect(.34, .14, .03), .03, _c('35c96a', .3, .7, emit=.5), None, (x, -.45, .72), .008); e = empty(None, (x, -.40, .04)); box((.40, .52, .22), _c('ff6a2a', .3, .8), e, (0, -.24, 0), bev=.06); L_.append((e, g.data.materials[0]))
    def an(u):
        n = u*40
        for i, (e, m) in enumerate(L_): q = max(0, min(1, (n-12*i-1)/9)); q = q*q*(3-2*q); e.rotation_euler = (rad(-42+84*q), 0, 0); c = srgb('35c96a') if q < .5 else srgb('f0302c'); I = m.node_tree.nodes['Principled BSDF'].inputs; I['Base Color'].default_value = c; I['Emission Color'].default_value = c
    return an
# ------------------------------------------------ Houston
@M('konsole', (4.0, 3.9, 0, -.05), 9, anim='still', px=1100)
def _(J):     # Pult mit leerem Bildschirm: Mitte (0, .62), Bildflaeche 2.3 x 1.5 Einheiten
    G = _c('9fb3a8', .5, .4); D = _c('6f8279', .5, .4); K = _c('171c22', .5, .4); W = _c('e9ecf5', .4); outline(rrect(3.4, 2.3, .22), 1.1, G, None, (0, .5, .62), .08); outline(rrect(2.56, 1.76, .2), .10, K, None, (0, -.09, .62), .03); outline(rrect(2.3, 1.5, .16), .06, _c('0c1a18', .12, 1), None, (0, -.13, .62), .02)
    [box((.24, .06, .14), _c(c, .3, .8, emit=.4), None, (1.48, -.08, z), bev=.02) for c, z in (('35c96a', 1.2), ('ffb52e', .95), ('ff4a3a', .70), ('35b4ff', .45))]; [cyl(.085, .10, K, None, (1.48, -.10, z), (rad(90), 0, 0), bev=.02) for z in (.12, -.14)]
    e = empty(None, (0, -.55, -.80)); e.rotation_euler = (rad(28), 0, 0); box((3.7, 1.25, .16), D, e, bev=.05); q = ['ffb52e', 'e9ecf5', '35b4ff', 'ff5a4a', '35c96a', 'e9ecf5']
    [box((.24, .20, .08), _c(q[(i*3+j*2+i*j) % 6], .35, .7, emit=.15), e, (-1.5+.334*i, -.36+.29*j, .11), bev=.025) for i in range(10) for j in range(3)]; box((3.4, .9, 1.0), G, None, (0, .1, -1.42), bev=.06); [box((1.45, .04, .7), D, None, (s*.8, -.36, -1.42), bev=.03) for s in (-1, 1)]
@M('salatschuessel', (3.7, 2.9, 0, .15), 14, anim='still', px=1000)
def _(J):     # Zahlensalat: Holzschale, Blaetter, Tomaten, Ziffern
    import random; r = random.Random(11); H_ = _c('b8743a', .45, .5, bump=.3, bscale=5); lathe([(0, -1.05), (.62, -1.05), (.72, -.98), (1.25, -.55), (1.55, .02), (1.58, .10), (1.50, .10), (1.18, -.45), (0, -.8)], H_, None, sy=1); torus(1.54, .05, _c('d8955a', .4, .6), None, (0, 0, .09)); B_ = [_c(c, .5, .4, bump=.6, bscale=7) for c in ('5fbf3f', '8fd957', '3f9a35', 'a9e36b')]
    for i in range(46):
        a = r.uniform(0, 6.28); q = r.random()**.5*1.3; o = sph(1, B_[i % 4], None, (q*cs(a), q*sn(a), .10+.42*(1-(q/1.3)**2)+r.uniform(-.05, .08)), (r.uniform(.28, .44), r.uniform(.24, .36), .05), (r.uniform(-.9, .9), r.uniform(-.9, .9), a), seg=40)
        for v in o.data.vertices: v.co.z += 2.6*noise.noise(Vector((v.co.x*2.2+i, v.co.y*2.2, 0))); v.co.x *= 1+.25*noise.noise(Vector((v.co.y*5, i, 1)))
    [sph(.19, _c('f23b2f', .15, 1), None, p) for p in ((-.95, -.75, .30), (.35, -1.0, .32), (1.02, -.45, .34))]
    for t_, c, p, ro in (('7', 'ffb52e', (-.42, -1.05, .42), 14), ('0', '35b4ff', (.86, -1.0, .36), -18), ('3', 'ff7ab0', (.16, -.62, .62), 8), ('9', 'fffaf0', (-.88, -.62, .55), -12), ('4', 'c39bff', (.62, -.30, .66), 22)): o, _w = text(t_, .72, _c(c, .3, .8), None, p, .09); o.rotation_euler = (rad(76), rad(ro), 0)
@M('abbruchknopf', (3.2, 2.9, 0, .0), 24, anim='still_an', px=900, frames=20)
def _(J):     # Bild 0 oben, 19 gedrueckt
    Y = _c('ffc72e', .35, .7); K = _c('1c1e2c', .45, .5); box((2.7, 2.0, .62), Y, None, (0, 0, -.75), bev=.12)
    [outline([(x-.10, -.26), (x+.14, -.26), (x+.34, .26), (x+.10, .26)], .03, K, None, (0, -1.01, -.75), .004) for x in (-1.24, -.96, .74, 1.02)]; outline(rrect(1.36, .44, .08), .05, _c('fffaf0', .4), None, (0, -1.02, -.75), .015); text('ABBRUCH', .245, _c('c81e1e', .4), None, (0, -1.055, -.75), .008, bevel=0); torus(.80, .09, K, None, (0, 0, -.40)); e = empty(None); cyl(.42, .5, _c('b4b9cc', .3, metal=.6), e, (0, 0, -.2)); lathe([(0, .52), (.35, .50), (.66, .38), (.78, .18), (.76, .02), (.66, -.04), (0, -.04)], _c('f0261e', .18, 1), e, sy=1)
    def an(u): e.location = (0, 0, -.26*u)
    return an
# ------------------------------------------------ Eiffelturm (330 m = 3.96 Einheiten, Fusspunkt z = -2)
@M('eiffelturm', (1.9, 4.2, 0, 0), 3, anim='still', px=1300)
def _(J):
    B_ = _c('a8724a', .45, .5, metal=.25); D = _c('8a5a3a', .5, .4, metal=.2); hb = lambda z: .75*math.exp(-z*1.02)*(1 if z < 3.4 else 1)+.012; Z_ = [i*.18 for i in range(19)]
    for sx in (-1, 1):
        for sy in (-1, 1):
            tube([(sx*hb(z), sy*hb(z), z-2) for z in (0, .3, .7, 1.2, 1.8, 2.5, 3.4)], .045, B_); w = lambda z: max(.0, .30*(1-z/1.5))
            tube([(sx*(hb(z)-w(z)), sy*hb(z), z-2) for z in (0, .3, .7, 1.1)], .032, B_); tube([(sx*hb(z), sy*(hb(z)-w(z)), z-2) for z in (0, .3, .7, 1.1)], .032, B_)
    for a, b in zip(Z_, Z_[1:]):
        for sy in (-1, 1):
            for s in (-1, 1):
                if a < 1.1: q = lambda z: (max(hb(z)-.30*(1-z/1.5), .02), hb(z)); tube([(s*q(a)[0], sy*hb(a), a-2), (s*q(b)[1], sy*hb(b), b-2)], .014, D); tube([(s*q(a)[1], sy*hb(a), a-2), (s*q(b)[0], sy*hb(b), b-2)], .014, D)
                else: tube([(-s*hb(a), sy*hb(a), a-2), (s*hb(b), sy*hb(b), b-2)], .014, D)
    for z, h_, e_ in ((.69, .10, .10), (1.38, .08, .06), (3.31, .09, .05)): box((2*hb(z)+2*e_, 2*hb(z)+2*e_, h_), B_, None, (0, 0, z-2), bev=.02)
    [tube([(sx*.42 if abs(sx) else 0, s*hb(.1), .02+q-2) for sx, q in ((-1, .10), (-.7, .42), (0, .56), (.7, .42), (1, .10))], .03, B_) for s in (-1, 1)]; cyl(.055, .3, B_, None, (0, 0, 1.45)); sph(.075, B_, None, (0, 0, 1.60)); cyl(.018, .42, D, None, (0, 0, 1.78), bev=0); [box((.42, .42, .10), _c('c9b9a0', .7, .1), None, (sx*.68, sy*.68, -2.02), bev=.02) for sx in (-1, 1) for sy in (-1, 1)]
# ------------------------------------------------ Fallschirmpaket, Stecker und Dosen
@M('fallschirmpaket', (2.9, 2.0, 0, 0), 12, amp=14, px=640)
def _(J):     # drei verschnuerte Schirme
    for i, (x, y) in enumerate(((-.78, 0), (.78, 0), (0, -.28))):
        e = empty(None, (x, y, 0)); cyl(.46, 1.25, _c('ff7a26' if i != 2 else 'f4f1ea', .7, .1, bump=.8, bscale=5), e, bev=.16); [torus(.47, .05, _c('2b2f45', .5), e, (0, 0, z)) for z in (-.32, .32)]; box((.13, .05, 1.2), _c('2b2f45', .5), e, (0, -.46, 0), bev=.01); torus(.14, .04, _c('c9cedb', .2, metal=.8), e, (0, 0, .72), (rad(90), 0, 0))
@M('steckdosen', (4.2, 2.3, 0, 0), 5, anim='still', px=1100)
def _(J):     # zwei Dosen: Mitte x = -1.0 und +1.0
    W = _c('f4f4f8', .3, .7); K = _c('14161f', .6)
    for s in (-1, 1):
        outline(rrect(1.86, 1.96, .22), .16, W, None, (s*1.0, .02, 0), .05); outline(rrect(1.28, .92, .40), .05, _c('d5d9e6', .4, .5), None, (s*1.0, -.08, .0), .015); [cyl(.095, .05, K, None, (s*1.0+x, -.11, z), (rad(90), 0, 0), bev=0) for x, z in ((-.30, .0), (.30, .0), (0, .16))]
@M('stecker', (1.9, 3.4, 0, -.7), 5, anim='still', px=900)
def _(J):     # von hinten, Kabel haengt nach unten; Steckermitte z = 0
    O = _c('ff7a26', .35, .8); outline(rrect(1.16, .84, .38), .62, O, None, (0, -.3, 0), .12); [box((.05, .03, .36), _c('c85208', .4), None, (x, -.62, 0), bev=.01) for x in (-.2, 0, .2)]; cone(.17, .11, .5, O, None, (0, -.3, -.6), (rad(180), 0, 0)); tube([(0, -.3, -.75), (.10, -.3, -1.2), (-.12, -.3, -1.8), (.05, -.3, -2.6)], .085, _c('2b2f45', .45, .6))
# ------------------------------------------------ Startplatz im Regen
@M('startplatz', (5.4, 4.2, 0, -1.6), 11, anim='still', px=1500)
def _(J):     # nasse Betonflaeche und Wiese bis zum Horizont, fuellt das Bild wie moonfloor
    import random; r = random.Random(2); RR = 7.0; sph(RR, _c('4f8a55', .8, .15, bump=.8, bscale=9), None, (0, 0, -RR), seg=160); Pk = lambda x, t, h=0: Vector((x*(RR+h), -sn(t)*(RR+h), cs(t)*(RR+h)-RR))
    def fl(pts, m, h):
        v = []; f = []; nx, ny = 40, 40
        for j in range(ny+1):
            t = pts[0]+(pts[1]-pts[0])*j/ny; a, b = pts[2](j/ny), pts[3](j/ny)
            for i in range(nx+1): x = (a+(b-a)*i/nx)/RR; q = (1-x*x)**.5; v.append((x*(RR+h), -sn(t)*q*(RR+h), cs(t)*q*(RR+h)-RR))
        for j in range(ny):
            for i in range(nx): k = j*(nx+1)+i; f.append((k, k+1, k+nx+2, k+nx+1))
        me = bpy.data.meshes.new('f'); me.from_pydata(v, [], f); o = bpy.data.objects.new('f', me); C.objects.link(o); fin(o, m)
    be = _c('8f97a8', .28, .9, bump=.25, bscale=6); fl((.10, 1.0, lambda q: -1.05-1.5*q, lambda q: 1.05+1.5*q), be, .012); [fl((t, t+.012+.004*i, lambda q, i=i: -1.0-1.3*(t-.1)/.9, lambda q, i=i: 1.0+1.3*(t-.1)/.9), _c('6d7588', .5), .016) for i, t in enumerate((.2, .32, .46, .62))]
    for i in range(70):
        x, t = r.uniform(-.42, .42), r.uniform(-.02, .7)
        if abs(x*RR) > 1.3+1.4*t: p = Pk(x, t, .02); [sph(r.uniform(.06, .12), _c(r.choice(['3f7a45', '6aa85c', '2f6a3c']), .8, .1), None, p+Vector((r.uniform(-.1, .1), r.uniform(-.05, .05), .03)), (1, 1, .8), seg=16) for _ in range(3)]
# ------------------------------------------------ Mondrakete, gross und scharf (ohne Flamme): 263 px je Einheit, Spitze z = 2.72, Triebwerke z = -2.55
@M('mondrakete', (2.2, 5.7, 0, .05), 0, amp=9, px=1500)
def _(J):
    REG['saturn5'][0](J); K = _c('1c1e2c', .5); W = _c('f4f1ea', .3, .6); R_ = _c('d8322c', .4, .5); G = _c('b4b9cc', .3, .6, metal=.5)
    bpy.context.view_layer.update(); [bpy.data.objects.remove(o) for o in list(ROOT.children) if o.type == 'MESH' and .7 < o.dimensions.z < .8 and o.dimensions.x < .1]     # roter Strich weg, dort sitzt das Gesicht
    [torus(.523, .012, G, None, (0, 0, z)) for z in (-2.0, -1.55, .10, -.42)]; [torus(.363, .010, G, None, (0, 0, z)) for z in (.84, 1.22)]
    for a in (-28, 28): e = empty(None); e.rotation_euler = (0, 0, rad(a)); [text(q, .20, R_, e, (0, -.528, -1.62-.21*i), .008, bevel=0) for i, q in enumerate('USA')]
    [box((.05, .03, .9), G, None, (.50*sn(rad(a)), -.50*cs(rad(a)), -.12), (0, 0, rad(a)), bev=.008) for a in (-55, 55)]
