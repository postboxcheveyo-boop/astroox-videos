"""Weinen im All (STS-100, 23.12.2026, Short weinen-im-all): Koepfe mit wachsender Traenenkugel, Augen-Makro, Roboterarm, Ventil, Traenen-Held, Seifen-Boesewicht.
_wblob(H): Wasser aus Metabaellen, das am Auge waechst und ueber die Nase ins andere Auge schwappt (Bild 0 trocken, 20 = grosse Kugel am linken Auge im Bild, 40 = ueber der Nase, 58 = beide Augen)."""
def _wwasser(a=.40):
    """klares Wasser: in der Mitte durchsichtig, am Rand kraeftig blau (Fresnel), ohne echte Brechung (die Augen darunter werden dafuer groesser)"""
    m = mat('58bcff', .02, coat=1, emit=.22); N = m.node_tree.nodes; l = m.node_tree.links; I = N['Principled BSDF'].inputs; w = N.new('ShaderNodeLayerWeight'); w.inputs[0].default_value = .35; r = N.new('ShaderNodeMapRange'); r.inputs[3].default_value = a*.55; r.inputs[4].default_value = .92; l.new(w.outputs[1], r.inputs[0]); l.new(r.outputs[0], I['Alpha']); return m
def _wblob(par, az=.14, gr=1.):
    mb = bpy.data.metaballs.new('b'); o = bpy.data.objects.new('b', mb); C.objects.link(o); o.parent = par; mb.resolution = .05; mb.render_resolution = .022; mb.threshold = .5; mb.materials.append(_wwasser()); E = [mb.elements.new() for _ in range(9)]
    ks = lambda x: (lambda q: q*q*(3-2*q))(max(0., min(1., x)))
    def setze(u):     # u 0..1 ueber die ganze Folge
        f = u*60; w = 2*math.pi*f/7.; a = max(0., min(1., f/20))**.7; b = ks((f-20)/18); c = ks((f-38)/19); g = gr
        P_ = [(-.17, .055+.27*a-.03*b+.02*c, 1.)]     # grosse Kugel am linken Auge
        for i in range(6): q = (i+1)/7; t = ks(b*1.5-q*.5); P_.append((-.17+.34*q*ks(b*1.15), .02+.13*t*(1+.5*abs(q-.5)), 1.))
        P_.append((.19, .01+.27*c, 1.)); P_.append((.21, .01+.12*b, 1.))
        for i, (e, (x, r, _)) in enumerate(zip(E, P_)):
            y = -.455-r*.42; e.co = ((x+.012*sn(w+i))*1., y, az-.015+.03*(abs(x) < .1)+.014*sn(w*1.3+i*1.7)); e.radius = max(.001, r*1.42*g*(1+.035*sn(w+i*2))); e.stiffness = 2.; e.hide = r < .035
        o.hide_render = f < .8
    return o, setze
def _wkopf(rolle, blob=True, mini=0., **neu):
    globals()['A'] = 'idle'; an = human(dict(ROLLEN[rolle], augen=1.35, **neu), 'idle'); T_ = _tteile(an); H = T_['H']; b, s_ = _wblob(H, .135) if blob else (None, None)
    return an, T_, s_
def _wnass(T_, u):
    f = u*60; a = min(1, f/14); c = max(0, min(1, (f-38)/12))
    for i, (e, k) in enumerate(zip(T_['EY'], (a, c))): e.scale = (1.05+.38*k, 1, (1.05+.10*k)*(1-.38*k)*(1+.10*sn(f*1.1+i)*k))
def _wmimik(T_, u, zu=(0, 0), traurig=1., mund=.5, zitter=1.):
    w = 2*math.pi*u
    for i, e in enumerate(T_['EY']): e.scale = (1.05, 1, max(.10, 1.05*(1-zu[i])))
    for i, (e, s) in enumerate(zip(T_['BR'], (-1, 1))): e.rotation_euler = (0, rad(20*traurig*s), 0); e.location.z = .345+.02*sn(w*3)-.05*zu[i]
    T_['MO'].scale = (1.15, .4, mund*(1+.35*zitter*sn(w*6))); T_['smile'].hide_render = mund > .12; c = -.05*traurig+.006*sn(w*8); setp(T_['smile'], [(-.10, -.462, -.115), (0, -.472, -.095-c-.05*(traurig < 0)), (.10, -.462, -.115)])
@M('wein_maedchen', (1.62, 1.75, 0, .93), 3, anim='still_an', px=1000, frames=60, step=2)
def _(J):     # Kopf gross, Traenenkugel waechst (Bild 0-58)
    an, T_, s_ = _wkopf('maedchen')
    def f(u): an(.1); s_(u); T_['b'].rotation_euler = (0, 0, rad(2*sn(2*math.pi*u))); T_['H'].rotation_euler = (rad(-2), rad(3*sn(2*math.pi*u*2)), rad(4*sn(2*math.pi*u*1.5))); _wmimik(T_, u, (0, 0), 1., .55 if u < .3 else .85); _wnass(T_, u)
    return f
ROLLEN['ev1'] = dict(ROLLEN['astronaut'], akz='e8453f')     # Raumanzug mit roten Streifen (EV1)
def _whaube(H):     # weisse Haube mit braunen Seiten und Mikrofon unter dem Helm
    W_ = mat('f1efe8', .7, coat=.1, bump=.15); B_ = mat('5a3a26', .6, coat=.2); D_ = mat('2b2f45', .4, coat=.5); capmesh(.556, lambda v: (v.y < .06 and v.z < .30-.05*abs(v.x) and abs(v.x) < .44) or v.z < -.30, W_, H, (0, .02, .11), thick=.05); [sph(.20, B_, H, (s*.44, -.06, .06), (.50, 1.0, 1.25)) for s in (-1, 1)]
    tube([(.44, -.22, -.04), (.36, -.44, -.16), (.17, -.52, -.17)], .017, D_, H); sph(.042, D_, H, (.16, -.525, -.17))
@M('wein_astro', (1.75, 1.75, 0, .92), 3, anim='still_an', px=1000, frames=60, step=2)
def _(J):     # Astronaut im Helm, gleiche Folge wie wein_maedchen
    an, T_, s_ = _wkopf('ev1'); _whaube(T_['H'])
    def f(u): an(.1); s_(u); T_['b'].rotation_euler = (0, 0, rad(2*sn(2*math.pi*u))); T_['H'].rotation_euler = (rad(-2), rad(2*sn(2*math.pi*u*2)), rad(4*sn(2*math.pi*u*1.5))); _wmimik(T_, u, (0, 0), 1., .4+.5*(u > .3)); _wnass(T_, u)
    return f
@M('wein_astro_froh', (1.75, 1.75, 0, .92), 3, anim='still_an', px=1000, frames=40, step=2)
def _(J):     # Augen frei: Bild 0 zu, ab 12 offen und strahlend
    an, T_, _ = _wkopf('ev1', False); _whaube(T_['H']); W_ = _wwasser(); D = [sph(r, W_, T_['H'], p, (1, .7, 1.1)) for r, p in ((.040, (-.30, -.42, .0)), (.032, (.33, -.40, .05)), (.028, (-.05, -.52, .22)))]
    def f(u):
        an(.1); q = max(0, min(1, (u*40-4)/8)); _wmimik(T_, u, (.9*(1-q),)*2, .15, .02, .2); [setattr(e.location, 'z', .33+.055*q) for e in T_['BR']]; setp(T_['smile'], [(-.12-.03*q, -.452, -.10+.02*q), (0, -.474, -.15-.03*q), (.12+.03*q, -.452, -.10+.02*q)]); T_['smile'].hide_render = False; T_['smile'].data.bevel_depth = .016+.007*q; T_['H'].rotation_euler = (rad(-4-3*q), rad(4*sn(2*math.pi*u*2)), 0)
    return f
@M('wein_astro_brennt', (1.75, 1.75, 0, .92), 3, anim='still_an', px=1000, frames=20, step=1)
def _(J):     # ein Auge (im Bild links, mit flip rechts) zugekniffen und geroetet, das andere schaut besorgt
    an, T_, _ = _wkopf('ev1', False); H = T_['H']; _whaube(H); sph(.15, mat('ee7f6c', .6, coat=.05), H, (-.17, -.400, .125), (1.12, .45, .95)); D_ = mat('241a22', .3, coat=.6); [tube([(-.17-.085, -.462, .15), (-.17, -.492, .118), (-.17+.085, -.480, .15)], .019, D_, H), tube([(-.17-.105, -.448, .185), (-.17-.075, -.466, .155)], .013, D_, H)]; T_['EY'][0].children[0].hide_render = T_['EY'][0].children[1].hide_render = True; tr = sph(.05, _wwasser(), H, (-.27, -.455, .10), (1, .7, 1.1))
    def f(u): an(.1); w = 2*math.pi*u; _wmimik(T_, u, (.90+.05*sn(w*2), .05), .9, .55, 1.); T_['BR'][0].location.z = .275; H.rotation_euler = (rad(-2+2*sn(w)), rad(4*sn(w)), rad(4*sn(2*w))); tr.scale = (1+.15*sn(w*2), .7, 1.1-.1*sn(w*2))
    return f
@M('astro_klopft', (2.3, 2.3, .0, .62), 4, anim='still_an', px=1000, frames=20, step=1)
def _(J):     # will sich das Auge reiben, der Handschuh prallt aussen an der Scheibe ab (Bild 0/10 = Aufprall)
    an, T_, _ = _wkopf('ev1', False); H = T_['H']; _whaube(H); gl = sph(.50, mat('bfe6ff', .02, coat=1, alpha=.24, emit=.10), H, (0, -.24, .09), (1, 1, .93), seg=72); LG_ = mat('ffffff', .2, emit=1.6); [tube([(-.30*q, -.24-.505*cs(rad(38))*1.02, .09+.40*q), (-.12*q, -.24-.50*.93, .09+.455*q), (.06*q, -.24-.50*.90, .09+.46*q)], .012, LG_, H) for q in (1., .86)]; W_ = _wwasser(); tr = sph(.10, W_, H, (-.17, -.50, .13), (1.1, .6, 1.05)); rot_ = mat('ff5a4a', .6, coat=.1); [tube([(-.17-.10*s, -.455, .06), (-.17, -.475, .035), (-.17+.10*s, -.455, .06)], .012, rot_, H) for s in (1,)]
    def f(u):
        an(.1); k = abs(sn(2*math.pi*u)); _wmimik(T_, u, (.86, 0), .9, .5); T_['b'].rotation_euler = (0, 0, rad(3)); H.rotation_euler = (rad(3*(1-k)), rad(-3*(1-k)), 0); q = 1-k
        T_['arms'](((-.33, 0, .22), (-.72, -.50, .34-.05*k), (-.40-.16*k, -1.02-.10*k, .92-.14*k)), ((.33, 0, .22), (.58, -.16, .02), (.66, -.34, .26+.10*k)))
    return f
@M('gum_junge', (1.9, 1.75, .0, .90), 3, anim='still_an', px=1000, frames=40, step=2)
def _(J):     # Kaugummiblase waechst vor dem Mund (Bild 0-38)
    an, T_, _ = _wkopf('junge', False); P_ = mat('ff6fb0', .12, coat=1, sss=.25, emit=.06); bl = sph(1, P_, T_['H'], (0, -.5, -.11), seg=64)
    def f(u):
        an(.1); q = min(1, u*40/38); r = .05+.33*q**.8; bl.scale = (r*(1+.03*sn(u*40)), r, r*(1-.03*sn(u*40))); bl.location = (0, -.47-r*.92, -.13-.10*q); _wmimik(T_, u, (0, 0), -.2, .02); T_['smile'].hide_render = True
        for e in T_['EY']: e.scale = (1+.12*q, 1, 1+.15*q)
        for e, s in zip(T_['BR'], (-1, 1)): e.rotation_euler = (0, 0, 0); e.location.z = .33+.05*q
        for e in T_['EY']: e.rotation_euler = (rad(12*q), 0, 0)
    return f
@M('dusch_mann', (1.9, 1.95, .0, .98), 3, anim='still_an', px=1000, frames=40, step=2)
def _(J):     # Schaum auf dem Kopf, ein Auge brennt vom Shampoo
    an, T_, _ = _wkopf('mann', False, bart=None, top='c98a5e'); H = T_['H']; F_ = mat('ffffff', .35, coat=.5, sss=.25, emit=.08); rr = __import__('random').Random(8); S_ = []
    for i in range(84):
        a = rr.uniform(0, 6.283); z = rr.uniform(.30, 1.); q = math.sqrt(1-z*z)
        if sn(a) < -.2 and z < .50: continue
        S_.append((sph(rr.uniform(.09, .17), F_, H, (q*cs(a)*.56, q*sn(a)*.56-.02, .14+z*.52), seg=24), rr.uniform(0, 6)))
    dr = sph(.055, F_, H, (-.17, -.49, .30), (1, .7, 1.5)); W_ = _wwasser(); tr = [sph(.042, W_, H, (-.24+.06*i, -.45, -.02-.12*i), (1, .7, 1.4)) for i in range(2)]
    def f(u):
        an(.1); w = 2*math.pi*u; _wmimik(T_, u, (.92, .35), .8, .95, .6); H.rotation_euler = (rad(4*sn(2*w)), rad(8*sn(w)), rad(10*sn(2*w))); [setattr(s, 'scale', (1+.06*sn(w+p),)*3) for s, p in S_]
        dr.location = (-.17, -.47-.02*((u*2) % 1), .36-.22*((u*2) % 1)); q = .20*sn(4*w)
        T_['arms'](((-.33, 0, .22), (-.62, -.24, .34), (-.36+.02*q, -.58, .90)), ((.33, 0, .22), (.62, -.10, .52), (.44+.2*q, -.16, 1.22)))
    return f
@M('shampoo', (1.2, 2.3, 0, 0), 5, amp=12, px=620)
def _(J):
    G_ = mat('ffc531', .2, coat=1); W_ = mat('ffffff', .35, coat=.6); lathe([(0, -1.0), (.44, -.99), (.50, -.90), (.50, .10), (.44, .34), (.20, .50), (.17, .56), (0, .56)], G_, None, sy=.7); cyl(.19, .20, W_, None, (0, 0, .64), bev=.04); cyl(.06, .20, W_, None, (0, 0, .80)); box((.42, .20, .12), W_, None, (-.10, 0, .92), bev=.05); outline(rrect(.66, .72, .16), .05, W_, None, (0, -.345, -.38), .02)
    [sph(r, mat(c, .1, coat=1), None, (x, -.38, z), (1, .35, 1)) for x, z, r, c in ((-.10, -.44, .15, '5fc8ff'), (.12, -.30, .10, '8fdcff'), (.10, -.55, .07, '5fc8ff'))]
@M('auge_makro', (2.8, 3.9, 0, 0), 0, anim='still_an', px=1250, frames=40, step=2)
def _(J):     # riesiges Auge, fuellt das Bild: Bild 0 klar, 38 feuerrot und zugekniffen
    sk = mat('f6c3a0', .5, coat=.12); lid = mat('eda983', .5, coat=.2); hair = mat('4a3020', .55, coat=.3, bump=.3, bscale=10); E = empty(None, (0, .55, 0))
    wm = mat('ffffff', .08, coat=1); wb = wm.node_tree.nodes['Principled BSDF'].inputs['Base Color']; sph(1.0, wm, E, seg=96); G = empty(E)
    def kappe(R, gr, c, em):
        o = lathe([(R*sn(rad(gr)*(1-i/12)), R*cs(rad(gr)*(1-i/12))) for i in range(13)], mat(c, .12, coat=1, emit=em), G, sy=1, n=72); o.rotation_euler = (rad(90), 0, 0)
    [kappe(*k) for k in ((1.004, 28, '17406e', 0), (1.010, 25.5, '2f8fd8', .12), (1.016, 19, '6fc8ff', .22), (1.022, 12.5, '10131f', 0))]
    [box((.012, .012, .11), mat('bfe8ff', .2, emit=.3), G, (.385*cs(a), -.945, .385*sn(a)), (0, math.pi/2-a, 0), bev=.003) for a in [i*math.pi/14 for i in range(28)]]; [sph(r, mat('ffffff', .1, emit=2.), E, p, (1, .3, 1)) for r, p in ((.095, (-.17, -1.02, .20)), (.045, (.15, -1.03, -.13)))]
    sph(1.012, mat('ffffff', .02, coat=1, alpha=.05), E, seg=96)
    bpy.ops.mesh.primitive_plane_add(size=1); pl = bpy.context.object; import bmesh; me = pl.data; bm = bmesh.new(); N = 90; vs = {}
    for i in range(N+1):
        for j in range(N+1):
            x = -2.0+4.0*i/N; z = -2.6+5.2*j/N; q = math.hypot(x/1.10, z/.92); y = .42-.62*math.exp(-max(0, q-.98)**2*3.2)-.30*math.exp(-((z-.98-.10*x*x*-1)/.24)**2)*math.exp(-(x/1.5)**4)-.75*math.exp(-((x-2.0)/.55)**2)*math.exp(-((z+.75)/1.1)**2); vs[i, j] = (bm.verts.new((x, y+.55, z)), q)
    for i in range(N):
        for j in range(N):
            qs = [vs[a] for a in ((i, j), (i+1, j), (i+1, j+1), (i, j+1))]
            if min(q for _, q in qs) > .84: bm.faces.new([v for v, _ in qs])
    bm.to_mesh(me); bm.free(); fin(pl, sk); m_ = pl.modifiers.new('s', 'SUBSURF'); m_.levels = m_.render_levels = 1
    hair = mat('4a3020', .6, coat=.15, bump=.8, bscale=7); brow = [tube([(-1.12, -.36, 1.02+d), (-.62, -.52, 1.26+d), (.05, -.55, 1.33+d), (.66, -.48, 1.22+d), (1.10, -.32, 1.0+d)], r, hair) for d, r in ((0, .105), (.09, .085))]
    LU, LD = empty(E), empty(E); capmesh(1.045, lambda v: v.z < .0 or v.y > .35, lid, LU, (0, 0, 0), (1.03, 1.02, 1.), thick=.05); capmesh(1.030, lambda v: v.z > .0 or v.y > .35, sk, LD, (0, 0, 0), (1.03, 1.02, 1.), thick=.05)
    [tube([(1.05*sn(a)*cs(.02), -1.05*cs(a), .01), (1.20*sn(a), -1.24*cs(a), -.02), (1.33*sn(a), -1.36*cs(a), .14)], .022, hair, LU) for a in [rad(-62+124*i/10) for i in range(11)]]
    vm = mat('d8202a', .3, coat=.8); rr = __import__('random').Random(5); VE = []
    for i in range(22):
        a = 2*math.pi*i/22+rr.uniform(-.1, .1); pts = []; w_ = a
        for k in range(5): th = rad(66-9.0*k); w_ += rr.uniform(-.10, .10); pts.append((1.004*sn(th)*cs(w_), -1.004*cs(th), 1.004*sn(th)*sn(w_)))
        VE.append(tube(pts, .010, vm, E))
    A0, A1 = srgb('ffffff'), srgb('ff8f86')
    def f(u):
        q = min(1, u*40/38); w = 2*math.pi*u; wb.default_value = tuple(a+(b-a)*q for a, b in zip(A0, A1)); G.rotation_euler = (rad(3*sn(w*3)*(1-.4*q)), 0, rad(6*sn(w*2)*(1-.4*q)))
        for i, v in enumerate(VE): v.data.bevel_depth = .0005+.0095*max(0, min(1, q*1.6-(i % 5)*.12))
        zu = q**1.3; LU.rotation_euler = (rad(-40+27*zu+3*sn(w*8)*q), 0, 0); LD.rotation_euler = (rad(38-22*zu-2*sn(w*8)*q), 0, 0)
        for i, b in enumerate(brow): b.location = (0, 0, -.10*zu)
    return f
@M('roboterarm', (5.2, 4.4, .9, .9), 5, anim='still_an', px=1300, frames=40, step=2)
def _(J):     # faltet sich auf: Bild 0 gefaltet, 38 ausgestreckt nach rechts oben; Fuss links unten
    W_ = mat('f4f1ea', .45, coat=.4, bump=.1); D_ = mat('2b2f45', .4, metal=.4); G_ = mat('c9cedb', .3, metal=.6); R_ = mat('e8453f', .35, coat=.8); cyl(.42, .34, G_, None, (-1.1, 0, -1.0)); cyl(.32, .40, W_, None, (-1.1, 0, -.72)); a = empty(None, (-1.1, 0, -.45)); L = 2.35
    def glied(par, gl):
        cyl(.27, .52, G_, par, (0, 0, 0), (rad(90), 0, 0)); cyl(.17, .56, R_, par, (0, 0, 0), (rad(90), 0, 0)); cyl(.165, gl-.3, W_, par, (0, 0, gl/2)); [cyl(.178, .07, D_, par, (0, 0, z)) for z in (.42, gl/2-.05, gl/2+.10, gl-.42)]
    glied(a, L); b = empty(a, (0, 0, L)); glied(b, L*.92); c = empty(b, (0, 0, L*.92)); cyl(.24, .48, G_, c, (0, 0, 0), (rad(90), 0, 0)); cyl(.20, .40, W_, c, (0, 0, .30)); cyl(.25, .12, D_, c, (0, 0, .52)); [box((.07, .12, .24), G_, c, (.17*cs(x), .17*sn(x), .66), bev=.02) for x in (.4, 2.5, 4.6)]
    def f(u): q = min(1, u*40/38); q = q*q*(3-2*q); a.rotation_euler = (0, rad(4+22*q), 0); b.rotation_euler = (0, rad(172-122*q), 0); c.rotation_euler = (0, rad(-150+175*q), 0)
    return f
@M('ventil_gross', (3.0, 3.0, 0, 0), 0, anim='still_an', px=1150, frames=40, step=2)
def _(J):     # Spuelventil aussen am Helm: 0 zu, 12 gedrueckt, 24 gedreht, 38 offen (Knopf springt heraus)
    W_ = mat('f4f1ea', .4, coat=.6, bump=.05); G_ = mat('b9bfd2', .25, metal=.7, coat=.4); D_ = mat('1b1e2e', .5); R_ = mat('e8453f', .25, coat=1); outline(rrect(2.7, 2.7, .55), .5, W_, None, (0, .35, 0), .16); torus(1.02, .07, mat('3f6fd8', .35, coat=.6), None, (0, .06, 0), (rad(90), 0, 0)); [(cyl(.085, .06, G_, None, (x, .07, z), (rad(90), 0, 0)), box((.11, .02, .025), D_, None, (x, .035, z), (0, .6*x, 0), bev=0)) for x in (-1.06, 1.06) for z in (-1.06, 1.06)]
    cyl(.86, .22, G_, None, (0, .02, 0), (rad(90), 0, 0)); [cyl(.055, .06, D_, None, (.70*cs(a_), -.095, .70*sn(a_)), (rad(90), 0, 0), bev=.0) for a_ in [i*math.pi/6 for i in range(12)]]; k_ = empty(None, (0, 0, 0)); cyl(.44, .44, R_, k_, (0, -.30, 0), (rad(90), 0, 0), bev=.07); cyl(.17, .5, G_, k_, (0, -.12, 0), (rad(90), 0, 0)); box((.17, .16, .80), mat('ffffff', .3, coat=.8), k_, (0, -.56, 0), bev=.06)
    rs = lambda x: (lambda q: q*q*(3-2*q))(max(0., min(1., x)))
    def f(u): b = u*40; k_.location = (0, .16*rs(b/10)-.16*rs((b-26)/6)-.42*rs((b-26)/8), 0); k_.rotation_euler = (0, rad(90*rs((b-12)/12)), 0)
    return f
@M('traene_held', (2.7, 2.7, 0, .0), 4, anim='still_an', px=760, frames=40, step=2)
def _(J):     # Traene mit rotem Umhang, Faeuste in den Hueften
    B_ = mat('3fb0ff', .06, coat=1, emit=.10, sss=.2); D_ = mat('241a22', .2, coat=1); Wt = mat('ffffff', .2, coat=.6, emit=.2); R_ = mat('e8453f', .5, coat=.3, bump=.1); e = empty(None); lathe([(0, -.86), (.40, -.80), (.66, -.55), (.72, -.26), (.62, .06), (.40, .42), (.20, .74), (.07, 1.02), (0, 1.12)], B_, e, sy=.92); hl = sph(.12, Wt, e, (-.34, -.50, .10), (1, .4, 1.7), (0, rad(18), 0))
    EY = [sph(.095, D_, e, (s*.21, -.61, -.16), (.85, .5, 1.25)) for s in (-1, 1)]; [sph(.032, Wt, e, (s*.21-.025, -.665, -.105)) for s in (-1, 1)]; [tube([(s*.10, -.62, .04), (s*.22, -.60, .055), (s*.34, -.55, .10)], .026, D_, e) for s in (-1, 1)]; tube([(-.17, -.655, -.40), (0, -.68, -.48), (.17, -.655, -.40)], .026, D_, e); [sph(.09, mat('7fd0ff', .5), e, (s*.42, -.52, -.32), (1, .4, .7)) for s in (-1, 1)]
    [tube([(s*.62, -.05, -.15), (s*1.0, -.10, -.32), (s*.76, -.34, -.52)], .085, B_, e) for s in (-1, 1)]; [sph(.135, B_, e, (s*.74, -.38, -.54)) for s in (-1, 1)]; [(tube([(s*.22, 0, -.76), (s*.24, -.02, -1.0)], .09, B_, e), sph(.14, R_, e, (s*.25, -.06, -1.06), (1, 1.4, .7))) for s in (-1, 1)]; torus(.40, .075, R_, e, (0, .02, .36), scale=(1.05, .98, .8)); sph(.09, mat('ffc531', .2, coat=1), e, (0, -.40, .34), (1, .5, 1))
    me = bpy.data.meshes.new('c'); N, K = 16, 14; F_ = [(i*(K+1)+j, i*(K+1)+j+1, (i+1)*(K+1)+j+1, (i+1)*(K+1)+j) for i in range(N) for j in range(K)]; me.from_pydata([(0, 0, 0)]*((N+1)*(K+1)), [], F_); c = bpy.data.objects.new('c', me); C.objects.link(c); fin(c, R_, e); q_ = c.modifiers.new('s', 'SOLIDIFY'); q_.thickness = .05; q_ = c.modifiers.new('ss', 'SUBSURF'); q_.levels = q_.render_levels = 1
    def f(u):
        w = 2*math.pi*u
        for i in range(N+1):
            for j in range(K+1): p = i/N; s = 2*j/K-1; b = .36+.86*p; me.vertices[i*(K+1)+j].co = (s*b+.10*p*sn(w), .30+.35*p+.10*p*sn(w*2+p*5+s*2), .42-1.30*p+.08*p*cs(w+s*3))
        me.update(); e.location = (0, 0, .03*sn(w)); e.rotation_euler = (0, rad(3*sn(w)), rad(5*sn(w))); bl = .12 if .45 < u < .52 else 1; [setattr(x, 'scale', (.85, .5, 1.25*bl)) for x in EY]
    return f
@M('seife_boese', (2.5, 2.3, 0, .05), 4, anim='still_an', px=760, frames=40, step=2)
def _(J):     # giftgruener Seifenklecks mit Blasen
    G_ = mat('9be23c', .12, coat=1, sss=.25, emit=.08); D_ = mat('1c2410', .2, coat=1); W_ = mat('ffffff', .3, coat=.6); B_ = mat('e6ffd0', .03, coat=1, alpha=.42, emit=.15); e = empty(None); P_ = [((0, 0, 0), .66), ((-.48, .05, -.18), .40), ((.50, .05, -.12), .42), ((-.26, .04, .42), .36), ((.30, .04, .40), .38), ((0, .02, -.44), .40), ((.62, .0, .32), .22), ((-.64, 0, .22), .24)]; S_ = [sph(r, G_, e, p) for p, r in P_]
    BL = [(sph(r, B_, e, (x, -.1, z)), x, z, p) for x, z, r, p in ((-.70, .70, .13, 0), (.78, .66, .17, 2), (.05, .92, .12, 4), (-.98, .10, .10, 1), (.98, -.05, .11, 3))]
    for s in (-1, 1): sph(.17, W_, e, (s*.23, -.60, .12), (1, .5, 1.05)); sph(.085, D_, e, (s*.20, -.69, .09), (1, .4, 1.1)); tube([(s*.05, -.70, .22), (s*.22, -.72, .31), (s*.42, -.62, .40)], .045, D_, e)
    mo = sph(.27, mat('3a0d1c', .5), e, (0, -.60, -.27), (1.1, .4, .62)); [cone(.055, .005, .13, W_, e, (x, -.70, -.19), (rad(180), 0, 0), bev=0) for x in (-.14, .0, .14)]
    def f(u):
        w = 2*math.pi*u; [setattr(s, 'scale', (1+.05*sn(w+i*1.3),)*3) for i, s in enumerate(S_)]; e.rotation_euler = (0, rad(5*sn(w)), rad(9*sn(w))); mo.scale = (1.1, .4, .62+.16*sn(2*w)); [setattr(o, 'location', (x+.04*sn(w+p), -.1, z+.06*sn(w+p*2))) for o, x, z, p in BL]
    return f
@M('issmodul', (5.0, 8.89, 0, 0), 0, anim='still', px=1920)
def _(J):     # Wand der Raumstation innen mit echtem Loch als Fenster (Mitte bei x 0, z 1.75; Radius 1.25)
    W1, W2 = mat('dfe4f0', .6, coat=.15, bump=.08, bscale=8), mat('cdd4e6', .6, coat=.15, bump=.08, bscale=8); D_ = mat('5d6684', .5); Y_ = mat('ffc531', .3, coat=.8); G_ = mat('c9cedb', .3, metal=.55); B_ = mat('3f6fd8', .4, coat=.6); O_ = mat('ff8a3a', .6, coat=.2, bump=.2)
    def loch(o):
        bpy.ops.mesh.primitive_cylinder_add(radius=1.25, depth=4, vertices=128, location=(0, .5, 1.75), rotation=(rad(90), 0, 0)); c = bpy.context.object; c.hide_render = True; m_ = o.modifiers.new('l', 'BOOLEAN'); m_.object = c; m_.operation = 'DIFFERENCE'; m_.solver = 'EXACT'
    b_ = box((5.4, .1, 9.4), D_, None, (0, .75, 0), bev=0); loch(b_)
    for i in range(3):
        for j in range(6):
            o = box((1.72, .22, 1.52), (W1, W2)[(i+j) % 2], None, (-1.8+1.8*i, .6, -3.98+1.6*j), bev=.06)
            if i == 1 and j in (2, 3, 4) or j in (3,) or j == 4: loch(o)
    torus(1.34, .15, G_, None, (0, .42, 1.75), (rad(90), 0, 0)); torus(1.24, .05, D_, None, (0, .40, 1.75), (rad(90), 0, 0)); [cyl(.055, .05, D_, None, (1.34*cs(a), .27, 1.75+1.34*sn(a)), (rad(90), 0, 0)) for a in [i*math.pi/8 for i in range(16)]]
    [tube([(s*2.15, .5, 3.1), (s*2.15, .15, 3.0), (s*2.15, .15, .9), (s*2.15, .5, .8)], .065, Y_) for s in (-1, 1)]; tube([(-1.5, .5, -.55), (-1.4, .15, -.55), (1.4, .15, -.55), (1.5, .5, -.55)], .065, Y_); box((1.25, .35, .95), O_, None, (-1.75, .35, -1.9), bev=.14); box((.10, .40, .97), mat('f4f1ea', .6), None, (-1.75, .33, -1.9), bev=.02); box((1.2, .16, .85), mat('2b2f45', .4), None, (1.7, .42, -1.75), bev=.05); box((1.02, .03, .66), mat('35a7ff', .3, emit=.7), None, (1.7, .33, -1.75), bev=.01); [box((.6-.12*i, .01, .05), mat('ffffff', .4, emit=.7), None, (1.55, .31, -1.55-.16*i), bev=0) for i in range(3)]
    tube([(-2.6, .35, -.9), (-1.6, .22, -1.15), (-.6, .30, -.95), (.4, .22, -1.2), (1.3, .30, -1.1), (1.6, .3, -1.3)], .045, B_); [tube([(x, .46, 4.3), (x+.02, .40, 3.8), (x, .46, 3.45)], .04, c) for x, c in ((-.3, B_), (-.15, O_), (.0, G_))]
