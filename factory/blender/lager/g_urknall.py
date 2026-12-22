"""Urknall (22.12.2026, Short urknall-3d): grosser Roehrenfernseher mit leerem Bildschirm, Rosinenteig, Teilchen, Dachantenne, Torte, Silvesteruhr"""
ROLLEN['urmensch'] = dict(skin='mittel', hair='3a2418', style='wild', top='b5793a', leg='d99a6c', shoe='6b4326', out='kleid', bart='voll', h=1.06)
@M('tv_gross', (3.3, 3.3, 0, .28), 0, anim='still', px=1100)
def _(J):     # Bildschirm liegt bei x -.36, z 0, Breite 1.86, Hoehe 1.42 (Einheiten) -> live fuellen
    H_ = _c('b06a3c', .4, .8, bump=.12, bscale=3); D_ = _c('5a3220', .5, .4); S_ = _c('241c2c', .3, .8); al = _c('d9c9a4', .25, .8, metal=.5)
    outline(rrect(3.0, 1.95, .26), .95, H_, None, (0, 0, 0), .14); outline(rrect(2.16, 1.68, .24), .10, al, None, (-.36, -.47, 0), .04); outline(rrect(2.04, 1.58, .22), .12, S_, None, (-.36, -.50, 0), .04)
    outline(rrect(.60, 1.62, .12), .08, D_, None, (1.10, -.47, 0), .03); [(cyl(.17, .14, al, None, (1.10, -.56, z), (rad(90), 0, 0), bev=.03), box((.04, .05, .24), D_, None, (1.10, -.64, z), (0, rad(a), 0), bev=.01)) for z, a in ((.52, 35), (.10, -20))]; [box((.42, .04, .045), al, None, (1.10, -.525, -.28-.11*i), bev=.015) for i in range(5)]
    sph(.20, D_, None, (0, .1, .98), (1.5, 1, .5)); [(tube([(s*.06, .1, 1.02), (s*.42, .1, 1.45), (s*.80, .1, 1.84)], .026, _c('d3d7e4', .2, .8, metal=.8)), sph(.055, _c('ff7a26', .3, .8), None, (s*.81, .1, 1.85))) for s in (-1, 1)]; [cone(.06, .10, .30, D_, None, (s*1.15, 0, -1.10)) for s in (-1, 1)]
@M('kommode', (4.4, 1.5, 0, 0), 7, anim='still', px=1100)
def _(J): H_ = _c('d9a066', .5, .4, bump=.1, bscale=3); g = _c('ffc02e', .3, .6, metal=.4, emit=.1); box((4.0, 1.2, .12), H_, None, (0, 0, .46), bev=.04); box((3.8, 1.05, .72), _c('c48a52', .5, .3), None, (0, 0, .06), bev=.05); [(box((1.75, .06, .56), H_, None, (s*.92, -.54, .06), bev=.04), sph(.06, g, None, (s*.92, -.61, .06))) for s in (-1, 1)]; [cone(.05, .09, .32, _c('7a4526'), None, (s*1.6, 0, -.46)) for s in (-1, 1)]
@M('teig', (3.4, 2.7, 0, 0), 12, anim='still', px=900)
def _(J):     # Hefeteig, von vorne oben
    o = sph(1.3, _c('f0c888', .62, .12, bump=.22, bscale=2.4, sss=.15), None, (0, 0, 0), (1.18, 1.0, .92), seg=96)
    for v in o.data.vertices: q = noise.noise(v.co*1.5)*.10+noise.noise(v.co*3.4+Vector((3, 1, 7)))*.035; v.co *= 1+q; v.co.z = max(v.co.z, -.86)
@M('schuessel', (3.6, 2.0, 0, -.1), 12, anim='still', px=950)
def _(J): lathe([(0, -.85), (.75, -.85), (.80, -.78), (1.25, -.35), (1.52, .22), (1.60, .30), (1.50, .32), (1.18, -.28), (.70, -.68), (0, -.72)], _c('4aa8e8', .25, .9), None, sy=1); torus(1.555, .05, _c('ffffff', .3, .8), None, (0, 0, .30)); cyl(.80, .10, _c('ffffff', .3, .8), None, (0, 0, -.88))
@M('rosine', (1.3, 1.0, 0, 0), 8, anim='still', px=240)
def _(J):
    o = sph(.45, _c('4a2038', .35, .7), None, (0, 0, 0), (1.22, .9, .82), (0, rad(-14), 0), seg=96)
    for v in o.data.vertices: v.co *= 1+.13*noise.noise(Vector((v.co.x*3.5, v.co.y*9, v.co.z*9)))-.03*abs(sn(v.co.z*26+v.co.x*4))
@M('torte', (3.0, 3.2, 0, .15), 10, amp=9, px=760)
def _(J):
    B_ = _c('ffd9e6', .45, .5); C_ = _c('8a4a2e', .6, .2); G_ = _c('ff6f9f', .3, .8); W = _c('ffffff', .35, .6); cyl(1.32, .08, W, None, (0, 0, -1.15), bev=.03); cyl(1.15, .72, B_, None, (0, 0, -.75), bev=.09); cyl(.80, .58, C_, None, (0, 0, -.11), bev=.08)
    [sph(.115, G_, None, (1.13*cs(a), 1.13*sn(a), -.42)) for a in [i*2*math.pi/18 for i in range(18)]]; [sph(.09, W, None, (.78*cs(a), .78*sn(a), .17)) for a in [i*2*math.pi/14 for i in range(14)]]; lathe([(.82, .20), (.86, .10), (.84, -.12), (.80, -.10), (.80, .18)], G_, None, sy=1)
    for i, (x, y) in enumerate(((-.48, -.12), (-.16, -.42), (.20, -.40), (.50, -.08), (.10, .15))): cyl(.055, .55, _c(('35b4ff', 'ffd23e', '6fd08a', 'ff7a26', 'b06aff')[i], .3, .7), None, (x, y, .45), bev=.02); e = empty(None, (x, y, .75)); lathe([(0, 0), (.07, .06), (.08, .12), (.035, .24), (0, .32)], mat('ffb01e', .5, emit=1.3, coat=0), e, sy=1)
@M('kugel', (2.1, 2.1, 0, 0), 0, anim='still', px=280)
def _(J): sph(1.0, _c('ffffff', .22, 1), None, seg=96)
def _teilchen(col, zeichen):
    sph(1.0, _c(col, .22, 1), None, seg=96); W = mat('ffffff', .3, coat=.6, emit=.25); box((.78, .16, .20), W, None, (0, -.96, 0), bev=.05); zeichen and box((.20, .16, .78), W, None, (0, -.96, 0), bev=.05)
@M('proton', (2.1, 2.1, 0, 0), 0, anim='still', px=360)
def _(J): _teilchen('f0453a', True)
@M('elektron', (2.1, 2.1, 0, 0), 0, anim='still', px=300)
def _(J): _teilchen('2f9bff', False)
@M('dachantenne', (4.9, 5.4, 0, -.32), 6, anim='still', yaw=-16, px=1300)
def _(J):     # Hausdach mit klassischer Fernsehantenne
    box((3.35, 1.85, 1.75), _c('ffe3b0', .7, .1), None, (0, .06, -2.38), bev=.04); [(box((.62, .10, .72), _c('ffffff', .4, .4), None, (x, -.88, -2.35), bev=.04), box((.50, .12, .60), _c('9fd8ff', .1, 1, emit=.35), None, (x, -.89, -2.35), bev=.02)) for x in (-.95, .95)]; R_ = _c('d8543a', .6, .2); al = _c('d3d7e4', .25, .7, metal=.75); outline([(-2.0, 0), (2.0, 0), (0, 1.15)], 1.9, _c('ffe3b0', .7, .1), None, (0, .08, -1.55), .04)
    for s in (-1, 1):
        e = empty(None, (0, 0, -.36)); e.rotation_euler = (0, s*math.atan2(1.15, 2.0), 0)
        for i in range(7): [box((.36, .33, .10), _c(('d8543a', 'c84a34', 'e2624a')[(i*2+j) % 3], .55, .3), e, (s*(.17+.325*i), -.86+.345*j, .06-.0*i), (0, rad(s*4), 0), bev=.035) for j in range(6)]
    [cyl(.13, 1.95, R_, None, (0, 0, -.28), (rad(90), 0, 0), bev=.03)]; box((.42, .42, .95), _c('a8584a', .75, .1, bump=.4, bscale=8), None, (-1.05, .15, -.62), bev=.03); box((.54, .54, .10), _c('5a4a52', .6), None, (-1.05, .15, -.12), bev=.03); outline([(-.24, 0), (.24, 0), (.24, .36), (0, .55), (-.24, .36)], .08, _c('9fd8ff', .1, 1, emit=.35), None, (0, -.90, -1.42), .03)
    cyl(.045, 2.1, al, None, (.55, 0, .45), bev=0); B = empty(None, (.55, 0, 1.45)); B.rotation_euler = (0, 0, rad(38)); cyl(.035, 2.5, al, B, (0, 0, 0), (0, rad(90), 0), bev=0); [cyl(.028, L, al, B, (x, 0, 0), (rad(90), 0, 0), bev=0) for x, L in ((-1.15, 1.9), (-.75, 1.6), (-.35, 1.45), (.05, 1.32), (.45, 1.2), (.85, 1.1), (1.18, 1.0))]; box((.22, .14, .16), _c('ff7a26', .4), B, (-.75, 0, -.06), bev=.03); tube([(.50, -.05, 1.38), (.45, -.08, .6), (.58, -.1, -.3)], .02, _c('241c2c'))
@M('pin', (1.7, 2.5, 0, -.05), 4, amp=14, px=520)
def _(J): R_ = _c('f0353a', .2, 1); lathe([(0, -1.15), (.05, -1.10), (.30, -.48), (.62, .02), (.72, .38), (.62, .78), (.36, 1.02), (0, 1.10)], R_, None, sy=.75); cyl(.30, .20, _c('ffffff', .3, .8), None, (0, -.48, .40), (rad(90), 0, 0), bev=.05)
@M('handspiegel', (2.1, 3.2, 0, -.10), 0, amp=16, px=640)
def _(J): G_ = _c('ffb728', .2, .9, metal=.4, emit=.1); torus(.78, .11, G_, None, (0, 0, .35), (rad(90), 0, 0), (1, 1.12, 1)); o = cyl(.77, .06, mat('dff2ff', .04, metal=.3, coat=1, emit=.25), None, (0, .02, .35), (rad(90), 0, 0), bev=.01); o.scale = (1, 1.12, 1); [box((.10, .02, L), mat('ffffff', .2, emit=.8), None, (x, -.03, z), (0, rad(32), 0), bev=.01) for x, z, L in ((-.28, .55, .62), (-.05, .42, .40))]; lathe([(.10, -.58), (.13, -.75), (.10, -1.15), (.15, -1.45), (.08, -1.56), (0, -1.58)], G_, None, sy=1); sph(.09, _c('f0353a', .2, 1), None, (0, -.12, 1.27))
@M('popcorn', (1.7, 2.0, 0, .05), 6, amp=12, px=480)
def _(J):
    import random; r_ = random.Random(3); cone(.43, .62, 1.15, _c('ffffff', .5, .4), None, (0, 0, -.27), bev=.02); [tube([(.43*cs(a), .43*sn(a), -.82), (.525*cs(a), .525*sn(a), -.27), (.62*cs(a), .62*sn(a), .28)], .04, _c('e8353f', .45, .4)) for a in [i*math.pi/5 for i in range(10)]]
    for i in range(80): a, q = r_.uniform(0, 6.28), r_.uniform(0, .52); sph(r_.uniform(.09, .14), _c(('fff4d6', 'ffe9b0', 'ffffff')[i % 3], .7, .05), None, (q*cs(a), q*sn(a), .34+.34*(1-(q/.55)**2)*r_.uniform(.1, 1)+r_.uniform(-.04, .06)), seg=16)
@M('silvesteruhr', (2.4, 2.4, 0, 0), 0, anim='still_an', px=760, h0=23.4, dh=.6)
def _(J): return b_clock(J)
