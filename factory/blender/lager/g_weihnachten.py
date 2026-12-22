"""Weihnachten und alte Astronomie (22.12.2026): Bethlehem, Stall, Stern, Kamel, Besen, Schriftrolle, Himmelsglobus; Figuren kepler, astronom_cn, weiser"""
ROLLEN.update({
 'kepler': dict(skin='hell', hair='3a2a20', style='kurz', top='262a3e', innen='4a5070', leg='1c2030', shoe='15131c', out='robe', bart='voll', kragen=1, h=1.1),
 'astronom_cn': dict(skin='f3c9a0', hair='2a2a30', style='kurz', top='1f7f8c', innen='ffcf4a', leg='1f5f6c', shoe='1a1a22', out='robe', bart='schnauz', hut='gelehrter', h=1.08),
 'weiser': dict(skin='mittel', hair='2b1a12', style='keine', top='6a3fc0', innen='ffcf4a', leg='3a2470', shoe='5a3a26', out='robe', bart='voll', hut='turban', turban='fff1d8', h=1.1)})
def _licht(): return _c('ffd98a', .3, .3, emit=1.1)
@M('bethlehem', (4.1, 3.0, 0, .35), 14, anim='still', px=1000)
def _(J):     # kleine Stadt aus Lehmhaeusern auf einer Sandinsel, Fenster leuchten
    _boden('e2bd7c', 'a8703c', 23, 0, .07); L_ = _licht(); rr = _rnd.Random(5)
    for i, (x, y, w_, h_, k) in enumerate(((-1.15, .35, .62, .62, 1), (-.55, .75, .70, .95, 0), (.12, .85, .62, 1.22, 1), (.78, .65, .66, .80, 0), (1.28, .22, .55, .55, 1), (-.35, .15, .56, .52, 0), (.42, .15, .60, .60, 1), (-.95, -.25, .46, .40, 0), (.98, -.28, .46, .38, 0))):
        W_ = _c(('f0d6a4', 'e6c48c', 'f6e2b8')[i % 3], .85, .05, bump=.25, bscale=9); box((w_, w_*.95, h_), W_, None, (x, y, h_/2), bev=.05); box((w_*1.08, w_*1.03, .07), W_, None, (x, y, h_), bev=.03)
        if k: sph(w_*.36, W_, None, (x, y, h_+.02), (1, 1, .85))
        yy = y-w_*.475-.01; outline([(-.075, 0), (.075, 0), (.075, .17), (0, .25), (-.075, .17)], .04, _c('6a3f22', .7), None, (x+.08*rr.choice((-1, 1)), yy, .02), .01); [box((.10, .03, .13), L_, None, (x+dx*w_*.28, yy, h_*.70), bev=.02) for dx in ((-1, 1) if w_ > .55 else (0,))]
    for x, y, h_ in ((-1.55, .05, .95), (1.62, .62, 1.05), (-.05, -.35, .62)):
        tube([(x, y, 0), (x+.05, y, h_*.5), (x+.02, y, h_)], .045, _c('8a5a34', .85, .02, bump=.6, bscale=20)); [tube([(x+.02, y, h_), (x+.02+.20*cs(a), y+.20*sn(a), h_+.10), (x+.02+.40*cs(a), y+.40*sn(a), h_-.10)], .040, _c('3f9a4c', .7, .1)) for a in [i*math.pi/3.5 for i in range(7)]]
@M('stall', (3.3, 2.9, 0, .15), 8, anim='still', px=820)
def _(J):     # offener Stall mit Krippe, warmes Licht
    H_ = _c('8a5630', .8, .05, bump=.5, bscale=14); H2 = _c('6e4224', .85, .05, bump=.5, bscale=14); S_ = _c('f0c24e', .9, .02, bump=.9, bscale=26); [box((.14, .14, 1.55), H2, None, (x, y, -.32), bev=.03) for x in (-1.15, 1.15) for y in (-.5, .6)]; [box((2.35, .07, .22), H_, None, (0, .62, -1.0+.25*i), bev=.02) for i in range(6)]
    [box((.07, 1.05, .22), H_, None, (s*1.16, .08, -1.0+.25*i), bev=.02) for s in (-1, 1) for i in range(6)]; [_noisy(box((1.62, 1.55, .16), S_, None, (s*.70, .0, .80), (0, rad(s*34), 0), bev=.05), .02, 3, 2) for s in (-1, 1)]; box((3.0, 1.7, .10), _c('c89a54', .9, .02, bump=.4), None, (0, .05, -1.13), bev=.04)
    K_ = empty(None, (0, -.28, -.68)); [box((.95, .06, .18), H_, K_, (0, s*.24, .06), (rad(s*-24), 0, 0), bev=.02) for s in (-1, 1)]; [tube([(x, -.26, -.34), (x, .22, .16)], .045, H2, K_) for x in (-.4, .4)]; [tube([(x, .26, -.34), (x, -.22, .16)], .045, H2, K_) for x in (-.4, .4)]; _noisy(sph(.30, S_, K_, (0, 0, .14), (1.55, .8, .55)), .12, 4, 3); sph(.13, _licht(), K_, (0, -.02, .32), (1.5, .8, .6)); sph(.12, _licht(), None, (0, .35, .42))
@M('stern8', (2.7, 2.7, 0, 0), 0, amp=16)
def _(J): G_ = _c('ffc52e', .14, 1, metal=.25, emit=.35); outline([((1.2 if i % 4 == 0 else .72 if i % 2 == 0 else .34)*sn(i*math.pi/8), (1.2 if i % 4 == 0 else .72 if i % 2 == 0 else .34)*cs(i*math.pi/8)) for i in range(16)], .30, G_, None, bev=.11); sph(.24, _c('fff4c8', .1, 1, emit=.8), None, (0, -.14, 0), (1, .5, 1))
@M('besen', (1.7, 3.6, 0, 0), 0, amp=20, px=620)
def _(J): cyl(.07, 2.0, _c('b5773e', .6, .3, bump=.2), None, (0, 0, .62)); cyl(.17, .24, _c('e8453f', .4, .5), None, (0, 0, -.42)); B_ = _c('f0c24e', .85, .05, bump=.8, bscale=40); [tube([(.11*cs(a)*q, .11*sn(a)*q, -.48), (.24*cs(a)*q, .20*sn(a)*q, -.95), (.46*cs(a)*q, .34*sn(a)*q, -1.55)], .042, B_) for q, n in ((1, 16), (.55, 9), (.1, 2)) for a in [2*math.pi*i/n for i in range(n)]]
@M('schriftrolle', (2.6, 2.7, 0, 0), 0, amp=14)
def _(J):
    P_ = _c('f7e3b4', .85, .03, bump=.15, bscale=6); box((1.7, .05, 1.75), P_, None, (0, 0, 0), bev=.02); [(cyl(.13, 1.75, P_, None, (0, -.02, z), (0, rad(90), 0)), cyl(.07, 2.1, _c('8a4a2a', .4, .6), None, (0, -.02, z), (0, rad(90), 0)), [sph(.11, _c('ffc02e', .2, 1, metal=.5), None, (x, -.02, z)) for x in (-1.08, 1.08)]) for z in (-.92, .92)]
    T_ = _c('5a3420', .8, 0); [[box((.10, .015, .018), T_, None, (.55-.36*k, -.03, .58-.17*i), (0, rad((i*37+k*61) % 50-25), 0), bev=0) for i in range(7)] for k in (0, 1)]; [box((.018, .015, .11), T_, None, (.55-.36*k+.02*((i % 3)-1), -.03, .58-.17*i), bev=0) for k in (0, 1) for i in range(7)]
    R_ = _c('d8342c', .5, .3, emit=.15); sph(.11, R_, None, (-.42, -.03, -.35), (1, .3, 1)); [tube([(-.42, -.035, -.30), (-.42+.10*k, -.035, .05), (-.42+.24*k, -.035, .42)], .018, R_) for k in (-1, -.5, 0, .5, 1)]
@M('armillar', (2.3, 2.9, 0, -.1), 8, anim='still_an')
def _(J):     # Himmelsglobus aus Ringen
    G_ = _c('e0a030', .2, .8, metal=.6); D_ = _c('6a4028', .4, .5); cyl(.5, .12, D_, None, (0, 0, -1.35)); cyl(.08, .5, D_, None, (0, 0, -1.08)); E_ = empty(None, (0, 0, .05)); [torus(.95, .035, G_, E_, (0, 0, 0), r) for r in ((rad(90), 0, 0), (0, rad(90), 0), (0, 0, 0))]; torus(.97, .07, G_, E_, (0, 0, 0), (rad(23), 0, 0)); sph(.24, _c('3f8fe8', .3, .8), E_, (0, 0, 0)); [sph(.075, _c(c, .3, .7, emit=.2), E_, (.95*cs(a), .95*sn(a)*cs(rad(23)), .95*sn(a)*sn(rad(23)))) for a, c in ((-.6, 'ffb06a'), (-1.7, 'ffe08a'), (2.4, 'e8453f'))]
    def an(u): E_.rotation_euler = (rad(12), rad(8), 2*math.pi*u)
    return an
@M('kamel', (3.2, 3.0, 0, .1), 6, anim='still_an', px=720)
def _(J):     # Dromedar, geht
    F_ = _c('d9a566', .85, .05, bump=.3, bscale=22); D_ = _c('b07c44', .85, .05); K_ = _c('241a22', .2, 1); B_ = empty(None); sph(.62, F_, B_, (0, 0, .05), (1.35, .72, .80)); sph(.36, F_, B_, (-.05, 0, .58), (1.0, .75, 1.05)); tube([(.62, 0, .10), (1.02, 0, .28), (1.10, 0, .92)], .17, F_, B_); sph(.24, F_, B_, (1.18, 0, 1.08), (1.35, .85, .9)); sph(.15, D_, B_, (1.42, 0, 1.00), (1, .9, .8)); [sph(.045, K_, B_, (1.26, s*.17, 1.18)) for s in (-1, 1)]; [sph(.07, D_, B_, (1.02, s*.13, 1.30), (.6, .6, 1.3)) for s in (-1, 1)]; tube([(-.80, 0, .15), (-1.0, 0, -.05), (-.98, 0, -.35)], .04, D_, B_)
    [box((.62, .98, .05), _c('c8324a', .8, .05, bump=.3), B_, (-.05, 0, .42), bev=.02), torus(.40, .05, _c('ffc02e', .3, .6), B_, (-.05, 0, .40), scale=(1.0, 1.05, .8))]; LG = [(tube([(x, s*.26, -.2), (x, s*.26, -.7), (x, s*.26, -1.2)], .085, F_, B_), x, s, p) for x, s, p in ((.52, -1, 0), (.52, 1, .5), (-.55, -1, .75), (-.55, 1, .25))]; HF = [sph(.12, D_, B_, (0, 0, 0), (1.2, 1, .6)) for _ in LG]
    def an(u):
        B_.location.z = .02*sn(4*math.pi*u)
        for (o, x, s, p), h in zip(LG, HF): q = .22*sn(2*math.pi*(u+p)); z = .10*max(0, cs(2*math.pi*(u+p))); setp(o, [(x, s*.26, -.2), (x+q*.35+.05, s*.26, -.68), (x+q, s*.26, -1.2+z)]); h.location = (x+q+.03, s*.26, -1.24+z)
    return an
