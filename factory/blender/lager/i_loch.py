"""Schwarzes Loch und Spaghetti (22.12.2026, Short sl-reise-3d): Nudelteller, Gabel mit Nudeln, Einbahn-Schild, Autobahn"""
import random as _rnd
def _nudeln(par, R, h, n, r=.052, seed=1, z0=0., loch=0.):
    g = _rnd.Random(seed); N_ = [_c('ffd873', .32, .55, sss=.12), _c('f7c653', .32, .55, sss=.12), _c('ffe39a', .32, .55, sss=.12)]
    for i in range(n):
        a = g.uniform(0, 6.283); q = (i+.5)/n; rr = R*math.sqrt(1-.93*q)*g.uniform(.62, 1.); zz = z0+h*q**.8; L = g.uniform(1.7, 4.2)*g.choice((-1, 1)); cx, cy = g.gauss(0, .10)*R, g.gauss(0, .10)*R; w = g.uniform(.03, .09)
        tube([(cx+(rr+w*sn(5*u+i))*cs(a+L*u), cy+(rr+w*sn(5*u+i))*.96*sn(a+L*u), zz+w*sn(7*u+i*2)+(-.10*(abs(u-.5)*2)**3)) for u in [k/11 for k in range(12)]], r, N_[i % 3], par)
@M('nudelteller', (3.9, 2.7, 0, .22), 24, anim='still', px=1100)
def _(J):     # Teller Spaghetti mit Tomatensauce, Fleischbaellchen, Basilikum
    W_ = _c('f6f7ff', .16, 1.); lathe([(0, -.42), (.85, -.42), (.95, -.36), (1.25, -.26), (1.78, -.05), (1.84, 0), (1.78, .02), (1.22, -.16), (.9, -.24), (0, -.26)], W_, None, sy=1); torus(1.70, .035, _c('3f8cff', .2, 1), None, (0, 0, .012))
    _nudeln(None, 1.16, .78, 74); S_ = _c('d8261c', .22, .9, bump=.35, bscale=5); o = sph(.74, S_, None, (0, 0, .50), (1, 1, .52), seg=96)
    for v in o.data.vertices: a = math.atan2(v.co.y, v.co.x); q = 1+.17*sn(3*a+.6)+.10*sn(7*a); e = max(0, 1-abs(v.co.z)/.74); v.co.x *= 1+(q-1)*e; v.co.y *= 1+(q-1)*e; v.co.z += .05*noise.noise(v.co*4)
    for x, y, z, r_ in ((-.30, -.32, .86, .25), (.33, -.20, .88, .27), (.02, .22, .98, .25)): b = sph(r_, _c('7c3a1e', .6, .3, bump=.6, bscale=9), None, (x, y, z), seg=48)
    B_ = _c('3fae3a', .35, .6)
    for a in (.5, 2.4, 4.3): l = sph(.20, B_, None, (.02+.14*cs(a), -.18+.14*sn(a), 1.13), (1.25, .62, .20), (0, rad(-18), a))
@M('gabel', (1.5, 3.9, 0, .12), 8, amp=22, px=760)
def _(J):     # Gabel, unten Nudelknaeuel aufgewickelt
    G_ = _c('dfe5f5', .14, 1., metal=.75); tube([(0, 0, 1.95), (0, .02, 1.2), (0, .05, .4), (0, 0, -.35)], .075, G_); sph(.12, G_, None, (0, 0, 1.92), (1.1, .8, 1.5)); box((.62, .10, .34), G_, None, (0, 0, -.42), bev=.05); [tube([(x, 0, -.5), (x, -.02, -.95), (x*.92, .04, -1.5)], .048, G_) for x in (-.255, -.085, .085, .255)]
    g = _rnd.Random(4); N_ = [_c('ffd873', .32, .55, sss=.12), _c('f7c653', .32, .55, sss=.12)]
    for i in range(24): z = -.72-.72*i/23; R = .30+.24*sn(math.pi*(i+.5)/24); a = g.uniform(0, 6.28); tube([(R*cs(a+u*6.6), R*sn(a+u*6.6), z+.05*sn(a+9*u)) for u in [k/12 for k in range(13)]], .055, N_[i % 2])
    [tube([(x, -.25, -1.3), (x*1.25+.04, -.27, -1.55), (x*1.1, -.2, -1.74-.08*i)], .052, N_[i % 2]) for i, x in enumerate((-.22, .02, .24))]
@M('einbahn', (2.3, 3.7, 0, -.30), 3, amp=9, px=760)
def _(J):     # blaues Einbahn-Schild, Pfeil zeigt nach unten
    P_ = _c('b9c0d2', .25, .7, metal=.6); cyl(.075, 3.3, P_, None, (0, .10, -.55), bev=.02); outline(rrect(1.96, 1.96, .16), .12, _c('ffffff', .25, .9), None, (0, 0, .50), .03); outline(rrect(1.80, 1.80, .12), .10, _c('1668e8', .22, 1., emit=.12), None, (0, -.045, .50), .03)
    outline([(.17, .66), (.17, -.10), (.50, -.10), (0, -.68), (-.50, -.10), (-.17, -.10), (-.17, .66)], .09, _c('ffffff', .3, .8, emit=.25), None, (0, -.10, .50), .025); [cyl(.05, .05, P_, None, (0, -.10, .50+z), (rad(90), 0, 0), bev=.01) for z in (-.80, .80)]
@M('autobahn', (6.6, 1.2, 0, 0), 26, anim='still', px=1300)
def _(J):     # Strassenstueck quer durchs Bild
    box((6.3, 1.5, .16), _c('454b63', .75, .1, bump=.2, bscale=20), None, (0, 0, -.05), bev=.05); [box((6.3, .05, .02), _c('ffffff', .5, .2), None, (0, y, .04), bev=.005) for y in (-.62, .62)]; [box((.42, .06, .02), _c('ffffff', .5, .2), None, (-2.8+.80*i, 0, .04), bev=.005) for i in range(8)]; [box((6.3, .06, .10), _c('c9cedb', .3, .5, metal=.5), None, (0, y, .16), bev=.02) for y in (.80,)]
