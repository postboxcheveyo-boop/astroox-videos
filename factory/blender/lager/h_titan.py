"""Titan: Fliegen mit Fluegelanzug, Dragonfly, Methansee, dichte Luft (22.12.2026, Short titan-fliegen-3d)
Der Flieger ist die Figuren-Maschine (human) mit Fluegeln an den Armen; Teile der Figur kommen aus dem Closure der Bewegung."""
def _tteile(an): return dict(zip(an.__code__.co_freevars, [c.cell_contents for c in an.__closure__]))
def _tfluegel(par, s, gr=1., col='2f8fff', rand='fff3dc'):
    """Stofffluegel am Arm: Wurzel an der Schulter, x = Spannweite (s = -1/1)"""
    e = empty(par, (s*.30, .05, .24)); k = lambda x, z: (s*x*gr, z*gr); M_ = _c(col, .55, .25, bump=.25, bscale=22); R_ = _c(rand, .45, .4)
    P_ = [k(0, .10), k(.55, .15), k(1.05, .17), k(1.42, .12), k(1.62, -.04), k(1.50, -.20), k(1.30, -.40), k(1.06, -.33), k(.92, -.58), k(.66, -.50), k(.46, -.76), k(.22, -.70), k(0, -.78)]
    outline(P_ if s > 0 else P_[::-1], .075, M_, e, (0, 0, 0), .035)
    tube([(s*x*gr, -.01, z*gr) for x, z in ((0, .10), (.55, .15), (1.05, .17), (1.42, .12), (1.60, -.03))], .055*gr**.5, R_, e)
    [tube([(s*.10*gr, -.045, .04*gr), (s*(x*.55+.05)*gr, -.052, z*.55*gr), (s*x*gr, -.045, z*gr)], .024*gr**.5, R_, e) for x, z in ((1.30, -.37), (.92, -.54), (.46, -.71))]
    return e
def _tflieger(gr=1., rolle='astronaut', heiz=False):
    R_ = dict(ROLLEN[rolle]); J_ = 'idle'; globals()['A'] = J_; an = human(R_, J_); T_ = _tteile(an); b = T_['b']; F_ = [_tfluegel(b, s, gr) for s in (-1, 1)]
    if heiz:
        G_ = mat('ff4a08', .4, emit=.9, coat=0); [tube([(s*(.10+.0*i), -.40, .20), (s*.36, -.30, .12), (s*.14, -.455, -.10), (s*.38, -.27, -.18), (s*.13, -.43, -.44)], .030, G_, b) for s in (-1, 1) for i in (0,)]; [tube([(s*.10, -.17, -.58), (s*.26, -.17, -.68), (s*.10, -.18, -.78), (s*.26, -.17, -.88)], .028, G_, b) for s in (-1, 1)]; torus(.44, .028, G_, b, (0, 0, .02), scale=(1, .92, 1))
    def fl(f, zur=0., vor=0.):      # f = Schlagwinkel in Grad (positiv = oben), zur = nach hinten gepfeilt
        L = []
        for s, e in zip((-1, 1), F_):
            q, z_ = rad(f), rad(zur); e.rotation_euler = (rad(vor), -s*q, s*z_); pt = lambda d: (s*(.30+d*cs(q)*cs(z_)), -.03+d*sn(z_)+.05*(d < .1), .24+.10+d*sn(q)); L.append((pt(.02), pt(.42), pt(.82)))
        T_['arms'](L[0], L[1])
    def beine(kn, sp=0., heb=0.):      # kn = Schwung -1..1, heb = beide Beine nach hinten
        for i, sd in enumerate((-1, 1)):
            k = kn*sd; f_ = max(0, -k); setp(T_['LG'][i], [(sd*.17, 0, -.5), (sd*(.17+sp*.4), -.06-.26*k+.10*heb, -.74+.05*abs(k)), (sd*(.17+sp), .20*f_-.30*k+.22*heb, -.98+.26*f_+.06*abs(k)+.03*heb)]); T_['FT'][i].location = (sd*(.18+sp), -.07+.24*f_-.34*k+.24*heb, -1.05+.28*f_+.03*heb)
            T_['FT'][i].rotation_euler = (rad(50*f_+25*heb), 0, 0)
    return an, T_, fl, beine
def _tmund(T_, auf): 
    if T_.get('MO'): T_['MO'].scale = (1.05, .4, max(.02, auf)); T_['smile'].hide_render = auf > .15
@M('flieger_steht', (4.1, 3.75, 0, .36), 5, anim='still_an', px=760, step=2)
def _(J):
    an, T_, fl, be = _tflieger()
    def f(u): an(u); w = 2*math.pi*u; T_['b'].rotation_euler = (rad(1.5*sn(w)), 0, rad(6*sn(w))); fl(6+9*sn(2*w)); _tmund(T_, .35+.2*sn(2*w))
    return f
@M('flieger_heiz', (4.1, 3.75, 0, .36), 5, anim='still_an', px=760, step=2)
def _(J):
    an, T_, fl, be = _tflieger(heiz=True)
    def f(u): an(u); w = 2*math.pi*u; T_['b'].rotation_euler = (0, 0, rad(5*sn(w))); fl(3+6*sn(2*w)); _tmund(T_, .1)
    return f
def _tlauf(gr):
    an, T_, fl, be = _tflieger(gr)
    def f(u):
        an(0); w = 2*math.pi*u; s2 = sn(2*w); T_['b'].location = (0, 0, .10*abs(cs(2*w))); T_['b'].rotation_euler = (rad(17), rad(3*s2), rad(50+4*s2)); T_['H'].rotation_euler = (rad(-14+3*cs(4*w)), 0, rad(-24)); fl(16+7*sn(4*w), 24); be(sn(2*w)*1.05); _tmund(T_, .7)
    return f
@M('flieger_lauf', (4.1, 3.75, 0, .36), 6, anim='still_an', px=760, frames=40, step=1)
def _(J): return _tlauf(1.)
@M('flieger_lauf_gross', (6.2, 4.3, 0, .30), 6, anim='still_an', px=1000, frames=40, step=1)
def _(J): return _tlauf(1.73)
def _tflug(gr):
    an, T_, fl, be = _tflieger(gr)
    def f(u):
        an(.1); w = 2*math.pi*u; T_['b'].location = (-.05, 0, .05*sn(w)+.25); T_['b'].rotation_euler = (rad(54+4*sn(w)), rad(-9+6*sn(w+1)), rad(40+3*sn(w))); T_['H'].rotation_euler = (rad(-44+3*sn(w)), rad(4*sn(w)), rad(-16)); fl(14+13*sn(2*w), 4); be(.10*sn(3*w), .02, 1.); _tmund(T_, .85)
    return f
@M('flieger_flug', (4.6, 3.6, 0, .30), 6, anim='still_an', px=900, step=2)
def _(J): return _tflug(1.)
@M('flieger_flug_gross', (6.6, 4.8, 0, .22), 6, anim='still_an', px=1080, step=2)
def _(J): return _tflug(1.73)
@M('flieger_vorn', (4.6, 3.2, 0, .30), 4, anim='still_an', px=1000, step=2)
def _(J):     # fliegt auf die Kamera zu
    an, T_, fl, be = _tflieger()
    def f(u):
        an(.1); w = 2*math.pi*u; T_['b'].location = (0, 0, .05*sn(w)+.25); T_['b'].rotation_euler = (rad(52+3*sn(w)), rad(7*sn(w)), rad(6*sn(w+.6))); T_['H'].rotation_euler = (rad(-46+2*sn(2*w)), rad(-5*sn(w)), 0); fl(12+13*sn(2*w), 6); be(.10*sn(2*w), .05, .8); _tmund(T_, .95)
    return f
@M('sportler_sprint', (2.9, 3.7, 0, .36), 5, anim='still_an', frames=40, step=1, px=620)
def _(J):     # sprintet nach rechts (allgemeiner Laeufer)
    globals()['A'] = 'idle'; an = human(dict(ROLLEN['sportler']), 'idle'); T_ = _tteile(an); m_ = T_['m']
    def f(u):
        an(0); w = 2*math.pi*u; k = sn(2*w); T_['b'].location = (0, 0, .13*abs(cs(2*w))); T_['b'].rotation_euler = (rad(20), 0, rad(58+6*k)); T_['H'].rotation_euler = (rad(-14), 0, rad(-26))
        ar = lambda q: ((.33, 0, .22), (.50, .30*q+.04, -.02+.05*q), (.40, -.18+.46*q, .10-.12*q)); T_['arms'](m_(ar(k)), ar(-k))
        for i, sd in enumerate((-1, 1)):
            q = -k*sd; f_ = max(0, -q); setp(T_['LG'][i], [(sd*.17, 0, -.5), (sd*.17, -.05-.30*q, -.74+.08*abs(q)), (sd*.17, .24*f_-.34*q, -.98+.30*f_+.08*abs(q))]); T_['FT'][i].location = (sd*.18, -.07+.28*f_-.40*q, -1.05+.34*f_+.03); T_['FT'][i].rotation_euler = (rad(60*f_-12*max(0, q)), 0, 0)
        _tmund(T_, .5)
    return f
# ------------------------------------------------ Dragonfly: Kufen, vier Ausleger mit je zwei Rotoren, Schuessel, Kernbatterie hinten
@M('dragonfly', (5.2, 3.3, 0, .12), 14, anim='still_an', px=1000, frames=30, step=1, yaw=-32)
def _(J):
    F = _farben(); go = mat('d9b46a', .35, metal=.5, coat=.4, bump=.4, bscale=10); K = _c('2b2f45', .4, .3); box((1.9, .82, .62), F['W'], None, (0, 0, 0), bev=.12); box((1.94, .86, .14), go, None, (0, 0, -.20), bev=.04); box((.9, .60, .12), K, None, (.1, 0, .34), bev=.04)
    cyl(.26, .78, K, None, (-1.22, 0, .04), (0, rad(90), 0), bev=.05); [box((.60, .02, .15), F['G'], None, (-1.25, .33*cs(a), .04+.33*sn(a)), (a-math.pi/2, 0, 0), bev=.005) for a in [i*math.pi/4 for i in range(8)]]
    _dish(None, (.30, 0, .52), .42, F, (rad(18), rad(10), 0)); cyl(.03, .3, F['G'], None, (.30, 0, .45)); [(sph(.105, K, None, (.96, y, .06)), sph(.06, F['B'], None, (1.03, y-.02, .06))) for y in (-.18, .18)]; tube([(.86, -.10, -.12), (.95, 0, -.17), (.86, .10, -.12)], .0, K); box((.05, .44, .05), F['O'], None, (.96, 0, .24), bev=.02)
    for y in (-.62, .62): tube([(-1.25, y, -.88), (-.9, y, -.96), (.9, y, -.96), (1.3, y, -.84)], .062, F['G']); [tube([(x, y*.60, -.25), (x*1.08, y, -.94)], .045, F['G']) for x in (-.62, .62)]
    RO = []
    for x in (-1, 1):
        for y in (-1, 1):
            tube([(x*.62, y*.36, .20), (x*1.05, y*.80, .30), (x*1.35, y*1.05, .30)], .06, F['W']); cyl(.075, .52, K, None, (x*1.35, y*1.05, .30))
            for d, z in ((1, .58), (-1, .02)):
                e = empty(None, (x*1.35, y*1.05, z)); RO.append((e, d, x+2*y)); cyl(.07, .07, F['O'], e); [box((.76, .11, .028), F['W'] if d > 0 else K, e, (q*.42, 0, 0), (rad(12*q), 0, 0), bev=.01) for q in (-1, 1)]
    def f(u): [setattr(e, 'rotation_euler', (0, 0, d*(2*math.pi*u*5.5*1.0909090909+ph))) for e, d, ph in RO]
    return f
@M('jetpack', (2.0, 2.5, 0, -.05), 8, amp=14, px=560)
def _(J):
    F = _farben(); [(cyl(.30, 1.15, F['O'], None, (s*.36, 0, .10), bev=.10), sph(.30, F['W'], None, (s*.36, 0, .66), (1, 1, .85)), torus(.305, .03, F['W'], None, (s*.36, 0, .1)), cone(.24, .16, .24, F['D'], None, (s*.36, 0, -.58)), _flame(None, (s*.36, 0, -.72), .17, .62)) for s in (-1, 1)]; box((.34, .3, .72), F['G'], None, (0, 0, .15), bev=.06); [tube([(s*.16, -.16, .5), (s*.26, -.42, .25), (s*.18, -.2, -.2)], .045, F['K']) for s in (-1, 1)]; cyl(.10, .06, F['B'], None, (0, -.17, .25), (rad(90), 0, 0))
@M('putzeimer', (2.5, 2.7, 0, .12), 16, amp=12, px=560)
def _(J):     # voller Putzeimer mit Schaum
    B_ = _c('ffcf3a', .35, .8); lathe([(0, -.85), (.60, -.85), (.63, -.80), (.80, .42), (.86, .46), (.86, .53), (.78, .53), (.74, .42), (.70, .30), (0, .30)], B_, None, sy=1); W_ = mat('5fc4ff', .08, coat=1, emit=.12); cyl(.745, .04, W_, None, (0, 0, .40), bev=0)
    from random import Random; R_ = Random(3); [sph(R_.uniform(.07, .17), mat('ffffff', .15, coat=1, alpha=.92), None, (r_*cs(a), r_*sn(a), .45+R_.uniform(0, .07)), seg=20) for r_, a in [(R_.uniform(.05, .62), R_.uniform(0, 6.28)) for _ in range(26)]]
    g = _c('c9cedb', .25, .8, metal=.7); tube([(-.86, 0, .44), (-.80, .05, 1.0), (0, .08, 1.30), (.80, .05, 1.0), (.86, 0, .44)], .035, g); cyl(.07, .42, _c('e8453f', .4), None, (0, .08, 1.29), (0, rad(90), 0)); [cyl(.07, .06, g, None, (s*.87, 0, .44), (0, rad(90), 0)) for s in (-1, 1)]; o = box((.62, .05, .44), _c('ff7ab0', .8, .05, bump=.5, bscale=16), None, (.30, -.80, .24), (rad(-8), 0, 0), bev=.03)
@M('sauerstoff', (1.6, 2.6, 0, .02), 8, amp=16, px=520)
def _(J):
    F = _farben(); W_ = _c('4fb0ff', .25, .9); lathe([(0, -1.0), (.36, -1.0), (.42, -.92), (.42, .48), (.34, .74), (.16, .86), (0, .88)], W_, None, sy=1); torus(.42, .035, F['W'], None, (0, 0, -.62)); torus(.42, .035, F['W'], None, (0, 0, .40)); cyl(.09, .22, F['G'], None, (0, 0, .94)); cyl(.17, .07, F['R'], None, (0, 0, 1.09), v=8); cyl(.12, .07, F['W'], None, (.22, -.10, .92), (rad(90), 0, rad(20))); tube([(0, 0, .93), (.12, -.04, .93), (.24, -.08, .92)], .035, F['G']); text('O2', .42, F['W'], None, (0, -.435, -.12), .015)
@M('gasflasche', (1.7, 2.4, 0, 0), 8, amp=14, px=520)
def _(J):
    F = _farben(); W_ = _c('e8453f', .3, .8); lathe([(0, -.86), (.50, -.86), (.58, -.76), (.58, .30), (.46, .56), (.2, .66), (0, .67)], W_, None, sy=1); cyl(.40, .16, _c('a8282c', .4), None, (0, 0, -.92)); torus(.30, .05, W_, None, (0, 0, .92)); [tube([(cs(a)*.30, sn(a)*.30, .55), (cs(a)*.30, sn(a)*.30, .92)], .045, W_) for a in (.5, 2.1, 3.7, 5.2)]; cyl(.10, .3, F['go'], None, (0, 0, .74)); cyl(.13, .06, F['K'], None, (0, 0, .88), v=8); outline([((.30*sn(q))*(1 if cs(q) < 0 else (1-cs(q))**.8*1.0+.0), -.12-.24*cs(q+math.pi) if cs(q) < 0 else -.12+.52*cs(q)) for q in [2*math.pi*i/48 for i in range(48)]], .06, F['W'], None, (0, -.58, -.15), .02)
# ------------------------------------------------ Molekuele (Farben wie im Chemiebuch: C dunkel, H weiss, N blau)
def _tmol(C_, H_, bo): [sph(.40, _c('3a3f55', .2, 1), None, p) for p in C_]; [sph(.25, _c('fbfaf5', .2, 1), None, p) for p in H_]; [tube([a, tuple((x+y)/2 for x, y in zip(a, b)), b], .075, _c('b4b9cc', .3)) for a, b in bo]
@M('methan', (2.1, 2.1, 0, 0), 8, amp=38, px=520)
def _(J): H_ = [(0, 0, .78)]+[(.74*cs(a), .74*sn(a), -.30) for a in (rad(-90), rad(30), rad(150))]; _tmol([(0, 0, 0)], H_, [((0, 0, 0), h) for h in H_])
@M('ethan', (2.9, 2.1, 0, 0), 8, amp=34, px=560)
def _(J): H_ = [(s*(.48+.30), .70*sn(a+(s > 0)*rad(60)), .70*cs(a+(s > 0)*rad(60))) for s in (-1, 1) for a in (0, rad(120), rad(240))]; C_ = [(-.46, 0, 0), (.46, 0, 0)]; _tmol(C_, H_, [(C_[0], C_[1])]+[(C_[0 if h[0] < 0 else 1], h) for h in H_])
@M('stickstoff', (1.7, 1.2, 0, 0), 0, anim='still', px=260)
def _(J): M_ = _c('3f9bff', .2, 1); sph(.42, M_, None, (-.32, 0, 0)); sph(.42, M_, None, (.32, 0, 0))
@M('luftkasten', (2.9, 3.3, 0, 0), 12, anim='still', px=760, yaw=24)
def _(J):     # Glaswuerfel mit Metallkanten (leer; Teilchen in der Szene dazwischen zeichnen)
    G_ = _c('dfe6f5', .22, .9, metal=.5); h = .98; [tube([(a*h, b*h, -h), (a*h, b*h, 0), (a*h, b*h, h)], .05, G_) for a in (-1, 1) for b in (-1, 1)]; [tube([(-h, a*h, b*h), (0, a*h, b*h), (h, a*h, b*h)], .05, G_) for a in (-1, 1) for b in (-1, 1)]; [tube([(a*h, -h, b*h), (a*h, 0, b*h), (a*h, h, b*h)], .05, G_) for a in (-1, 1) for b in (-1, 1)]; [sph(.085, _c('ff7a26', .3, .8), None, (a*h, b*h, c*h)) for a in (-1, 1) for b in (-1, 1) for c in (-1, 1)]; box((1.9, 1.9, .02), mat('9fd0ff', .1, coat=1, alpha=.16), None, (0, 0, -h), bev=0)
@M('schultafel', (3.9, 3.4, 0, -.12), 4, anim='still', px=1100, yaw=-6)
def _(J):
    H_ = _c('a86a3c', .45, .5, bump=.15); box((3.4, .10, 2.1), _c('1f5a48', .85, .05, bump=.12, bscale=9), None, (0, 0, .22), bev=.02); [box((3.6, .18, .14), H_, None, (0, 0, .22+s*1.08), bev=.03) for s in (-1, 1)]; [box((.14, .18, 2.3), H_, None, (s*1.73, 0, .22), bev=.03) for s in (-1, 1)]; box((1.5, .26, .06), H_, None, (.4, -.16, -.94), bev=.02); [cyl(.035, .24, _c(c, .8), None, (x, -.2, -.88), (0, rad(90), rad(10*i)), bev=.01) for i, (x, c) in enumerate(((.1, 'ffffff'), (.45, 'ffd23e'), (.85, '7fd0ff')))]; [box((.13, .13, .95), H_, None, (s*1.45, .06, -1.35), (0, rad(-6*s), 0), bev=.03) for s in (-1, 1)]
@M('laufbahn', (5.4, 1.5, 0, 0), 16, anim='still', px=1500)
def _(J): box((5.2, 2.4, .24), _c('c8503a', .85, .05, bump=.35, bscale=30), None, (0, 0, -.10), bev=.07); [box((5.1, .05, .02), _c('fff6e8', .6), None, (0, y, .025), bev=0) for y in (-1.05, -.35, .35, 1.05)]; [box((.05, .40, .02), _c('fff6e8', .6), None, (x*.5-2.25, -.70, .026), bev=0) for x in range(10)]
@M('eiszapfen_rand', (6.0, 2.2, 0, -.55), 0, anim='still', px=1200)
def _(J):     # vereister oberer Bildrand
    from random import Random; R_ = Random(8); E_ = mat('c4e8ff', .06, coat=1, alpha=.88, emit=.05); S_ = _c('f6fbff', .8, .1, bump=.4, bscale=12)
    for i in range(27): x = -3+i*.232+R_.uniform(-.05, .05); l = R_.uniform(.35, 1.45)*(1-.35*(abs(x) < 1.2)); cone(.03+.09*l**.5, .004, l, E_, None, (x, R_.uniform(-.1, .1), .30-l/2), (rad(180), 0, 0), bev=0)
    [sph(R_.uniform(.20, .34), S_, None, (-3+i*.27, 0, .42+R_.uniform(-.05, .08)), (1.2, .8, .7)) for i in range(24)]
@M('badeente', (1.9, 1.9, 0, .05), 8, amp=16, px=480)
def _(J): Y_ = _c('ffd23e', .22, 1); K = _c('241a22', .1, 1); O_ = _c('ff7a26', .3, .8); sph(.62, Y_, None, (.08, 0, -.32), (1.12, .85, .72)); sph(.24, Y_, None, (.72, 0, -.08), (1, .7, .8), (0, rad(-30), 0)); sph(.42, Y_, None, (-.28, -.05, .36)); [sph(.24, Y_, None, (.15, s*.50, -.25), (1.3, .4, .8), (0, rad(-14), 0)) for s in (-1, 1)]; [sph(.055, K, None, (-.55, s*.17-.09, .46), (.6, .9, 1.25)) for s in (-1, 1)]; sph(.16, O_, None, (-.68, -.09, .30), (1.2, 1, .40))
# ------------------------------------------------ Landschaft: Eiskiesel, Duenen, Seen
def _tboden(seed, see, col):
    from random import Random; import numpy as np
    R_ = Random(seed); RR = 7.0; bpy.ops.mesh.primitive_uv_sphere_add(radius=RR, segments=720, ring_count=360); o = bpy.context.object; me = o.data; n = len(me.vertices); co = np.empty(n*3); me.vertices.foreach_get('co', co); co = co.reshape(-1, 3); u_ = co/RR; h = np.full(n, .07 if see else .05)
    def ho(v):
        g = noise.noise(v*2.6+Vector((seed*.37, .2, 0)))
        if not see: return .13*g+.05*abs(sn(v.x*26+4*noise.noise(v*4)))**2
        d = math.hypot(v.x/.31, (math.atan2(-v.y, v.z)-.27)/.15)*(1+.55*noise.noise(v*5)); return -.10+.17*min(1, max(0, (d-.82)/.5))+.04*g      # See in der Mitte, unregelmaessiges Ufer
    for i in np.nonzero(co[:, 2] > 3.8)[0]: v = Vector(u_[i]); h[i] = ho(v)+.025*noise.noise(v*10)+.010*noise.noise(v*36)
    co += u_*h[:, None]; me.vertices.foreach_set('co', co.ravel()); me.update(); fin(o, _c(col, .95, 0, bump=.45, bscale=24), None, (0, 0, -RR))
    if see: sph(RR+.002, mat('5a2f18', .55, coat=0, emit=.14), None, (0, 0, -RR), seg=360)
    KS = [_c(c, .75, .15, bump=.3, bscale=12) for c in ('b98a5c', 'a3764e', 'cfa574')]
    for i in range(230):
        x = R_.uniform(-.40, .40); t = R_.uniform(.04, .60); d_ = Vector((x, -sn(t)*(1-x*x)**.5, cs(t)*(1-x*x)**.5)); r_ = R_.choice((.03, .04, .05, .07, .10))*(1+t); hh = ho(d_)
        if see and hh < .03 or not see and R_.random() < .35: continue
        sph(r_, KS[i % 3], None, tuple(d_*(RR+hh+r_*.25)-Vector((0, 0, RR))), (1.25, 1, .72), (0, 0, i*.7), seg=20)
@M('titanboden', (5.4, 4.2, 0, -1.6), 9, anim='still', px=1500)
def _(J): _tboden(5, False, 'b5702c')
@M('titansee', (5.4, 4.2, 0, -1.6), 11, anim='still', px=1500)
def _(J): _tboden(9, True, 'a8652c')
# ------------------------------------------------ Trick-Motiv und Kleines
@M('zauberhut', (2.5, 2.5, 0, .05), 14, amp=10, px=560)
def _(J):     # umgedrehter Zylinder: daraus steigt etwas auf
    K = _c('2a2140', .35, .7); S_ = _c('7a4ad8', .4, .6); lathe([(0, -.95), (.60, -.95), (.66, -.90), (.70, -.2), (.74, .42), (1.10, .46), (1.16, .52), (1.08, .57), (.72, .54), (.66, .40), (.62, 0), (0, 0)], K, None, sy=1); cyl(.735, .22, S_, None, (0, 0, .24), bev=.02); cyl(.64, .02, mat('0c0818', .9, coat=0), None, (0, 0, .30), bev=0)
    go = _c('ffd23e', .3, .8, emit=.35); [outline([(r_*(1 if i % 2 == 0 else .45)*sn(i*math.pi/5), r_*(1 if i % 2 == 0 else .45)*cs(i*math.pi/5)) for i in range(10)], .06, go, None, (x, -.70*(1-x*x)**.5-.02, z), .02, (0, 0, rad(50*x))) for x, z, r_ in ((-.25, -.20, .17), (.22, -.55, .13), (.40, -.02, .10))]
@M('boden_titan', (3.9, 2.0, 0, -.25), 18, anim='still', px=620)
def _(J):
    _boden('b5702c', '7a4218', 7, 0, .12); from random import Random; R_ = Random(6); [sph(R_.uniform(.05, .13), _c(R_.choice(('b98a5c', 'a3764e', 'cfa574')), .75, .15), None, (r_*cs(a), r_*sn(a)*.95, .10), (1.25, 1, .7), seg=20) for r_, a in [(R_.uniform(.7, 1.55), R_.uniform(0, 6.28)) for _ in range(22)]]
@M('feder', (1.3, 2.3, 0, 0), 0, amp=34, px=420)
def _(J): W_ = _c('fbfaf5', .6, .2); L_ = [(.05, -.62), (.26, -.40), (.36, 0), (.33, .45), (.18, .85), (.02, 1.0)]; outline(L_+[(-x*.9, z) for x, z in L_[::-1]], .06, W_, None, (0, 0, 0), .025); tube([(0, -.02, -1.0), (.02, -.04, -.2), (0, -.03, .85)], .028, _c('9fc4f5', .4)); [outline([(s*.40, z), (s*.12, z-.10), (s*.42, z-.06)][::s], .09, _c('8f86b8', .8), None, (0, 0, 0), .001) for s, z in ()]
@M('druckanzug', (3.0, 3.6, 0, .02), 6, amp=12, px=700)
def _(J):     # prall aufgeblasener Druckanzug mit Manometer (leer, goldenes Visier)
    A_ = _c('c9d84a', .45, .5); B_ = _c('4a5230', .5, .4); F = _farben(); [torus(.52-.03*abs(i-2)**1.5, .24, A_, None, (0, 0, .48-.27*i), scale=(1, .82, .95)) for i in range(5)]; sph(.60, A_, None, (0, 0, 0), (1, .82, 1.1)); [torus(.60-.02*abs(i-1.5), .035, B_, None, (0, 0, .345-.27*i), scale=(1.06, .88, 1)) for i in range(4)]
    for s in (-1, 1):
        [sph(.25-.015*i, A_, None, (s*(.72+.20*i), -.04*i, .46-.13*i)) for i in range(4)]; [torus(.21-.012*i, .03, B_, None, (s*(.82+.20*i), -.04*i, .40-.13*i), (0, rad(90+30*s), 0)) for i in range(3)]; sph(.19, B_, None, (s*1.50, -.16, -.03))
        [sph(.30, A_, None, (s*.33, 0, -.84-.22*i), (1, .95, .8)) for i in range(3)]; [torus(.26, .03, B_, None, (s*.33, 0, -.95-.22*i)) for i in range(2)]; sph(.27, B_, None, (s*.35, -.10, -1.46), (1, 1.4, .6))
    torus(.40, .08, F['G'], None, (0, 0, .76)); sph(.56, A_, None, (0, 0, 1.12), (1, .96, .95)); sph(.42, mat('ffa826', .08, metal=.55, coat=1), None, (0, -.20, 1.13), (1, .95, .85)); torus(.42, .05, B_, None, (0, -.36, 1.13), (rad(90), 0, 0), (1, .86, 1))
    cyl(.27, .10, F['W'], None, (0, -.70, .08), (rad(90), 0, 0)); torus(.27, .04, F['D'], None, (0, -.75, .08), (rad(90), 0, 0)); box((.035, .03, .20), F['R'], None, (.06, -.77, .15), (0, rad(40), 0), bev=.005); sph(.04, F['K'], None, (0, -.77, .08)); [box((.02, .02, .05), F['K'], None, (.20*sn(a), -.755, .08+.20*cs(a)), (0, a, 0), bev=0) for a in [rad(-120+40*i) for i in range(7)]]
