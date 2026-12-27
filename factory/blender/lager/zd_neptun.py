"""Neptun: leerer Eimer (auch mit Spinnennetz), Diamant, Schnitt durch Neptun (blass), Seilwinde mit Kurbel, Windboe mit Gesicht, verstaubte Torte, Farbregler (27.12.2026, Short neptun-3d)"""
def _neimer(netz):
    Y_ = _c('ffc928', .3, .9); O_ = _c('ff7a26', .3, .9); D_ = _c('8a5a10', .75, .05); g = _c('d5dae8', .2, .8, metal=.8); R_ = _c('e8453f', .4)
    lathe([(0, -.86), (.60, -.86), (.64, -.80), (.82, .44), (.90, .48), (.90, .56), (.82, .57), (.78, .50), (.77, .42)], Y_, None, sy=1); lathe([(.775, .47), (.60, -.70), (0, -.72)], D_, None, sy=1); torus(.725, .035, O_, None, (0, 0, -.18), scale=(1, 1, 1.6)); torus(.655, .03, O_, None, (0, 0, -.66), scale=(1, 1, 1.4))
    tube([(-.89, 0, .46), (-.84, .06, 1.02), (0, .10, 1.36), (.84, .06, 1.02), (.89, 0, .46)], .038, g); cyl(.075, .46, R_, None, (0, .10, 1.35), (0, rad(90), 0)); [cyl(.08, .07, g, None, (s*.90, 0, .46), (0, rad(90), 0)) for s in (-1, 1)]
    P_ = [(.21*(1 if i % 2 else .45)*sn(math.pi*i/5+math.pi), .21*(1 if i % 2 else .45)*cs(math.pi*i/5+math.pi)) for i in range(10)]; outline(P_[::-1], .07, _c('fff6e6', .3, .8), None, (0, -.79, .13), bev=.02, rot=(rad(9), 0, 0))
    if netz:
        W_ = mat('ffffff', .6, emit=.35); N = 9; K = [(.80*cs(2*math.pi*i/N), .80*sn(2*math.pi*i/N)) for i in range(N)]
        for x, y in K: tube([(0, 0, .44), (x*.5, y*.5, .46), (x, y, .54)], .011, W_)
        for q in (.25, .5, .75): [tube([(K[i][0]*q, K[i][1]*q, .445+.07*q*q), ((K[i][0]+K[(i+1) % N][0])/2*q*.90, (K[i][1]+K[(i+1) % N][1])/2*q*.90, .435+.07*q*q), (K[(i+1) % N][0]*q, K[(i+1) % N][1]*q, .445+.07*q*q)], .009, W_) for i in range(N)]
        s = _c('2b2438', .4, .8); sph(.095, s, None, (.17, -.30, .52), (1, 1.15, .8)); sph(.055, s, None, (.15, -.42, .52)); [tube([(.17, -.32, .53), (.17+k*.16, -.32+j*.10, .62), (.17+k*.23, -.32+j*.17, .48)], .012, s) for k in (-1, 1) for j in (-1, -.2, .6)]; [sph(.018, mat('ffffff', .2, emit=.6), None, (.15+k*.022, -.47, .54)) for k in (-1, 1)]
M('eimer_leer', (2.5, 2.9, 0, .22), 26, amp=10, px=900)(lambda J: _neimer(False))
M('eimer_netz', (2.5, 2.9, 0, .22), 30, amp=6, px=900)(lambda J: _neimer(True))

@M('diamant', (2.3, 2.1, 0, -.08), 12, anim='spin', frames=48, px=560)
def _(J):     # Brillant: Tafel, Krone, Rundiste, Pavillon; jede Facette eigene Farbe
    n = 8; T_ = [(.52*cs(2*math.pi*(i+.5)/n), .52*sn(2*math.pi*(i+.5)/n), .58) for i in range(n)]; G_ = [(1.0*cs(math.pi*i/n), 1.0*sn(math.pi*i/n), .20) for i in range(2*n)]; U_ = [(p[0], p[1], .10) for p in G_]; S_ = (0, 0, -.92); F_ = [T_]
    for i in range(n): a, b = T_[i-1], T_[i]; g0, g1, g2 = G_[(2*i-1) % 16], G_[2*i], G_[(2*i+1) % 16]; F_ += [(a, g0, g1), (a, g1, b), (b, g1, g2)]
    for i in range(16): j = (i+1) % 16; F_.append((G_[i], U_[i], U_[j], G_[j]))
    for i in range(n): p = U_[2*i]; m0, m1 = [tuple(.5*(x+y) for x, y in zip(U_[(2*i+k) % 16], S_)) for k in (-1, 1)]; F_ += [(p, U_[(2*i-1) % 16], m0), (p, m0, m1), (p, m1, U_[(2*i+1) % 16]), (m0, S_, m1)]
    K = ['f4fdff', '9fe6ff', '5fc4f6', 'd6f6ff', '7fd6ff', 'b9efff', '3f9fe0', 'ffffff']; MS = [mat(c, .04, coat=1, emit=.22) for c in K]
    for k, f in enumerate(F_): me = bpy.data.meshes.new('f'); me.from_pydata([tuple(p) for p in f], [], [tuple(range(len(f)))]); o = bpy.data.objects.new('f', me); C.objects.link(o); fin(o, MS[0 if k == 0 else (k*5+k//3) % 8], smooth=False)

SCHICHT['neptun'] = ('neptune_blass', [(1, 'bfe6ea', .08), (.97, '9fd6e2', .10), (.86, '2f86c8', .22), (.67, '1f55a8', .24), (.30, 'b8653c', .25)])
@M('schnitt_neptun', (2.2, 2.2, 0, 0), 0, anim='sway', amp=6, px=1100)
def _(J): _schnitt('neptun', 'neptune_blass')

@M('seilwinde', (3.4, 3.3, .1, .05), 10, anim='still_an', frames=48, px=760, yaw=-22)
def _(J):     # Seilwinde: 0..47 = eine Umdrehung der Kurbel
    H_ = _c('c98a4a', .6, .2, bump=.2, bscale=10); H2 = _c('a86a34', .6, .2, bump=.2, bscale=10); g = _c('d5dae8', .2, .8, metal=.8); O_ = _c('ff7a26', .3, .9); S_ = _c('fff0cf', .8, .05); R_ = _c('e8453f', .35, .8)
    box((2.4, 1.3, .16), H2, None, (0, 0, -1.25), bev=.05)
    for s in (-1, 1): tube([(s*.86, -.55, -1.2), (s*.86, 0, .16)], .10, H_); tube([(s*.86, .55, -1.2), (s*.86, 0, .16)], .10, H_); cyl(.21, .16, O_, None, (s*.86, 0, .14), (0, rad(90), 0))
    W_ = empty(None, (0, 0, .14)); cyl(.09, 2.3, g, W_, (.12, 0, 0), (0, rad(90), 0)); cyl(.36, 1.3, H_, W_, (0, 0, 0), (0, rad(90), 0)); [cyl(.56, .09, O_, W_, (s*.62, 0, 0), (0, rad(90), 0)) for s in (-1, 1)]; [torus(.42, .062, S_, W_, (-.50+.1*i, 0, 0), (rad(4*(-1)**i), rad(90), 0)) for i in range(11)]; [box((.10, .16, .5), H2, W_, (s*.62, 0, 0), (rad(a), 0, 0), bev=.02) for s in (-1, 1) for a in (0,)]
    box((.10, .16, .92), g, W_, (1.22, 0, .36), bev=.04); cyl(.10, .52, R_, W_, (1.48, 0, .74), (0, rad(90), 0), bev=.05); return lambda u: setattr(W_, 'rotation_euler', (2*math.pi*u, 0, 0))

@M('windboe', (4.6, 2.7, -.35, 0), 4, anim='still_an', frames=48, px=1000)
def _(J):     # sausende Windboe mit Gesicht (fliegt nach rechts)
    W_ = _c('eafaff', .45, .4, emit=.12); B_ = _c('bfe9fb', .45, .4, emit=.10); D = _c('20304f', .2, 1); P_ = _c('ff9fb4', .6, .1); X = mat('ffffff', .1, emit=.7); K = empty(None, (.62, 0, 0)); KU = [(0, 0, 0, .80), (-.55, .1, .36, .56), (-.62, .1, -.30, .54), (.12, .15, .52, .46), (-1.02, .1, .05, .42)]
    [sph(r_, W_, K, (x, y, z)) for x, y, z, r_ in KU]; EY = [sph(.115, D, K, (.22+s*.25, -.76, .20), (.8, .5, 1.25)) for s in (-1, 1)]; [sph(.036, X, K, (.18+s*.25, -.835, .26)) for s in (-1, 1)]; [sph(.12, P_, K, (.22+s*.44, -.68, -.04), (1.2, .4, .8)) for s in (-1, 1)]; torus(.10, .045, D, K, (.24, -.80, -.18), (rad(90), 0, 0)); [tube([(.22+s*.13, -.80, .43), (.22+s*.27, -.77, .43+.02), (.22+s*.40, -.68, .52)], .030, D, K) for s in (-1, 1)]
    PF = [(sph(r_, W_ if i % 2 else B_, None, (x, .1, z)), x, z) for i, (x, z, r_) in enumerate(((-1.05, .30, .34), (-1.20, -.28, .30), (-1.62, .06, .24), (-1.75, .48, .17), (-1.95, -.32, .15), (-2.25, .14, .11)))]
    def an(u):
        w = 2*math.pi*u; K.location = (.62+.05*sn(2*w), 0, .04*cs(w)); K.scale = (1.03+.04*sn(2*w), 1, 1-.03*sn(2*w))
        for i, (o, x, z) in enumerate(PF): o.location = (x+.10*sn(2*w+i*1.3), .1, z+.07*cs(2*w+i)); o.scale = (1.35+.12*sn(2*w+i), 1, .88)
    return an

@M('torte_alt', (3.0, 3.2, 0, .15), 10, amp=6, px=760)
def _(J):     # dieselbe Torte nach sehr langer Zeit: grau, verstaubt, Kerzen aus, Spinnweben
    g = REG['torte'][0].__globals__; alt = g['_c']; L_ = {}
    def grau(c, *a, **k):
        v = [int(c[i:i+2], 16) for i in (0, 2, 4)]; m = sum(v)/3; v = [int(.55*(.30*x+.70*m)+.45*165) for x in v]; return alt('%02x%02x%02x' % tuple(v), .9, .02, bump=.4, bscale=22)
    g['_c'] = grau
    try: REG['torte'][0](J)
    finally: g['_c'] = alt
    for o in list(C.objects):     # Flammen weg
        if o.type == 'MESH' and o.parent and o.parent.type == 'EMPTY' and o.parent != ROOT and o.parent.location.z > .7: o.hide_render = True
    W_ = mat('ffffff', .7, emit=.2); S_ = [(-1.25, -.30, -.40), (-.85, -.5, .05), (-.48, -.25, .72), (-.16, -.50, .70), (.20, -.48, .70), (.50, -.2, .72), (.9, -.45, .05), (1.28, -.25, -.42)]
    for a, b in ((0, 2), (0, 3), (1, 3), (2, 4), (3, 5), (4, 6), (4, 7), (5, 7), (1, 2), (5, 6)): p, q = S_[a], S_[b]; tube([p, tuple((x+y)/2-(.12 if i == 2 else .06 if i == 1 else 0) for i, (x, y) in enumerate(zip(p, q))), q], .011, W_)
    [sph(.05+.02*(i % 3), _c('d9d6d0', .95, .02), None, (1.2*cs(i*1.7), 1.2*sn(i*1.7)-.05, -1.10), (1.6, 1.2, .5)) for i in range(14)]

def _nregler():
    B = empty(None); D = _c('2b2f52', .4, .6); O_ = _c('ff8a3a', .3, .8); K = _c('0f1226', .5, .3); W_ = _c('f4f1ff', .4, .4); box((1.7, .30, 4.4), O_, B, (0, .06, 0), bev=.16); box((1.52, .30, 4.2), D, B, (0, 0, 0), bev=.13); box((.20, .06, 3.4), K, B, (0, -.15, 0), bev=.03)
    [box((.34 if i % 5 == 0 else .20, .03, .045), W_, B, (s*.44, -.16, -1.6+.32*i), bev=.01) for i in range(11) for s in (-1, 1)]; [sph(.07, _c('c9cedb', .2, .8, metal=.8), B, (x, -.15, z), (1, .4, 1)) for x in (-.6, .6) for z in (-1.95, 1.95)]
M('regler', (2.0, 4.7, 0, 0), 4, anim='still', px=1000, yaw=-10)(lambda J: _nregler())
@M('regler_knopf', (1.7, 1.0, 0, 0), 4, anim='still', px=360, yaw=-10)
def _(J): box((1.15, .42, .56), _c('fff6e6', .25, .9), None, (0, -.2, 0), bev=.12); box((1.17, .44, .09), _c('ff5a2a', .3, .9), None, (0, -.2, 0), bev=.03); [box((.95, .03, .03), _c('c9c2b6', .5, .2), None, (0, -.42, z), bev=.008) for z in (-.17, .17)]

ROLLEN['rechner1846'] = dict(skin='hell', hair='8a6238', style='scheitel', top='2f6b52', leg='4a4038', shoe='241c1c', out='anzug', tie='fff6e6', schal='fff6e6', h=1.10)     # Mathematiker um 1846 (allgemeine Figur, kein Portraet)
@M('rechenpult', (5.4, 4.2, 0, .22), 9, anim='still_an', px=1150, step=2)
def _(J):     # dichterpult ohne Schaedel
    f = REG['dichterpult'][0](J)
    for o in C.objects:
        p = o.parent
        if p and p.type == 'EMPTY' and abs(p.location.x+1.55) < .01 and p.location.z > .4: o.hide_render = True
    return f
