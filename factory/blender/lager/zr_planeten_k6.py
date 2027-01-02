"""planeten k6 (2.1.2027): Vega-Sonde mit Landekugel, Vega-Ballon und Gondel, Heliumteilchen, Kranhaken, «du» im saeurefesten Anzug mit Maske, «du» atmet tief durch, stolze Saeurewolke."""
ROLLEN['du_saeure'] = dict(ROLLEN['du'], top='7d4fe0', leg='7d4fe0', shoe='ffc62e', out='hemdlos')
# ---------------------------------------------------------------- Vega
@M('vega_sonde', (6.2, 3.9, 0, -.15), 10, anim='sway', amp=7, yaw=-20, px=1300, frames=60, step=3)
def _(J):     # Mutterschiff ohne Kugel: Ring fuer die Kugel bei z 1.05
    W_ = _c('eef0f6', .35, .6); G = _c('c9cedb', .25, .7, metal=.6); D_ = _c('2b2f45', .4, .5); O_ = _c('ff7a26', .35, .7); GO = _c('ffc23a', .25, .8, metal=.35); B_ = _c('2356c8', .18, 1, emit=.10); L_ = _c('bfe0ff', .3, .4)
    lathe([(0, -1.35), (.62, -1.30), (.78, -1.05), (.78, -.55), (.60, -.38), (.50, -.1), (.50, .45), (.62, .70), (.72, .82), (.55, .86), (0, .86)], W_, None, sy=1); torus(.79, .05, O_, None, (0, 0, -.80)); torus(.51, .035, D_, None, (0, 0, .18)); torus(.70, .075, GO, None, (0, 0, .84))
    [sph(.24, GO, None, (.66*cs(a), .66*sn(a), -.12), (1, 1, 1.15)) for a in [rad(30+60*i) for i in range(6)]]; cone(.42, .22, .34, D_, None, (0, 0, -1.50)); [tube([(.55*cs(a), .55*sn(a), -.35), (.62*cs(a), .62*sn(a), .78)], .028, G) for a in [rad(60*i) for i in range(6)]]
    for s in (-1, 1):      # Solarfluegel
        cyl(.05, .55, G, None, (s*.98, 0, -.10), (0, rad(90), 0)); box((1.72, .07, 1.30), G, None, (s*2.06, 0, -.10), bev=.03); box((1.62, .04, 1.20), B_, None, (s*2.06, -.035, -.10), bev=.01)
        [box((.022, .02, 1.20), L_, None, (s*2.06+x, -.062, -.10), bev=0) for x in (-.54, -.27, 0, .27, .54)]; [box((1.62, .02, .022), L_, None, (s*2.06, -.062, -.10+z), bev=0) for z in (-.3, 0, .3)]
    e = empty(None, (.0, -.80, -.02)); e.rotation_euler = (rad(78), 0, rad(-14)); lathe([(.05, .0), (.34, .07), (.55, .22), (.58, .27), (.53, .25), (.32, .12), (0, .05)], W_, e, sy=1); tube([(.40, 0, .18), (0, 0, .55), (-.40, 0, .18)], .016, G, e); sph(.06, O_, e, (0, 0, .55))
    st = text('CCCP', .40, _c('e8302c', .4, .6), None, (0, -.86, -1.02), .02); return None
@M('vega_kugel', (2.1, 2.1, 0, 0), 6, anim='sway', amp=10, px=640, frames=60, step=3)
def _(J):     # Landekugel: zwei Halbschalen mit Naht
    S_ = _c('f6ead2', .45, .5, bump=.06, bscale=18); O_ = _c('e8302c', .35, .7); sph(.92, S_, None); torus(.925, .05, O_, None, (0, 0, .0)); [sph(.045, _c('8d93a8', .3, .6, metal=.5), None, (.90*cs(a)*cs(.25), .90*sn(a)*cs(.25), .23*q)) for a in [2*math.pi*i/14 for i in range(14)] for q in (-1, 1)]
    for s in (-1, 1): sph(.10, _c('241a22', .2, 1), None, (s*.27, -.83, .30), (.85, .5, 1.25)); sph(.034, _c('ffffff', .3, .5), None, (s*.27-.03, -.885, .345))
    tube([(-.11, -.895, .12), (0, -.915, .08), (.11, -.895, .12)], .022, _c('241a22', .3))
@M('vega_ballon', (4.3, 5.3, 0, -.10), 4, anim='still', px=1800)
def _(J):     # heller Ballon, Mitte z .30, Radius 2; Seil beginnt bei z -2.35
    W_ = _c('f7f8ff', .14, 1, sss=.15) if 0 else mat('f4f6ff', .14, coat=1, emit=.05); N_ = _c('c4ccde', .3, .8); G = _c('9aa2b8', .3, .7, metal=.5); R0 = 2.0; z0 = .30; sph(R0, W_, None, (0, 0, z0), (1, 1, 1), seg=128)
    for i in range(16): a = 2*math.pi*(i+.5)/16; tube([((R0+.004)*cs(q)*cs(a), (R0+.004)*cs(q)*sn(a), z0+(R0+.004)*sn(q)) for q in [rad(-87+174*j/18) for j in range(19)]], .014, N_)
    cone(.26, .13, .34, N_, None, (0, 0, z0-R0-.10)); cyl(.17, .16, G, None, (0, 0, z0-R0-.30)); torus(.10, .03, G, None, (0, 0, z0-R0-.42), (rad(90), 0, 0)); sph(.16, G, None, (0, 0, z0+R0), (1, 1, .35))
@M('vega_gondel', (1.9, 4.2, 0, 0), 5, anim='sway', amp=9, px=1150, frames=60, step=3)
def _(J):     # Gondel: kegelfoermige Antenne, Messkasten mit Fuehler, Batteriekasten; Seil oben bei z 2.0
    W_ = _c('f4f4f8', .4, .6); G = _c('9aa2b8', .3, .7, metal=.5); O_ = _c('ff7a26', .35, .8); D_ = _c('2b2f45', .4, .6); tube([(0, 0, 2.05), (0, 0, 1.55)], .03, _c('fff6e6', .6)); cone(.46, .07, 1.02, W_, None, (0, 0, 1.02), bev=.02); torus(.46, .035, O_, None, (0, 0, .52)); [tube([(s*.30, 0, .52), (s*.30, 0, .26)], .025, G) for s in (-1, 1)]
    box((.86, .62, .74), W_, None, (0, 0, -.12), bev=.09); box((.90, .66, .10), O_, None, (0, 0, .12), bev=.03); [tube([(s*.30, 0, -.48), (s*.30, 0, -.78)], .025, G) for s in (-1, 1)]; box((.74, .56, .86), _c('dfe3ee', .4, .6), None, (0, 0, -1.22), bev=.09); box((.78, .60, .10), D_, None, (0, 0, -1.48), bev=.03)
    tube([(.42, 0, -.10), (.72, 0, -.10), (.80, 0, -.02)], .03, G); [sph(.10, O_, None, (.80+.12*cs(a), 0, -.02+.12*sn(a)), (1, .6, 1)) for a in (0, 2.1, 4.2)]; sph(.075, mat('ff3b2e', .3, emit=2.0), None, (-.26, -.34, -1.08)); [sph(.05, mat(c, .3, emit=.8), None, (x, -.30, -1.10), (1, .6, 1)) for x, c in ((-.02, '3fd06a'), (.16, 'ffc531'))]
    for s in (-1, 1): sph(.075, D_, None, (s*.19, -.32, -.12), (.85, .5, 1.25)); sph(.025, _c('ffffff', .3, .5), None, (s*.19-.02, -.355, -.085)); sph(.055, _c('ff8f86', .6), None, (s*.31, -.305, -.24), (1, .4, .7))
    tube([(-.08, -.32, -.25), (0, -.33, -.285), (.08, -.32, -.25)], .018, D_)
@M('teil_helium', (1.7, 1.7, 0, 0), 4, anim='sway', amp=10, px=520)
def _(J):     # Heliumteilchen: eine einzelne goldgelbe Kugel
    sph(.66, _c('ffd23e', .15, 1), None); _k5gesicht(ROOT, .66)
# ---------------------------------------------------------------- Haken
@M('kranhaken', (3.0, 5.2, .0, .0), 4, anim='sway', amp=12, px=1300, frames=60, step=3)
def _(J):
    S_ = _c('aab2c6', .22, .9, metal=.55); Y_ = _c('ffc62e', .3, .8); D_ = _c('2b2f45', .4, .6); R_ = _c('8d93a8', .5, .4)
    [tube([(x, 0, 2.7), (x, 0, 1.9)], .035, R_) for x in (-.22, .22)]; box((.95, .50, 1.00), Y_, None, (0, 0, 1.45), bev=.14); [box((.17, .53, .30), D_, None, (x, 0, 1.45), (0, rad(28), 0), bev=.01) for x in (-.24, .12)]; cyl(.30, .58, S_, None, (0, 0, 1.72), (rad(90), 0, 0)); cyl(.10, .62, D_, None, (0, 0, 1.72), (rad(90), 0, 0)); cyl(.17, .50, S_, None, (0, 0, .72)); torus(.20, .06, D_, None, (0, 0, .92))
    P_ = [(0, .55), (0, .15), (.30, -.12), (.66, -.50), (.70, -1.05), (.36, -1.52), (-.18, -1.60), (-.64, -1.28), (-.80, -.78)]; RA = [1., 1.05, 1.15, 1.3, 1.4, 1.35, 1.15, .80, .28]; c = tube([(x, 0, z) for x, z in P_], .20, S_)
    for q, r in zip(c.data.splines[0].bezier_points, RA): q.radius = r
    return None
# ---------------------------------------------------------------- Menschen
@M('du_saeure', (2.6, 3.55, 0, .37), 5, anim='person', px=1040)
def _(J):     # violetter Gummianzug mit Kapuze, gelben Handschuhen und Stiefeln, Atemmaske
    an, T = _k5fig('du_saeure', 'idle', 2); b, H = T['b'], T['H']; V_ = _c('7d4fe0', .22, 1); D_ = _c('5a32b8', .3, .9); Y_ = _c('ffc62e', .22, 1); K = _c('2b2f45', .4, .6)
    lathe([(0, -.66), (.40, -.64), (.43, -.48), (.43, -.10), (.41, .14), (.33, .34), (.20, .44), (0, .45)], V_, b); torus(.435, .04, Y_, b, (0, 0, -.36), scale=(1, .86, 1)); box((.05, .03, .72), Y_, b, (0, -.375, .02), (rad(-2), 0, 0), bev=.01); torus(.26, .085, D_, b, (0, 0, .39), scale=(1, .95, .8))
    for a in T['AR']: a.data.bevel_depth = .135; a.data.materials[0] = V_
    for l_ in T['LG']: l_.data.bevel_depth = .175; l_.data.materials[0] = V_
    for h in T['HA']: h.scale = (1.35, 1.35, 1.35); h.data.materials.clear(); h.data.materials.append(Y_)
    for f_ in T['FT']: f_.scale = (1.20, 1.65, .95)
    [torus(.19, .045, Y_, b, (s*.17, 0, -.80), scale=(1, 1, 1.5)) for s in (-1, 1)]
    hr = srgb(ROLLEN['du']['hair'])
    for o in H.children_recursive:      # Haare unter die Kapuze
        if o.type == 'MESH' and o.data.materials and max(o.dimensions) > .30:
            q = [n for n in o.data.materials[0].node_tree.nodes if n.type == 'BSDF_PRINCIPLED']; c = q and q[0].inputs['Base Color'].default_value
            if c and sum(abs(c[i]-hr[i]) for i in range(3)) < .03: o.hide_render = True
    capmesh(.60, lambda v: v.y < -.06 and (v.x/.46)**2+((v.z+.03)/.46)**2 < 1 or v.z < -.46, V_, H, (0, .04, .10), thick=.07)
    torus(.475, .062, K, H, (0, -.33, .07), (rad(90), 0, 0), (1.0, 1.0, 1)); sph(.475, mat('bfeeff', .03, coat=1, alpha=.20, emit=.08), H, (0, -.33, .07), (1, .62, 1))
    cyl(.15, .20, K, H, (0, -.60, -.30), (rad(68), 0, 0)); cyl(.10, .05, _c('e8453f', .3, .8), H, (0, -.70, -.34), (rad(68), 0, 0)); tube([(.10, -.66, -.34), (.50, -.62, -.40), (.82, -.28, .05), (.80, -.05, .70), (.66, 0, 1.75)], .055, _c('2f9fff', .3, .9, emit=.10), H)
    return an
@M('du_atmet', (3.2, 3.55, 0, .37), 5, anim='still_an', px=1040, frames=60, step=2)
def _(J):     # Bild 0 ausgeatmet, 30 = Brust ganz voll, Arme weit offen, Augen zu, laechelt (Schleife)
    an, T = _k5fig('du', 'idle', 6); b, H = T['b'], T['H']; D_ = _c('241a22', .3); BL = [tube([(s*.17-.10, -.455, .125), (s*.17, -.475, .155), (s*.17+.10, -.455, .125)], .021, D_, H) for s in (-1, 1)]; z0 = T['b'].location.z
    def f(u):
        an(.1); k = .5-.5*cs(2*math.pi*u); T['arms'](((-.32, 0, .24), (-.55-.14*k, -.06, .02+.15*k), (-.66-.36*k, -.16, -.24+.38*k)), ((.32, 0, .24), (.55+.14*k, -.06, .02+.15*k), (.66+.36*k, -.16, -.24+.38*k))); s0 = 1.0; b.rotation_euler = (rad(-3-6*k), 0, 0); H.rotation_euler = (rad(4-13*k), 0, 0); H.location.z = .82+.05*k
        for e in T['EY']: e.scale = (.001, .001, .001)
        T['MO'].hide_render = True; T['smile'].hide_render = False
        for o in b.children:
            if o.type == 'MESH' and abs(o.location.x) < .01 and abs(o.location.z) < .2 and o.dimensions.x > .55: o.scale = (1+.13*k, 1+.24*k, 1+.05*k)
    return f
# ---------------------------------------------------------------- Saeurewolke
@M('saeurewolke', (5.2, 3.6, 0, -.05), 3, anim='sway', amp=6, px=1250, frames=60, step=3)
def _(J):
    C_ = _c('dff08a', .55, .5); D_ = _c('241a22', .2, 1); W_ = _c('ffffff', .3, .5); A_ = _c('a8e62a', .10, 1, emit=.12)
    [sph(r, C_, None, (x, y, z)) for x, y, z, r in ((0, 0, .35, 1.10), (-1.0, .05, .05, .85), (1.02, .05, .10, .88), (-1.75, .1, -.20, .55), (1.80, .1, -.18, .58), (-.45, -.1, -.30, .80), (.50, -.1, -.30, .82), (-.62, .25, .85, .62), (.66, .25, .78, .68))]
    for s in (-1, 1): sph(.17, D_, None, (s*.42, -.98, .28), (.85, .45, 1.25)); sph(.055, W_, None, (s*.42-.05, -1.06, .37)); sph(.15, _c('ffb35a', .6), None, (s*.82, -.86, .02), (1, .4, .7)); tube([(s*.22, -1.03, .60), (s*.44, -1.0, .67), (s*.66, -.90, .62)], .045, D_)
    tube([(-.30, -1.02, .02), (0, -1.05, -.14), (.34, -1.01, .07)], .045, D_)
    DR = [lathe([(0, -.24), (.13, -.19), (.17, -.08), (.13, .06), (.05, .20), (0, .30)], A_, empty(None, (x, -.35, z)), sy=1) for x, z in ((-1.35, -.95), (-.60, -1.28), (.30, -1.32), (1.15, -1.0))]
    def f(u): [setattr(o.parent, 'scale', (1, 1, 1+.18*sn(2*math.pi*u+i*1.7))) for i, o in enumerate(DR)]
    return f
