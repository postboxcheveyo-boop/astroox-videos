"""Raumfahrt: Raketen, Kapseln, Lander, Stationen, Sonden, Teleskope"""
def _farben(): return dict(W=mat('f4f1ea', .3, coat=.6), O=mat('ff7a26', .35, coat=.6), D=mat('2b2f45', .4, metal=.4), G=mat('b4b9cc', .3, metal=.55), go=mat('e8a52c', .28, metal=.85, coat=.4, bump=.9, bscale=9), B=mat('35b4ff', .1, emit=.8, coat=1), R=mat('e8453f', .35, coat=.6), K=mat('1c1e2c', .5), S=mat('2a4fa8', .15, metal=.3, coat=1))
def _panel(par, loc, w, h, F, rot=(0, 0, 0), n=4, k=2):
    e = empty(par, loc); e.rotation_euler = rot; box((w, .05, h), F['G'], e, bev=.015)
    for i in range(n):
        for j in range(k): box((w/n*.88, .03, h/k*.88), F['S'], e, (-w/2+w/n*(i+.5), -.03, -h/2+h/k*(j+.5)), bev=.008)
    return e
def _dish(par, loc, r, F, rot=(0, 0, 0)):
    e = empty(par, loc); e.rotation_euler = rot; lathe([(0, 0), (r*.3, .02*r), (r*.7, .18*r), (r, .42*r), (r*1.03, .43*r), (r, .46*r), (r*.66, .24*r), (r*.25, .07*r), (0, .05*r)], F['W'], e, sy=1); [tube([(cs(a)*r*.75, sn(a)*r*.75, .28*r), (cs(a)*r*.3, sn(a)*r*.3, .62*r), (0, 0, .8*r)], .02*r+.006, F['G'], e) for a in (.4, 2.5, 4.6)]; sph(.09*r, F['O'], e, (0, 0, .82*r)); return e
def _leg4(f): return [f(i*math.pi/2+math.pi/4) for i in range(4)]
def _flame(par, loc, r, h, kern=True):
    M1 = mat('ff5a08', .6, emit=.75, coat=0); M2 = mat('ffc21e', .6, emit=1.0, coat=0); e = empty(par, loc); lathe([(0, 0), (r*.8, -.05*h), (r, -.25*h), (r*.7, -.6*h), (r*.2, -.92*h), (0, -h)], M1, e, sy=1); 
    if kern: lathe([(0, .02), (r*.55, -.02*h), (r*.62, -.2*h), (r*.35, -.45*h), (0, -.66*h)], M2, e, sy=1).location = (0, -r*.55, 0)
    return e
def _flick(e):
    def an(u): q = 1+.10*sn(2*math.pi*u*7)+.06*sn(2*math.pi*u*11); e.scale = (1/q**.4, 1/q**.4, q)
    return an

@M('lander', (3.6, 3.3, 0, -.05), 8, amp=12)
def _(J):     # Mondlandefaehre (Apollo)
    F = _farben(); o = cyl(1.0, .62, F['go'], None, (0, 0, -.45), (0, 0, rad(22.5)), bev=.05, v=8); o.data.polygons.foreach_set('use_smooth', [False]*len(o.data.polygons)); cyl(1.02, .06, F['D'], None, (0, 0, -.12), (0, 0, rad(22.5)), v=8); cone(.34, .2, .3, F['D'], None, (0, 0, -.88))
    def leg_(a): x, y = cs(a), sn(a); tube([(x*.8, y*.8, -.25), (x*1.2, y*1.2, -.75), (x*1.48, y*1.48, -1.22)], .055, F['go']); tube([(x*.85, y*.85, -.7), (x*1.1, y*1.1, -.85), (x*1.36, y*1.36, -1.02)], .035, F['G']); cone(.25, .19, .09, F['go'], None, (x*1.5, y*1.5, -1.3))
    _leg4(leg_); [cyl(.02, .5, F['G'], None, (.0, -1.12-.05*i, -.35-.17*i), (0, rad(90), 0), bev=0) for i in range(5)]; [tube([(s*.22, -1.05, -.15), (s*.22, -1.2, -.6), (s*.22, -1.42, -1.15)], .025, F['G']) for s in (-1, 1)]
    box((1.15, .95, .85), F['W'], None, (0, .05, .36), bev=.16); o = cyl(.5, 1.05, F['G'], None, (0, .05, .42), (0, rad(90), 0), bev=.05); box((.5, .2, .52), F['W'], None, (0, -.52, .22), bev=.05); box((.32, .04, .34), F['D'], None, (0, -.625, .2), bev=.02)
    [outline([(0, .16), (s*.30, .16), (s*.05, -.14)], .05, F['K'], None, (s*.24, -.475, .56), .02) for s in (-1, 1)]; [(box((.24, .24, .24), F['G'], None, (s*.78, -.15, .55), bev=.04), [cone(.03, .07, .12, F['D'], None, (s*.78+dx, -.15, .55+dz), (0, r, 0)) for dx, dz, r in ((0, .18, math.pi), (0, -.18, 0), (s*.18, 0, -s*math.pi/2))]) for s in (-1, 1)]
    cyl(.2, .14, F['G'], None, (0, .05, .85)); _dish(None, (.42, .1, .85), .26, F, (rad(38), rad(18), 0)); tube([(-.36, .1, .8), (-.38, .1, 1.0), (-.40, .1, 1.25)], .016, F['G']); sph(.035, F['R'], None, (-.40, .1, 1.27)); box((.24, .02, .15), mat('3f6fd8', .4), None, (.36, -.99, -.42), (0, 0, rad(24)), bev=.01)
@M('lander_oben', (2.2, 2.2, 0, .25), 6, amp=12)
def _(J):     # Aufstiegsstufe allein
    F = _farben(); box((1.15, .95, .85), F['W'], None, (0, .05, .36), bev=.16); cyl(.5, 1.05, F['G'], None, (0, .05, .42), (0, rad(90), 0), bev=.05); box((.5, .2, .52), F['W'], None, (0, -.52, .22), bev=.05); box((.32, .04, .34), F['D'], None, (0, -.625, .2), bev=.02); [outline([(0, .16), (s*.30, .16), (s*.05, -.14)], .05, F['K'], None, (s*.24, -.475, .56), .02) for s in (-1, 1)]; [box((.24, .24, .24), F['G'], None, (s*.78, -.15, .55), bev=.04) for s in (-1, 1)]; cyl(.2, .14, F['G'], None, (0, .05, .85)); _dish(None, (.42, .1, .85), .26, F, (rad(38), rad(18), 0)); cone(.3, .16, .24, F['D'], None, (0, 0, -.18)); return _flick(_flame(None, (0, 0, -.28), .17, .55))
@M('saturn5', (1.9, 5.8, 0, 0), 0, amp=20, px=900)
def _(J):     # Mondrakete
    F = _farben(); cyl(.52, 1.5, F['W'], None, (0, 0, -1.55), bev=.02); [box((.26, .06, .5), F['K'], None, (cs(a)*.50, sn(a)*.50, -1.25), (0, 0, a+math.pi/2), bev=.01) for a in [i*math.pi/3 for i in range(6)]]; cyl(.525, .16, F['K'], None, (0, 0, -.74), bev=.01); cyl(.52, 1.1, F['W'], None, (0, 0, -.1), bev=.02); cyl(.525, .14, F['K'], None, (0, 0, .28), bev=.01); cone(.52, .36, .32, F['W'], None, (0, 0, .60)); cyl(.36, .62, F['W'], None, (0, 0, 1.05), bev=.02); cyl(.365, .1, F['K'], None, (0, 0, 1.32), bev=.01); cone(.36, .2, .42, F['W'], None, (0, 0, 1.58)); cyl(.2, .26, F['G'], None, (0, 0, 1.9), bev=.01); cone(.2, .05, .24, F['W'], None, (0, 0, 2.15)); cyl(.03, .4, F['W'], None, (0, 0, 2.45), bev=0); cone(.05, .0, .12, F['R'], None, (0, 0, 2.7), bev=0)
    [cone(.21, .12, .3, F['D'], None, (cs(a)*.3, sn(a)*.3, -2.42)) for a in [i*math.pi/2+.4 for i in range(4)]]; [box((.05, .42, .5), F['W'], None, (cs(a)*.62, sn(a)*.62, -2.08), (0, 0, a+math.pi/2), bev=.02) for a in [i*math.pi/2+.4 for i in range(4)]]; cone(.6, .52, .3, F['W'], None, (0, 0, -2.2)); [box((.06, .02, .75), F['R'], None, (.0+dx, -.525, .0), bev=.004) for dx in (0,)]
@M('saturn5_start', (2.4, 7.6, 0, -.8), 0, anim='still_an', px=1000)
def _(J): REG['saturn5'][0](J); ROOT.rotation_euler = (0, 0, .3); return _flick(_flame(None, (0, 0, -2.5), .55, 1.9))
@M('rakete_flug', (1.9, 3.9, 0, -.55), 0, anim='still_an', px=760)
def _(J): build(dict(kind='rocket')); return _flick(_flame(None, (0, 0, -1.0), .3, 1.35))
@M('kapsel', (2.4, 2.4, 0, 0), 6, amp=14)
def _(J):     # Apollo-Kapsel
    F = _farben(); lathe([(0, -.86), (.55, -.84), (.98, -.70), (1.02, -.62), (.92, -.42), (.34, .62), (.24, .72), (0, .74)], F['G'], sy=1); cone(1.0, .55, .16, mat('6a4a38', .7, bump=.4), None, (0, 0, -.76)).rotation_euler = (math.pi, 0, 0); box((.5, .06, .55), F['W'], None, (0, -.70, -.05), (rad(-29), 0, 0), bev=.06); box((.22, .06, .22), F['B'], None, (0, -.66, .06), (rad(-29), 0, 0), bev=.05); [box((.24, .05, .2), F['K'], None, (s*.42, -.47, .08), (rad(-27), 0, s*rad(38)), bev=.05) for s in (-1, 1)]; cyl(.2, .16, F['W'], None, (0, 0, .78)); torus(.99, .035, F['O'], None, (0, 0, -.60))
@M('kapsel_schirm', (4.7, 5.5, 0, 1.4), 0, amp=9, px=760)
def _(J):     # Landung an drei Fallschirmen
    e = ROOT; REG['kapsel'][0](J); F = _farben()
    for (x, y, z, r) in ((-1.15, .2, 2.7, .3), (1.15, .2, 2.7, -.3), (0, -.2, 2.95, 0)):
        q = empty(None, (x, y, z)); q.rotation_euler = (0, -r, 0)
        for i in range(12):
            a0, a1 = 2*math.pi*i/12, 2*math.pi*(i+1)/12; v = []; f = []
            for j in range(9):
                ph = j/8*math.pi*.52
                for k in range(5): a = a0+(a1-a0)*k/4; b = 1+.05*sn(math.pi*k/4)*(j/8); v.append((.95*sn(ph)*cs(a)*b, .95*sn(ph)*sn(a)*b, .75*cs(ph)))
            f = [(j*5+k, j*5+k+1, (j+1)*5+k+1, (j+1)*5+k) for j in range(8) for k in range(4)]; me = bpy.data.meshes.new('p'); me.from_pydata(v, [], f); o = bpy.data.objects.new('p', me); C.objects.link(o); fin(o, F['O'] if i % 2 else F['W'], q); so = o.modifiers.new('s', 'SOLIDIFY'); so.thickness = .03
        for i in range(8): a = i*math.pi/4; m_ = q.matrix_basis; p0 = m_ @ Vector((.94*cs(a), .94*sn(a), .0)); tube([p0, p0.lerp(Vector((0, 0, .8)), .5), (0, 0, .8)], .009, F['W'])
@M('sojus', (4.6, 2.4, 0, 0), 8, amp=14, px=640)
def _(J):     # rundes Kapselraumschiff mit Sonnensegeln (Woschod/Sojus-Art)
    F = _farben(); g = mat('5b7a5e', .45, coat=.4, bump=.3); e = empty(None); e.rotation_euler = (0, 0, 0); sph(.5, g, e, (0, 0, .72)); lathe([(0, .3), (.3, .3), (.55, -.05), (.62, -.3), (0, -.32)], mat('8d8a80', .5, coat=.3), e, sy=1); cyl(.58, .62, g, e, (0, 0, -.62)); cone(.66, .56, .2, F['D'], e, (0, 0, -.98)); cyl(.13, .1, F['G'], e, (0, 0, 1.22)); sph(.13, F['B'], e, (0, -.44, .76), (1, .4, 1)); [_panel(e, (s*1.45, 0, -.62), 1.6, .52, F, n=5, k=1) for s in (-1, 1)]; [tube([(0, 0, 1.2), (s*.3, 0, 1.0), (s*.62, -.1, .5)], .015, F['G'], e) for s in (-1, 1)]
@M('iss', (5.6, 3.4, 0, 0), 24, amp=12, px=820)
def _(J):
    F = _farben(); box((4.2, .14, .14), F['G'], None, bev=.02); [_panel(None, (x, 0, s*.82), .48, 1.25, F, n=2, k=6) for x in (-1.95, -1.4, 1.4, 1.95) for s in (-1, 1)]; [cyl(.23, .9, F['W'], None, (x, -.25, 0), (0, rad(90), 0)) for x in (-.45, .5)]; [cyl(.22, .7, F['W'], None, (x, -.6, 0), (rad(90), 0, 0)) for x in (-.15, .62)]; cyl(.2, .8, F['W'], None, (.1, -.25, .5)); cyl(.16, .5, F['G'], None, (.1, -.25, -.45)); [box((.75, .04, .32), F['W'], None, (x, .2, z), bev=.01) for x in (-.8, .8) for z in (-.3, .3)]; torus(.23, .03, F['O'], None, (0, -.25, 0), (0, rad(90), 0)); sph(.14, F['B'], None, (-.15, -.98, 0), (1, .5, 1))
@M('satellit', (4.4, 2.4, 0, .05), 14, amp=18)
def _(J): F = _farben(); box((.8, .7, 1.0), F['go'], None, bev=.06); [(_panel(None, (s*1.42, 0, 0), 1.5, .78, F, n=4, k=2), cyl(.03, .4, F['G'], None, (s*.55, 0, 0), (0, rad(90), 0))) for s in (-1, 1)]; _dish(None, (0, -.2, .5), .5, F, (rad(28), 0, 0)); cyl(.12, .2, F['D'], None, (0, -.4, -.2), (rad(90), 0, 0)); cyl(.09, .02, F['B'], None, (0, -.51, -.2), (rad(90), 0, 0))
@M('sputnik', (3.0, 2.8, .35, 0), 0, amp=16)
def _(J): F = _farben(); s_ = mat('dfe4f0', .08, metal=.9, coat=1); sph(.62, s_, None, (-.35, 0, 0), seg=72); torus(.625, .018, F['D'], None, (-.35, 0, 0), (0, rad(90), 0)); [tube([(-.1, y*.4, z*.35), (.6, y*.75, z*.7), (1.55, y*1.2, z*1.15)], .022, F['G']) for y, z in ((-.7, .9), (-.7, -.9), (.7, .7), (.7, -.7))]
@M('hubble', (4.0, 2.8, 0, 0), 10, amp=14, px=640)
def _(J): F = _farben(); e = empty(None); e.rotation_euler = (0, rad(-22), 0); s_ = mat('ccd2e2', .2, metal=.7, bump=.25, bscale=16); cyl(.52, 1.3, s_, e, (-.5, 0, 0), (0, rad(90), 0)); cyl(.42, 1.0, s_, e, (.6, 0, 0), (0, rad(90), 0)); torus(.43, .04, F['O'], e, (1.1, 0, 0), (0, rad(90), 0)); cyl(.38, .02, F['K'], e, (1.105, 0, 0), (0, rad(90), 0), bev=0); o = cyl(.44, .05, F['G'], e, (1.32, 0, .46), (0, rad(38), 0)); [_panel(e, (-.05, -.0, s*.98), 1.15, .72, F, n=3, k=2) for s in (-1, 1)]; [cyl(.03, .5, F['G'], e, (-.05, 0, s*.55)) for s in (-1, 1)]
@M('webb', (3.8, 3.3, 0, .1), 14, amp=14, px=640)
def _(J):     # James-Webb-Teleskop
    F = _farben(); gm = mat('ffb52a', .22, metal=.45, coat=1, emit=.12); e = empty(None, (0, .1, .45)); e.rotation_euler = (rad(-6), 0, rad(-14))
    for q in range(-2, 3):
        for r_ in range(-2, 3):
            if abs(q+r_) > 2 or (q, r_) == (0, 0): continue
            x = .36*1.5*q*.62*1.02; z = .36*math.sqrt(3)*(r_+q/2)*.62*1.02; o = cyl(.215, .06, gm, e, (x, 0, z), (rad(90), rad(30), 0), bev=.015, v=6); o.data.polygons.foreach_set('use_smooth', [False]*len(o.data.polygons))
    [tube([(cs(a)*.95, -.05, sn(a)*.95), (cs(a)*.5, -.75, sn(a)*.5), (0, -1.15, 0)], .022, F['K'], e) for a in (1.57, 3.8, 5.6)]; cyl(.12, .08, F['K'], e, (0, -1.15, 0), (rad(90), 0, 0))
    for i in range(5): o = outline([(-1.75+.07*i, 0), (-.9, .78-.05*i), (.9, .78-.05*i), (1.75-.07*i, 0), (.9, -.78+.05*i), (-.9, -.78+.05*i)], .025, mat(('c79ad8', 'd4a6dc', 'dcb4e0', 'e6c6e6', 'f0d8ee')[i], .2, metal=.5, coat=.6), None, (0, 0, -.95+.075*i), .008); o.rotation_euler = (rad(8), 0, 0)
    box((.4, .4, .3), F['D'], None, (0, .1, -.62), bev=.03)
@M('voyager', (4.2, 3.0, .1, .1), 14, amp=18, px=640)
def _(J): F = _farben(); cyl(.42, .3, F['D'], None, (0, 0, -.1), v=10); _dish(None, (0, 0, .1), .95, F, (rad(18), 0, 0)); cyl(.17, .03, mat('ffc02e', .1, metal=.9, coat=1), None, (0, -.44, -.1), (rad(90), 0, 0)); tube([(.3, 0, -.1), (1.1, 0, -.35), (1.95, 0, -.6)], .03, F['G']); [cyl(.11, .32, F['D'], None, (1.2+.32*i, 0, -.40-.09*i), (0, rad(107), 0)) for i in range(3)]; tube([(-.3, 0, -.1), (-1.0, 0, -.3), (-1.7, 0, -.5)], .03, F['G']); box((.34, .3, .26), F['go'], None, (-1.7, 0, -.55), bev=.03); [tube([(0, 0, -.2), (s*.6, .1, -.7), (s*1.2, .1, -1.1)], .012, F['G']) for s in (-1, 1)]
@M('marsrover', (3.4, 2.9, .05, .1), 12, amp=14, px=640)
def _(J):
    F = _farben(); box((1.5, .9, .36), F['W'], None, (0, 0, -.1), bev=.07); box((1.3, .8, .06), F['S'], None, (0, 0, .11), bev=.02); [(cyl(.29, .24, F['K'], None, (x, y, -.82), (rad(90), 0, 0), bev=.06), [box((.05, .26, .05), F['G'], None, (x+.28*cs(a), y, -.82+.28*sn(a)), (0, -a, 0), bev=.01) for a in [i*math.pi/6 for i in range(12)]], cyl(.1, .27, F['G'], None, (x, y, -.82), (rad(90), 0, 0))) for x in (-.95, 0, .95) for y in (-.62, .62)]; [(tube([(-.95, y*.95, -.82), (-.5, y*.9, -.35), (.0, y*.85, -.35), (.5, y*.9, -.4), (.95, y*.95, -.82)], .045, F['G'])) for y in (-.62, .62)]
    cyl(.05, .85, F['G'], None, (.5, -.1, .5)); H_ = empty(None, (.5, -.1, 1.0)); box((.52, .28, .28), F['W'], H_, bev=.08); [(sph(.1, F['K'], H_, (s*.12, -.13, .0), (1, .6, 1)), sph(.035, mat('ffffff', .2, emit=1), H_, (s*.12-.03, -.19, .04))) for s in (-1, 1)]; tube([(-.7, -.4, 0), (-1.05, -.75, .35), (-1.2, -.95, -.05)], .05, F['G']); cyl(.12, .16, F['D'], None, (-1.2, -.95, -.12)); box((.35, .3, .3), F['D'], None, (-.8, .1, .22), bev=.04)
    def an(u): H_.rotation_euler = (rad(4*sn(4*math.pi*u)), 0, rad(26*sn(2*math.pi*u)))
    return an
@M('marsheli', (3.6, 2.4, 0, 0), 10, anim='still_an', px=560, step=1)
def _(J):
    F = _farben(); box((.42, .42, .36), F['go'], None, (0, 0, -.2), bev=.05); cyl(.03, .9, F['G'], None, (0, 0, .4)); _panel(None, (0, 0, .86), .4, .3, F, (rad(90), 0, 0), 2, 1); sph(.09, F['K'], None, (0, -.22, -.2)); _leg4(lambda a: tube([(cs(a)*.15, sn(a)*.15, -.1), (cs(a)*.6, sn(a)*.6, -.55), (cs(a)*.85, sn(a)*.85, -1.0)], .022, F['G'])); RO = [empty(None, (0, 0, z)) for z in (.32, .54)]; [box((1.6, .16, .025), F['W'], e, (s*.82, 0, 0), (rad(10*s), 0, 0), bev=.01) for e in RO for s in (-1, 1)]
    def an(u): RO[0].rotation_euler.z = 2*math.pi*u*7+.3; RO[1].rotation_euler.z = -2*math.pi*u*7
    return an
@M('mondauto', (3.8, 2.6, 0, .1), 12, amp=14, px=640)
def _(J): F = _farben(); box((2.0, .9, .1), F['G'], None, (0, 0, -.35), bev=.03); [(cyl(.36, .22, mat('9aa0b4', .5, metal=.4, bump=.8, bscale=30), None, (x, y, -.65), (rad(90), 0, 0), bev=.05), cyl(.12, .25, F['O'], None, (x, y, -.65), (rad(90), 0, 0)), torus(.42, .05, F['O'], None, (x, y, -.60), (rad(90), 0, 0), (1, 1, .6)).scale) for x in (-1.0, 1.0) for y in (-.62, .62)]; [(box((.42, .36, .08), F['W'], None, (-.15, y, -.15), bev=.03), box((.08, .36, .5), F['W'], None, (-.38, y, .1), (0, rad(-12), 0), bev=.03)) for y in (-.24, .24)]; cyl(.03, .7, F['G'], None, (.6, 0, 0)); _dish(None, (1.05, .1, .55), .42, F, (0, rad(35), 0)); cyl(.025, .9, F['G'], None, (1.05, .1, .1)); box((.5, .7, .35), F['go'], None, (-.8, 0, -.12), bev=.04)
@M('parabolantenne', (2.8, 3.2, 0, .1), 6, amp=16, px=640)
def _(J): F = _farben(); cone(.62, .34, .9, F['W'], None, (0, 0, -.95)); cyl(.7, .12, F['G'], None, (0, 0, -1.4)); box((.5, .4, .4), F['G'], None, (0, 0, -.42), bev=.05); _dish(None, (0, -.05, -.15), 1.25, F, (rad(42), 0, rad(-12)))
@M('startrampe', (3.0, 5.8, 0, 0), 6, amp=6, px=900)
def _(J): F = _farben(); r_ = mat('d8543a', .45, coat=.3); [cyl(.07, 4.6, r_, None, (x, y, .0), bev=0) for x in (-.4, .4) for y in (-.4, .4)]; [tube([(-.4, y, z), (0, y, z+.38), (.4, y, z+.76)], .035, r_) for z in [-2.2+.78*i for i in range(6)] for y in (-.4, .4)]; [box((.95, .95, .06), r_, None, (0, 0, -2.2+.78*i), bev=.01) for i in range(6)]; [box((.8, .14, .14), F['G'], None, (.78, 0, z), bev=.02) for z in (-1, .2, 1.4)]; box((2.8, 1.4, .3), F['G'], None, (0, 0, -2.45), bev=.05); tube([(0, 0, 2.3), (0, 0, 2.5), (0, 0, 2.65)], .03, F['G'])
@M('flagge_mond', (2.4, 2.6, .2, 0), 0, amp=8)
def _(J): F = _farben(); cyl(.03, 2.3, F['G'], None, (-.75, 0, 0)); outline([(-.72, 1.05), (.1, 1.0), (1.0, 1.06), (.98, .1), (.15, .04), (-.72, .1)], .05, F['W'], None, (0, 0, 0), .015); text('astroox', .30, mat('ff7a26', .4), None, (.14, -.05, .56), .012); sph(.05, F['O'], None, (-.75, 0, 1.17))
@M('flamme', (1.3, 2.5, 0, -1.0), 0, anim='still_an', px=420)
def _(J): return _flick(_flame(None, (0, 0, 0), .45, 2.1))
@M('raumhelm', (1.7, 1.7, 0, .05), 0, amp=18)
def _(J): capmesh(.70, lambda v: v.y < -.10 and (v.x/.52)**2+((v.z-.01)/.46)**2 < 1 or v.z < -.60, mat('f4f1ea', .25, coat=.8), None, (0, 0, 0)); torus(.51, .07, mat('3f6fd8', .35, coat=.6), None, (0, -.43, .01), (rad(90), 0, 0), (1.03, .92, 1)); sph(.56, mat('ffa826', .08, metal=.55, coat=1), None, (0, -.05, .01), (1, 1, .92)); [cyl(.13, .1, mat('aab0c4', .35, metal=.4), None, (s*.70, 0, 0), (0, rad(90), 0)) for s in (-1, 1)]
