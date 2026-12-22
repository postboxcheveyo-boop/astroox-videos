"""Lichtreise Teil k5 (22.12.2026): Mammut, Eissteppe, Alp bei Nacht, Savanne mit Urmensch, Ufer auf Proxima b, Zeituhr ohne Zeiger, Kinderwagen, Tresor, Nachbartuer."""
def _k5(h, r=.5, c=.3, **k): return mat(h, r, coat=c, **k)
@M('mammut', (5.8, 4.3, .42, .05), 5, anim='still_an', px=1000, step=2)
def _(J):
    """Wollhaarmammut, geht nach rechts"""
    from random import Random
    R_ = Random(3); F1, F2, F3 = [_k5(c, .9, .03, bump=.35, bscale=16) for c in ('7a4526', '8f5530', '633620')]; I_, K_, P_ = _k5('fff1d2', .25, .8), _k5('20151a', .1, 1), _k5('5a3222', .8, .05); B_ = empty(None)
    sph(1.0, F1, B_, (-.25, 0, .25), (1.28, .82, .92)); sph(.74, F1, B_, (.42, 0, .78), (.95, .86, .88)); sph(.6, F1, B_, (-1.05, 0, .10), (.9, .9, 1.05)); H_ = empty(B_, (1.22, 0, .82)); sph(.58, F1, H_, (0, 0, 0), (.92, .92, 1.08)); sph(.40, F2, H_, (-.05, 0, .52), (.95, .9, .8))
    def zotte(p, L, r, m, par, nx=0): sph(r*1.15, m, par, (p[0], p[1], p[2]-L*.25), (1, .8, L/r*.55), (rad(R_.uniform(-14, 14)), rad(R_.uniform(-16, 16)+nx), 0), seg=16)
    for i in range(230):      # Fell in Zotten
        a, h_ = R_.uniform(-1.45, 1.05), R_.uniform(-1, 1); s = -1 if R_.random() < .8 else 1; z = .25+.62*h_; q = max(.05, 1-((a+.25)/1.30)**2-((z-.25)/.94)**2)
        zotte((a, s*((.80 if a < .1 else .70)*q**.5+(.02 if a < .1 else .10)), z+(.35 if a > .05 and z > .3 else 0)), R_.uniform(.30, .52), R_.uniform(.07, .12), R_.choice((F1, F2, F3)), B_)
    for i in range(34): x = -1.35+2.1*i/33; [zotte((x, s*(.42+.12*sn(i*2.1)), -.42+.10*sn(i*1.7)), R_.uniform(.40, .62), .11, R_.choice((F2, F3, F1)), B_) for s in (-1, 1)]      # langer Bauchbehang
    for i in range(26): a = R_.uniform(0, 6.283); zotte((-.05+.30*cs(a), .30*sn(a), .72+R_.uniform(-.1, .12)), .40, .085, R_.choice((F2, F3)), H_, R_.uniform(-30, 30))
    for i in range(18): zotte((R_.uniform(-.35, .25), -.50, R_.uniform(-.3, .3)), .3, .075, R_.choice((F1, F2, F3)), H_)
    EY = [sph(.075, K_, H_, (.30, s*.44, .14), (.9, .6, 1.15)) for s in (-1, 1)]; [sph(.022, _k5('ffffff', .2, 1, emit=.6), H_, (.31, s*.49, .18)) for s in (-1, 1)]; [sph(.24, P_, H_, (-.26, s*.50, -.02), (.85, .25, 1.15), (0, rad(12), 0)) for s in (-1, 1)]
    for s in (-1, 1): tube([(.30, s*.26, -.34), (.72, s*.44, -.86), (1.30, s*.50, -.92), (1.72, s*.34, -.42), (1.66, s*.20, .02)], .095, I_, H_)      # Stosszaehne
    TR = tube([(0, 0, 0)]*5, .17, F1, H_); TR.data.bevel_factor_mapping_end = 'SPLINE'
    for b, q in zip(TR.data.splines[0].bezier_points, (1.25, 1.0, .82, .68, .56)): b.radius = q
    LG = [(tube([(x, s*.40, -.2), (x, s*.40, -.8), (x, s*.40, -1.5)], .25, F1 if s < 0 else F3, B_), x, s, p) for x, s, p in ((.55, -1, 0), (.55, 1, .5), (-.95, -1, .75), (-.95, 1, .25))]; HF = [cyl(.27, .20, P_, B_, (0, 0, 0), bev=.06) for _ in LG]; NA = [[sph(.055, I_, h, (.20*cs(a), .22*sn(a), -.04), (1, .8, .9)) for a in (-1.5, -.9, -.3)] for h in HF]
    S_ = tube([(-1.5, 0, .35), (-1.74, 0, .05), (-1.78, 0, -.35)], .055, F3, B_); KZ = [zotte((-1.78+.05*i, 0, -.45), .35, .06, F3, B_) for i in range(3)]
    def an(u):
        w = 2*math.pi*u; B_.location.z = .035*sn(2*w); H_.rotation_euler.y = rad(5*sn(w)); setp(TR, [(.40, 0, -.14), (.66+.03*sn(w), 0, -.62), (.70+.07*sn(w-.5), 0, -1.08), (.76+.13*sn(w-1), 0, -1.46), (.98+.16*sn(w-1.4), 0, -1.62+.05*cs(w))])
        for (o, x, s, p), h in zip(LG, HF): q = .24*sn(w+2*math.pi*p); z = .14*max(0, cs(w+2*math.pi*p)); setp(o, [(x, s*.40, -.2), (x+q*.40+.03, s*.40, -.82), (x+q, s*.40, -1.55+z)]); h.location = (x+q, s*.40, -1.66+z)
    return an
def _huegel5(R, m, loc, sc, seed, amp, fr=1.1, seg=260):
    """grosser Huegel mit Relief"""
    o = sph(R, m, None, loc, sc, seg=seg)
    for v in o.data.vertices: d = v.co.normalized(); v.co += d*amp*(noise.noise(d*R*fr+Vector((seed, 0, 0)))+.45*noise.noise(d*R*fr*2.7+Vector((0, seed, 0))))
    return o
def _grat5(m, y, zs, seed, schnee=None, z0=-1.2, tief=1.0):
    """Bergkette: zs = [(x, spitze_z, breite)]"""
    from random import Random
    R_ = Random(seed)
    for x, z, b in zs:
        bpy.ops.mesh.primitive_cone_add(radius1=b, radius2=.02, depth=z-z0, vertices=40); o = bpy.context.object; o.location = (x, y, (z+z0)/2); md = o.modifiers.new('s', 'SUBSURF'); md.subdivision_type = 'SIMPLE'; md.levels = md.render_levels = 6; bpy.context.view_layer.update(); bpy.context.view_layer.objects.active = o; bpy.ops.object.modifier_apply(modifier='s'); s = R_.uniform(0, 50); H = z-z0
        o.data.materials.append(m); schnee and o.data.materials.append(schnee)
        for v in o.data.vertices: p = v.co.copy(); h = (p.z+H/2)/H; w = (1-h*.75); v.co += Vector((noise.noise(p*1.5+Vector((s, 0, 0))), .6*noise.noise(p*1.5+Vector((0, s, 0))), .7*noise.noise(p*1.8+Vector((0, 0, s)))))*.34*w+Vector((1, 1, 0))*.09*noise.noise(p*5+Vector((s, 0, 0)))
        if schnee:
            for f in o.data.polygons: c = f.center; h = (c.z+H/2)/H; f.material_index = int(h > .60+.12*noise.noise(Vector((c.x*4, c.y*4, s)))+.05*sn(c.x*9))
        o.parent = ROOT; o.data.polygons.foreach_set('use_smooth', [False]*len(o.data.polygons))
@M('eissteppe', (12.4, 4.7, 0, .70), 7, anim='still', px=2400)
def _(J):
    """Eiszeit-Steppe, fuellt die ganze Breite: Schnee, Gletscherberge, Grasbueschel, Findlinge"""
    from random import Random
    R_ = Random(8); S1, S2, B_, G_, St = _k5('e6eefb', .8, .15, bump=.2, bscale=5), _k5('c3d4f0', .8, .1, bump=.2, bscale=4), _k5('6d7fae', .8, .05), _k5('c79a4c', .9, .02), _k5('6b6f8e', .8, .1, bump=.5, bscale=4)
    _grat5(B_, 13, ((-6.2, 1.5, 2.3), (-3.7, .8, 1.9), (-1.0, 1.1, 2.1), (2.0, .6, 1.9), (4.4, 1.4, 2.3), (6.6, .8, 1.8)), 4, S1); _huegel5(9, S2, (-6.5, 8, -9.3), (1.2, .5, 1.08), 3, .12); _huegel5(9, S2, (6.2, 8.5, -9.2), (1.2, .5, 1.08), 9, .12); _huegel5(14, S1, (0, 2, -14.2), (1.15, 1, 1), 5, .11, .7, 320)
    h = lambda x, y: -14.2+14*max(0, 1-(x/16.1)**2-((y-2)/14)**2)**.5
    for i in range(46):
        x, y = R_.uniform(-6.2, 6.2), R_.uniform(-2.2, 3.5); e = empty(None, (x, y, h(x, y)-.04)); e.scale = (R_.uniform(.7, 1.3),)*3
        for j in range(9): a = R_.uniform(0, 6.28); cone(.022, .003, R_.uniform(.22, .42), G_, e, (.05*cs(a), .05*sn(a), .15), (rad(22*sn(a)), rad(22*cs(a)), 0), bev=0)
    for x, y, s in ((-5.2, .3, .42), (-4.7, .8, .25), (5.3, -.4, .36), (3.4, 2.8, .30), (-2.2, 3.0, .26)): o = sph(s, St, None, (x, y, h(x, y)+s*.3), (1.3, 1, .8), seg=24); [setattr(v, 'co', v.co*(1+.25*noise.noise(v.co*4+Vector((x, y, 0))))) for v in o.data.vertices]; sph(s*.86, S1, None, (x-.02, y, h(x, y)+s*.62), (1.2, .95, .55), seg=24)
@M('almnacht', (12.4, 5.2, 0, .95), 7, anim='still', px=2400)
def _(J):
    """Alp bei Nacht, fuellt die ganze Breite: Berge mit Schnee, Huette mit Licht, Zaun, See"""
    B1, B2, S_, G1, G2, Ho, Da, St, Ta = _k5('26335f', .85, .05), _k5('303f70', .85, .05), _k5('8ea6da', .8, .1), _k5('1f4a4c', .95, .02, bump=.3, bscale=4), _k5('19404a', .95, .02, bump=.3, bscale=4), _k5('8a5432', .7, .1, bump=.3, bscale=9), _k5('46557f', .7, .1), _k5('4a5678', .8), _k5('16443f', .8, .1, bump=.3, bscale=8)
    _grat5(B1, 14, ((-6.4, 1.2, 2.2), (-4.2, 1.8, 2.4), (-1.6, .4, 1.9), (1.2, .1, 1.8), (3.9, 1.0, 2.3), (6.4, 1.8, 2.5)), 11, S_); _huegel5(9, G2, (-6.8, 8, -9.2), (1.2, .5, 1.12), 2, .10); _huegel5(9, G2, (6.9, 8, -9.2), (1.2, .5, 1.12), 6, .10); _huegel5(14, G1, (0, 2, -14.2), (1.15, 1, 1), 7, .08, .7, 320)
    h = lambda x, y: -14.2+14*max(0, 1-(x/16.1)**2-((y-2)/14)**2)**.5
    e = empty(None, (4.0, .6, h(4.0, .6)-.05)); e.rotation_euler.z = rad(-14); L_ = mat('ffd27a', .4, emit=3.0); box((1.9, 1.3, .42), St, e, (0, 0, .18), bev=.05); [box((1.8, 1.2, .17), Ho, e, (0, 0, .46+.175*i), bev=.05) for i in range(5)]; outline([(-1.18, 1.18), (0, 1.98), (1.18, 1.18), (1.18, 1.30), (0, 2.14), (-1.18, 1.30)][::-1], 1.75, Da, e, (0, 0, 0), .04); outline([(-.88, 1.20), (.88, 1.20), (0, 1.84)], 1.1, Ho, e, (0, 0, 0), .02); [(box((.34, .05, .34), L_, e, (x, -.61, .86), bev=.02), box((.03, .04, .34), Ho, e, (x, -.64, .86), bev=0), box((.34, .04, .03), Ho, e, (x, -.64, .86), bev=0)) for x in (-.55, .55)]; box((.32, .05, .68), _k5('5a3424', .7), e, (0, -.61, .72), bev=.02); box((.22, .05, .22), L_, e, (0, -.58, 1.48), bev=.02); box((.24, .24, .6), St, e, (.55, .2, 1.95), bev=.04)
    for i in range(18): x = -6.2+.43*i; box((.08, .07, .5), Ho, None, (x, -1.5, h(x, -1.5)+.18), (0, rad(4*sn(i*2.3)), 0), bev=.02)
    for i in range(17): x = -6.2+.43*i; [box((.50, .04, .07), Ho, None, (x+.21, -1.54, h(x+.2, -1.5)+q), (0, rad(-1.5*x*.6), 0), bev=.02) for q in (.12, .30)]
    for x, y, s in ((-5.4, 1.4, 1.0), (-4.5, 2.2, .8), (-6.1, .4, .8), (2.4, 2.0, .75), (5.8, 1.2, 1.05), (6.2, -.2, .8), (1.7, 2.8, .6)):
        q = empty(None, (x, y, h(x, y)-.05)); q.scale = (s, s, s); cyl(.08, .4, Ho, q, (0, 0, .2)); [cone(.46-.10*i, .04, .72, Ta, q, (0, 0, .62+.40*i), bev=.03) for i in range(4)]
@M('savanne', (12.4, 4.7, 0, .70), 7, anim='still', px=2400)
def _(J):
    """Savanne vor 2,5 Millionen Jahren, fuellt die ganze Breite: Schirmakazien, Gras, Vulkan in der Ferne"""
    from random import Random
    R_ = Random(5); B_, G1, G2, St, La, La2, Gr, Fe = _k5('8a5a78', .85, .05), _k5('c98f3e', .95, .02, bump=.3, bscale=4), _k5('b5743c', .95, .02, bump=.3, bscale=3), _k5('5e3a28', .8), _k5('5f8a3a', .85, .05, bump=.6, bscale=5), _k5('4d7634', .85, .05, bump=.6, bscale=5), _k5('e8bf5c', .9, .02), _k5('9a6a5a', .8, .1, bump=.5, bscale=4)
    _grat5(B_, 14, ((-4.6, 1.0, 3.0), (3.6, .5, 2.6), (6.2, .9, 2.4)), 2); _huegel5(9, G2, (-6.4, 8, -9.5), (1.2, .5, 1.08), 3, .10); _huegel5(9, G2, (6.4, 8.5, -9.5), (1.2, .5, 1.08), 5, .10); _huegel5(14, G1, (0, 2, -14.2), (1.15, 1, 1), 9, .09, .7, 320)
    h = lambda x, y: -14.2+14*max(0, 1-(x/16.1)**2-((y-2)/14)**2)**.5
    for x, y, s in ((-5.0, .8, 1.15), (5.4, 1.2, 1.25), (2.6, 4.4, .75), (-2.6, 5.0, .65)):
        e = empty(None, (x, y, h(x, y)-.06)); e.scale = (s, s, s); tube([(0, 0, 0), (.05, 0, .7), (-.08, 0, 1.3)], .10, St, e); [tube([(-.05, 0, 1.0+.1*i), (.45*cs(a), .3*sn(a), 1.5), (.95*cs(a), .5*sn(a), 1.85)], .05, St, e) for i, a in enumerate((.2, 1.7, 3.0, 4.6))]
        for i in range(16): a = R_.uniform(0, 6.28); r = R_.uniform(0, 1.15); sph(R_.uniform(.32, .46), R_.choice((La, La2)), e, (r*cs(a), .6*r*sn(a), 2.0+.16*(1.2-r)), (1.25, 1, .48), seg=20)
    for i in range(90):
        x, y = R_.uniform(-6.2, 6.2), R_.uniform(-2.3, 3.5); e = empty(None, (x, y, h(x, y)-.04)); e.scale = (R_.uniform(.7, 1.3),)*3
        for j in range(8): a = R_.uniform(0, 6.28); cone(.022, .003, R_.uniform(.24, .46), Gr, e, (.05*cs(a), .05*sn(a), .16), (rad(22*sn(a)), rad(22*cs(a)), 0), bev=0)
    for x, y, s in ((-3.4, -.6, .30), (4.0, -.7, .34), (3.6, -.4, .2)): o = sph(s, Fe, None, (x, y, h(x, y)+s*.3), (1.3, 1, .8), seg=24); [setattr(v, 'co', v.co*(1+.25*noise.noise(v.co*4+Vector((x, y, 0))))) for v in o.data.vertices]
def _urmensch5(b, F_, F2, Ha, K_, kind=0):
    from random import Random
    R_ = Random(6); sph(.42, F_, b, (0, 0, -.05), (.92, .78, 1.22)); H = empty(b, (0, -.04, .78)); sph(.46, F_, H, (0, .05, .06), (1, .96, .95)); sph(.40, Ha, H, (0, -.13, -.03), (.90, .82, .86)); sph(.25, Ha, H, (0, -.34, -.16), (1.15, .75, .72)); tube([(-.27, -.40, .13), (0, -.47, .17), (.27, -.40, .13)], .055, F2, H)
    [sph(.105, Ha, H, (s*.46, .02, .02), (.5, .85, 1.1)) for s in (-1, 1)]; [(sph(.062, K_, H, (s*.15, -.445, .045), (.9, .5, 1.2)), sph(.019, _k5('ffffff', .2, 1, emit=.5), H, (s*.15-.018, -.482, .075))) for s in (-1, 1)]; sph(.075, Ha, H, (0, -.53, -.06), (1.25, .7, .75)); tube([(-.11, -.515, -.21), (0, -.54, -.235), (.11, -.515, -.21)], .017, _k5('4d1f1c', .5), H)
    for i in range(34): a = R_.uniform(.0, 6.28); q = R_.uniform(.0, .30); sph(.085, R_.choice((F_, F2)), H, (q*cs(a), .04+q*sn(a), .50-.25*q), (.7, .7, 1.5), (rad(-30*sn(a)), rad(40*q/.3*cs(a)), 0), seg=16)
    return H
@M('urmensch', (2.9, 3.4, .05, .12), 5, anim='still_an', px=700, step=2)
def _(J):
    """Fruehmensch vor 2,5 Mio. Jahren (keine echte Person): Steinwerkzeug in der Hand, schaut zum Himmel hoch"""
    F_, F2, Ha, K_, S_ = _k5('5a3826', .9, .04, bump=.4, bscale=20), _k5('48291c', .9, .04), _k5('a8704e', .6, .15), _k5('1d1418', .1, 1), _k5('8b8fa8', .7, .2, bump=.5, bscale=5); b = empty(None); b.scale = (1.12,)*3; H = _urmensch5(b, F_, F2, Ha, K_)
    [(tube([(s*.19, 0, -.45), (s*.23, -.05, -.75), (s*.21, .02, -1.05)], .125, F_, b), sph(.15, Ha, b, (s*.22, -.09, -1.12), (.95, 1.5, .55))) for s in (-1, 1)]; AR = [tube([(0, 0, 0)]*3, .10, F_, b) for _ in range(2)]; HA = [sph(.115, Ha, b, (0, 0, 0)) for _ in range(2)]; Q = empty(b); o = sph(.19, S_, Q, (0, 0, 0), (.8, .7, 1.25), seg=16); [setattr(v, 'co', v.co*(1+.35*noise.noise(v.co*5))) for v in o.data.vertices]
    def an(u):
        w = 2*math.pi*u; b.location.z = .02*sn(w); H.rotation_euler = (rad(-15+4*sn(w)), 0, rad(14+6*sn(w))); z = .10*sn(w)
        L_ = [(-.36, 0, .24), (-.68, -.12, -.08), (-.60, -.26, -.36+z*.4)]; R2 = [(.36, 0, .24), (.74, -.10, .30), (.86, -.18, .74+z*.6)]; setp(AR[0], L_); setp(AR[1], R2); HA[0].location = L_[2]; HA[1].location = R2[2]; Q.location = (L_[2][0]-.02, L_[2][1]-.12, L_[2][2]-.06)
    return an
@M('proximaufer', (12.4, 4.7, 0, .70), 7, anim='still', px=2400)
def _(J):
    """Ufer auf Proxima b (Kuenstlerbild), fuellt die ganze Breite: Felsnadeln, spiegelnder See, rotes Licht von hinten"""
    from random import Random
    R_ = Random(12); G1, G2, W_, Fe, Fe2, Fa = _k5('8a4a58', .9, .05, bump=.4, bscale=4), _k5('6e3a58', .9, .05, bump=.4, bscale=3), _k5('ff8f7a', .06, 1, metal=.35), _k5('74405e', .75, .15, bump=.5, bscale=3), _k5('95546a', .75, .15, bump=.5, bscale=3), _k5('5c2f52', .85, .05)
    _grat5(Fa, 15, ((-6.6, 1.9, 1.5), (-5.0, 1.3, 1.2), (5.2, 1.5, 1.3), (6.7, 2.2, 1.6)), 5); box((40, 26, .1), W_, None, (0, 5, -.62), bev=0); _huegel5(9, G1, (-7.0, -1.0, -8.9), (1.0, .7, 1), 3, .26, 1.0, 300); _huegel5(9, G2, (7.2, -.8, -8.9), (1.0, .7, 1), 8, .26, 1.0, 300); _huegel5(6, G1, (0, -5.4, -6.6), (2.2, .6, 1), 5, .2, .9, 260)
    for x, y, z, s, hh in ((-5.6, 1.2, -.1, .55, 2.6), (-4.6, 1.9, -.4, .38, 1.7), (-6.3, .4, 0, .4, 1.6), (5.3, 1.5, -.2, .5, 2.2), (6.2, .7, 0, .6, 2.9), (4.4, 2.3, -.4, .30, 1.1)):      # Felsnadeln
        bpy.ops.mesh.primitive_cone_add(radius1=s, radius2=s*.28, depth=hh, vertices=28); o = bpy.context.object; md = o.modifiers.new('s', 'SUBSURF'); md.subdivision_type = 'SIMPLE'; md.levels = 4; bpy.context.view_layer.objects.active = o; bpy.ops.object.modifier_apply(modifier='s')
        for v in o.data.vertices: p = v.co; v.co += Vector((noise.noise(p*2.2+Vector((x, 0, 0))), noise.noise(p*2.2+Vector((0, x, 0))), .3*noise.noise(p*2)))*.22+Vector((.12*(p.z/hh+.5)**2*(1 if x > 0 else -1), 0, 0))
        fin(o, R_.choice((Fe, Fe2)), None, (x, y, z+hh/2-.2))
    for i in range(34):
        x = R_.choice((-1, 1))*R_.uniform(1.8, 5.8); s = R_.uniform(.06, .22); o = sph(s, R_.choice((Fe, Fe2, G1)), None, (x, R_.uniform(-1.6, .2), -.50+.10*abs(x)*.5+R_.uniform(0, .05)), (1.3, 1, .75), seg=16); [setattr(v, 'co', v.co*(1+.3*noise.noise(v.co*6+Vector((x, i, 0))))) for v in o.data.vertices]
@M('zeituhr', (4.4, 4.4, 0, 0), 0, anim='still', px=1100)
def _(J):
    """grosse Reise-Uhr ohne Zeiger (Zeiger: zeituhr_zeiger), dunkles Loch in der Mitte"""
    Go, W_, D, O = _k5('ffb92e', .2, .9, metal=.45, emit=.06), _k5('2a1f5c', .4, .5), _k5('150e36', .7, .1), _k5('ff7a26', .3, .8); torus(2.0, .15, Go, None, (0, 0, 0), (rad(90), 0, 0)); torus(1.80, .035, O, None, (0, -.05, 0), (rad(90), 0, 0)); cyl(1.95, .18, W_, None, (0, .1, 0), (rad(90), 0, 0), bev=.02); torus(.62, .07, Go, None, (0, -.02, 0), (rad(90), 0, 0)); cyl(.62, .06, D, None, (0, 0, 0), (rad(90), 0, 0), bev=.01); I_ = _k5('ffe9b8', .3, .6, emit=.35)
    for i in range(60): a = 2*math.pi*i/60; g = i % 5 == 0; box((.10 if g else .03, .06, .30 if g else .12), I_ if g else O, None, (1.60*sn(a), -.02, 1.60*cs(a)), (0, a, 0), bev=.015 if g else .005)
@M('zeituhr_zeiger', (4.4, 4.4, 0, 0), 0, anim='still', px=1100)
def _(J): O, G = _k5('ff7a26', .25, .9, emit=.15), _k5('ffc531', .2, .9, metal=.4, emit=.1); outline([(-.10, -.38), (.10, -.38), (.065, 1.15), (.15, 1.15), (0, 1.52), (-.15, 1.15), (-.065, 1.15)], .10, O, None, (0, -.16, 0), .025); cyl(.17, .16, G, None, (0, -.2, 0), (rad(90), 0, 0), bev=.04)
@M('kinderwagen', (2.8, 2.7, 0, .05), 6, anim='sway', amp=14, px=480)
def _(J):
    B_, B2, W_, G_, K_, H_ = _k5('4aa8e8', .6, .3), _k5('2f7fc4', .6, .3), _k5('fff6ea', .7, .1), _k5('b4b9cc', .25, .8, metal=.6), _k5('2b2350', .4, .5), _k5('f6c3a0', .5, .1, sss=.1)
    bpy.ops.mesh.primitive_uv_sphere_add(radius=.85, segments=64, ring_count=32); o = bpy.context.object; import bmesh; bm = bmesh.new(); bm.from_mesh(o.data); bmesh.ops.delete(bm, geom=[v for v in bm.verts if v.co.z > .02], context='VERTS'); bm.to_mesh(o.data); bm.free(); fin(o, B_, None, (0, 0, .05), scale=(1.1, .72, .85)); q = o.modifiers.new('s', 'SOLIDIFY'); q.thickness = .07
    bpy.ops.mesh.primitive_uv_sphere_add(radius=.86, segments=64, ring_count=32); o = bpy.context.object; bm = bmesh.new(); bm.from_mesh(o.data); bmesh.ops.delete(bm, geom=[v for v in bm.verts if v.co.z < -.02 or v.co.x > .06], context='VERTS'); bm.to_mesh(o.data); bm.free(); fin(o, B2, None, (0, 0, .08), scale=(1.1, .73, .95)); q = o.modifiers.new('s', 'SOLIDIFY'); q.thickness = .07
    torus(.86, .045, W_, None, (0, 0, .08), scale=(1.1, .73, 1)); sph(.27, H_, None, (.24, -.12, .42)); [sph(.032, K_, None, (.24+s*.10, -.375, .46), (.9, .5, 1.2)) for s in (-1, 1)]; sph(.045, _k5('ff7a8a', .4), None, (.24, -.39, .36)); sph(.5, W_, None, (.32, 0, .06), (1.1, .9, .42)); tube([(.80, 0, .10), (1.10, 0, .45), (1.28, 0, .62)], .045, G_); cyl(.06, .7, K_, None, (1.28, 0, .62), (rad(90), 0, 0))
    for x in (-.52, .52): [(torus(.27, .055, K_, None, (x, y, -.86), (rad(90), 0, 0)), cyl(.06, .1, G_, None, (x, y, -.86), (rad(90), 0, 0)), [box((.03, .02, .50), G_, None, (x, y, -.86), (0, rad(60*i), 0), bev=0) for i in range(3)]) for y in (-.5, .5)]; tube([(x, 0, -.55), (x, 0, -.86)], .05, G_)
@M('tresor', (4.6, 3.9, -.45, 0), 5, anim='still_an', frames=40, px=1000, step=1)
def _(J):
    """Tresor: frame 0 = offen (Uhr darin), 39 = zu"""
    D, D2, G, Go, I_, W_, O, K = _k5('3f5fae', .35, .6, metal=.2), _k5('2c4588', .4, .5, metal=.2), _k5('c9cedb', .2, .9, metal=.7), _k5('ffb92e', .2, .9, metal=.5, emit=.05), _k5('1a1440', .7), _k5('fff3dc', .3, .6, emit=.15), _k5('ff7a26', .3, .8, emit=.1), _k5('2b2350', .5)
    box((3.0, .3, 3.0), D2, None, (0, 1.0, 0), bev=.1); [box((.3, 1.6, 3.0), D, None, (s*1.35, .3, 0), bev=.09) for s in (-1, 1)]; [box((2.44, 1.56, .3), D, None, (0, .31, s*1.35), bev=.03) for s in (-1, 1)]; box((2.5, .05, 2.5), I_, None, (0, .84, 0), bev=0); [box((.5, .7, .18), K, None, (s*.95, .2, -1.6), bev=.04) for s in (-1, 1)]
    cyl(.82, .16, W_, None, (0, .1, -.05), (rad(90), 0, 0), bev=.03); torus(.84, .10, O, None, (0, .05, -.05), (rad(90), 0, 0)); [box((.05, .04, .16), K, None, (.64*sn(a), .0, -.05+.64*cs(a)), (0, a, 0), bev=.01) for a in [i*math.pi/6 for i in range(12)]]; text('?', .95, _k5('e8453f', .3, .7), None, (0, -.02, -.05), .04, bevel=.02)
    T = empty(None, (-1.45, -.52, 0)); box((2.86, .26, 2.86), D, T, (1.45, 0, 0), bev=.1); box((2.4, .12, 2.4), D2, T, (1.45, -.13, 0), bev=.06); [cyl(.09, .1, G, T, (1.45+x, -.18, z), (rad(90), 0, 0), bev=.02) for x in (-1.05, 1.05) for z in (-1.05, 1.05)]; [cyl(.12, .5, G, T, (0, 0, z), bev=.03) for z in (-.9, .9)]; RD = empty(T, (1.45, -.30, 0)); torus(.52, .07, Go, RD, (0, -.08, 0), (rad(90), 0, 0)); cyl(.17, .24, Go, RD, (0, 0, 0), (rad(90), 0, 0), bev=.04); [tube([(0, -.08, 0), (.52*sn(a), -.08, .52*cs(a))], .05, Go, RD) for a in [i*math.pi/2.5 for i in range(5)]]; cyl(.20, .08, G, T, (2.28, -.22, .75), (rad(90), 0, 0), bev=.02)
    def an(u): k = min(1, u*40/22); k = k*k*(3-2*k); T.rotation_euler.z = rad(-112*(1-k)); v = max(0, min(1, (u*40-22)/17)); RD.rotation_euler.y = rad(200*v*v*(3-2*v))
    return an
@M('nachbartuer', (3.7, 4.4, .08, .12), 6, anim='still_an', frames=30, px=900, step=1)
def _(J):
    """Haustuer auf Proxima b: Klingel, Briefkasten, Fussmatte; frame 0..29: der Briefkasten wackelt"""
    Ra, Tu, Tu2, Go, Ma, Ro, St, L_ = _k5('fff1e0', .5, .4), _k5('2f9e8f', .35, .7), _k5('258074', .4, .6), _k5('ffc02e', .2, .9, metal=.5, emit=.06), _k5('b5643c', .95, .02, bump=.6, bscale=22), _k5('e8453f', .3, .8), _k5('8a5a78', .8, .1, bump=.4, bscale=4), mat('ffd27a', .3, emit=2.2)
    box((2.0, .34, 3.3), Ra, None, (-.25, .1, .25), bev=.1); box((1.5, .2, 2.95), Tu, None, (-.25, -.12, .12), bev=.05); [box((w_, .08, h_), Tu2, None, (-.25+x, -.24, z), bev=.04) for x, z, w_, h_ in ((-.35, -.72, .5, .9), (.35, -.72, .5, .9), (-.35, .30, .5, .75), (.35, .30, .5, .75))]; outline([(.55*cs(a), .55*sn(a)) for a in [math.pi*i/20 for i in range(21)]], .1, L_, None, (-.25, -.20, .88), .01); [box((.05, .12, .5), Tu, None, (-.25+x, -.25, 1.12), (0, r, 0), bev=.01) for x, r in ((0, 0), (-.22, rad(-42)), (.22, rad(42)))]; sph(.10, Go, None, (.36, -.34, -.18)); cyl(.12, .06, Go, None, (-.25, -.30, .72), (rad(90), 0, 0)); torus(.17, .035, Go, None, (-.25, -.34, .60), (rad(90), 0, 0))
    sph(1.9, St, None, (0, .2, -2.45), (1.0, .7, .565), seg=96); box((1.5, .7, .07), Ma, None, (-.25, -.72, -1.50), (rad(4), 0, 0), bev=.03); B = empty(None, (1.18, -.2, -.15)); cyl(.055, 1.5, Go, None, (1.18, -.1, -.95)); box((1.14, .5, .55), Ro, B, (0, 0, .02), bev=.08); outline([(-.57, .28)]+[(.57*cs(a), .28+.24*sn(a)) for a in [math.pi*i/16 for i in range(17)]][::-1], .5, Ro, B, (0, 0, 0), .03); text('PROXIMA b', .20, _k5('ffffff', .5, .1), B, (0, -.27, .10), .01, bevel=.003); box((.44, .03, .05), _k5('3a1418'), B, (0, -.26, .30), bev=.01)
    def an(u): B.rotation_euler.y = rad(5*sn(4*math.pi*u)*(1-u))
    return an
