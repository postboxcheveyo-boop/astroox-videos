"""Requisiten fuer Raumfahrt-Geschichten und fremde Orte (22.12.2026)"""
@M('filter_eckig', (2.2, 2.0, 0, 0), 14, amp=20)
def _(J): box((1.35, 1.35, 1.0), _c('dfe3ee', .4, .5), bev=.06); box((1.05, .04, .72), _c('4ec3b0', .7, .1, bump=.8, bscale=30), None, (0, -.68, 0), bev=.02); [box((1.38, 1.38, .08), _c('8d93a8', .4), None, (0, 0, z), bev=.02) for z in (-.42, .42)]; cyl(.2, .06, _c('ff7a26'), None, (0, 0, .52))
@M('filter_rund', (2.2, 2.0, 0, 0), 14, amp=20)
def _(J): cyl(.66, 1.0, _c('dfe3ee', .4, .5), None, bev=.05); [torus(.66, .05, _c('8d93a8', .4), None, (0, 0, z)) for z in (-.4, .4)]; cyl(.5, .04, _c('4ec3b0', .7, .1, bump=.8, bscale=30), None, (0, 0, .5)); cyl(.2, .06, _c('ff7a26'), None, (0, 0, .54))
@M('anschluss_rund', (2.4, 2.4, 0, 0), 6, amp=12)
def _(J): box((2.0, .22, 2.0), _c('8d93a8', .5, .3, bump=.2, bscale=8), bev=.08); torus(.72, .12, _c('c9cedb', .25, .8, metal=.5), None, (0, -.12, 0), (rad(90), 0, 0)); cyl(.66, .1, _c('14161f', .8, 0), None, (0, -.09, 0), (rad(90), 0, 0)); [cyl(.07, .06, _c('c9cedb', metal=.7), None, (x, -.13, z), (rad(90), 0, 0)) for x in (-.8, .8) for z in (-.8, .8)]
@M('socke', (1.8, 2.2, 0, 0), 0, amp=20)
def _(J): W_ = _c('f4f1ea', .85, .05, bump=.7, bscale=30); tube([(-.25, 0, .8), (-.25, 0, .1), (-.2, 0, -.45), (.15, 0, -.62), (.55, 0, -.62)], .27, W_); tube([(-.25, 0, .82), (-.25, 0, .5)], .295, _c('e8453f', .85, .05, bump=.6, bscale=30)); sph(.275, _c('e8453f', .85, .05), None, (.6, 0, -.62))
@M('plastiksack', (1.9, 2.5, 0, .05), 0, amp=20)
def _(J): m_ = mat('d8ecff', .12, coat=1, alpha=.62); o = sph(.72, m_, None, (0, 0, -.2), (1, .55, 1.15)); _noisy(o, .10, 2.4, 5); [tube([(s*.18, 0, .55), (s*.38, 0, .85), (s*.30, 0, 1.0), (s*.12, 0, .8)], .045, m_) for s in (-1, 1)]
@M('handbuch', (1.9, 2.2, 0, 0), 0, amp=18)
def _(J): box((1.3, .16, 1.75), _c('f4f1ea', .6, .2), bev=.03); box((1.36, .05, 1.8), _c('2f5fb8', .5, .3), None, (0, -.09, 0), bev=.03); box((.9, .02, .34), _c('fffaf0', .6, .1), None, (0, -.12, .42), bev=.02); [box((.7-.2*(i % 2), .02, .05), _c('9db8e8', .6, 0), None, (0, -.12, -.05-.15*i), bev=0) for i in range(4)]; [torus(.08, .02, _c('c9cedb', metal=.7), None, (-.64, 0, z), (rad(90), 0, 0)) for z in (-.6, 0, .6)]
@M('notfilter', (2.6, 2.2, 0, 0), 14, amp=18)
def _(J): box((1.2, 1.2, .9), _c('dfe3ee', .4, .5), None, (-.35, 0, 0), bev=.06); [box((1.24, 1.24, .16), _c('aab0c4', .25, .7), None, (-.35, 0, z), (0, rad(4*k), 0), bev=.02) for k, z in ((1, .2), (-1, -.22))]; box((.05, 1.24, .92), _c('aab0c4', .25, .7), None, (-.55, 0, 0), bev=.01); tube([(.2, -.1, .1), (.6, -.2, .3), (.95, -.1, -.1), (1.1, 0, -.6)], .15, _c('5b6178', .5, bump=.9, bscale=30)); box((.5, .5, .5), mat('d8ecff', .12, coat=1, alpha=.7), None, (.2, -.1, .1), bev=.1)
@M('venera', (2.6, 3.3, 0, .12), 6, amp=16)
def _(J):     # sowjetische Venus-Landesonde
    F = _farben(); torus(.78, .17, F['G'], None, (0, 0, -1.05)); [tube([(cs(a)*.5, sn(a)*.5, -.35), (cs(a)*.75, sn(a)*.75, -.95)], .035, F['G']) for a in [i*math.pi/4 for i in range(8)]]; sph(.62, _c('d8d2bf', .35, .6, metal=.2), None, (0, 0, -.1), seg=64); torus(.63, .05, F['D'], None, (0, 0, -.1)); cyl(.72, .08, F['G'], None, (0, 0, .62)); cyl(.3, .55, _c('d8d2bf', .35, .6), None, (0, 0, .8)); cyl(.12, .4, F['D'], None, (0, 0, 1.2)); [(cyl(.12, .16, F['D'], None, (s*.38, -.50, -.02), (rad(90), 0, rad(-s*36))), cyl(.08, .02, F['B'], None, (s*.43, -.58, -.02), (rad(90), 0, rad(-s*36)))) for s in (-1, 1)]; [tube([(cs(a)*.3, sn(a)*.3, .9), (cs(a)*.5, sn(a)*.5, 1.15), (cs(a)*.42, sn(a)*.42, 1.4)], .015, F['G']) for a in (0, 2.1, 4.2)]
@M('philae', (3.0, 2.6, 0, .05), 8, amp=16)
def _(J):     # kleiner Kometen-Lander
    F = _farben(); o = cyl(.62, .72, F['S'], None, (0, 0, .1), (0, 0, rad(22)), bev=.03, v=6); o.data.polygons.foreach_set('use_smooth', [False]*len(o.data.polygons)); cyl(.64, .06, F['W'], None, (0, 0, .48), (0, 0, rad(22)), v=6); cyl(.12, .5, F['G'], None, (0, 0, -.4)); [(tube([(0, 0, -.45), (cs(a)*.7, sn(a)*.7, -.55), (cs(a)*1.15, sn(a)*1.15, -.95)], .04, F['G']), cyl(.17, .08, F['go'], None, (cs(a)*1.17, sn(a)*1.17, -1.0))) for a in (-.6, 1.5, 3.6)]; [tube([(x, 0, .5), (x*1.3, 0, .85), (x*1.5, 0, 1.15)], .014, F['G']) for x in (-.3, .3)]; box((.24, .1, .2), F['K'], None, (0, -.58, .2), bev=.03)
@M('rosetta', (6.2, 2.2, 0, 0), 12, amp=16, px=780)
def _(J): F = _farben(); box((.8, .75, .9), F['go'], None, bev=.05); [_panel(None, (s*1.75, 0, 0), 2.2, .56, F, n=6, k=2) for s in (-1, 1)]; _dish(None, (0, -.4, .1), .5, F, (rad(80), 0, 0)); [cyl(.08, .2, F['K'], None, (s*.2, -.4, -.35), (rad(90), 0, 0)) for s in (-1, 1)]
@M('woschod', (3.1, 3.4, .2, .15), 6, amp=16)
def _(J):     # runde Kapsel mit aufblasbarer Schleuse
    F = _farben(); g_ = _c('8f9a86', .45, .4, bump=.3); sph(.78, g_, None, (-.15, 0, 0), seg=64); cone(.5, .72, .5, _c('6a6f66', .5, .3), None, (-.15, 0, -.85)); cyl(.3, .06, F['D'], None, (-.15, -.74, .1), (rad(84), 0, 0)); cyl(.2, .04, F['B'], None, (-.15, -.79, .1), (rad(84), 0, 0)); [torus(.32, .13, _c('f4f1ea', .7, .1, bump=.4), None, (.42+.17*i, 0, .52+.17*i), (0, rad(45), 0)) for i in range(5)]; torus(.34, .06, _c('ff7a26'), None, (1.22, 0, 1.32), (0, rad(45), 0)); [tube([(-.4, .2, .7), (-.7, .3, 1.1), (-.95, .3, 1.4)], .018, F['G'])]
@M('kapsel_verkohlt', (2.2, 2.2, 0, 0), 6, amp=14)
def _(J): _noisy(sph(.85, _c('4a4240', .8, .1, bump=.9, bscale=10), None, seg=64), .05, 2, 4); cyl(.3, .08, _c('8d8a80', .5), None, (0, -.80, .12), (rad(82), 0, 0)); cyl(.2, .04, _c('1c1e2c', .2, 1), None, (0, -.86, .12), (rad(82), 0, 0)); cyl(.26, .06, _c('c9a24a', .5), None, (.45, -.52, .5), (rad(60), 0, rad(35)))
@M('fallschirm', (2.8, 2.8, 0, .1), 0, amp=12)
def _(J):
    for i in range(12):
        a0 = 2*math.pi*i/12; v = []
        for j in range(9):
            ph = j/8*math.pi*.52
            for k in range(5): a = a0+2*math.pi/12*k/4; b_ = 1+.05*sn(math.pi*k/4)*(j/8); v.append((1.2*sn(ph)*cs(a)*b_, 1.2*sn(ph)*sn(a)*b_, .95*cs(ph)+.25))
        me = bpy.data.meshes.new('p'); me.from_pydata(v, [], [(j*5+k, j*5+k+1, (j+1)*5+k+1, (j+1)*5+k) for j in range(8) for k in range(4)]); o = bpy.data.objects.new('p', me); C.objects.link(o); fin(o, _c('ff7a26' if i % 2 else 'fff6e8', .55), None); q = o.modifiers.new('s', 'SOLIDIFY'); q.thickness = .03
    [tube([(1.18*cs(a), 1.18*sn(a), .22), (.6*cs(a), .6*sn(a), -.45), (0, 0, -1.15)], .010, _c('f4f1ea')) for a in [i*math.pi/4 for i in range(8)]]
@M('strommast', (2.2, 3.6, 0, 0), 4, amp=10, yaw=-24, px=600)
def _(J): g_ = _c('9aa0b4', .4, .4, metal=.4); [tube([(x*.5, y*.5, -1.6), (x*.2, y*.2, .3), (x*.05, y*.05, 1.55)], .035, g_) for x in (-1, 1) for y in (-1, 1)]; [tube([(-w_, 0, z), (0, 0, z+.12), (w_, 0, z)], .04, g_) for w_, z in ((.85, .55), (.65, 1.0))]; [(cyl(.05, .2, _c('ff7a26'), None, (s*w_, 0, z-.12))) for s in (-1, 1) for w_, z in ((.83, .55), (.63, 1.0))]; [tube([(-a_, -a_, z), (a_, -a_, z+.3)], .022, g_) for a_, z in ((.45, -1.4), (.36, -1.0), (.29, -.6), (.22, -.2))]
@M('taschentuch', (2.0, 1.8, 0, 0), 16, amp=20)
def _(J): box((1.4, .8, .6), _c('5fc8e8', .5, .3), None, (0, 0, -.3), bev=.06); box((.7, .3, .03), _c('2f8fb0', .6), None, (0, 0, .02), bev=.01); o = cone(.38, .05, .75, _c('ffffff', .9, .02, bump=.4, bscale=4), None, (0, 0, .35)); _noisy(o, .15, 3, 3)
@M('wasserkugel', (1.8, 1.8, 0, 0), 0, anim='still_an')
def _(J):     # schwebende Wasserkugel (Traenen, Trinken im All)
    o = sph(.7, mat('6fc4ff', .02, coat=1, alpha=.72, emit=.10), None, seg=80); sph(.13, _c('ffffff', emit=.7), None, (-.26, -.58, .30), (1, .4, .7)); sph(.06, _c('ffffff', emit=.7), None, (.28, -.62, -.2), (1, .4, .8))
    def an(u): w = 2*math.pi*u; o.scale = (1+.06*sn(2*w), 1, 1-.06*sn(2*w)); o.rotation_euler.y = rad(20*sn(w))
    return an
@M('eisen_tropfen', (2.2, 2.0, 0, 0), 4, anim='still_an')
def _(J):     # schmelzender Eisenblock
    box((1.1, .9, .7), _c('6a6f80', .35, .6, metal=.5), None, (0, 0, .3), bev=.12); G_ = mat('ff5a08', .3, coat=.5, emit=.7); sph(.85, G_, None, (0, 0, -.62), (1, .75, .22)); T_ = [sph(.13, G_, None) for _ in range(4)]; [tube([(x, -.42, .1), (x, -.48, -.2), (x*1.05, -.45, -.5)], .09, G_) for x in (-.35, .05, .4)]
    def an(u): [setattr(o, 'location', (-.4+.27*i, -.5, .1-.75*((u*2+i*.27) % 1)**2)) for i, o in enumerate(T_)]
    return an
@M('boden_venus', (3.95, 2.1, 0, -.22), 16, anim='still', px=1000)
def _(J): _boden('d8a04a', '8a4a22', 13, 0, .05); [box((.5+.12*(i % 3), .42, .07), _c('b87c34', .9, .03, bump=.4), None, (-1.1+.44*(i % 6), -.7+.6*(i//6), .05), (rad(3), rad(-3+2*(i % 3)), rad(17*i)), bev=.03) for i in range(16)]
@M('boden_komet', (3.95, 2.3, 0, -.12), 16, anim='still', px=1000)
def _(J): _boden('5b5866', '34323e', 17, 5, .30); [_fels(.2+.07*i, '4c4956', None, (x, y, .12), 30+i) for i, (x, y) in enumerate(((-1.2, .5), (1.15, .6), (1.3, -.3), (-1.0, -.6)))]
@M('boden_schnee', (3.95, 2.9, 0, .15), 14, anim='still', px=1000)
def _(J):
    _boden('f2f7ff', '8fa6c8', 19, 0, .10)
    for x, y, s_ in ((-1.25, .55, 1.0), (-.85, .95, .8), (1.2, .6, 1.1), (.75, 1.0, .8), (1.45, .1, .7)):
        e = empty(None, (x, y, 0)); e.scale = (s_,)*3; cyl(.05, .25, _c('6a4a34'), e, (0, 0, .1)); [(cone(r_, .02, .42, _c('2f7a55', .8, .05), e, (0, 0, z)), cone(r_*.72, .0, .26, _c('ffffff', .8, .05), e, (0, 0, z+.12))) for r_, z in ((.32, .36), (.25, .60), (.17, .82))]
