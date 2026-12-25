"""Sonnenfahrt: Cabrio (Seite und Heck, je hintere und vordere Schicht, Oxi sitzt dazwischen), Tanklaster, Zapfsaeule, Autobahnschild (leer), Lenkrad, Pferdekutsche, Motorwagen von 1886, Rasthof im All (25.12.2026, Short sonnenfahrt-3d)"""
_an = lambda X, n=1: (lambda u: [setattr(q, 'rotation_euler', (0, 2*math.pi*u*n, 0)) for q in X])
def _reifen(p, x, y, z, r, w, felge='f4f1ea'):     # Rad mit Speichen, dreht um y
    q = empty(p, (x, y, z)); cyl(r, w, _c('1d2030', .6, .1), q, (0, 0, 0), (rad(90), 0, 0), bev=.07); cyl(r*.60, w+.02, _c(felge, .22, 1), q, (0, 0, 0), (rad(90), 0, 0), bev=.03); [box((r*.92, w+.05, r*.12), _c('9aa0b8', .3, .6), q, (0, 0, 0), (0, rad(60*i), 0), bev=.01) for i in range(3)]; cyl(r*.17, w+.08, _c('ffc62e', .2, 1), q, (0, 0, 0), (rad(90), 0, 0), bev=.02); return q
def _speichenrad(p, x, y, z, r, n=12, col='7a4526', reif='2a2030'):     # duennes Kutschenrad
    q = empty(p, (x, y, z)); torus(r, .045, _c(reif, .5, .2), q, (0, 0, 0), (rad(90), 0, 0)); torus(r-.06, .035, _c(col, .5, .3), q, (0, 0, 0), (rad(90), 0, 0)); [tube([(0, 0, 0), (r*.5*cs(a), 0, r*.5*sn(a)), (r*cs(a), 0, r*sn(a))], .020, _c(col, .5, .3), q) for a in [2*math.pi*i/n for i in range(n)]]; cyl(.085, .16, _c('e0a83a', .25, 1, metal=.3), q, (0, 0, 0), (rad(90), 0, 0), bev=.02); return q
def _cabrio(vorn, dreh=-17):
    B = empty(None); B.rotation_euler = (0, 0, rad(dreh)); R_ = _c('ec3b36', .16, 1); W_ = _c('fff4e4', .25, .9); K = _c('23263a', .5, .3); L_ = _c('d99a5b', .55, .3); CH = _c('dfe4f2', .12, 1, metal=.5); X = []
    if vorn:
        if dreh != 90: outline([(.48, -.30), (1.66, -.30), (1.80, -.10), (1.76, .10), (1.50, .22), (.62, .30), (.48, .34)], 1.36, R_, B, (0, 0, 0), .10)
        outline([(-1.72, -.30), (-.98, -.30), (-.98, .34), (-1.10, .32), (-1.62, .26), (-1.80, .06)], 1.36, R_, B, (0, 0, 0), .10)
        outline([(-1.2, -.30), (.7, -.30), (.7, .31), (.50, .34), (-1.2, .33)], .22, R_, B, (0, -.57, 0), .08)     # nur die nahe Tuer, dahinter ist der Innenraum offen
        box((3.30, .10, .07), W_, B, (0, -.66, -.06), bev=.02); [box((.16, 1.44, .15), CH, B, (s*1.76, 0, -.22), bev=.06) for s in ((-1,) if dreh == 90 else (-1, 1))]     # Zierstreifen, Stossstangen
        box((1.44, .05, .10), L_, B, (-.24, -.66, .36), bev=.04); box((.20, .05, .05), CH, B, (-.62, -.71, .14), bev=.02)     # Tuerpolster, Griff
        if dreh != 90: [sph(.15, _c('fff2c0', .15, 1, emit=1.2), B, (1.73, y, .06), (.45, 1, 1)) for y in (-.46, .46)]
        [box((.06, .26, .13), _c('ff3a2e', .15, 1, emit=1.1), B, (-1.79, y, .08), bev=.02) for y in (-.46, .46)]
        cyl(.06, .3, CH, B, (-1.86, .30, -.30), (0, rad(90), 0), bev=.01); q = box((.05, .62, .20), _c('ffffff', .35, .5), B, (-1.86, 0, -.06), bev=.02); T_ = text('OXI 170', .15, _c('1b2a6a', .4), None, (0, 0, 0), .008, bevel=0)[0]; T_.parent = B; T_.location = (-1.895, 0, -.06); T_.rotation_euler = (rad(90), 0, rad(-90))
        k = _c('9a5a2c', .55, .3, bump=.1); box((.52, 1.0, .40), k, B, (-1.40, 0, .50), bev=.08); [box((.55, .09, .43), _c('5e3418', .5, .3), B, (-1.40, y, .50), bev=.03) for y in (-.30, .30)]; box((.40, .72, .26), _c('3aa0e8', .4, .5), B, (-1.40, .04, .82), bev=.08); tube([(-1.63, -.12, .55), (-1.72, 0, .58), (-1.63, .12, .55)], .03, _c('5e3418', .5), B)
        X = [_reifen(B, x, -.60, -.34, .40, .24) for x in ((-1.08,) if dreh == 90 else (-1.08, 1.12))]+[_reifen(B, -1.08, .60, -.34, .40, .24)]
    else:
        X = [_reifen(B, 1.12, .60, -.34, .40, .24)]
        if dreh == 90: outline([(.48, -.30), (1.66, -.30), (1.80, -.10), (1.76, .10), (1.50, .22), (.62, .30), (.48, .34)], 1.36, R_, B, (0, 0, 0), .10)
        outline([(-1.2, -.30), (.7, -.30), (.7, .31), (.50, .34), (-1.2, .33)], .22, R_, B, (0, .57, 0), .08); box((1.6, 1.0, .10), K, B, (-.25, 0, -.20), bev=.02); g = _c('bfe6ff', .05, 1, alpha=.38); f = empty(B, (.58, 0, .30)); f.rotation_euler = (0, rad(-24), 0); box((.04, 1.16, .50), g, f, (0, 0, .28), bev=.02); [box((.07, .06, .58), CH, f, (0, y, .27), bev=.02) for y in (-.60, .60)]; box((.07, 1.26, .06), CH, f, (0, 0, .56), bev=.02)
        [box((.18, .46, .62), L_, B, (-.92, y, .50), (0, rad(-10), 0), bev=.08) for y in (-.30, .30)]
        w = empty(B, (.36, .28, .52)); w.rotation_euler = (0, rad(62), 0); torus(.20, .03, K, w)
    def an(u): _an(X)(u); B.location.z = .018*sn(4*math.pi*u)
    return an
_CR = (4.3, 2.5, -.02, .26)
@M('cabrio_h', _CR, 7, anim='still_an', px=1000, frames=20)
def _(J): return _cabrio(False)
@M('cabrio_v', _CR, 7, anim='still_an', px=1000, frames=20)
def _(J): return _cabrio(True)
@M('heck_h', (2.4, 2.8, 0, .14), 20, anim='still_an', px=900, frames=20)
def _(J): return _cabrio(False, 90)
@M('heck_v', (2.4, 2.8, 0, .14), 20, anim='still_an', px=900, frames=20)
def _(J): return _cabrio(True, 90)
@M('tanklaster', (6.4, 2.6, 0, .10), 7, anim='still_an', px=1000, frames=20)
def _(J):
    B = empty(None); B.rotation_euler = (0, 0, rad(-14)); W_ = _c('eef1f7', .14, 1, metal=.25); R_ = _c('ff7a1a', .2, 1); K = _c('23263a', .5, .3); G = _c('9fd8ff', .08, 1, emit=.12)
    lathe([(0, -2.02), (.45, -2.0), (.66, -1.85), (.70, -1.5), (.70, 1.5), (.66, 1.85), (.45, 2.0), (0, 2.02)], W_, B, (-.72, 0, .38), 1).rotation_euler = (0, rad(90), 0); [torus(.705, .035, R_, B, (x, 0, .38), (0, rad(90), 0)) for x in (-2.2, -1.2, .7)]
    [cyl(.17, .14, K, B, (x, 0, 1.12)) for x in (-1.9, -.7, .5)]; box((4.5, .74, .16), K, B, (-.5, 0, -.42), bev=.03); text('BENZIN', .50, R_, B, (-.50, -.74, .40), .03)
    box((.98, 1.24, 1.44), R_, B, (2.10, 0, .34), bev=.16); box((.50, 1.27, .50), G, B, (2.24, 0, .62), bev=.06); box((.06, 1.0, .50), G, B, (2.58, 0, .62), bev=.03); box((.10, 1.24, .26), K, B, (2.58, 0, -.26), bev=.04); [sph(.11, _c('fff2c0', .15, 1, emit=1.2), B, (2.62, y, -.06), (.5, 1, 1)) for y in (-.42, .42)]
    X = [_reifen(B, x, y, -.60, .36, .24) for x in (-2.35, -1.55, 1.10, 2.10) for y in (-.52, .52)]
    def an(u): _an(X)(u); B.location.z = .012*sn(6*math.pi*u)
    return an
@M('zapfsaeule', (2.3, 3.4, .12, .0), 5, anim='still', yaw=0, px=900)
def _(J):
    R_ = _c('ec3b36', .18, 1); W_ = _c('fff4e4', .25, .9); K = _c('161a30', .35, .6); box((1.30, .80, 2.30), R_, None, (0, 0, -.25), bev=.16); box((1.10, .10, 1.86), W_, None, (0, -.38, -.28), bev=.06); box((.94, .08, .52), K, None, (0, -.44, .30), bev=.05); box((1.50, 1.0, .20), _c('8d93a8', .5, .3), None, (0, 0, -1.46), bev=.05); text('BENZIN', .19, R_, None, (0, -.45, -.18), .02)
    tr = _c('2fa7ff', .15, 1, emit=.35); outline([(.17*sn(a)*(1+.0*a), -.02) if False else p for p in [(0, .30), (.13, .06), (.17, -.08), (.12, -.21), (0, -.26), (-.12, -.21), (-.17, -.08), (-.13, .06)]], .08, tr, None, (0, -.44, -.70), .03) if False else sph(.17, _c('ffc62e', .15, 1, emit=.4), None, (0, -.44, -.70), (1, .5, 1))
    [tube([(0, -.46, -.70), (.15*cs(a), -.46, -.70+.15*sn(a)), (.29*cs(a), -.46, -.70+.29*sn(a))], .028, _c('ffc62e', .2, 1, emit=.4)) for a in [i*math.pi/4 for i in range(8)]]
    sph(.42, _c('fff6d8', .15, 1, emit=.7), None, (0, 0, 1.24), (1, .55, .9)); cyl(.2, .2, _c('8d93a8', .3, .8), None, (0, 0, .96)); h = _c('23263a', .5, .4); tube([(.62, 0, .55), (1.05, -.1, .30), (1.12, -.1, -.55), (.92, -.1, -.85), (.80, -.1, -.35), (.80, -.2, .02)], .055, h); box((.16, .20, .42), h, None, (.80, -.22, .20), (0, rad(-12), 0), bev=.05); tube([(.84, -.22, .38), (.92, -.24, .58), (1.06, -.26, .60)], .042, _c('dfe4f2', .15, 1, metal=.5))
@M('autobahnschild', (4.6, 3.0, 0, -.25), 5, anim='still', px=1150)
def _(J): W_ = _c('ffffff', .3, .6); outline(rrect(4.1, 1.7, .22), .14, W_, None, (0, 0, .30), .04); outline(rrect(3.9, 1.5, .16), .06, _c('1a56d6', .25, .8), None, (0, -.09, .30), .02); [cyl(.085, 2.2, _c('aab0c4', .3, .8, metal=.3), None, (x, .16, -.55)) for x in (-1.45, 1.45)]
@M('lenkrad', (2.3, 2.3, 0, 0), 0, anim='still', px=640)
def _(J): K = _c('23263a', .4, .6); torus(.92, .11, K, None, (0, 0, 0), (rad(90), 0, 0)); [tube([(0, 0, 0), (.45*cs(a), -.03, .45*sn(a)), (.90*cs(a), 0, .90*sn(a))], .075, _c('dfe4f2', .15, 1, metal=.5)) for a in (0, math.pi, -math.pi/2)]; cyl(.30, .16, _c('ec3b36', .16, 1), None, (0, -.06, 0), (rad(90), 0, 0), bev=.05); outline([(.17*(1 if i % 2 == 0 else .45)*sn(i*math.pi/5), .17*(1 if i % 2 == 0 else .45)*cs(i*math.pi/5)) for i in range(10)], .05, _c('ffc62e', .2, 1, emit=.2), None, (0, -.16, 0), .012)
@M('pferdekutsche', (6.6, 3.5, .1, .28), 6, anim='still_an', px=1100, frames=40)
def _(J):     # Pferd zieht eine geschlossene Kutsche nach rechts, Beine traben
    B = empty(None); B.rotation_euler = (0, 0, rad(-12)); G = _c('1f6b4f', .25, .9); D = _c('17302a', .4, .6); O_ = _c('e0a83a', .25, 1, metal=.3); FL = _c('ffe2a0', .1, 1, emit=.5); K = _c('2a2030', .5, .3)
    outline([(-2.55, .10), (-2.35, -.35), (-1.05, -.35), (-.80, .10), (-.72, 1.15), (-2.62, 1.15)], 1.25, G, B, (0, 0, 0), .10); box((2.10, 1.40, .16), D, B, (-1.67, 0, 1.24), bev=.07); [box((.56, .05, .52), FL, B, (x, -.63, .72), bev=.05) for x in (-2.12, -1.22)]; [box((.64, .04, .60), O_, B, (x, -.62, .72), bev=.05) for x in (-2.12, -1.22)]; box((.05, .05, 1.2), D, B, (-1.67, -.64, .42), bev=.01); box((.16, .06, .05), O_, B, (-1.52, -.67, .32), bev=.01)
    box((.60, 1.1, .14), D, B, (-.42, 0, .55), bev=.05); box((.12, 1.1, .5), D, B, (-.70, 0, .78), bev=.05); cyl(.09, .26, FL, B, (-.62, -.70, 1.12)); cyl(.11, .06, O_, B, (-.62, -.70, 1.28)); box((2.6, .5, .10), D, B, (-1.4, 0, -.42), bev=.03); X = [_speichenrad(B, -2.25, y, -.58, .62, 14, 'c9902f') for y in (-.70, .70)]+[_speichenrad(B, -.60, y, -.74, .46, 12, 'c9902f') for y in (-.70, .70)]
    [tube([(-.5, y, -.45), (.6, y, -.10), (2.1, y, .12)], .035, _c('7a4526', .5), B) for y in (-.36, .36)]
    P_ = _c('a5622f', .5, .35, bump=.08); M_ = _c('3a2216', .7, .1); H = empty(B, (1.45, 0, .10)); sph(.53, P_, H, (0, 0, .03), (1.78, .74, .86)); sph(.42, P_, H, (.52, 0, .08), (1, .8, 1)); sph(.44, P_, H, (-.50, 0, .06), (1, .82, 1)); N = empty(H, (.68, 0, .22)); tube([(-.10, 0, -.05), (.22, 0, .42), (.38, 0, .78)], .22, P_, N); sph(.24, P_, N, (.46, 0, .86), (1.1, .78, 1)); sph(.17, _c('8a4d24', .5, .3), N, (.74, 0, .70), (1.35, .85, .85), (0, rad(28), 0)); [cone(.075, .01, .20, P_, N, (.36, y, 1.10)) for y in (-.10, .10)]; sph(.045, _c('17101a', .1, 1), N, (.56, -.18, .92)); sph(.016, _c('ffffff', .2, 1, emit=.6), N, (.575, -.22, .94)); [sph(.13, M_, N, (.24-.10*i, 0, 1.02-.20*i), (.9, .6, 1.2)) for i in range(5)]; sph(.09, M_, N, (.50, 0, 1.10), (1.1, .8, .8)); torus(.26, .05, _c('7a1f2b', .4, .5), N, (.10, 0, .22), (0, rad(-55), 0)); tube([(.62, -.20, .70), (.1, -.36, .5), (-1.8, -.3, .75)], .018, K, N)
    TA = tube([(-.88, 0, .16), (-1.14, 0, -.05), (-1.18, 0, -.55)], .10, M_, H); LE = [(tube([(0, 0, 0)]*3, .105, P_, H), sph(.135, M_, H), x, y, ph) for x, y, ph in ((.50, -.24, 0), (.50, .24, .5), (-.55, -.24, .5), (-.55, .24, 0))]
    def an(u):
        _an(X)(u); H.location.z = .10+.05*abs(sn(4*math.pi*u)); N.rotation_euler = (0, rad(4*sn(4*math.pi*u)), 0)
        for o, f, x, y, ph in LE: a = 2*math.pi*(2*u+ph); sw = .30*sn(a); li = .20*max(0, cs(a)); kn = (x+sw*.55+.10*li, y, -.62+li*.5); fu = (x+sw, y, -1.12+li); setp(o, [(x, y, -.15), kn, fu]); f.location = (fu[0]+.03, y, fu[2]-.02); f.scale = (1.1, .9, .7)
        setp(TA, [(-.88, 0, .16), (-1.14, 0, -.02), (-1.18-.10*sn(4*math.pi*u), 0, -.52)])
    return an
@M('motorwagen', (4.2, 3.0, -.05, .10), 7, anim='still_an', px=1000, frames=40)
def _(J):     # dreiraedriger Motorwagen nach dem Patent von 1886: zwei grosse Raeder hinten, ein kleines vorn, Bank, Lenkkurbel, Schwungrad
    B = empty(None); B.rotation_euler = (0, 0, rad(-20)); S_ = _c('8a2a2a', .3, .8); H_ = _c('7a4526', .45, .5); L_ = _c('2b2438', .4, .7, bump=.08); O_ = _c('e0a83a', .2, 1, metal=.35); E_ = _c('5b6178', .35, .6, metal=.4)
    [tube([(-1.35, y, -.20), (-.1, y, -.22), (.75, y, -.12), (1.35, y*.35, .10)], .055, S_, B) for y in (-.42, .42)]; box((1.7, .84, .08), H_, B, (-.55, 0, -.12), bev=.02); box((.75, 1.02, .20), L_, B, (-.35, 0, .42), bev=.09); box((.20, 1.02, .62), L_, B, (-.76, 0, .76), (0, rad(-10), 0), bev=.09); [tube([(-.05, y, .42), (0, y, .72), (-.55, y, .74)], .030, O_, B) for y in (-.50, .50)]; [tube([(x, y, .32), (x, y, -.12)], .030, S_, B) for x in (-.62, -.08) for y in (-.40, .40)]
    cyl(.17, .70, O_, B, (-1.12, 0, .12), (0, rad(90), 0), bev=.03); cyl(.22, .55, E_, B, (-1.30, .15, .42)); FW = empty(B, (-1.28, 0, -.34)); cyl(.52, .10, E_, FW, (0, 0, 0), (0, 0, 0), bev=.02); [box((.90, .09, .13), O_, FW, (0, 0, 0), (0, 0, rad(60*i)), bev=.02) for i in range(3)]
    tube([(1.35, 0, -.45), (1.36, 0, .15), (1.22, 0, .62)], .045, S_, B); tube([(1.22, 0, .62), (1.0, 0, .74), (.78, 0, .72)], .035, O_, B); sph(.075, H_, B, (.76, 0, .76)); [tube([(1.36, 0, .02), (1.42, y, -.05), (1.42, y, -.58)], .035, S_, B) for y in (-.12, .12)]
    X = [_speichenrad(B, -.72, y, -.42, .82, 20, 'c9902f') for y in (-.66, .66)]; V_ = _speichenrad(B, 1.42, 0, -.70, .53, 16, 'c9902f')
    def an(u): _an(X)(u); V_.rotation_euler = (0, 4*math.pi*u, 0); FW.rotation_euler = (0, 0, 6*math.pi*u); B.location.z = .014*sn(12*math.pi*u)
    return an
@M('rasthof', (4.8, 4.0, 0, .10), 12, anim='still', yaw=-10, px=1200)
def _(J):     # kleiner Asteroid mit Schlaf-Gasthaus
    f = _c('5d5676', .8, .05, bump=.5, bscale=5); o = sph(1.0, f, None, (0, 0, -1.05), (2.25, 1.5, .72)); [sph(r, _c('4a4462', .85, 0), None, (x, y, z), (1, .8, .30)) for x, y, z, r in ((1.35, -.92, -.62, .22), (-1.5, -.8, -.62, .18), (.35, -1.25, -.68, .16))]
    W_ = _c('fff0d8', .5, .3); R_ = _c('ec3b36', .3, .7); FL = _c('ffd86a', .1, 1, emit=2.2); box((2.2, 1.1, .95), W_, None, (-.35, 0, .05), bev=.05); box((2.5, 1.4, .18), R_, None, (-.35, 0, .60), bev=.06); [box((.42, .05, .40), FL, None, (x, -.56, .12), bev=.03) for x in (-1.05, -.45)]; box((.36, .06, .66), _c('2f7fd0', .3, .8), None, (.32, -.56, -.08), bev=.03); sph(.035, _c('ffc62e', .2, 1), None, (.44, -.61, -.08))
    cyl(.05, 1.9, _c('aab0c4', .3, .8), None, (1.35, .1, .55)); outline(rrect(1.45, .62, .16), .14, _c('2a1f5c', .3, .8), None, (1.20, -.02, 1.55), .04); text('MOTEL', .30, _c('ff6fc0', .2, 1, emit=2.6), None, (1.20, -.13, 1.55), .02); [text('Z', s, _c('8fe0ff', .2, 1, emit=1.6), None, (x, -.1, z), .02) for s, x, z in ((.30, -.75, 1.02), (.38, -.42, 1.32), (.48, -.02, 1.68))]
