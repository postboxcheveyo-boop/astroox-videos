"""Woschod 2 (23.12.2026, Short leonov-woelfe): Leonow im weissen Anzug (blaeht sich auf), Schleuse zum Hineinrutschen, Raumschiff, Pult, offene Kapsel, Winterwald, Hubschrauber, Skifahrer"""
_LEO = dict(skin='hell', hair='b98a4e', style='kurz', anzug='f4f1ea', akz='e8453f', out='raum', leg='f4f1ea', shoe='6d7388', h=1.0)
ROLLEN['leonow'] = _LEO; ROLLEN['beljajew'] = _LEO | dict(hair='2b1d14', akz='3f6fd8', h=1.05)
def _lcccp(b, h=1.):     # Schrift auf dem Helm (Kopf-Knoten = erstes leeres Kind)
    H = [o for o in b.children if o.type == 'EMPTY'][0]; e = empty(H, (0, -.415, .665)); e.rotation_euler = (rad(-24), 0, 0); box((.66, .10, .20), mat('f4f1ea', .25, coat=.8), e, (0, .05, 0), bev=.05); text('CCCP', .165, _c('d8322c', .4, .5), e, (0, -.005, -.058), .012); return H
for r_ in ('leonow', 'beljajew'):
    for a_ in BEWEGUNG:
        def _mk(J, r_=r_, a_=a_): f = human(ROLLEN[r_], a_); _lcccp(ROOT.children[0]); return f
        M(f'{r_}_{a_}', (2.6, 3.55, 0, .37), 5, anim='person')(_mk)
def _lprall(kurve, bew='sad'):
    """Leonow blaeht sich auf: kurve(u) -> (0..1 prall, zappeln)"""
    f = human(_LEO, bew); b = ROOT.children[0]; H = _lcccp(b); K = list(b.children); AR = [o for o in K if o.type == 'CURVE' and abs(o.data.bevel_depth-.13) < 1e-3]; LG = [o for o in K if o.type == 'CURVE' and abs(o.data.bevel_depth-.165) < 1e-3]
    sr = lambda o: max(v.co.x for v in o.data.vertices) if o.type == 'MESH' else 0
    HA = [o for o in K if o.type == 'MESH' and abs(sr(o)-.14) < 1e-3]; FT = [o for o in K if o.type == 'MESH' and abs(sr(o)-.19) < 1e-3]; R_ = [(o, o.location.copy(), o.scale.copy(), o.type == 'CURVE' or o.dimensions.x > .55) for o in K if o not in AR+LG+HA+FT and o is not H]
    N_ = [torus(1, .035, _c('cfd3df', .6, .2), b, (0, 0, z), scale=(.01, .01, .01)) for z in (-.30, .20)]; ba = sph(1, mat('f4f1ea', .55, coat=.35, bump=.12, bscale=20), b, (0, 0, -.06), (.3, .3, .3), seg=80)
    Kp = [sph(1, mat('f4f1ea', .6, coat=.25, bump=.18, bscale=26), b, (0, 0, 0), (.1,)*3) for _ in range(4)]; hals = [r for r in R_ if r[0].type == 'MESH' and .6 < r[0].dimensions.x < .7 and r[1].z > .35]; R_ = [r for r in R_ if r not in hals]
    def an(u):
        k, w = kurve(u); f(.1); b.rotation_euler = (rad(4*sn(2*w)), rad(5*sn(w)), rad(5*sn(w+1))); b.location = (0, 0, .03*sn(2*w)); q = k*k*(3-2*k); sx, sy = 1+.72*q, 1+.62*q
        for o, l, s, gross in R_: o.location = (l.x*sx, l.y*sy*(1+.32*q if l.y < -.3 else 1), l.z); o.scale = (s.x*sx, s.y*sy, s.z) if gross and o.dimensions.y < 3 else s
        ba.scale = (.42+.39*q, .36+.33*q, .52+.20*q); ba.hide_render = q < .02
        for o, z, r in zip(N_, (-.36, .20), (.735, .745)): o.scale = (r*(.55+.45*q), r*.86*(.55+.45*q), .8); o.location.z = z; o.hide_render = q < .25
        for o, l, *_ in hals: o.location = (0, 0, l.z+.20*q)
        H.location.z = .82+.20*q; H.rotation_euler = (rad(-4+3*sn(2*w)), rad(6*sn(w)), rad(9*sn(w+.6)))
        for o, h, s in zip(AR, HA, (-1, 1)):
            z_ = .06*sn(2*w+s); p = [(s*(.33+.14*q), 0, .22), (s*(.50+.36*q), -.08, .0+.20*q), (s*(.46+.80*q), -.16, -.26+.44*q+z_)]; setp(o, p); o.data.bevel_depth = .13+.125*q; d = (Vector(p[2])-Vector(p[1])).normalized(); h.location = Vector(p[2])+d*(.06+.20*q); h.scale = (1+.25*q,)*3; c_ = Kp[0 if s < 0 else 1]; c_.location = p[2]; c_.scale = (.128+.127*q,)*3
        for o, h, s in zip(LG, FT, (-1, 1)):
            z_ = .05*sn(2*w+s*1.3)*q; setp(o, [(s*(.17+.14*q), 0, -.5), (s*(.17+.24*q), -.02, -.78), (s*(.17+.30*q), -.02, -1.0+z_)]); o.data.bevel_depth = .165+.125*q; c_ = Kp[2 if s < 0 else 3]; c_.location = (s*(.17+.30*q), -.02, -1.0+z_+.02); c_.scale = (.160+.128*q, .160+.128*q, .12+.10*q); h.location = (s*(.18+.33*q), -.08, -1.07-.10*q+z_); h.scale = (.95*(1+.15*q), 1.5, .65*(1+.1*q))
    return an
@M('leo_prall', (3.5, 3.9, 0, .30), 4, anim='still_an', px=760, frames=48, step=2)
def _(J): return _lprall(lambda u: (min(1, u*1.07), 0))     # Bild 0 schlank, 46 prall
@M('leo_prall_zappelt', (3.5, 3.9, 0, .30), 4, anim='still_an', px=760, frames=60, step=2)
def _(J): return _lprall(lambda u: (1, 2*math.pi*u), 'shock')
# ------------------------------------------------ Raumschiff
def _woschod2(schleuse=True):
    g_ = _c('97a38c', .5, .35, bump=.35, bscale=16); F = _farben(); sph(.92, g_, None, (0, 0, -.45), seg=80); torus(.925, .03, F['G'], None, (0, 0, -.45)); lathe([(0, -1.25), (.62, -1.22), (.98, -1.40), (1.0, -1.72), (.62, -2.10), (.52, -2.12), (0, -2.12)], _c('6f7688', .4, .5, metal=.3), None, sy=1); torus(.99, .05, F['W'], None, (0, 0, -1.56)); [box((.16, .06, .26), F['K'], None, (1.0*cs(a), 1.0*sn(a), -1.56), (0, 0, a+rad(90)), bev=.02) for a in [i*math.pi/6 for i in range(12)]]; cyl(.30, .16, F['D'], None, (0, 0, -2.16)); [sph(.11, F['G'], None, (.74*cs(a), .74*sn(a), -1.22)) for a in [i*math.pi/5 for i in range(10)]]
    a = rad(-24); d = Vector((sn(a), -cs(a), 0)); [cyl(r, dd, m_, None, Vector((0, 0, -.40))+d*q, (rad(90), 0, a), bev=.02) for r, dd, m_, q in ((.34, .16, F['G'], .88), (.255, .10, mat('5cc8ff', .08, coat=1, emit=.7), .935))]
    [tube([(s*.55, .3, .2), (s*.95, .4, .65), (s*1.25, .4, 1.05)], .018, F['G']) for s in (-1, 1)]
    if not schleuse: cyl(.44, .10, F['D'], None, (0, 0, .46)); torus(.45, .045, F['go'], None, (0, 0, .50)); return None
    W_ = _c('fbf8f0', .75, .1, bump=.5, bscale=18); cyl(.50, .16, F['G'], None, (0, 0, .46)); Rg = [torus(.42, .145, W_, None, (0, 0, .6)) for _ in range(8)]; L_ = [cyl(.05, 1, F['O'], None, (.57*cs(q), .57*sn(q), .5), bev=.01) for q in (-.5, -1.6, -2.7)]; T_ = empty(None); torus(.46, .075, F['O'], T_, (0, 0, .02)); cyl(.40, .05, _c('10131f', .9, 0), T_, (0, 0, .0), bev=.01)
    def an(u):
        q = min(1., u*1.04); q = q*q*(3-2*q); L = .28+1.62*q
        for i, o in enumerate(Rg): o.location.z = .56+L*i/8; o.scale = (1+.05*sn(9*q+i), 1+.05*sn(9*q+i), 1+.35*q)
        for o in L_: o.scale = (1, 1, L); o.location.z = .50+L/2
        T_.location.z = .56+L
    return an
@M('woschod2', (3.2, 5.4, 0, .25), 10, anim='still_an', px=1100, frames=40, step=2)
def _(J): return _woschod2()     # Bild 0 Schleuse gefaltet, 38 ganz ausgefahren (nach oben)
@M('woschod2_ohne', (3.2, 3.8, 0, -.60), 10, amp=8, px=900, yaw=0)
def _(J): _woschod2(False)      # nach dem Abwurf der Schleuse; Bremsduese unten
def _halb(o):      # nur die vordere Haelfte (y < 0) behalten
    import bmesh; bm = bmesh.new(); bm.from_mesh(o.data); M_ = o.matrix_basis; bmesh.ops.delete(bm, geom=[v for v in bm.verts if (M_ @ v.co).y > .02], context='VERTS'); bm.to_mesh(o.data); bm.free(); return o
SFR = (3.3, 3.9, 0, -1.2)
@M('schleuse_h', SFR, 24, anim='still', px=1000)
def _(J):     # hinten: Oeffnung und Innenwand. Reihenfolge: schleuse_h, Figur, schleuse_v (gleiche Mitte)
    F = _farben(); D_ = _c('2a3154', .85, .05); lathe([(1.0, .02), (1.0, -2.2), (0, -2.2)], D_, None, sy=1); torus(1.10, .13, F['O'], None, (0, 0, 0)); [torus(1.0, .025, _c('4d5a8c', .7), None, (0, 0, z)) for z in (-.35, -.7, -1.05)]
@M('schleuse_v', SFR, 24, anim='still', px=1000)
def _(J):
    F = _farben(); W_ = _c('fbf8f0', .75, .1, bump=.5, bscale=14); _halb(torus(1.10, .13, F['O'], None, (0, 0, 0))); [_halb(torus(1.05, .20, W_, None, (0, 0, -.27-.33*i))) for i in range(8)]; [tube([(1.28*cs(a), 1.28*sn(a), -.1), (1.31*cs(a), 1.31*sn(a), -1.2), (1.28*cs(a), 1.28*sn(a), -2.6)], .05, F['O']) for a in (rad(-35), rad(-90), rad(-145))]; [tube([(1.12*cs(a-.18), 1.12*sn(a-.18), .05), (1.38*cs(a-.14), 1.38*sn(a-.14), .22), (1.38*cs(a+.14), 1.38*sn(a+.14), .22), (1.12*cs(a+.18), 1.12*sn(a+.18), .05)], .035, F['G']) for a in (rad(-60), rad(-120))]
# ------------------------------------------------ Vergleich: Luftmatratze vor der Haustuer
@M('hauseingang', (3.6, 3.9, 0, .0), 4, anim='still', px=1000)
def _(J):      # Hausfassade mit offener Tuer (Oeffnung 1.15 breit, x -0.575..0.575, z -1.6..0.95)
    W_ = _c('fff6ea', .45, .5); Z_ = _c('e98f5a', .85, .05, bump=.35, bscale=12); [box(q, Z_, None, l, bev=.05) for q, l in (((1.05, .4, 3.55), (-1.15, .15, -.02)), ((1.05, .4, 3.55), (1.15, .15, -.02)), ((1.3, .4, .72), (0, .15, 1.395)))]; box((1.3, .1, 2.7), _c('ffcf7a', .8, 0, emit=.55), None, (0, .55, -.35), bev=0); box((1.3, .12, .5), _c('8a5a34', .8, .1), None, (0, .46, -1.45), bev=0); [box(q, W_, None, l, bev=.04) for q, l in (((.14, .3, 2.75), (-.65, -.08, -.32)), ((.14, .3, 2.75), (.65, -.08, -.32)), ((1.44, .3, .16), (0, -.08, 1.05)))]
    e = empty(None, (.66, -.18, -.35)); e.rotation_euler = (0, 0, rad(-62)); box((1.12, .09, 2.5), _c('2f8fd8', .35, .8), e, (.56, 0, 0), bev=.03); sph(.07, _c('ffc62e', .25, .9, metal=.5), e, (.98, -.09, -.05)); box((1.75, .75, .14), _c('b9bdca', .8, .1, bump=.4), None, (0, -.35, -1.78), bev=.04); box((.30, .05, .22), _c('2b3350', .4), None, (-1.12, -.07, .55), bev=.03); text('7', .17, W_, None, (-1.12, -.11, .49), .015); cyl(.13, .16, mat('fff0b0', .2, emit=1.4), None, (1.12, -.16, .62), bev=.04); [sph(.2, _c('4fae55', .8, .05, bump=.8, bscale=14), None, (s*1.25+x, -.35, -1.62), (1, .8, .9)) for s in (-1, 1) for x in (-.18, .18)]
@M('luftmatratze', (3.0, 3.4, 0, .05), 4, anim='still_an', px=820, frames=40, step=2)
def _(J):      # Bild 0 schlapp, 38 prall
    C_ = [_c(h, .28, .8) for h in ('ff5a4a', 'fff1d8', '2fa7ff', 'fff1d8', 'ffc531', 'fff1d8', 'ff5a4a')]; T_ = [tube([(0, 0, 0)]*4, .1, c) for c in C_]; Ki = tube([(0, 0, 0)]*3, .2, _c('2fa7ff', .28, .8)); E_ = [[sph(1, c, None, (0, 0, 0), (.1,)*3) for _ in range(2)] for c in C_]; KE = [sph(1, Ki.data.materials[0], None, (0, 0, 0), (.1,)*3) for _ in range(2)]; V_ = cyl(.07, .14, _c('2b3350', .4), None, (1.0, -.1, -1.1), (0, rad(90), 0))
    def an(u):
        q = min(1, u*1.05); q = q*q*(3-2*q); s = 1-q; r = .075+.115*q; d = .30-.055*s
        for i, o in enumerate(T_): x = (i-3)*d; o.data.bevel_depth = r; setp(o, [(x+.25*s, 0, -1.15), (x-.22*s, -.1*s, -.4), (x+.30*s, 0, .35-.2*s), (x+.05*s, -.2*s, 1.02-.55*s)]); [(setattr(k, 'location', l), setattr(k, 'scale', (r*.985, r*.985, r*.75))) for k, l in zip(E_[i], ((x+.25*s, 0, -1.15), (x+.05*s, -.2*s, 1.02-.55*s)))]
        Ki.data.bevel_depth = .10+.13*q; setp(Ki, [(-.80, -.05, 1.15-.60*s), (0, -.08, 1.2-.72*s), (.80, -.05, 1.15-.62*s)]); [(setattr(k, 'location', (q_*.80, -.05, 1.15-.61*s)), setattr(k, 'scale', (.07+.06*q, .10+.13*q, .10+.13*q))) for k, q_ in zip(KE, (-1, 1))]
    return an
# ------------------------------------------------ Druck und Ventil
@M('druckmesser', (2.7, 2.7, 0, 0), 0, anim='still', px=700)
def _(J):     # Zeiger: co2_zeiger, gleiche Mitte; 0 = -105 Grad, 0.5 at = +105 Grad (0.4 = 63, 0.27 = 8.4)
    cyl(1.25, .3, _c('c9a24a', .3, .7, metal=.6), None, (0, .05, 0), (rad(90), 0, 0), bev=.08); cyl(1.08, .06, _c('fffaf0', .5), None, (0, -.12, 0), (rad(90), 0, 0), bev=.01)
    for i in range(26):
        a = rad(-105+210*i/25); L = i % 5 == 0; box((.05 if L else .028, .03, .22 if L else .12), _c('2b2f45'), None, ((.95-(.11 if L else .06))*sn(a), -.17, (.95-(.11 if L else .06))*cs(a)), (0, a, 0), bev=.004)
    for t0, r_ in (('0,4', 63), ('0,27', 8.4)): a = rad(r_); box((.07, .04, .26), _c('2fbf5f' if r_ > 30 else 'f0502c', .35, .6), None, (.86*sn(a), -.19, .86*cs(a)), (0, a, 0), bev=.005)
    text('DRUCK', .22, _c('2b2f45', .5), None, (0, -.17, -.62), .02)
@M('anzug_ventil', (2.8, 2.8, 0, 0), 0, anim='still_an', px=800, frames=40, step=2)
def _(J):     # Brust des Anzugs mit rotem Drehventil
    W_ = _c('f4f1ea', .7, .15, bump=.5, bscale=14); o = sph(1.25, W_, None, (0, .75, 0), (1, .75, 1), seg=80); torus(1.15, .03, _c('cfd3df', .7), None, (0, .70, .62), scale=(.90, .675, 1)); torus(1.15, .085, _c('e8302c', .35, .7), None, (0, .70, -.68), scale=(.875, .66, 1)); box((.42, .10, .26), _c('c9cedb', .35, .5), None, (-.62, -.02, .42), (rad(-14), 0, rad(-28)), bev=.04); [sph(.045, mat(c, .3, emit=.6), None, (-.72+.10*i, -.10+.055*(1-i), .42), (1, .7, 1)) for i, c in enumerate(('e8453f', 'ffc531', '3fae6a'))]; cyl(.52, .20, _c('aab0c4', .3, .7, metal=.5), None, (0, -.22, 0), (rad(90), 0, 0), bev=.05); e = empty(None, (0, -.42, 0)); R_ = _c('e8302c', .25, 1); torus(.36, .085, R_, e, (0, 0, 0), (rad(90), 0, 0)); [box((.66, .09, .10), R_, e, (0, 0, 0), (0, a, 0), bev=.03) for a in (0, rad(60), rad(120))]; cyl(.12, .16, _c('ffc62e', .25, .9, metal=.4), e, (0, -.05, 0), (rad(90), 0, 0)); cyl(.12, .34, _c('5b6178', .4, .5, metal=.4), None, (.62, -.16, .30), (0, rad(60), 0)); cyl(.085, .02, _c('10131f'), None, (.78, -.16, .39), (0, rad(60), 0))
    def an(u): e.rotation_euler.y = -2*math.pi*u/3*2
    return an
# ------------------------------------------------ Pult
def _lpult(aus):
    P_ = _c('7f9088', .5, .4, bump=.15); F = _farben(); D_ = _c('1f2436', .4, .6); box((3.3, .35, 2.1), P_, None, bev=.09); [cyl(.045, .05, F['G'], None, (x, -.18, z), (rad(90), 0, 0), bev=.01) for x in (-1.52, 1.52) for z in (-.92, .92)]
    cyl(.60, .10, D_, None, (-.88, -.18, .20), (rad(90), 0, 0)); torus(.60, .06, F['G'], None, (-.88, -.22, .20), (rad(90), 0, 0)); s = sph(.50, _c('2f86d8', .3, .9), None, (-.88, -.12, .20), seg=64)
    import random; r = random.Random(5)
    for i in range(16): a, z = r.uniform(-1.2, 1.2), r.uniform(-.8, .8); q = math.sqrt(1-z*z); d = Vector((sn(a)*q, -cs(a)*q, z)); sph(.12, _c('4fae55', .5, .5), None, Vector((-.88, -.12, .20))+d*.465, (r.uniform(.7, 1.7), .5, r.uniform(.6, 1.2)))
    [box((1.02, .02, .018), _c('fffaf0'), None, (-.88, -.66, .20), (0, q, 0), bev=0) for q in (0, rad(90))]; box((.98, .06, .40), D_, None, (.40, -.19, .60), bev=.05); text('AUTO', .27, mat('ff4a3a' if aus else '5dff9a', .4, emit=1.3), None, (.40, -.24, .51), .01)
    for i in range(4): on = not aus and i != 2; cyl(.10, .08, mat(('ff3b30' if i % 2 else '5a2020') if aus else ('41e07a' if on else 'ffc531'), .2, coat=1, emit=1.2 if (on or (aus and i % 2)) else .2), None, (1.12, -.20, .72-.30*i), (rad(90), 0, 0), bev=.03)
    [(cyl(.21, .07, _c('fffaf0', .5), None, (x, -.19, .02), (rad(90), 0, 0)), torus(.21, .03, F['G'], None, (x, -.22, .02), (rad(90), 0, 0)), box((.03, .02, .17), _c('e8302c'), None, (x+.05*sn(q), -.245, .02+.05*cs(q)), (0, q, 0), bev=0)) for x, q in ((.18, 2.2 if aus else .5), (.66, -2.0 if aus else -.4))]
    [(box((.18, .06, .28), D_, None, (-1.3+.36*i, -.19, -.70), bev=.02), tube([(-1.3+.36*i, -.2, -.70), (-1.3+.36*i, -.36, -.60 if not aus or i % 2 else -.80)], .035, F['W'])) for i in range(8)]
    if aus: [tube([(.40+x, -.24, .36), (.36+x*1.2, -.30, .28), (.42+x, -.27, .20)], .016, _c('ffd23e', .3, emit=1)) for x in (-.2, .25)]
@M('pult_auto', (3.7, 2.5, 0, 0), 6, anim='still', px=1000)
def _(J): _lpult(False)
@M('pult_streik', (3.7, 2.5, 0, 0), 6, anim='still', px=1000)
def _(J): _lpult(True)
# ------------------------------------------------ Kapsel im Wald
def _lkapsel2(tuer):
    m_ = _c('5b4a40', .85, .08, bump=.9, bscale=9); o = sph(1.0, m_, None, seg=96); _noisy(o, .035, 2.6, 4); [_noisy(sph(.30, _c('8d7a68', .9, .03, bump=.8), None, (1.0*sn(a)*cs(b)*.80, -1.0*cs(a)*cs(b)*.80, .80*sn(b)), (.9, .9, .55)), .05, 4, i) for i, (a, b) in enumerate(((1.0, .7), (-1.15, -.3), (.9, -.75)))]
    e = empty(None); e.rotation_euler = (rad(-6), 0, rad(-14)); cyl(.60, .14, _c('b4a78c', .45, .5, metal=.3), e, (0, -.86, .06), (rad(90), 0, 0), bev=.03)
    if tuer: cyl(.52, .12, _c('6b574a', .8, .1, bump=.8, bscale=10), e, (0, -.92, .06), (rad(90), 0, 0), bev=.04); cyl(.16, .06, _c('1c1e2c', .15, 1), e, (0, -.99, .10), (rad(90), 0, 0)); torus(.17, .035, _c('b4a78c', .4, metal=.4), e, (0, -1.0, .10), (rad(90), 0, 0))
    else:
        cyl(.515, .06, _c('120e1c', .95, 0), e, (0, -.99, .06), (rad(90), 0, 0), bev=0); cyl(.40, .02, mat('6a3a24', .9, coat=0, emit=.35), e, (.03, -1.022, .03), (rad(90), 0, 0), bev=0); [outline(rrect(.27, .50, .12), .05, _c('2f5f7a', .7, .1), e, (x, -1.04, -.08), .025) for x in (-.15, .17)]; [outline(rrect(.19, .15, .06), .05, _c('d8c9a4', .7, .1), e, (x, -1.07, .15), .02) for x in (-.15, .17)]
        torus(.55, .06, _c('b4a78c', .45, .5, metal=.3), e, (0, -1.0, .06), (rad(90), 0, 0))
    [cyl(.045, .05, _c('d8c79a', .3, .6, metal=.5), e, (.555*cs(a), -.93 if tuer else -1.05, .06+.555*sn(a)), (rad(90), 0, 0), bev=.01) for a in [i*math.pi/6 for i in range(12)]]
@M('kapsel_zu', (2.4, 2.4, 0, 0), 5, anim='still', px=900)
def _(J): _lkapsel2(True)
@M('kapsel_auf', (2.4, 2.4, 0, 0), 5, anim='still', px=900)
def _(J): _lkapsel2(False)
@M('kapsel_tuer', (1.5, 1.5, 0, 0), 6, anim='spin', px=560, tilt=20, frames=40, step=2)
def _(J): cyl(.55, .14, _c('6b574a', .8, .1, bump=.8, bscale=10), None, (0, -.02, 0), (rad(90), 0, 0), bev=.05); cyl(.50, .04, _c('b4a78c', .4, .5, metal=.4), None, (0, .06, 0), (rad(90), 0, 0)); cyl(.17, .20, _c('1c1e2c', .15, 1), None, (0, 0, .04), (rad(90), 0, 0)); torus(.18, .04, _c('b4a78c', .4, metal=.4), None, (0, -.10, .04), (rad(90), 0, 0))
def _ohnetolle(H): [bpy.data.objects.remove(o, do_unlink=True) for o in list(H.children) if o.type == 'MESH' and abs(max(v.co.x for v in o.data.vertices)-.2) < 1e-3]     # Haartolle weg (unter Muetzen)
def _lkap(par, col='7a5638'):     # Fellmuetze mit Ohrenklappen
    m_ = _c(col, .95, 0, bump=1., bscale=22); l_ = _c('4a3a30', .7, .1); capmesh(.60, lambda v: v.z < .24, l_, par, (0, .03, .12)); _noisy(torus(.52, .13, m_, par, (0, .02, .36), scale=(1.04, .98, 1.15)), .03, 7, 2); [_noisy(sph(.17, m_, par, (s*.55, .02, -.02), (.55, .95, 1.75)), .03, 7, 3+s) for s in (-1, 1)]; return m_
def _lwickel(h_, haar, kap, seed, schal):
    R = dict(skin='hell', hair=haar, style='kurz', top='e8762c', leg='3b3f55', shoe='6d7388', out='robe', h=h_); f = human(R, 'sad'); b = ROOT.children[0]; H = [o for o in b.children if o.type == 'EMPTY'][0]; [setattr(o, 'hide_render', True) for o in b.children if (o.type == 'CURVE' or (o.type == 'MESH' and max(v.co.x for v in o.data.vertices) < .12))]
    _ohnetolle(H); n = 14; A_, B_ = _c('ff7a26', .7, .15, bump=.2, bscale=12), _c('fff1d8', .7, .15, bump=.2, bscale=12)
    for i in range(n):
        a0 = 2*math.pi*i/n+.2; v = []; fa = []
        for j in range(15):
            z = .50-1.52*j/14; q = j/14; r_ = .20+.42*min(1, q*3.2)**.6+.10*q
            for k in range(7): a = a0+2*math.pi/n*k/6+.45*q; rr = r_*(1+.045*sn(math.pi*k/6)+.035*sn(5*a+seed+4*q)); v.append((rr*cs(a), rr*sn(a)*.88, z+.02*sn(3*a+seed)))
        for j in range(14):
            for k in range(6): fa.append((j*7+k, j*7+k+1, (j+1)*7+k+1, (j+1)*7+k))
        me = bpy.data.meshes.new('w'); me.from_pydata(v, [], fa); o = bpy.data.objects.new('w', me); C.objects.link(o); fin(o, A_ if i % 2 else B_, b); q_ = o.modifiers.new('s', 'SOLIDIFY'); q_.thickness = .05
    _noisy(torus(.36, .13, _c(schal, .85, .05, bump=.4, bscale=20), b, (0, -.02, .44), scale=(1.1, 1.0, .9)), .035, 4, seed)
    if kap: capmesh(.62, lambda v: v.y < -.08 and v.z < .30, B_ if kap == 1 else A_, H, (0, .03, .10), thick=.08)
    def an(u): f(u); H.rotation_euler.z += rad(2*sn(20*math.pi*u)); b.rotation_euler = (0, rad(1.5*sn(2*math.pi*u)), rad(8*sn(2*math.pi*u)))
    return an
@M('leo_wickel', (2.4, 3.4, 0, .32), 5, anim='person', frames=60)
def _(J): return _lwickel(1.0, 'b98a4e', 1, 1., 'e8302c')
@M('bel_wickel', (2.4, 3.4, 0, .32), 5, anim='person', frames=60)
def _(J): return _lwickel(1.05, '2b1d14', 1, 3., '3564c4')
def _lski(rolle, jacke, haar, h_, skif, bew='walk'):
    R = dict(skin='hell', hair=haar, style='kurz', top=jacke, leg='3a4258', shoe='5a3f2c', out='pulli', h=h_); f = human(R, 'walk'); b = ROOT.children[0]; K = list(b.children); H = [o for o in K if o.type == 'EMPTY'][0]; _ohnetolle(H); _lkap(H); sr = lambda o: max(v.co.x for v in o.data.vertices) if o.type == 'MESH' else 0
    AR = [o for o in K if o.type == 'CURVE' and abs(o.data.bevel_depth-.095) < 1e-3]; HA = [o for o in K if o.type == 'MESH' and abs(sr(o)-.115) < 1e-3]; FT = [o for o in K if o.type == 'MESH' and abs(sr(o)-.15) < 1e-3 and o.location.z < -.9]; jm = _c(jacke, .8, .08, bump=.25, bscale=16); [torus(.375, .10, jm, b, (0, 0, z), scale=(1.06, .92, .85)) for z in (-.42, -.24, -.06, .12)]; torus(.24, .10, _c('7a5638', .95, 0, bump=1., bscale=22), b, (0, 0, .36), scale=(1, .95, .8)); box((.03, .03, .55), _c('e8d9b8', .4), b, (0, -.44, -.14), bev=.01)
    for o in AR: o.data.bevel_depth = .125
    for o in HA: o.data.materials[0] = _c('4a3a30', .8, .1); o.scale = (1.15,)*3
    S_ = []; sm = _c(skif, .25, 1)
    for s in (-1, 1): e = empty(b); box((.19, 2.35, .045), sm, e, (0, -.10, 0), bev=.02); tube([(0, -1.20, .0), (0, -1.42, .06), (0, -1.55, .22)], .055, sm, e).scale = (1.7, 1, 1); sph(.056, sm, e, (0, -1.55, .22), (1.7, 1, 1)); box((.21, .34, .07), _c('2b2f45'), e, (0, .02, .04), bev=.02); S_.append(e)
    PO = [tube([(0, 0, 0)]*2, .022, _c('c9a56a', .5, .4), b) for _ in range(2)]; TE = [torus(.10, .018, _c('2b2f45'), b) for _ in range(2)]
    def an(u):
        f(u); w = 2*math.pi*u; b.rotation_euler = (rad(9), 0, rad(58+2*sn(w))); b.location = (0, 0, .03*abs(sn(w))); H.rotation_euler = (rad(-6), 0, rad(-14+4*sn(w)))
        for i, s in enumerate((-1, 1)):
            S_[i].location = (s*.20, FT[i].location.y+.02, -1.17); q = -s*sn(w); p = [(s*.33, 0, .20), (s*.52, -.10-.20*q, -.02), (s*.50, -.34-.30*q, .10+.12*q)]; setp(AR[i], p); HA[i].location = p[2]; z = (s*.62, .42-.55*q, -1.12+.26*max(0, cs(w)*s)); setp(PO[i], [(p[2][0], p[2][1]-.03, p[2][2]+.16), z]); TE[i].location = (z[0], z[1]-.02, z[2]+.12)
    return an
@M('leo_ski', (3.3, 3.7, 0, .30), 6, anim='person', px=760, frames=40)
def _(J): return _lski('leo', 'd8402f', 'b98a4e', 1.0, 'ffc531')
@M('bel_ski', (3.3, 3.7, 0, .30), 6, anim='person', px=760, frames=40)
def _(J): return _lski('bel', '3564c4', '2b1d14', 1.05, 'ff7a26')
# ------------------------------------------------ Wald, Kleider, Hubschrauber
def _ltanne(seed, n, br, hoch):
    G_ = [_c(h, .85, .05, bump=.7, bscale=16) for h in ('2f7a55', '2a6d4e', '37875f')]; W_ = _c('f6faff', .85, .08, bump=.25); cyl(.14, .7, _c('6a4a34', .9, 0, bump=.7), None, (0, 0, -.2))
    for i in range(n):
        q = i/(n-1); r_ = br*(1-q)**.85+.20; z = .10+hoch*q; o = cone(r_, .05, hoch/n*1.75, G_[i % 3], None, (0, 0, z+.25), (rad(3*sn(seed+i*2)), rad(3*cs(seed*2+i)), i*.7+seed), bev=.03); _noisy(o, .07*r_+.02, 3.2, seed+i)
        k = sph(1, W_, None, (.06*sn(i+seed), -.04, z+.25+hoch/n*.40), (r_*.62, r_*.62, hoch/n*.42)); _noisy(k, .05, 4, seed+i+9)
        [sph(.13*r_+.05, W_, None, (r_*.80*cs(a), r_*.80*sn(a), z+.10), (1.5, 1.1, .55), (0, 0, a)) for a in [seed+i*1.3+j*2.1 for j in range(3)]]
@M('tanne_gross', (2.9, 4.6, 0, 1.75), 5, anim='still', px=1000)
def _(J): _ltanne(1., 6, 1.12, 3.2)
@M('tanne_schmal', (2.3, 4.6, 0, 1.75), 5, anim='still', px=1000)
def _(J): _ltanne(4., 7, .80, 3.3)
@M('jacke_warm', (2.5, 2.4, 0, 0), 4, amp=14)
def _(J): m_ = _c('c8483a', .8, .1, bump=.3, bscale=14); [torus(.42, .15, m_, None, (0, 0, z), scale=(1.05, .72, .95)) for z in (-.62, -.36, -.10, .16)]; lathe([(0, -.72), (.42, -.70), (.44, .1), (.34, .38), (.2, .46), (0, .46)], m_, None, sy=.7); [tube([(s*.36, 0, .22), (s*.68, -.05, -.02), (s*.84, -.08, -.42)], .165, m_) for s in (-1, 1)]; [torus(.13, .07, _c('8a6642', .95, 0, bump=1., bscale=22), None, (s*.86, -.08, -.50), (0, rad(s*16), 0)) for s in (-1, 1)]; _noisy(torus(.25, .14, _c('8a6642', .95, 0, bump=1., bscale=22), None, (0, 0, .46), scale=(1.1, .9, .9)), .03, 6, 2); box((.04, .04, .95), _c('e8d9b8', .4), None, (0, -.42, -.18), bev=.01)
@M('hose_warm', (1.9, 2.4, 0, 0), 4, amp=14)
def _(J): m_ = _c('4a6a9a', .8, .1, bump=.3, bscale=14); [tube([(s*.17, 0, .7), (s*.22, 0, 0), (s*(.36+.1*s), -.05, -.85)], .235, m_) for s in (-1, 1)]; torus(.31, .11, _c('2b3350', .6), None, (0, 0, .78), scale=(1.1, .8, 1)); [torus(.21, .06, _c('2b3350', .6), None, (s*(.36+.1*s), -.05, -.88), (0, rad(-s*8), 0)) for s in (-1, 1)]
@M('fellstiefel', (2.2, 2.0, 0, 0), 6, amp=14)
def _(J):
    for x, y, r_ in ((-.38, .1, 8), (.40, -.15, -10)): e = empty(None, (x, y, 0)); e.rotation_euler = (0, 0, rad(r_-30)); m_ = _c('8d8a92', .95, 0, bump=1., bscale=18); tube([(0, 0, .65), (0, 0, .1), (0, -.02, -.40), (0, -.34, -.50)], .24, m_, e); sph(.255, m_, e, (0, -.34, -.51), (1, 1, .95)); torus(.24, .10, _c('d8d2c4', .95, 0, bump=1., bscale=22), e, (0, 0, .66)); box((.46, .86, .10), _c('3a2a20', .7), e, (0, -.22, -.72), bev=.045)
@M('hubschrauber', (6.4, 3.4, .42, .15), 7, anim='still_an', px=1200, frames=10)
def _(J):      # kleiner Kolben-Hubschrauber, Nase links
    G_ = _c('5d7f4d', .4, .6); W_ = _c('f4f1ea', .4, .6); D_ = _c('2b2f45', .4, .5); B_ = mat('9fdcff', .06, coat=1, emit=.25); o = sph(1, G_, None, (-.35, 0, -.12), (1.12, .62, .74), seg=80); sph(1, B_, None, (-.72, 0, .02), (.80, .575, .60), seg=64); [tube([(-1.02, s*.02-.0, .60), (-1.12, -.42, .28), (-1.10, -.46, -.32)], .035, G_) for s in (1,)]; tube([(-.40, -.44, .56), (-.42, -.60, .1), (-.42, -.52, -.42)], .05, G_); box((.62, .06, .82), G_, None, (.02, -.585, -.16), (0, 0, rad(4)), bev=.05); outline(rrect(.42, .36, .08), .04, B_, None, (.02, -.63, .04), .015); torus(.33, .05, W_, None, (1.35, 0, .15), (0, rad(94), 0))
    cone(.42, .11, 2.6, G_, None, (1.75, 0, .12), (0, rad(94), 0)); outline([(2.75, .0), (3.10, .0), (3.30, .85), (3.02, .85)], .08, G_, None, (0, 0, .05), .03); outline([(2.5, -.02), (2.9, -.02), (2.9, .12), (2.6, .12)], .9, G_, None, (0, 0, .0), .02); T_ = empty(None, (3.14, -.14, .78)); [box((.09, .03, 1.05), D_, T_, (0, 0, 0), (0, a, 0), bev=.02) for a in (0, rad(90))]; cyl(.06, .12, W_, T_, (0, 0, 0), (rad(90), 0, 0)); cyl(.12, .55, D_, None, (-.15, 0, .82)); cyl(.17, .12, W_, None, (-.15, 0, 1.08)); R_ = empty(None, (-.15, 0, 1.10)); [box((2.15, .17, .035), D_, R_, (1.10*cs(a), 1.10*sn(a), 0), (0, 0, a), bev=.01) for a in (0, rad(120), rad(240))]; cyl(2.18, .01, mat('dfe8ff', .4, alpha=.13), R_, (0, 0, 0), bev=0, v=96)
    [(tube([(x, y*.7, -.6), (x, y, -1.0)], .04, D_), cyl(.17, .12, _c('1c1e2c', .8), None, (x, y, -1.05), (rad(90), 0, 0))) for x, y in ((-1.05, 0), (.45, -.62), (.45, .62))]; sph(.07, mat('ff4a3a', .2, emit=2), None, (3.1, 0, 1.0))
    def an(u): R_.rotation_euler.z = rad(240*u); T_.rotation_euler.y = rad(360*u); 
    return an
@M('wolf_heult', (2.6, 3.2, .05, .35), 0, anim='still_an', px=760, frames=40, step=2)
def _(J):      # sitzt seitlich und heult nach links oben
    m_ = _c('66708f', .7, .12, bump=.4, bscale=16); W_ = _c('d9deec', .7, .1, bump=.3, bscale=16); e = empty(None); sph(1, m_, e, (.22, 0, -.42), (.52, .38, .50)); o = sph(1, m_, e, (-.02, 0, .10), (.37, .33, .66), (0, rad(12), 0)); sph(1, W_, e, (-.20, -.03, .06), (.26, .29, .50), (0, rad(12), 0)); [tube([(-.26, s*.16, .0), (-.34, s*.17, -.5), (-.38, s*.17, -.88)], .095, m_, e) for s in (-1, 1)]; [sph(.13, m_, e, (-.46, s*.17, -.92), (1.35, .8, .6)) for s in (-1, 1)]; sph(.27, m_, e, (.36, -.26, -.62), (1.15, .6, 1)); sph(.14, m_, e, (.12, -.32, -.90), (1.7, .8, .6)); tube([(.62, 0, -.75), (1.0, .05, -.85), (1.18, .05, -.58)], .12, m_, e); sph(.10, W_, e, (1.20, .05, -.50))
    H_ = empty(e, (-.08, 0, .82)); sph(.31, m_, H_, (0, 0, 0), (1.05, .95, .95)); cone(.20, .09, .46, m_, H_, (-.30, 0, .24), (0, rad(-52), 0), bev=.05); sph(.06, _c('241a22', .1, 1), H_, (-.52, 0, .42)); U_ = tube([(-.16, 0, -.02), (-.34, 0, .06), (-.44, 0, .14)], .05, m_, H_); [cone(.12, .02, .36, m_, H_, (.20, s*.17, .24), (0, rad(38), 0), bev=.02) for s in (-1, 1)]; tube([(-.10, -.285, .10), (-.03, -.30, .06), (.03, -.285, .10)], .02, _c('241a22'), H_)
    def an(u): w = 2*math.pi*u; H_.rotation_euler.y = rad(5*sn(w)); U_.location = (-.02, 0, -.05-.03*sn(2*w))
    return an
@M('sessellift', (2.6, 3.2, 0, .3), 6, amp=10)
def _(J): F = _farben(); tube([(0, 0, 1.75), (0, 0, .9), (.55, .1, .6), (.55, .1, -.2)], .05, F['G']); cyl(.12, .3, F['D'], None, (0, 0, 1.72), (0, rad(90), 0)); [box((1.5, .10, .16), _c('ff7a26', .4, .6), None, (0, .22, z), bev=.04) for z in (.05, .28)]; [box((1.5, .16, .08), _c('ffc531', .4, .6), None, (0, y, -.28), bev=.03) for y in (-.35, -.13, .09)]; [tube([(s*.72, .22, .4), (s*.72, .2, -.28), (s*.72, -.42, -.30)], .045, F['G']) for s in (-1, 1)]; tube([(-.7, -.42, -.3), (-.7, -.62, -.75), (.7, -.62, -.75), (.7, -.42, -.3)], .035, F['G'])
@M('ski_paar', (3.4, 1.5, 0, 0), 14, anim='still', px=900)
def _(J):
    for y, h in ((-.22, 'ff5a3a'), (.22, 'ff5a3a')): m_ = _c(h, .25, 1); e = empty(None, (0, y, 0)); e.rotation_euler = (0, 0, rad(-9)); box((2.6, .22, .06), m_, e, bev=.02); o = tube([(1.30, 0, .0), (1.48, 0, .06), (1.60, 0, .24)], .055, m_, e); o.scale = (1, 2, 1); sph(.056, m_, e, (1.60, 0, .24), (1, 2, 1)); box((.42, .24, .08), _c('2b2f45'), e, (0, 0, .05), bev=.02); [box((.12, .225, .065), _c('fff1d8', .3, .8), e, (x, 0, .001), bev=.01) for x in (-.9, .9)]
@M('karte_taiga', (4.2, 3.6, 0, 0), 38, anim='still', px=1100)
def _(J):      # gefaltete Karte: links Felder, Fluss, rechts der grosse Wald (kein Weg eingezeichnet)
    import random; r = random.Random(8); [box((1.0, 2.9, .06), _c('f3e3b8' if i % 2 else 'ead7a4', .8, .1), None, (-1.5+1.0*i, 0, .03*(i % 2)), (0, rad(4*(-1)**i), 0), bev=.02) for i in range(4)]; tube([(-1.95, -.9, .09), (-1.0, -.35, .10), (-.35, -.75, .10), (.35, -.1, .10), (.15, .8, .10), (.6, 1.42, .09)], .07, _c('4aa8e8', .3, .8))
    [sph(.17, _c('a9cf6a', .8, .1), None, (x, y, .05), (1.5, 1, .25)) for x, y in ((-1.6, .5), (-1.0, .9), (-1.55, -.2), (-.9, -1.1), (-.5, .2))]
    for i in range(46):
        x, y = r.uniform(.35, 1.85), r.uniform(-1.3, 1.3)
        if (x-1.22)**2+(y-.55)**2 < .09 or x < .55 and y > -.4: continue
        s_ = r.uniform(.8, 1.2); [cone(.13*s_*q, .0, .20*s_, _c(h, .8, .1), None, (x, y, .14+z*s_), bev=.01) for q, z, h in ((1, 0, '2f7a55'), (.75, .12, '37875f'), (.45, .24, 'f4f8ff'))]
@M('baer_wild', (2.3, 2.5, 0, .12), 6, anim='still_an')
def _(J):      # wie baer, ohne Halsband
    f = REG['baer'][0](J)
    for e in list(ROOT.children):
        for o in list(e.children):
            if o.type == 'MESH' and abs(max(v.co.x for v in o.data.vertices)-.36) < 2e-3 and abs(max(v.co.z for v in o.data.vertices)-.05) < 2e-3: bpy.data.objects.remove(o, do_unlink=True)
    return f
@M('schirm_tuch', (3.0, 1.9, 0, .55), 4, amp=12, px=900)
def _(J):      # nur der Stoff des Fallschirms, ohne Leinen
    for i in range(14):
        a0 = 2*math.pi*i/14; v = []
        for j in range(13):
            ph = j/12*math.pi*.52
            for k in range(7): a = a0+2*math.pi/14*k/6; b_ = 1+(.05*sn(math.pi*k/6)+.03*sn(3*a+1))*(j/12); v.append((1.34*sn(ph)*cs(a)*b_, 1.34*sn(ph)*sn(a)*b_, .85*cs(ph)+.15+.05*sn(4*a)*(j/12)**3))
        me = bpy.data.meshes.new('p'); me.from_pydata(v, [], [(j*7+k, j*7+k+1, (j+1)*7+k+1, (j+1)*7+k) for j in range(12) for k in range(6)]); o = bpy.data.objects.new('p', me); C.objects.link(o); fin(o, _c('ff7a26' if i % 2 else 'fff1d8', .65, .15, bump=.2, bscale=12), None); q = o.modifiers.new('s', 'SOLIDIFY'); q.thickness = .04
@M('steuerhebel', (1.3, 1.7, 0, .15), 14, anim='still_an', px=420, frames=40, step=2)
def _(J):
    F = _farben(); cyl(.42, .18, F['D'], None, (0, 0, -.50)); torus(.40, .04, F['G'], None, (0, 0, -.40)); e = empty(None, (0, 0, -.42)); cyl(.06, .85, F['G'], e, (0, 0, .42)); sph(.17, _c('e8302c', .2, 1), e, (0, 0, .92)); torus(.13, .07, F['K'], e, (0, 0, .03))
    def an(u): e.rotation_euler = (rad(8*sn(4*math.pi*u)), rad(24*sn(2*math.pi*u)), 0)
    return an
