"""Alltag: Gegenstaende fuer Vergleiche und Geschichten"""
def _c(h, r=.4, c=.5, **k): return mat(h, r, coat=c, **k)
def _kontur(pts, d, col, loc=(0, 0, 0), bev=.05, par=None, **k): return outline(pts, d, col if not isinstance(col, str) else _c(col, **k), par, loc, bev)
def _kreis(r, n=40, x=0, z=0): return [(x+r*cs(2*math.pi*i/n), z+r*sn(2*math.pi*i/n)) for i in range(n)]
def _rad(par, x, y, z, r, d=.16, felge='c9cedb'): cyl(r, d, _c('1f2130', .6, .1), par, (x, y, z), (rad(90), 0, 0), bev=.05); cyl(r*.55, d+.02, _c(felge, .3), par, (x, y, z), (rad(90), 0, 0), bev=.02)

@M('filzstift', (3.4, 1.4, 0, 0), 0, amp=20, px=640)
def _(J): e = empty(None); e.rotation_euler = (0, rad(-18), 0); s_ = _c('c9cedb', .25, .8); cyl(.2, 1.7, s_, e, (-.3, 0, 0), (0, rad(90), 0), bev=.03); cyl(.205, .3, _c('2b2f45'), e, (.05, 0, 0), (0, rad(90), 0), bev=.01); cyl(.17, .26, _c('2b2f45'), e, (.68, 0, 0), (0, rad(90), 0)); cone(.11, .05, .3, _c('4a4f66'), e, (.94, 0, 0), (0, rad(90), 0)); cone(.05, .025, .14, _c('16161e', .7, 0), e, (1.13, 0, 0), (0, rad(90), 0)); cyl(.21, .14, _c('2b2f45'), e, (-1.2, 0, 0), (0, rad(90), 0))
@M('filzstift_kappe', (1.4, 1.0, 0, 0), 0, amp=20, px=360)
def _(J): cyl(.23, .75, _c('2b2f45', .25, .8), None, (0, 0, 0), (0, rad(90), 0), bev=.06); box((.6, .05, .09), _c('c9cedb', .25), None, (.05, -.26, .06), bev=.02)
def _tafel(kaputt):
    box((2.6, .3, 1.8), _c('8d93a8', .55, .2, bump=.2, bscale=8), bev=.08); box((2.4, .06, 1.6), _c('5b6178', .6, .1), None, (0, -.15, 0), bev=.04); [cyl(.05, .04, _c('c9cedb', .3, metal=.7), None, (x, -.19, z), (rad(90), 0, 0)) for x in (-1.1, 1.1) for z in (-.7, .7)]
    for j in range(2):
        for i in range(5):
            x, z = -.86+.43*i, .38-.72*j; box((.30, .05, .42), _c('3a3f55', .5), None, (x, -.18, z), bev=.03); k = (i, j) == (2, 1)
            if k and kaputt: cyl(.06, .06, _c('ff3b30', .4, emit=.6), None, (x, -.21, z), (rad(90), 0, 0), bev=.01); torus(.13, .018, _c('ff3b30', .4, emit=.9), None, (x, -.215, z), (rad(90), 0, 0))
            else: cyl(.055, .18, _c('f4f1ea' if not k else 'ffc531', .4), None, (x, -.27, z+.05), (rad(74), 0, 0), bev=.02)
            box((.24, .02, .05), _c('e6e9f2', .5, 0), None, (x, -.185, z+.29), bev=.005)
@M('schalttafel', (2.9, 2.1, 0, 0), 4, amp=12, px=640)
def _(J): _tafel(False)
@M('schalttafel_defekt', (2.9, 2.1, 0, 0), 4, amp=12, px=640)
def _(J): _tafel(True)
@M('schalter_abgebrochen', (1.3, 1.0, 0, 0), 0, amp=24, px=340)
def _(J): cyl(.13, .7, _c('f4f1ea', .4), None, (0, 0, 0), (0, rad(65), 0), bev=.05); cone(.13, .05, .14, _c('9aa0b4', .7), None, (-.36, 0, -.17), (0, rad(-115), 0))
@M('hammer_richter', (2.4, 1.9, 0, 0), 4, anim='still_an', px=520)
def _(J):
    h = _c('7a4526', .35, .8); g_ = _c('ffc02e', .2, .8, metal=.22, emit=.10); e = empty(None, (.75, 0, -.35)); cyl(.075, 1.5, h, e, (-.75, 0, 0), (0, rad(90), 0)); cyl(.27, .75, h, e, (-1.35, 0, 0), bev=.06); [torus(.27, .035, g_, e, (-1.35, 0, z)) for z in (-.2, .2)]; cyl(.42, .16, h, None, (-.6, 0, -.8), bev=.05); cyl(.34, .08, g_, None, (-.6, 0, -.69), bev=.02)
    def an(u): q = abs(sn(2*math.pi*u)); e.rotation_euler = (0, rad(48*q**.7), 0)
    return an
@M('klebeband', (2.0, 1.7, 0, 0), 12, amp=22)
def _(J): lathe([(.42, -.3), (.80, -.3), (.82, -.28), (.82, .28), (.80, .3), (.42, .3), (.40, .28), (.40, -.28), (.42, -.3)], _c('aab0c4', .3, .6), None, (0, 0, 0), 1); lathe([(.38, -.3), (.43, -.3), (.43, .3), (.38, .3), (.38, -.3)], _c('c98a4a', .8, 0), None, (0, 0, 0), 1); box((.05, .7, .56), _c('b9bfd2', .3, .6), None, (.83, -.35, 0), bev=.01)
@M('uhr', (2.4, 2.5, 0, .1), 0, anim='still_an')
def _(J):
    cyl(1.0, .3, _c('ff7a26', .3, .8), None, (0, 0, 0), (rad(90), 0, 0), bev=.08); cyl(.86, .06, _c('fffaf0', .4), None, (0, -.15, 0), (rad(90), 0, 0), bev=.01); [box((.05 if i % 3 else .08, .03, .12 if i % 3 else .2), _c('2b2f45'), None, (.70*sn(a), -.19, .70*cs(a)), (0, a, 0), bev=.005) for i, a in [(i, i*math.pi/6) for i in range(12)]]; A = empty(None, (0, -.21, 0)); box((.07, .03, .6), _c('2b2f45'), A, (0, 0, .24), bev=.02); B_ = empty(None, (0, -.24, 0)); box((.09, .03, .42), _c('2b2f45'), B_, (0, 0, .16), bev=.02); cyl(.07, .06, _c('ff7a26'), None, (0, -.26, 0), (rad(90), 0, 0)); [sph(.26, _c('ff7a26', .3, .8), None, (s*.55, 0, .95), (1, .8, .7), (0, rad(s*32), 0)) for s in (-1, 1)]
    def an(u): A.rotation_euler.y = 2*math.pi*u; B_.rotation_euler.y = 2*math.pi*(u/12+.1)
    return an
@M('sanduhr', (1.8, 2.5, 0, 0), 4, amp=18)
def _(J): h = _c('a86a3c', .4, .7); [cyl(.72, .16, h, None, (0, 0, z), bev=.05) for z in (-1, 1)]; [cyl(.055, 1.9, h, None, (.58*cs(a), .58*sn(a), 0)) for a in (.5, 2.6, 4.7)]; gl = mat('cfe8ff', .05, coat=1, alpha=.28); lathe([(.5, -.9), (.5, -.5), (.07, 0), (.5, .5), (.5, .9)], gl, None, (0, 0, 0), 1); sa = _c('ffc04a', .8, 0, bump=.5, bscale=60); lathe([(0, -.88), (.46, -.88), (.46, -.62), (.2, -.38), (0, -.3)], sa, None, (0, 0, 0), 1); lathe([(0, .02), (.05, .04), (.36, .36), (.36, .40), (0, .36)], sa, None, (0, 0, 0), 1); cyl(.015, .7, sa, None, (0, 0, -.1), bev=0)
@M('stoppuhr', (2.0, 2.5, 0, .15), 0, anim='still_an')
def _(J):
    cyl(.9, .28, _c('2fa7ff', .3, .8), None, (0, 0, -.1), (rad(90), 0, 0), bev=.08); cyl(.76, .05, _c('fffaf0'), None, (0, -.15, -.1), (rad(90), 0, 0), bev=.01); cyl(.12, .3, _c('c9cedb', .3, metal=.5), None, (0, 0, .92)); cyl(.2, .14, _c('e8453f'), None, (0, 0, 1.12)); [box((.04, .03, .12), _c('2b2f45'), None, (.62*sn(a), -.18, -.1+.62*cs(a)), (0, a, 0), bev=.005) for a in [i*math.pi/6 for i in range(12)]]; A = empty(None, (0, -.21, -.1)); box((.06, .03, .62), _c('e8453f'), A, (0, 0, .22), bev=.02); cyl(.07, .05, _c('2b2f45'), None, (0, -.23, -.1), (rad(90), 0, 0))
    def an(u): A.rotation_euler.y = 2*math.pi*u
    return an
@M('kalender', (2.1, 2.5, 0, .08), 0, amp=14)
def _(J): box((1.6, .22, 1.7), _c('fffaf0', .5, .2), None, (0, 0, -.05), bev=.07); box((1.62, .25, .45), _c('e8453f', .4), None, (0, 0, .62), bev=.07); [torus(.11, .03, _c('c9cedb', .2, metal=.7), None, (x, -.02, .92), (0, rad(90), 0)) for x in (-.45, .45)]; [box((.2, .04, .2), _c('ffb52e' if (i, j) == (2, 1) else 'dcd6e6', .5, .1), None, (-.51+.34*i, -.12, .18-.34*j), bev=.03) for i in range(4) for j in range(3)]
@M('buch', (2.2, 1.7, 0, 0), 18, amp=20)
def _(J): R_ = _c('3f6fd8', .4, .6); box((1.6, 1.15, .07), R_, None, (0, 0, .2), bev=.03); box((1.6, 1.15, .07), R_, None, (0, 0, -.2), bev=.03); box((1.5, 1.05, .34), _c('fff6e2', .8, 0), None, (.03, 0, 0), bev=.02); cyl(.235, 1.6, R_, None, (0, .55, 0), (0, rad(90), 0), bev=.02); outline([(.2*(1 if i % 2 == 0 else .45)*sn(i*math.pi/5), .2*(1 if i % 2 == 0 else .45)*cs(i*math.pi/5)) for i in range(10)], .05, _c('ffd23e', .3, emit=.2), None, (0, -.05, .25), .01, (rad(-90), 0, 0))
@M('zeitung', (2.0, 2.4, 0, 0), 0, amp=16)
def _(J): W_ = _c('f2ecdd', .8, 0, bump=.1); K_ = _c('3a3648', .7, 0); G_ = _c('9d97a8', .8, 0); box((1.6, .1, 2.1), W_, bev=.02); text('NEWS', .42, K_, None, (0, -.06, .78), .01, bevel=0); box((1.4, .02, .03), K_, None, (0, -.055, .52), bev=0); box((.68, .02, .62), _c('6fa8dc', .6, 0), None, (-.35, -.055, .12), bev=.01); [box((.62, .02, .045), G_, None, (.38, -.055, .38-.12*i), bev=0) for i in range(6)]; [box((1.4 if i < 5 else .9, .02, .045), G_, None, (0 if i < 5 else -.25, -.055, -.32-.12*i), bev=0) for i in range(6)]
@M('gluehbirne', (1.7, 2.4, 0, 0), 0, amp=16)
def _(J): lathe([(0, 1.0), (.3, .97), (.62, .68), (.70, .35), (.58, .0), (.36, -.32), (.30, -.5), (0, -.5)], mat('ffd84a', .1, coat=1, emit=.55), None, (0, 0, 0), 1); [torus(.29, .055, _c('c9cedb', .25, metal=.7), None, (0, 0, -.56-.12*i)) for i in range(3)]; cone(.24, .1, .16, _c('2b2f45'), None, (0, 0, -.94), (math.pi, 0, 0)); [tube([(x, -.60, .15), (x*.5, -.66, .42), (x*.2, -.67, .3)], .02, _c('ff9a26', emit=1), None) for x in (-.2, .2)]
@M('lupe', (2.2, 2.4, .1, -.1), 0, amp=16)
def _(J): torus(.68, .10, _c('ff7a26', .3, .8), None, (-.2, 0, .3), (rad(90), 0, 0)); cyl(.66, .05, mat('bfe4ff', .03, coat=1, alpha=.35), None, (-.2, 0, .3), (rad(90), 0, 0), bev=.02); cyl(.11, .95, _c('2b2f45', .35, .8), None, (.62, 0, -.54), (0, rad(-45), 0), bev=.05)
@M('thermometer', (1.1, 2.9, 0, 0), 0, anim='still_an')
def _(J):
    outline(rrect(.62, 2.6, .31), .22, _c('fffaf0', .35, .8), None, (0, 0, .05), .07); r_ = _c('ff3b30', .2, 1, emit=.25); sph(.24, r_, None, (0, -.12, -.9), (1, .6, 1)); T_ = empty(None, (0, -.13, -.85)); o = cyl(.09, 1.0, r_, T_, (0, 0, .5), bev=.02); [box((.12, .02, .03), _c('2b2f45'), None, (.2, -.12, -.5+.22*i), bev=0) for i in range(8)]
    def an(u): T_.scale = (1, 1, 1.15+.45*sn(2*math.pi*u-1.57))
    return an
@M('waage', (2.4, 2.2, 0, 0), 14, amp=16)
def _(J): box((1.9, 1.5, .3), _c('4ec3b0', .35, .7), None, (0, 0, -.3), bev=.12); box((1.6, 1.0, .05), _c('e6f7f3', .5, .2), None, (0, .15, -.13), bev=.04); box((.8, .3, .08), _c('1c2a33', .2, 1), None, (0, -.52, -.12), bev=.04); [box((.09, .02, .015), _c('9ff57a', .3, emit=2), None, (-.2+.2*i, -.52, -.07), bev=0) for i in range(3)]
@M('balkenwaage', (3.8, 2.8, 0, 0), 0, anim='still_an')
def _(J):
    g_ = _c('ffc02e', .22, .8, metal=.22, emit=.10); cyl(.07, 2.0, g_, None, (0, 0, -.1)); cone(.55, .2, .25, g_, None, (0, 0, -1.15)); B_ = empty(None, (0, 0, .85)); cyl(.055, 2.5, g_, B_, (0, 0, 0), (0, rad(90), 0)); sph(.13, g_, B_); S_ = [empty(None) for _ in range(2)]
    for e in S_: lathe([(0, -.95), (.3, -.93), (.52, -.80), (.54, -.76), (.5, -.77), (.28, -.88), (0, -.89)], g_, e, sy=1); [tube([(0, 0, 0), (cs(a)*.25, sn(a)*.25, -.4), (cs(a)*.52, sn(a)*.52, -.77)], .012, g_, e) for a in (.3, 2.4, 4.5)]
    def an(u):
        k = rad(9*sn(2*math.pi*u)); B_.rotation_euler.y = k
        for e, s in zip(S_, (-1, 1)): e.location = (s*1.22*cs(k), 0, .85-s*1.22*sn(k))
    return an
@M('muenze', (1.9, 1.9, 0, 0), 0, anim='spin')
def _(J): g_ = _c('ffc02e', .2, .9, metal=.22, emit=.10); cyl(.8, .16, g_, None, (0, 0, 0), (rad(90), 0, 0), bev=.03); [(torus(.68, .035, g_, None, (0, s*.09, 0), (rad(90), 0, 0)), outline([(.38*(1 if i % 2 == 0 else .45)*sn(i*math.pi/5), .38*(1 if i % 2 == 0 else .45)*cs(i*math.pi/5)) for i in range(10)], .06, g_, None, (0, s*.10, 0), .015)) for s in (-1, 1)]
@M('geldstapel', (2.7, 1.8, 0, .05), 16, amp=18)
def _(J): [(box((1.9, .9, .17), _c('6fc06a', .6, .1), None, (.04*(i % 2), 0, -.42+.19*i), (0, 0, rad((-3, 4, -2, 3, 0)[i])), bev=.02), box((.34, .92, .175), _c('fff6e2', .6, .1), None, (.04*(i % 2), 0, -.42+.19*i), (0, 0, rad((-3, 4, -2, 3, 0)[i])), bev=.01)) for i in range(5)]; cyl(.24, .02, _c('3f8f4a', .6), None, (.6, 0, .44)); cyl(.24, .02, _c('3f8f4a', .6), None, (-.6, 0, .44))
@M('goldbarren', (2.4, 1.6, 0, 0), 16, amp=20)
def _(J):
    g_ = _c('ffb82e', .18, .9, metal=.22, emit=.10)
    for x, z in ((-.5, -.25), (.5, -.25), (0, .15)): o = box((.95, .8, .36), g_, None, (x, 0, z), bev=.04); [setattr(v.co, 'x', v.co.x*.82) or setattr(v.co, 'y', v.co.y*.82) for v in o.data.vertices if v.co.z > 0]
@M('strafzettel', (1.8, 2.3, 0, 0), 0, amp=16)
def _(J): box((1.4, .06, 1.95), _c('fff2b0', .7, .05), bev=.02); box((1.4, .07, .42), _c('e8453f', .5), None, (0, 0, .76), bev=.02); text('BUSSE', .30, _c('ffffff'), None, (0, -.05, .76), .01, bevel=0); [box((1.0 if i % 2 else .8, .02, .05), _c('a89a6a', .8, 0), None, (-.05, -.035, .35-.17*i), bev=0) for i in range(4)]; text('$', .62, _c('e8453f', .5), None, (0, -.05, -.62), .015, bevel=.01)
@M('pokal', (2.4, 2.4, 0, 0), 4, amp=18)
def _(J): g_ = _c('ffc02e', .16, 1, metal=.22, emit=.10); lathe([(0, -.35), (.12, -.33), (.2, -.2), (.55, .15), (.66, .55), (.68, .92), (.62, .92), (.5, .3), (0, .1)], g_, None, (0, 0, 0), 1); cyl(.09, .4, g_, None, (0, 0, -.5)); cyl(.42, .16, g_, None, (0, 0, -.72)); box((.95, .8, .26), _c('5a3426', .4, .7), None, (0, 0, -.92), bev=.04); [tube([(s*.62, 0, .72), (s*1.0, 0, .62), (s*.85, 0, .15), (s*.45, 0, .02)], .06, g_) for s in (-1, 1)]; outline([(.2*(1 if i % 2 == 0 else .45)*sn(i*math.pi/5), .2*(1 if i % 2 == 0 else .45)*cs(i*math.pi/5)) for i in range(10)], .06, _c('ffffff', emit=.3), None, (0, -.64, .5), .015)
@M('medaille', (1.7, 2.7, 0, .15), 0, amp=20)
def _(J): [box((.3, .05, 1.1), _c('e8453f' if s < 0 else 'ffffff', .6, .1), None, (s*.22, .02*s, .65), (0, rad(-s*20), 0), bev=.02) for s in (-1, 1)]; g_ = _c('ffc02e', .18, 1, metal=.22, emit=.10); cyl(.6, .14, g_, None, (0, -.05, -.35), (rad(90), 0, 0), bev=.05); text('1', .75, g_, None, (0, -.16, -.35), .05)
@M('auto', (3.2, 1.7, 0, 0), 6, anim='still_an', yaw=-28, px=640)
def _(J):
    B_ = empty(None); r_ = _c(J.get('farbe', 'e8453f'), .22, 1); box((2.5, 1.15, .48), r_, B_, (0, 0, -.18), bev=.18); box((1.35, 1.0, .5), r_, B_, (-.12, 0, .26), bev=.2); g_ = _c('9fd8ff', .08, 1); box((1.1, 1.03, .3), g_, B_, (-.12, 0, .28), bev=.08); box((1.39, .8, .3), g_, B_, (-.12, 0, .28), bev=.08); [sph(.11, _c('fff2c0', .2, emit=.8), B_, (1.22, y, -.12), (.5, 1, 1)) for y in (-.38, .38)]; [_rad(None, x, y, -.48, .29, .2) for x in (-.75, .78) for y in (-.52, .52)]
    def an(u): B_.location.z = .02*sn(4*2*math.pi*u); B_.rotation_euler.y = rad(.8*sn(2*2*math.pi*u))
    return an
@M('zug', (4.6, 1.6, 0, 0), 8, anim='still_an', yaw=-18, px=760)
def _(J):
    B_ = empty(None); W_ = _c('f4f1ea', .25, .9); outline([(-2.0, -.45), (1.55, -.45), (2.05, -.25), (1.75, .15), (1.25, .48), (-2.0, .48)], .85, W_, B_, (0, 0, .05), .12); box((3.4, .87, .12), _c('e8453f', .3, .8), B_, (-.3, 0, -.18), bev=.02); [box((.34, .87, .26), _c('27456e', .1, 1), B_, (-1.6+.46*i, 0, .22), bev=.05) for i in range(6)]; [_rad(None, x, y, -.50, .15, .12) for x in (-1.5, -1.1, .8, 1.2) for y in (-.3, .3)]
    def an(u): B_.location.z = .012*sn(6*2*math.pi*u)
    return an
@M('flugzeug', (4.4, 2.4, 0, .1), 14, amp=9, yaw=-30, px=700)
def _(J): W_ = _c('f4f1ea', .25, .9); O_ = _c('ff7a26', .3, .8); o = sph(.36, W_, None, (0, 0, 0), (5.0, 1, 1)); [outline([(0, 0), (.5, 0), (-.25, 1.75), (-.55, 1.75)], .07, W_, None, (.1, s*.0, -.08), .02, (rad(-90 if s < 0 else -90), 0, 0)).scale.__setitem__(1, -s) for s in (-1, 1)]; outline([(-1.72, .1), (-1.2, .1), (-1.62, .85), (-1.88, .85)], .07, O_, None, (0, 0, .1), .02); [outline([(-1.7, 0), (-1.35, 0), (-1.65, .6), (-1.85, .6)], .05, O_, None, (0, 0, .08), .015, (rad(-90), 0, 0)).scale.__setitem__(1, -s) for s in (-1, 1)]; [cyl(.14, .42, O_, None, (.15, s*.72, -.24), (0, rad(90), 0)) for s in (-1, 1)]; [sph(.045, _c('27456e'), None, (-1.0+.2*i, -.345, .08), (1, .4, 1.2)) for i in range(11)]
@M('schiff', (3.6, 2.4, 0, .2), 6, amp=9, yaw=-22, px=640)
def _(J): outline([(-1.5, 0), (1.7, 0), (1.25, -.65), (-1.2, -.65)], .8, _c('27456e', .3, .7), None, (0, 0, 0), .12); outline([(-1.5, .02), (1.7, .02), (1.66, -.12), (-1.48, -.12)], .84, _c('ffffff'), None, (0, 0, 0), .04); box((1.5, .6, .4), _c('f4f1ea'), None, (-.25, 0, .2), bev=.06); box((1.0, .5, .32), _c('f4f1ea'), None, (-.35, 0, .55), bev=.06); [cyl(.13, .5, _c('e8453f'), None, (x, 0, .9)) for x in (-.6, -.2)]; [sph(.06, _c('27456e'), None, (-.8+.3*i, -.31, .22), (1, .4, 1)) for i in range(5)]
@M('haus', (2.4, 2.4, 0, .05), 8, amp=8, yaw=-24)
def _(J): box((1.5, 1.2, 1.1), _c('ffe3b0', .7, .1, bump=.1), None, (0, 0, -.45), bev=.04); outline([(-.98, 0), (.98, 0), (0, .82)], 1.45, _c('d8543a', .6, .2, bump=.4, bscale=12), None, (0, 0, .08), .05); box((.34, .06, .62), _c('7a4526'), None, (0, -.61, -.68), bev=.03); [box((.32, .05, .32), _c('9fd8ff', .1, 1, emit=.15), None, (x, -.61, -.35), bev=.03) for x in (-.48, .48)]; box((.05, .32, .32), _c('9fd8ff', .1, 1), None, (.76, 0, -.35), bev=.03); box((.24, .24, .55), _c('a8584a', .7), None, (.42, .2, .72), bev=.03)
@M('hochhaus', (1.7, 4.1, 0, .15), 6, amp=8, yaw=-26, px=640)
def _(J): B_ = _c('5b86c8', .25, .8); box((1.0, .9, 2.9), B_, None, (0, 0, -.2), bev=.04); [box((.22, .05, .24), _c('ffe9a8' if (i*3+j*5) % 4 else '27456e', .2, .6, emit=.35 if (i*3+j*5) % 4 else 0), None, (-.30+.3*i, -.45, -1.35+.36*j), bev=.02) for i in range(3) for j in range(7)]; [box((.05, .22, .24), _c('ffe9a8', .2, .6, emit=.3), None, (.5, -.27+.27*i, -1.35+.36*j), bev=.02) for i in range(3) for j in range(7) if (i+j) % 3]; box((.6, .55, .2), B_, None, (0, 0, 1.34), bev=.03); cyl(.03, .5, _c('c9cedb'), None, (0, 0, 1.6), bev=0)
@M('kirche', (2.4, 3.6, 0, .15), 6, amp=8, yaw=-24, px=600)
def _(J): W_ = _c('f4ead6', .7, .1); D_ = _c('8a4a3a', .6, .2); box((.8, .8, 1.7), W_, None, (-.35, 0, -.45), bev=.03); cone(.62, .0, 1.2, D_, None, (-.35, 0, .98)).data; box((1.1, .75, 1.0), W_, None, (.45, .02, -.8), bev=.03); outline([(-.62, 0), (.62, 0), (0, .5)], 1.15, D_, None, (.45, .02, -.32), .03).rotation_euler = (rad(90), 0, rad(90)); cyl(.2, .04, _c('fffaf0'), None, (-.35, -.41, .1), (rad(90), 0, 0)); box((.03, .03, .16), _c('2b2f45'), None, (-.35, -.44, .16), bev=0); outline([(-.13, 0), (.13, 0), (.13, .3), (0, .46), (-.13, .3)], .05, _c('7a4526'), None, (-.35, -.41, -1.28), .02); box((.04, .04, .3), _c('ffc02e', metal=.22, emit=.10), None, (-.35, 0, 1.66), bev=0); box((.18, .04, .04), _c('ffc02e', metal=.22, emit=.10), None, (-.35, 0, 1.70), bev=0)
@M('fussball', (1.8, 1.8, 0, 0), 0, anim='spin', tilt=14)
def _(J):
    sph(.75, _c('ffffff', .35, .7), None, seg=72); g5 = (1+5**.5)/2
    for v in [(0, a, b*g5) for a in (-1, 1) for b in (-1, 1)]+[(a, b*g5, 0) for a in (-1, 1) for b in (-1, 1)]+[(b*g5, 0, a) for a in (-1, 1) for b in (-1, 1)]: n = Vector(v).normalized(); o = cyl(.26, .06, _c('22242f', .4, .6), None, n*.728, v=5, bev=.01); o.rotation_euler = n.to_track_quat('Z', 'Y').to_euler()
@M('badewanne', (3.4, 2.1, 0, .1), 14, anim='still_an', px=600)
def _(J):
    W_ = _c('ffffff', .2, 1); lathe([(0, -.65), (.62, -.63), (.85, -.3), (.98, .22), (1.08, .27), (1.06, .32), (.92, .28), (.80, -.2), (0, -.25)], W_, None, (0, 0, 0), .62).scale = (1.3, 1, 1); o = cyl(.93, .04, _c('4fbcff', .05, 1), None, (0, 0, .16), bev=0); o.scale = (1.3, .62, 1); [sph(.13, _c('c98a2e', metal=.7), None, (x, y, -.75)) for x in (-.7, .7) for y in (-.25, .25)]; BL = [sph(r_, _c('ffffff', .1, 1, emit=.1), None, (x, y, .2)) for x, y, r_ in ((-.8, -.1, .2), (-.55, .15, .15), (-.62, -.3, .13), (.75, .1, .17), (.9, -.12, .12))]; tube([(1.15, .1, .0), (1.2, .1, .65), (.95, .05, .72), (.9, .05, .6)], .05, _c('c9cedb', .15, metal=.8))
    def an(u): [setattr(b_.location, 'z', .2+.03*sn(2*math.pi*u+i)) for i, b_ in enumerate(BL)]
    return an
@M('pizza', (2.4, 1.7, 0, 0), 38, amp=18)
def _(J): cyl(1.0, .14, _c('e0a04a', .7, .1, bump=.4, bscale=10), None, (0, 0, 0), bev=.06); torus(.95, .1, _c('d08f3a', .7, .1, bump=.4, bscale=10), None, (0, 0, .05)); cyl(.88, .06, _c('ffd05a', .5, .4, bump=.6, bscale=9), None, (0, 0, .09), bev=.02); [cyl(.15, .05, _c('d8402e', .4, .5), None, (r_*cs(a), r_*sn(a), .14), bev=.02) for r_, a in ((.55, .2), (.6, 1.4), (.5, 2.6), (.62, 3.7), (.55, 5.0), (.1, 1))]; [sph(.05, _c('3f8f4a', .5), None, (r_*cs(a), r_*sn(a), .14), (1.6, .8, .4)) for r_, a in ((.35, .8), (.3, 3), (.7, 2), (.72, 4.4), (.32, 5.4))]
@M('sandwich', (2.4, 1.7, 0, 0), 14, amp=18)
def _(J): br = _c('d9994a', .7, .15, bump=.3, bscale=12); o = [(-.85, -.6), (.85, -.6), (0, .75)]; q = lambda col, z, d, sc=1: setattr(outline([(x*sc, y*sc) for x, y in o], d, col, None, (0, 0, z), min(.05, d*.4)), 'rotation_euler', (0, 0, 0)); q(br, -.38, .26); q(_c('6fc04a', .5, .3), -.2, .08, 1.08); q(_c('d8604a', .5, .4), -.09, .12, 1.0); q(_c('ffd04a', .4, .4), .02, .07, 1.06); q(_c('e8453f', .4, .5), .11, .09, .95); q(br, .29, .26)
@M('teeloeffel', (3.2, 1.2, 0, 0), 20, amp=16, px=600)
def _(J): s_ = _c('c9cedb', .12, 1, metal=.8); o = sph(.42, s_, None, (-1.05, 0, 0), (1.35, 1, .28)); tube([(-.6, 0, .03), (0, 0, .12), (.7, 0, .10), (1.35, 0, .02)], .07, s_); sph(.12, s_, None, (1.38, 0, .02), (1.6, 1, .5)); sph(.36, _c('ffd23e', .5, .3, bump=.6, bscale=30, emit=.3), None, (-1.05, 0, .06), (1.3, 1, .45))
@M('tasse', (2.0, 1.9, .1, 0), 14, amp=16)
def _(J): lathe([(0, -.6), (.42, -.6), (.52, -.45), (.58, .5), (.52, .5), (.46, -.3), (0, -.4)], _c('ff7a26', .25, .9), None, (0, 0, 0), 1); cyl(.52, .03, _c('5a3220', .2, .8), None, (0, 0, .36), bev=0); torus(.28, .07, _c('ff7a26', .25, .9), None, (.72, 0, .02), (rad(90), 0, 0))
@M('apfel', (1.6, 1.8, 0, 0), 4, amp=18)
def _(J): lathe([(0, -.55), (.18, -.62), (.45, -.52), (.68, -.1), (.66, .28), (.4, .52), (.14, .46), (0, .34)], _c('e8302e', .18, 1), None, (0, 0, 0), 1); tube([(0, 0, .36), (.03, 0, .55), (.1, 0, .72)], .035, _c('6a4226')); o = sph(.2, _c('6fc04a', .4), None, (.28, 0, .64), (1.4, .3, .6), (0, rad(-25), 0))
@M('ei', (1.5, 1.8, 0, 0), 0, amp=14)
def _(J): lathe([(0, -.7), (.35, -.64), (.58, -.25), (.52, .2), (.28, .62), (0, .75)], _c('fff0dc', .4, .5), None, (0, 0, 0), 1)
@M('eiswuerfel', (1.8, 1.8, 0, 0), 20, amp=22)
def _(J): box((1.0, 1.0, 1.0), mat('a8dcff', .05, coat=1, alpha=.72), None, (0, 0, 0), (0, 0, rad(30)), bev=.14); [sph(.05+.02*i, _c('ffffff', .2, emit=.3), None, (.2*cs(i*2), .2*sn(i*2), .12*i-.2)) for i in range(4)]
@M('schneemann', (2.2, 2.95, 0, .12), 4, amp=12)
def _(J): W_ = _c('fafcff', .7, .2, bump=.15, bscale=10); [sph(r_, W_, None, (0, 0, z)) for r_, z in ((.68, -.6), (.48, .3), (.34, .92))]; cone(.07, .0, .34, _c('ff8a2e'), None, (0, -.48, .9), (rad(90), 0, 0)); [sph(.045, _c('1c1e2c'), None, (s*.12, -.31, 1.02)) for s in (-1, 1)]; [sph(.05, _c('1c1e2c'), None, (0, -.47, .2+.18*i)) for i in range(3)]; torus(.34, .08, _c('e8453f', .7), None, (0, 0, .64)); [tube([(s*.42, 0, .4), (s*.7, 0, .6), (s*.92, 0, .85)], .03, _c('6a4226')) for s in (-1, 1)]; cyl(.36, .05, _c('2b2f45'), None, (0, 0, 1.16)); cyl(.24, .3, _c('2b2f45'), None, (0, 0, 1.3))
@M('regenschirm', (2.4, 2.6, 0, 0), 4, amp=14)
def _(J):
    for i in range(8):
        v = []; a0 = i*math.pi/4
        for j in range(8):
            for k in range(5): ph = j/7*math.pi*.5; a = a0+k*math.pi/16; b_ = 1-.10*sn(math.pi*k/4)*(j/7); v.append((1.05*sn(ph)*cs(a)*b_, 1.05*sn(ph)*sn(a)*b_, .75*cs(ph)+.35))
        me = bpy.data.meshes.new('u'); me.from_pydata(v, [], [(j*5+k, j*5+k+1, (j+1)*5+k+1, (j+1)*5+k) for j in range(7) for k in range(4)]); o = bpy.data.objects.new('u', me); C.objects.link(o); fin(o, _c('ff7a26' if i % 2 else 'fff1dc', .5)); q = o.modifiers.new('s', 'SOLIDIFY'); q.thickness = .03
    tube([(0, 0, 1.2), (0, 0, 0), (0, 0, -1.0), (.12, 0, -1.18), (.26, 0, -1.02)], .035, _c('7a4526'))
@M('fernseher', (2.4, 2.2, 0, .1), 6, amp=14)
def _(J): box((1.9, .8, 1.35), _c('a8623a', .45, .7), None, (0, 0, -.1), bev=.14); box((1.25, .06, 1.0), _c('7fc4e8', .08, 1, emit=.5), None, (-.2, -.40, -.1), bev=.12); [cyl(.1, .08, _c('fff1dc'), None, (.70, -.42, z), (rad(90), 0, 0)) for z in (.25, -.05)]; [box((.26, .03, .03), _c('5a3220'), None, (.70, -.41, -.35-.09*i), bev=0) for i in range(3)]; [tube([(0, 0, .55), (s*.25, 0, .85), (s*.5, 0, 1.12)], .025, _c('c9cedb', metal=.7)) for s in (-1, 1)]; [cone(.05, .07, .25, _c('5a3220'), None, (x, 0, -.9)) for x in (-.7, .7)]
@M('handy', (1.5, 2.6, 0, 0), 0, amp=20)
def _(J): box((1.1, .14, 2.2), _c('2b2f45', .2, 1), bev=.1); box((.98, .02, 2.02), _c('5a8cff', .1, 1, emit=.55), None, (0, -.07, 0), bev=.01); [box((.2, .02, .2), _c(('ff7a26', 'ffc531', '6fd08a', 'ff6a9a', '8f7aff', 'ffffff')[(i+j*3) % 6], .3, emit=.4), None, (-.3+.3*i, -.085, .55-.32*j), bev=.04) for i in range(3) for j in range(4)]
@M('laptop', (2.6, 2.0, 0, .05), 14, amp=14)
def _(J): box((2.0, 1.25, .1), _c('b4b9cc', .3, .7, metal=.3), None, (0, 0, -.65), bev=.04); box((1.7, .62, .02), _c('2b2f45'), None, (0, .14, -.59), bev=.01); e = empty(None, (0, .60, -.60)); e.rotation_euler = (rad(-14), 0, 0); box((2.0, .08, 1.35), _c('b4b9cc', .3, .7, metal=.3), e, (0, 0, .68), bev=.04); box((1.82, .02, 1.17), _c('16324a', .1, 1, emit=.7), e, (0, -.045, .68), bev=.01); [box((.9-.2*(i % 3), .01, .05), _c('8ff5c0', .3, emit=1.2), e, (-.35-.1*(i % 3)+.0, -.06, 1.05-.17*i), bev=0) for i in range(5)]
@M('computer_alt', (2.8, 2.2, 0, 0), 8, amp=12)
def _(J): W_ = _c('d8d2bf', .5, .3); box((1.7, 1.0, .4), W_, None, (0, 0, -.65), bev=.06); box((1.35, .9, 1.1), W_, None, (0, 0, .12), bev=.1); box((1.0, .05, .76), _c('10382a', .1, 1, emit=.5), None, (0, -.45, .15), bev=.08); [box((.55-.12*(i % 2), .02, .05), _c('8fff9a', .3, emit=1.5), None, (-.12-.06*(i % 2), -.49, .35-.14*i), bev=0) for i in range(4)]; box((1.7, .5, .1), W_, None, (0, -.95, -.82), bev=.03); box((1.5, .36, .04), _c('8d8776'), None, (0, -.95, -.75), bev=.01)
@M('mikrowelle', (2.8, 1.9, 0, 0), 8, amp=14)
def _(J): box((2.3, 1.1, 1.35), _c('e6e9f2', .3, .8), bev=.09); box((1.45, .05, 1.0), _c('22242f', .1, 1), None, (-.33, -.55, 0), bev=.04); box((1.15, .03, .7), _c('ffb94a', .2, .6, emit=.6), None, (-.33, -.575, 0), bev=.05); box((.36, .04, .16), _c('0f2a1c', .2, 1, emit=.2), None, (.76, -.56, .42), bev=.02); [cyl(.05, .04, _c('8d93a8'), None, (.65+.11*i, -.565, .12-.16*j), (rad(90), 0, 0)) for i in range(3) for j in range(3)]; cyl(.035, .9, _c('8d93a8', metal=.6), None, (.44, -.63, 0))
@M('radio', (2.6, 2.2, 0, .1), 6, amp=14)
def _(J): box((2.0, .6, 1.1), _c('e8453f', .3, .9), None, (0, 0, -.2), bev=.2); cyl(.38, .05, _c('fff1dc', .6, .1, bump=.6, bscale=40), None, (-.5, -.31, -.2), (rad(90), 0, 0)); box((.8, .03, .24), _c('fff1dc', emit=.3), None, (.42, -.31, .05), bev=.03); box((.03, .03, .22), _c('e8453f'), None, (.5, -.33, .05), bev=0); [cyl(.13, .1, _c('2b2f45'), None, (.2+.44*i, -.34, -.42), (rad(90), 0, 0)) for i in range(2)]; tube([(.8, 0, .35), (.95, 0, .8), (1.1, 0, 1.2)], .02, _c('c9cedb', metal=.7))
@M('kamera', (2.2, 1.8, 0, .05), 6, amp=18)
def _(J): box((1.7, .6, 1.0), _c('2b2f45', .5, .5), None, (0, 0, -.1), bev=.1); box((1.7, .62, .3), _c('c9cedb', .3, .7, metal=.4), None, (0, 0, .36), bev=.08); box((.5, .5, .24), _c('c9cedb', .3, .7, metal=.4), None, (0, 0, .58), bev=.06); cyl(.42, .5, _c('1c1e2c', .3, .8), None, (0, -.45, -.08), (rad(90), 0, 0), bev=.04); cyl(.30, .02, _c('5a7aff', .03, 1, emit=.2), None, (0, -.71, -.08), (rad(90), 0, 0), bev=0); cyl(.1, .1, _c('e8453f'), None, (.6, 0, .56)); box((.3, .05, .16), _c('fff6c0', emit=.6), None, (-.55, -.31, .38), bev=.03)
@M('mikroskop', (1.9, 2.8, 0, .08), 6, amp=18)
def _(J): W_ = _c('f4f1ea', .3, .7); D_ = _c('2b2f45'); box((1.0, .9, .16), D_, None, (0, 0, -1.05), bev=.05); tube([(.3, .1, -1), (.5, .1, -.3), (.3, .1, .4)], .13, W_); e = empty(None, (0, 0, .2)); e.rotation_euler = (0, rad(-18), 0); cyl(.17, 1.0, W_, e, (0, 0, .3)); cyl(.12, .35, D_, e, (0, 0, .92)); cyl(.10, .3, D_, e, (0, 0, -.32)); box((.8, .6, .08), D_, None, (0, 0, -.5), bev=.02); cyl(.12, .2, _c('ff7a26'), None, (.52, 0, -.2), (rad(90), 0, 0))
@M('schluessel', (2.4, 1.2, 0, 0), 0, amp=22)
def _(J): g_ = _c('ffc02e', .18, 1, metal=.22, emit=.10); torus(.36, .1, g_, None, (-.72, 0, 0), (rad(90), 0, 0)); cyl(.08, 1.3, g_, None, (.28, 0, 0), (0, rad(90), 0)); [box((.13, .1, h_), g_, None, (x, 0, -h_/2), bev=.02) for x, h_ in ((.55, .28), (.78, .36))]
@M('schloss', (1.6, 2.0, 0, 0), 0, amp=18)
def _(J): g_ = _c('ffc02e', .2, .9, metal=.22, emit=.10); box((1.15, .42, .95), g_, None, (0, 0, -.35), bev=.12); tube([(-.34, 0, .1), (-.34, 0, .55), (0, 0, .85), (.34, 0, .55), (.34, 0, .1)], .085, _c('c9cedb', .15, 1, metal=.8)); cyl(.12, .04, _c('2b2f45'), None, (0, -.22, -.28), (rad(90), 0, 0)); box((.09, .04, .26), _c('2b2f45'), None, (0, -.22, -.45), bev=.01)
@M('werkzeugkasten', (2.4, 1.8, 0, .05), 10, amp=16)
def _(J): R_ = _c('e8453f', .35, .7); box((1.9, .85, .75), R_, None, (0, 0, -.35), bev=.06); box((1.94, .89, .22), _c('b8302c', .35, .7), None, (0, 0, .1), bev=.05); tube([(-.5, 0, .2), (-.45, 0, .55), (0, 0, .62), (.45, 0, .55), (.5, 0, .2)], .055, _c('2b2f45')); [box((.16, .06, .22), _c('c9cedb', metal=.6), None, (x, -.45, .0), bev=.02) for x in (-.6, .6)]
@M('batterie', (1.3, 2.1, 0, 0), 4, amp=20)
def _(J): cyl(.42, 1.3, _c('2b2f45', .3, .8), None, (0, 0, -.2), bev=.04); cyl(.425, .45, _c('ffc02e', .25, .9, metal=.22, emit=.10), None, (0, 0, .38), bev=.04); cyl(.16, .16, _c('c9cedb', metal=.7), None, (0, 0, .68)); outline([(.05, .42), (-.2, -.04), (-.02, -.04), (-.07, -.42), (.2, .08), (.02, .08)], .06, _c('ffd23e', emit=.6), None, (0, -.44, -.35), .015)
@M('magnet', (2.0, 2.1, 0, 0), 0, amp=18)
def _(J): R_ = _c('e8302e', .25, .9); tube([(-.6, 0, -.35), (-.6, 0, .2), (0, 0, .8), (.6, 0, .2), (.6, 0, -.35)], .22, R_); [cyl(.225, .34, _c('dfe4f0', .2, .9, metal=.6), None, (s*.6, 0, -.55), bev=.03) for s in (-1, 1)]
@M('kompass', (2.0, 2.0, 0, 0), 26, anim='still_an')
def _(J):
    g_ = _c('ffc02e', .2, .9, metal=.22, emit=.10); cyl(.85, .2, g_, None, (0, 0, 0), bev=.06); cyl(.72, .04, _c('fffaf0'), None, (0, 0, .11), bev=0); N_ = empty(None, (0, 0, .17)); [outline([(0, .58*s), (.11, 0), (-.11, 0)], .05, _c('e8302e' if s > 0 else '2b2f45'), N_, (0, 0, 0), .01, (rad(-90), 0, 0)) for s in (1, -1)]; cyl(.06, .08, g_, None, (0, 0, .2))
    def an(u): N_.rotation_euler.z = rad(-30+34*sn(2*math.pi*u)*cs(4*math.pi*u))
    return an
@M('landkarte', (2.6, 2.0, 0, 0), 0, amp=12)
def _(J): [box((.72, .04, 1.6), _c('f0e0b0', .8, .05), None, (-.72+.72*i, .06*(i % 2), 0), (0, 0, rad(10 if i % 2 else -10)), bev=.01) for i in range(3)]; tube([(-.85, -.08, -.4), (-.3, -.06, .1), (.2, -.08, -.1), (.7, -.12, .4)], .02, _c('e8302e')); [box((.26, .03, .06), _c('e8302e'), None, (.72, -.12, .42), (0, a, 0), bev=.01) for a in (.78, -.78)]; [sph(.16, _c(c, .8, 0), None, (x, 0, z), (1.4, .15, .8)) for x, z, c in ((-.7, .4, '6fc07a'), (.05, -.45, '6fc07a'), (.6, -.3, '7ab8e8'))]
@M('koffer', (2.2, 2.0, 0, .05), 8, amp=16)
def _(J): B_ = _c('a86a3c', .4, .6); box((1.7, .6, 1.15), B_, None, (0, 0, -.2), bev=.12); [box((.13, .63, 1.17), _c('6a4226'), None, (x, 0, -.2), bev=.02) for x in (-.5, .5)]; tube([(-.25, 0, .38), (-.22, 0, .58), (.22, 0, .58), (.25, 0, .38)], .05, _c('6a4226')); cyl(.18, .03, _c('ffc531'), None, (0, -.31, -.1), (rad(90), 0, 0))
@M('golfschlaeger', (2.2, 2.8, 0, 0), 0, amp=12)
def _(J): cyl(.045, 2.3, _c('c9cedb', .2, .8, metal=.7), None, (0, 0, .1), (0, rad(28), 0)); cyl(.075, .6, _c('2b2f45'), None, (.42, 0, .9), (0, rad(28), 0)); sph(.3, _c('c9cedb', .15, 1, metal=.7), None, (-.72, 0, -.98), (1.2, .7, .55)); sph(.13, _c('ffffff', .5, bump=.8, bscale=40), None, (-1.0, -.1, -.6)).hide_render = True
@M('golfball', (1.0, 1.0, 0, 0), 0, anim='spin', px=260)
def _(J): sph(.42, _c('ffffff', .35, .7, bump=1.2, bscale=26), None, seg=64)
@M('fackel_kerze', (1.1, 2.3, 0, 0), 4, anim='still_an')
def _(J):
    cyl(.3, 1.3, _c('fff1dc', .5, .4, sss=.2), None, (0, 0, -.45), bev=.06); cyl(.02, .18, _c('2b2f45'), None, (0, 0, .27), bev=0); F_ = empty(None, (0, 0, .3)); lathe([(0, 0), (.15, .1), (.17, .25), (.08, .5), (0, .72)], _c('ff7a10', .6, 0, emit=.8), F_, sy=1); lathe([(0, .04), (.08, .12), (.08, .22), (0, .42)], _c('ffd23e', .6, 0, emit=1.1), F_, sy=1).location = (0, -.12, 0)
    def an(u): F_.scale = (1, 1, 1+.10*sn(6*math.pi*u)); F_.rotation_euler.y = rad(5*sn(4*math.pi*u))
    return an
