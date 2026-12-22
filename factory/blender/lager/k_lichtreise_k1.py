"""Lichtreise Teil k1 (22.12.2026): Tor am Rand des Universums, Startdorf bei Nacht, Wegweiser im All, Reisegepaeck, Startampel, Bus, Flughafen, Abreisskalender, Gedankenwolke."""
def _k(h, r=.4, c=.5, **k): return mat(h, r, coat=c, **k)
@M('weltraumtor', (4.6, 5.3, 0, .17), 4, anim='still_an', frames=40, px=1000, step=2)
def _(J):
    """frame 0 = zu, 39 = weit offen; dahinter Licht"""
    St, Go, Do, Dk = _k('4b3f86', .55, .3, bump=.25, bscale=5), _k('ffc02e', .2, .9, metal=.25, emit=.12), _k('7a3fd0', .3, .8), _k('2a2058', .5)
    li = mat('d9c4ff', .3, emit=3.2); outline([(-1.25, -1.75), (1.25, -1.75)]+[(1.25*cs(a), .55+1.25*sn(a)) for a in [math.pi*i/24 for i in range(25)]], .04, li, None, (0, .34, 0), .0)
    for s in (-1, 1):
        box((.62, .8, 2.55), St, None, (s*1.62, 0, -.55), bev=.07); box((.80, .95, .26), Go, None, (s*1.62, 0, -1.86), bev=.06); box((.76, .92, .18), Go, None, (s*1.62, 0, .74), bev=.05); [box((.08, .06, 2.0), Dk, None, (s*1.62+q, -.41, -.58), bev=.02) for q in (-.16, .16)]; sph(.19, mat('8ff0ff', .1, coat=1, emit=1.3), None, (s*1.62, -.50, 1.0))
    n = 11      # Bogen aus Steinen
    for i in range(n):
        a = math.pi*(i+.5)/n; box((.46, .80, .60), Go if i == n//2 else St, None, (1.58*cs(a), 0, .74+1.58*sn(a)), (0, math.pi/2-a, 0), bev=.06)
    outline([(.26*(1 if i % 2 == 0 else .45)*sn(i*math.pi/5), .26*(1 if i % 2 == 0 else .45)*cs(i*math.pi/5)) for i in range(10)], .10, mat('fff3c0', .2, emit=1.2), None, (0, -.46, 2.33), .02)
    box((4.2, 1.3, .18), St, None, (0, -.15, -2.06), bev=.06); box((3.4, 1.7, .14), Dk, None, (0, -.3, -2.2), bev=.05); T = []
    for s in (-1, 1):
        e = empty(None, (s*1.27, .02, 0)); T.append(e); q = [(0, -1.78), (-s*1.25, -1.78), (-s*1.25, .55+1.25)]+[(-s*(1.27-1.25*cs(b)), .55+1.25*sn(b)) for b in [math.pi/2*(1-i/16) for i in range(1, 17)]]
        outline(q if s < 0 else q[::-1], .16, Do, e, (0, 0, 0), .03); [box((1.12, .08, .10), Go, e, (-s*.62, -.12, z), bev=.03) for z in (-1.45, -.35, .62)]; [sph(.055, Go, e, (-s*(.18+.29*j), -.17, z)) for z in (-1.45, -.35, .62) for j in range(4)]; torus(.13, .032, Go, e, (-s*1.08, -.20, -.55), (rad(90), 0, 0))
    def an(u): k = u*40/39; k = k*k*(3-2*k); T[0].rotation_euler.z = -rad(74*k); T[1].rotation_euler.z = rad(74*k)
    return an
def _haus(x, y, s, wand, dach, yaw=0, z=0, kamin=True):
    e = empty(None, (x, y, z), ); e.rotation_euler.z = rad(yaw); e.scale = (s, s, s); W_, D_, F_ = _k(wand, .7, .1), _k(dach, .6, .2), mat('ffd27a', .4, emit=2.6); box((1.2, 1.0, .9), W_, e, (0, 0, .45), bev=.04)
    outline([(-.76, .82), (.76, .82), (0, 1.56)], 1.16, D_, e, (0, 0, 0), .05); kamin and box((.16, .2, .5), D_, e, (.36, .1, 1.35), bev=.03); box((.26, .06, .5), _k('5a3424'), e, (0, -.51, .27), bev=.02)
    for a in (-.37, .37): box((.25, .05, .27), F_, e, (a, -.51, .55), bev=.02); [box(q, W_, e, (a, -.54, .55), bev=.0) for q in ((.03, .03, .27), (.25, .03, .03))]
    cyl(.12, .05, F_, e, (0, -.60, 1.10), (rad(90), 0, 0), bev=.01); return e
@M('startdorf', (12.4, 4.7, 0, .70), 7, anim='still', px=2400)
def _(J):
    """Dorf bei Nacht, fuellt die ganze Breite (quer): P.p('startdorf', 540, y, .85, sh=0)"""
    G, G2, We, Ta, St = _k('234a5c', .95, .02, bump=.3, bscale=3), _k('1b3a52', .95, .02, bump=.3, bscale=4), _k('5a6a92', .8, .05), _k('1f5a58', .8, .1, bump=.3, bscale=8), _k('5a3424', .7)
    sph(14, G, None, (0, 2, -14.0), (1.15, 1, 1), seg=160); sph(9, G2, None, (-7.5, 11, -9.9), (1, .5, 1.15), seg=96); sph(9, G2, None, (7.6, 12, -9.8), (1.1, .5, 1.12), seg=96)
    zb = lambda x, y=-1.6: 0      # Hoehe des Huegels an (x, y)
    def h(x, y): q = 1-(x/(14*1.15))**2-((y-2)/14)**2; return -14.0+14*max(0, q)**.5
    for x, y, s, w_, d, r in ((-4.7, -.4, .92, 'f2d9b0', 'b8433a', 14), (-3.0, .9, .74, 'c9d6ee', '7a4a9a', -12), (-5.9, 1.2, .7, 'efc8a8', '3f7f8a', 20), (3.9, .5, .84, 'f6e3c0', 'c65a34', -16), (5.5, -.2, .95, 'd5dcf2', 'a83a55', -10)): _haus(x, y, s, w_, d, r, h(x, y)-.05)
    e = empty(None, (2.5, 1.7, h(2.5, 1.7)-.05)); box((.62, .62, 1.7), _k('dfe3f5', .7, .1), e, (0, 0, .85), bev=.03); cone(.56, .02, 1.15, _k('8a3a4e', .5), e, (0, 0, 2.25), (0, 0, rad(45))); cyl(.17, .05, mat('ffe6a0', .4, emit=2.2), e, (0, -.33, 1.35), (rad(90), 0, 0), bev=.01); box((1.1, 1.3, .7), _k('dfe3f5', .7, .1), e, (.7, .1, .35), bev=.03); outline([(-.2, .66), (1.42, .66), (1.42, .72), (.7, 1.22), (-.2, .9)][::1], 1.3, _k('8a3a4e', .5), e, (0, .1, 0), .03)
    for x, y, s in ((-2.05, .1, .8), (-3.85, 1.9, 1.0), (-1.7, 1.9, .72), (1.75, .5, .62), (3.0, -.5, .55), (4.75, 1.6, 1.05), (-5.65, -.9, .6), (6.1, 1.4, .9), (-6.1, .2, .85)):
        e = empty(None, (x, y, h(x, y)-.05)); e.scale = (s, s, s); cyl(.08, .4, St, e, (0, 0, .2)); [cone(.46-.10*i, .04, .72, Ta, e, (0, 0, .62+.40*i), bev=.03) for i in range(3)]
    for i in range(13): x = -1.5+.25*i; o = box((.10, .06, .34), We, None, (x, -1.5, h(x, -1.5)+.12), bev=.03)
    [box((3.1, .04, .06), We, None, (0, -1.47, h(0, -1.5)+q), bev=.02) for q in (.10, .22)]
    for x in (-1.75, 1.75): cyl(.03, .8, St, None, (x, -1.2, h(x, -1.2)+.4)); sph(.11, mat('ffe0a0', .3, emit=4), None, (x, -1.2, h(x, -1.2)+.86))
@M('wegweiser', (5.1, 4.5, 0, .1), 4, anim='sway', amp=9, px=860)
def _(J):
    Ho, Me = _k('a86a3c', .6, .2, bump=.25, bscale=6), _k('c9cedb', .25, .8, metal=.6); cyl(.10, 3.9, Ho, None, (0, 0, -.05)); sph(.17, _k('ffc531', .2, .9, emit=.2), None, (0, 0, 1.98)); cone(.45, .1, .22, Me, None, (0, 0, -2.0))
    for i, (tx, f, s, w_, r) in enumerate((('MOND', 'e8e4f4', 1, 1.55, 3), ('NEPTUN', '3f8cff', -1, 1.85, -4), ('PROXIMA', 'ff5a4a', 1, 2.0, -3), ('ANDROMEDA', '9a6bff', -1, 2.3, 4))):
        z = 1.45-.78*i; e = empty(None, (0, -.14, z)); e.rotation_euler.y = rad(r); x0, x1 = -s*.55, s*(w_-.35); P_ = [(x0, -.27), (x1, -.27), (x1+s*.34, 0), (x1, .27), (x0, .27)]; outline(P_ if s > 0 else P_[::-1], .14, _k(f, .35, .7), e, (0, 0, 0), .05); text(tx, .34, _k('2a1a4a' if i == 0 else 'ffffff', .5, .1), e, ((x0+x1)/2, -.085, 0), .012, bevel=.004); [cyl(.045, .05, Me, e, (q, -.09, 0), (rad(90), 0, 0), bev=.01) for q in (s*0.0-s*.42,)]
@M('koffer_offen', (3.2, 3.0, 0, .15), 14, anim='sway', amp=10)
def _(J):
    B, R, G, I = _k('a35a2a', .45, .5), _k('5a2f1c', .5, .4), _k('ffb728', .25, .8, metal=.4), _k('e8b46a', .8, .05); box((2.4, 1.3, .62), B, None, (0, 0, -.7), bev=.12); box((2.2, 1.1, .1), I, None, (0, 0, -.38), bev=.03); e = empty(None, (0, .65, -.4)); e.rotation_euler.x = rad(-14); box((2.4, .34, 1.35), B, e, (0, .1, .7), bev=.12); box((2.16, .06, 1.12), I, e, (0, -.08, .7), bev=.03); [box((.18, .36, 1.38), R, e, (x, .1, .7), bev=.03) for x in (-.75, .75)]; [box((.18, 1.32, .66), R, None, (x, 0, -.7), bev=.03) for x in (-.75, .75)]; [box((.2, .08, .16), G, None, (x, -.68, -.48), bev=.02) for x in (-.75, .75)]; tube([(-.3, -.72, -.7), (-.26, -.92, -.62), (.26, -.92, -.62), (.3, -.72, -.7)], .06, R)
    sph(.30, _k('ff5a7a', .8, .05), None, (-.55, .05, -.32), (1.3, 1, .6)); sph(.28, _k('4ec3b0', .8, .05), None, (.10, .1, -.30), (1.4, 1, .6)); sph(.28, _k('ffd23e', .8, .05), None, (.68, 0, -.32), (1.2, 1, .6))
@M('zahnbuerste', (2.9, 1.7, 0, .12), 6, anim='sway', amp=24, px=460)
def _(J):
    e = empty(None); e.rotation_euler = (0, rad(-14), 0); O, W_ = _k('2fb4ff', .25, .9), _k('ffffff', .4, .4); tube([(-1.2, 0, 0), (-.3, 0, .03), (.5, 0, -.02), (1.15, 0, 0)], .10, O).parent = e; box((.62, .2, .13), O, e, (.95, 0, .0), bev=.05); [box((.10, .16, .24), W_ if i % 2 else _k('ff7a26', .4), e, (.72+.13*i, 0, .16), bev=.02) for i in range(4)]; sph(.13, W_, e, (.80, 0, .34), (1.4, 1, .7)); sph(.10, W_, e, (1.0, 0, .33), (1.3, 1, .7))
@M('teddy', (2.5, 2.9, 0, .1), 4, anim='sway', amp=20)
def _(J):
    B, H_, D = _k('b97a45', .95, .02, bump=.5, bscale=30), _k('efcf9f', .95, .02, bump=.4, bscale=30), _k('2a1a22', .2, 1); sph(.68, B, None, (0, 0, -.45), (1, .85, 1.05)); sph(.46, H_, None, (0, -.28, -.45), (1, .75, 1.05)); sph(.58, B, None, (0, -.05, .62), (1.08, .95, .95)); sph(.24, H_, None, (0, -.52, .50), (1.15, .8, .85)); sph(.075, D, None, (0, -.72, .58), (1.3, .8, .9)); tube([(-.10, -.71, .42), (0, -.735, .38), (.10, -.71, .42)], .018, D)
    for s in (-1, 1): sph(.21, B, None, (s*.47, .02, 1.08), (1, .6, 1)); sph(.13, H_, None, (s*.47, -.10, 1.08), (1, .5, 1)); sph(.07, D, None, (s*.22, -.555, .74)); sph(.02, mat('ffffff', .2, emit=1), None, (s*.22-.02, -.62, .765)); sph(.24, B, None, (s*.76, -.08, -.18), (1.35, .85, .8), (0, rad(s*36), 0)); sph(.28, B, None, (s*.45, -.28, -1.05), (.9, 1.2, 1)); sph(.17, H_, None, (s*.45, -.60, -1.05), (1, .3, 1))
    R = _k('e8453f', .4, .5); [cone(.19, .05, .30, R, None, (s*.17, -.52, .12), (0, rad(-s*90), 0)) for s in (-1, 1)]; sph(.08, R, None, (0, -.55, .12))
@M('startampel', (3.6, 1.7, 0, 0), 3, anim='still_an', frames=4, px=820)
def _(J):
    """frame 0..3 = aus, 1. rot, 2. gelb, 3. alle gruen"""
    box((3.2, .4, 1.16), _k('241c46', .35, .8), None, (0, 0, 0), bev=.16); box((3.34, .3, 1.3), _k('ff8a28', .3, .9), None, (0, .1, 0), bev=.18); L = [mat(c, .12, coat=1, emit=1) for c in ('ff3126', 'ffb31e', '35e06a')]; Of = _k('4a4270', .3, .8); G_ = []
    for i, x in enumerate((-1.02, 0, 1.02)): torus(.41, .06, _k('0f0b22', .4), None, (x, -.22, 0), (rad(90), 0, 0)); a = sph(.37, L[i], None, (x, -.18, 0), (1, .5, 1)); b = sph(.37, Of, None, (x, -.18, 0), (1, .5, 1)); G_.append((a, b))
    def an(u):
        k = int(round(u*4)); 
        for i, (a, b) in enumerate(G_): on = k == i+1; a.hide_render = not on; b.hide_render = on
    return an
@M('reisebus', (4.6, 2.5, 0, 0), 5, anim='sway', amp=7, px=760)
def _(J):
    Y, G, D, S_ = _k('ffc21e', .28, .9), mat('8fd4ff', .12, coat=1, emit=.25), _k('1f2130', .6, .1), _k('f4f1ea', .4, .6); box((3.8, 1.3, 1.35), Y, None, (0, 0, .12), bev=.18); box((3.7, 1.2, .16), S_, None, (0, 0, .82), bev=.07); box((3.84, 1.32, .13), _k('e8453f', .3, .8), None, (0, 0, -.22), bev=.04); [box((.52, .06, .46), G, None, (-1.42+.62*i, -.64, .38), bev=.06) for i in range(4)]; box((.52, .06, .94), G, None, (1.08, -.64, .14), bev=.05); box((.04, .08, .94), Y, None, (1.08, -.65, .14), bev=.01); box((.06, 1.05, .60), G, None, (1.90, 0, .33), bev=.05); box((.06, .22, .14), mat('fff3c0', .2, emit=2.4), None, (1.92, -.42, -.36), bev=.03); box((.06, .22, .14), mat('ff4a3a', .2, emit=1.2), None, (-1.92, -.42, -.36), bev=.03); box((.9, .05, .18), D, None, (-.1, -.67, -.02), bev=.03); text('BUS', .15, mat('ffd23e', .4, emit=1.6), None, (-.1, -.70, -.02), .006, bevel=0)
    for x in (-1.15, 1.2):
        for y in (-.52, .52): cyl(.34, .24, D, None, (x, y, -.62), (rad(90), 0, 0), bev=.06); cyl(.17, .26, S_, None, (x, y, -.62), (rad(90), 0, 0), bev=.03)
    H_ = _k('f0b58c', .6, .2)      # Fahrgaeste
    for i, c in enumerate(('5a3424', 'e8b04a', '2a1a22')): x = -1.42+.62*i; sph(.13, H_, None, (x, -.69, .32), (1, .4, 1)); sph(.135, _k(c, .7), None, (x, -.68, .38), (1.02, .4, .7)); [sph(.017, D, None, (x+q, -.745, .32)) for q in (-.045, .045)]
@M('flughafen', (9.4, 4.4, 0, .45), 24, anim='still', px=1700)
def _(J):
    G, A, W_, L_ = _k('4f9a55', .95, .02, bump=.25, bscale=5), _k('4a4f66', .8, .05), _k('f4f1ea', .5, .3), mat('ffe27a', .3, emit=3); box((8.8, 4.2, .5), G, None, (0, 0, -.5), bev=.2); box((8.5, 1.15, .06), A, None, (0, -.75, -.24), bev=.02); [box((.62, .10, .02), W_, None, (-3.3+1.1*i, -.75, -.20), bev=.0) for i in range(7)]; [box((.5, .07, .02), W_, None, (s*3.95, -1.10+.14*j, -.20), bev=0) for s in (-1, 1) for j in range(6)]; [sph(.055, L_, None, (-4.1+.63*i, y, -.18)) for i in range(14) for y in (-1.42, -.10)]
    cyl(.26, 1.5, W_, None, (2.4, 1.0, .45)); cone(.34, .52, .34, mat('8fd4ff', .12, coat=1, emit=.3), None, (2.4, 1.0, 1.34)); cyl(.55, .12, _k('ff7a26', .3, .8), None, (2.4, 1.0, 1.56)); cyl(.02, .5, W_, None, (2.4, 1.0, 1.85)); sph(.05, mat('ff3a2a', .3, emit=3), None, (2.4, 1.0, 2.12)); box((3.4, 1.0, .7), W_, None, (-1.0, 1.1, .08), bev=.1); box((3.2, .06, .34), mat('8fd4ff', .12, coat=1, emit=.4), None, (-1.0, .58, .14), bev=.03); outline([(-1.8, .42), (1.8, .42), (1.55, .60), (0, .78), (-1.55, .60)], 1.1, _k('ff7a26', .3, .8), None, (-1.0, 1.1, 0), .03)
@M('abreisskalender_tag', (2.5, 2.9, 0, .05), 3, anim='sway', amp=8, px=640)
def _(J): R, W_, M_ = _k('e8453f', .3, .8), _k('fffaf0', .7, .05), _k('c9cedb', .25, .7, metal=.6); box((2.1, .34, 2.5), _k('a83a34', .5), None, (0, .1, -.02), bev=.08); [box((1.96-.02*i, .06, 1.86), W_, None, (0, -.08-.04*i, -.26+.01*i), (0, rad((1, -1.4, .3)[i]), 0), bev=.015) for i in range(3)]; box((2.14, .42, .52), R, None, (0, -.04, .94), bev=.09); [torus(.13, .035, M_, None, (x, -.10, 1.22), (0, rad(90), 0)) for x in (-.6, .6)]; text('TAG', .36, _k('ffffff', .4), None, (0, -.27, .93), .012, bevel=.004)
@M('kalenderblatt_leer', (2.2, 2.2, 0, 0), 6, anim='still_an', frames=40, px=420)
def _(J):
    e = empty(None); W_ = _k('fffaf0', .75, .05); n = 28; v = [((i/n-.5)*1.7, .16*sn(j/n*5.2)+.10*sn(i/n*3+.6), (j/n-.5)*1.75) for j in range(n+1) for i in range(n+1)]; fa = [(j*(n+1)+i, j*(n+1)+i+1, (j+1)*(n+1)+i+1, (j+1)*(n+1)+i) for j in range(n) for i in range(n)]; me = bpy.data.meshes.new('b'); me.from_pydata(v, [], fa); o = bpy.data.objects.new('b', me); C.objects.link(o); fin(o, W_, e); q = o.modifiers.new('s', 'SOLIDIFY'); q.thickness = .02
    def an(u): e.rotation_euler = (rad(28*sn(6.283*u)), rad(16*cs(6.283*u)), rad(34*sn(6.283*u+1)))
    return an
@M('gedankenwolke', (6.0, 4.2, 0, 0), 0, anim='still', px=1300)
def _(J):
    W_ = _k('eef0ff', .7, .2, sss=0)
    for i in range(16): a = 2*math.pi*i/16; sph(.66+.10*sn(i*2.3), W_, None, (2.1*cs(a), .5, 1.25*sn(a)), (1, .5, 1))
    I = mat('1c1550', .6, coat=.1); sph(1, I, None, (0, .1, 0), (2.18, .28, 1.33), seg=96); torus(1, .035, mat('b9a8ff', .3, emit=1.0), None, (0, -.1, 0), (rad(90), 0, 0), (2.18, 1.33, 1))
@M('karavelle', (3.6, 3.3, 0, .35), 6, anim='sway', amp=12)
def _(J):
    """Segelschiff um 1500, Bug rechts"""
    Ho, H2, Se, Go, Ro = _k('8a5530', .55, .3, bump=.2, bscale=6), _k('5a3420', .6, .3), _k('fff4dc', .8, .05), _k('ffc02e', .25, .8, metal=.2), _k('d8392f', .7, .1); lathe([(.02, -.55), (.55, -.45), (.92, -.10), (1.0, .20), (.93, .20), (.84, -.05), (0, -.12)], Ho, None, (0, 0, -.55), .36).scale = (1.25, 1, 1); box((.70, .66, .42), Ho, None, (-.96, 0, -.36), (0, rad(4), 0), bev=.05); box((.46, .56, .26), Ho, None, (.98, 0, -.40), (0, rad(-6), 0), bev=.05); box((.76, .72, .07), Go, None, (-.96, 0, -.12), (0, rad(4), 0), bev=.02); [sph(.055, Go, None, (-.55+.32*i, -.375, -.50), (1, .4, 1)) for i in range(5)]
    for x, h_, w_ in ((.05, 2.1, 1.15), (-.95, 1.35, .72), (.92, 1.45, .72)):
        cyl(.045, h_, H2, None, (x, 0, -.25+h_/2)); cyl(.045, .6, H2, None, (x, 0, -.45)); n = 20; v = [(x+(i/n-.5)*w_*(1-.12*j/n), -.10-.26*sn(math.pi*j/n)*(.6+.4*sn(math.pi*i/n)), -.25+h_*.36+h_*.52*j/n) for j in range(n+1) for i in range(n+1)]; fa = [(j*(n+1)+i, j*(n+1)+i+1, (j+1)*(n+1)+i+1, (j+1)*(n+1)+i) for j in range(n) for i in range(n)]; me = bpy.data.meshes.new('b'); me.from_pydata(v, [], fa); o = bpy.data.objects.new('b', me); C.objects.link(o); fin(o, Se); q = o.modifiers.new('s', 'SOLIDIFY'); q.thickness = .03
        [cyl(.03, w_*1.08, H2, None, (x, -.06, -.25+h_*z), (0, rad(90), 0), bev=.01) for z in (.36, .88)]; outline([(x, 0), (x+.34, -.07), (x, -.16)][::-1], .03, Ro, None, (0, 0, -.25+h_+.02), .005); w_ > 1 and [box(q, Ro, None, (x, -.36, .92), (rad(4), 0, 0), bev=.01) for q in ((.13, .05, .62), (.50, .05, .13))]
    cyl(.035, .9, H2, None, (1.55, 0, .05), (0, rad(62), 0), bev=.01)
@M('wecker_sieben', (2.5, 2.8, 0, .06), 3, anim='sway', amp=10, px=600)
def _(J):
    """Wecker zeigt 7 Uhr"""
    O, W_, D = _k('ff7a26', .3, .8), _k('fffaf0', .4), _k('2b2f45', .4); cyl(1.0, .34, O, None, (0, 0, 0), (rad(90), 0, 0), bev=.08); cyl(.86, .06, W_, None, (0, -.17, 0), (rad(90), 0, 0), bev=.01); [box((.05 if i % 3 else .08, .03, .12 if i % 3 else .2), D, None, (.70*sn(a), -.21, .70*cs(a)), (0, a, 0), bev=.005) for i, a in [(i, i*math.pi/6) for i in range(12)]]
    for a, l, w_, y in ((0, .60, .07, -.23), (math.pi*7/6, .42, .10, -.26)): e = empty(None, (0, y, 0)); e.rotation_euler.y = a; box((w_, .03, l), D, e, (0, 0, l*.40), bev=.02)
    cyl(.08, .07, O, None, (0, -.28, 0), (rad(90), 0, 0)); [sph(.28, _k('ffc531', .2, .9, metal=.2), None, (s*.55, 0, .97), (1, .85, .75), (0, rad(s*32), 0)) for s in (-1, 1)]; box((.07, .1, .24), D, None, (0, 0, 1.14), bev=.03); [tube([(s*.55, 0, -.82), (s*.78, 0, -1.18)], .09, O) for s in (-1, 1)]
