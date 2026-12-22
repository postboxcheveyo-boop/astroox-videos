"""Lichtreise Teil k6 (22.12.2026): Rolltreppe (laeuft abwaerts, eine Stufe = 12 Bilder), Uhren ohne Zeiger + Zeiger, Mauerstein, vergessener Znacht."""
def _k(h, r=.4, c=.5, **k): return mat(h, r, coat=c, **k)
@M('rolltreppe', (8.6, 6.4, 0, -.05), 5, anim='still_an', frames=12, px=1500)
def _(J):
    """steigt nach rechts, Stufen laufen nach links unten; frame 0..11 = eine Stufe weiter (Schleife)"""
    Da, Me, Or, Ha, Ge, Pa = _k('2b2350', .5, .5), _k('b9c0d8', .3, .7, metal=.5), _k('ff8a28', .3, .9), _k('1a1530', .35, .7), _k('ffd23e', .3, .7, emit=.25), _k('5b4bb0', .35, .8)
    x0, z0, x1, z1 = -2.7, -1.9, 2.7, 1.7; sl = (z1-z0)/(x1-x0); st = .45; n = int((x1-x0)/st)
    def sz(x): return z0 if x < x0 else z1 if x > x1 else z0+(x-x0)*sl
    outline([(-4.1, -2.35), (-2.55, -2.35), (2.95, 1.30), (4.1, 1.30), (4.1, .55), (3.05, .55), (-2.3, -2.95), (-4.1, -2.95)][::-1], .34, Pa, None, (0, -.72, .12), .06)      # Wange vorn
    outline([(-4.1, -2.35), (-2.55, -2.35), (2.95, 1.30), (4.1, 1.30), (4.1, .55), (3.05, .55), (-2.3, -2.95), (-4.1, -2.95)][::-1], .34, Pa, None, (0, .78, .12), .06)
    for y in (.80,):      # Handlauf auf Stuetzen (nur hinten, damit man die Figur auf den Stufen sieht)
        h = 1.02; P_ = [(-3.95, y, -2.15), (-4.02, y, -2.15+h*.6), (-3.75, y, -2.15+h), (-2.9, y, -2.15+h), (-2.4, y, -1.98+h), (0, y, -.36+h), (2.6, y, 1.38+h), (3.1, y, 1.52+h), (3.75, y, 1.52+h), (4.02, y, 1.52+h*.6), (3.95, y, 1.52)]; tube(P_, .10, Or)
        [cyl(.035, .92, Me, None, (x, y, sz(x)+.34), bev=.01) for x in (-3.3, -2.2, -1.1, 0, 1.1, 2.2, 3.3)]
    [box((1.35, 1.2, .12), Me, None, (s*3.42, 0, (z0 if s < 0 else z1)-.10), bev=.03) for s in (-1, 1)]
    S_ = []
    for i in range(-1, n+2):
        e = empty(None); box((st*1.02, 1.12, .40), Me, e, (0, 0, -.22), bev=.025); box((.055, 1.12, .035), Ge, e, (-st*.5+.05, 0, -.005), bev=.008); [box((st*.8, .022, .02), Ha, e, (.02, -.46+.155*j, 0), bev=.0) for j in range(7)]; S_.append((i, e))
    def an(u):
        for i, e in S_:
            x = x0+(i+.5-u)*st; z = sz(x+st*.5) if x < x1-st*.5 else z1; e.location = (x, 0, min(z1-.03, max(z0-.03, z))); e.scale = (1, 1, 1) if x0-st*.6 < x < x1+st*.6 else (.001,)*3
    return an
def _uhr(rand_, blatt, extra):
    R, B, D = _k(rand_, .25, .9), _k(blatt, .6, .25), _k('2a1f48', .4, .5); torus(1.12, .15, R, None, (0, 0, 0), (rad(90), 0, 0)); cyl(1.12, .16, B, None, (0, .02, 0), (rad(90), 0, 0), bev=.02, v=128)
    for i in range(12): a = math.pi*i/6; g = i % 3 == 0; box((.09 if g else .05, .05, .24 if g else .14), D, None, (.90*sn(a), -.085, .90*cs(a)), (0, a, 0), bev=.012)
    [cyl(.16, .22, R, None, (s*.62, 0, 1.24), (0, rad(s*28), 0), bev=.03) for s in (-1, 1)] if extra else cyl(.13, .26, R, None, (0, 0, 1.34), bev=.03)
@M('uhr_kapsel', (2.9, 3.1, 0, .12), 0, anim='still', px=760)
def _(J): _uhr('2f9bff', 'eaf6ff', False)
@M('uhr_erde', (2.9, 3.1, 0, .12), 0, anim='still', px=760)
def _(J): _uhr('38b86a', 'fff8e8', False)
@M('zeiger_gross', (2.4, 2.4, 0, 0), 0, anim='still', px=620)
def _(J): outline([(-.045, -.22), (.045, -.22), (.03, .86), (-.03, .86)], .06, _k('ff5a2a', .3, .8), None, (0, 0, 0), .01); cyl(.09, .10, _k('2a1f48', .3, .8), None, (0, -.03, 0), (rad(90), 0, 0), bev=.02)
@M('zeiger_klein', (2.4, 2.4, 0, 0), 0, anim='still', px=620)
def _(J): outline([(-.075, -.16), (.075, -.16), (.05, .56), (-.05, .56)], .06, _k('2a1f48', .3, .8), None, (0, 0, 0), .01)
@M('mauerstein', (1.5, .95, 0, 0), 5, anim='still', px=300)
def _(J): box((1.24, .7, .60), _k('8a5bd0', .7, .15, bump=.35, bscale=7), None, (0, 0, 0), bev=.07)
@M('mauerstein_b', (1.5, .95, 0, 0), 5, anim='still', px=300)
def _(J): box((1.24, .7, .60), _k('6d48b8', .75, .12, bump=.4, bscale=6), None, (0, 0, 0), bev=.07)
@M('znacht_alt', (5.6, 4.7, 0, .05), 13, anim='still', px=1250)
def _(J):
    """vergessener Znacht: Roesti mit Spiegelei, verstaubt, Spinnweben, Kerze abgebrannt"""
    Ho, H2, Te, Bl, Ro, Ei, Do, Me, Sp, St = _k('a8683a', .5, .4, bump=.2, bscale=5), _k('7a4526', .55, .3), _k('d9dce8', .35, .6), _k('3f8cff', .3, .7), _k('b98a3e', .95, .02, bump=.9, bscale=16), _k('d9dccf', .6, .2), _k('b9a23a', .4, .5), _k('9aa2b8', .35, .6, metal=.6), mat('f4f4ff', .5, emit=.35), _k('8f8a92', 1, .0, bump=.6, bscale=22)
    cyl(2.25, .20, Ho, None, (0, 0, -.65), bev=.06, v=128); cyl(.24, 1.35, H2, None, (0, .1, -1.35)); cone(.95, .28, .28, H2, None, (0, .1, -2.0)); cyl(1.02, .07, Te, None, (0, -.35, -.50), bev=.03, v=128); torus(.96, .05, Bl, None, (0, -.35, -.46))
    sph(.70, Ro, None, (-.05, -.35, -.42), (1, 1, .26)); r = [(.13, .24), (-.35, .30), (.36, -.14), (-.28, -.36), (.02, -.5), (.48, .3)]; [sph(.09, _k('8f6a30', .95), None, (-.05+x, -.35+y, -.27), (1.5, .6, .5), (0, 0, x*5)) for x, y in r]
    sph(.42, Ei, None, (0, -.38, -.23), (1.1, .95, .12)); sph(.16, Do, None, (.02, -.42, -.17), (1, 1, .55)); [sph(.10, _k('5f9a6a', .95), None, (x, y, -.21), (1.2, .9, .35)) for x, y in ((-.30, -.62), (.38, -.5), (-.42, -.2))]      # Schimmel
    box((.07, .9, .03), Me, None, (-1.35, -.35, -.53), bev=.01); [box((.025, .26, .03), Me, None, (-1.35+.05*q, .22, -.53), bev=.005) for q in (-1, 0, 1)]; box((.09, .95, .03), Me, None, (1.35, -.3, -.53), (0, 0, 0), bev=.01)
    cyl(.30, .06, Me, None, (1.05, .85, -.52)); cyl(.12, .26, _k('fff0d8', .5), None, (1.05, .85, -.38)); sph(.15, _k('fff0d8', .5), None, (1.05, .8, -.47), (1.4, 1.2, .35)); cyl(.012, .1, _k('1a1520'), None, (1.05, .85, -.2), bev=.0)
    cyl(.27, .55, mat('a9dcff', .12, coat=1, emit=.1), None, (-1.0, .85, -.28), bev=.04); [sph(.17, St, None, (x, y, -.55), (1.5, 1.1, .16)) for x, y in ((-1.7, .5), (.95, -1.35), (-.95, -1.4), (1.8, .15), (.1, 1.4))]
    C0 = (0, .3, 1.35); An = [(-1.0, .85, 0.0), (-2.1, .2, -.55), (1.05, .85, -.2), (2.1, .2, -.55), (-.9, -.6, -.45), (.9, -.6, -.45)]      # Netz
    ap = lambda a, u: tuple(C0[i]+(a[i]-C0[i])*u+(-.16*math.sin(math.pi*u) if i == 2 else 0) for i in range(3)); [tube([ap(a, j/8) for j in range(9)], .014, Sp) for a in An]; o = [0, 1, 4, 5, 3, 2]
    for u in (.18, .32, .46, .60, .74):
        for i in range(5): p, q = ap(An[o[i]], u), ap(An[o[i+1]], u); tube([tuple(p[k]+(q[k]-p[k])*j/6+(-.10*u*math.sin(math.pi*j/6) if k == 2 else 0) for k in range(3)) for j in range(7)], .010, Sp)
    sph(.10, _k('1a1424', .3, .8), None, (.52, -.1, .52), (1, 1, .9)); sph(.06, _k('1a1424', .3, .8), None, (.52, -.2, .47)); [tube([(.52, -.1, .52), (.52+s*.15, -.15, .62-.06*j), (.52+s*.24, -.18, .50-.10*j)], .010, _k('1a1424')) for s in (-1, 1) for j in range(4)]; [sph(.018, mat('ffffff', .2, emit=1), None, (.52+s*.025, -.255, .48)) for s in (-1, 1)]
@M('eiswand', (6.4, 4.4, 0, .4), 8, anim='still', px=1250)
def _(J):
    """Gletscherfront (Eiszeit), schiebt sich ins Bild"""
    import random; R = random.Random(4); I = [_k(c, .18, 1, bump=.3, bscale=2.5) for c in ('a9d8f8', 'c9eafc', '86c2f0', 'e6f6ff')]
    for i in range(34): x = -2.8+5.6*R.random(); y = -.7+1.7*R.random(); h = 1.5+1.9*R.random()*(1-.25*abs(x)/2.8); w = .5+.55*R.random(); box((w, w*.9, h), I[i % 4], None, (x, y, -1.7+h/2), (R.uniform(-.10, .10), R.uniform(-.12, .12), R.uniform(0, 1.5)), bev=.07)
    for i in range(16): x = -2.7+5.4*R.random(); s = .15+.22*R.random(); box((s, s, s), I[i % 4], None, (x, -1.35+.3*R.random(), -1.6+s*.4), (R.random(), R.random(), R.random()), bev=.04)
# derselbe Junge (Rolle junge), aelter geworden: jungemitte_cheer, jungealt_cheer
ROLLEN.update({'jungemitte': dict(skin='hell', hair='d9a441', style='scheitel', top='2fa7ff', leg='34507a', shoe='e8453f', out='pulli', h=1.12), 'jungealt': dict(skin='hell', hair='e9e9f0', style='kurz', top='2fa7ff', leg='34507a', shoe='e8453f', out='pulli', bart='voll', brille='2b2f45', h=1.05)})
