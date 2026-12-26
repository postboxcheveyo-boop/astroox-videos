"""Zwei Sonnen: Solarheizung (Bild 0 kalt bis 20 gluehend), Sonnencreme im Eisblock, Lagerfeuer, blaue Daunenjacke, Garderobe (26.12.2026, Short zwei-sonnen)"""
@M('solarheizung', (3.3, 4.0, 0, .12), 9, anim='still_an', px=1000, frames=21)
def _(J):
    B = empty(None); B.rotation_euler = (0, 0, rad(-14)); W_ = _c('fff1dc', .3, .8); O_ = _c('ff7a26', .25, .9); D_ = _c('22253a', .5, .3); S_ = _c('c9cedb', .2, .7, metal=.6); G_ = _c('6f7690', .3, .5, metal=.5)
    box((2.35, .85, 1.45), W_, B, (0, 0, -.95), bev=.22); box((2.42, .90, .20), O_, B, (0, 0, -.32), bev=.08); box((1.95, .10, .86), D_, B, (0, -.42, -.98), bev=.05)
    K = []
    for i in range(4):
        z = -1.29+i*.205; m = _c('ff5a14', .4, .2, emit=.01); K.append(m); tube([(-.86+.215*k, -.475, z+(.028 if k % 2 else -.028)) for k in range(9)], .050, m, B)
    [cyl(.022, 1.86, S_, B, (0, -.545, -1.36+i*.255), (0, rad(90), 0), bev=0) for i in range(4)]; [cyl(.024, .88, S_, B, (x, -.555, -.98), bev=0) for x in (-.62, 0, .62)]
    [sph(.13, D_, B, (s*.85, y, -1.68), (1, 1, .7), seg=24) for s in (-1, 1) for y in (-.25, .25)]; tube([(-.50, 0, -.24), (-.42, 0, -.02), (0, 0, .03), (.42, 0, -.02), (.50, 0, -.24)], .055, O_, B)
    cyl(.09, 1.1, S_, B, (.82, .22, .2), bev=.02); tube([(.82, .22, .40), (.6, .22, .62), (.12, .20, .92)], .075, S_, B)      # Mast
    T = empty(B, (.0, .10, 1.16)); T.rotation_euler = (rad(-28), rad(-4), rad(5)); box((2.75, .12, 1.55), S_, T, (0, 0, 0), bev=.05); box((2.60, .06, 1.40), _c('12327e', .12, 1), T, (0, -.055, 0), bev=.02)
    for i in range(5):
        for k in range(3): box((.475, .03, .425), _c('2456c8' if (i+k) % 2 else '1d47b0', .10, 1), T, (-1.03+i*.515, -.088, -.455+k*.455), bev=.03)
    tube([(.78, .10, .62), (1.12, .02, .1), (1.10, -.05, -.35)], .032, D_, B)
    I = [m.node_tree.nodes['Principled BSDF'].inputs for m in K]; a, b, c = srgb('4a4f66'), srgb('ff2a06'), srgb('ff8a1e')
    def an(u):
        q = min(1, u*21/20); mix_ = lambda p, r, k: tuple(x+(y-x)*k for x, y in zip(p[:3], r[:3]))+(1,); col = mix_(a, b, min(1, q*2.2)) if q < .45 else mix_(b, c, (q-.45)/.55*.55)
        for i in I: i['Base Color'].default_value = col; i['Emission Color'].default_value = col; i['Emission Strength'].default_value = 1.25*q**1.2
    return an

@M('creme_eis', (2.5, 3.5, 0, -.12), 8, anim='sway', amp=14, px=760, step=2, frames=40)
def _(J):
    B = empty(None); Y = _c('ffb21e', .25, .9); W_ = _c('fffdf6', .3, .8); F = empty(B); F.rotation_euler = (0, rad(7), 0)
    lathe([(0, -1.05), (.58, -1.05), (.64, -.95), (.62, .35), (.40, .72), (.30, .78), (0, .78)], Y, F, sy=.62); cyl(.30, .48, W_, F, (0, 0, 1.0), bev=.05); outline(rrect(.94, .98, .12), .06, W_, F, (0, -.375, -.30), .02); sph(.20, _c('ff8410', .3), F, (0, -.41, -.12), (1, .3, 1)); [box((.05, .04, .12), _c('ff8410', .3), F, (.30*sn(a), -.41, -.12+.30*cs(a)), (0, a, 0), bev=.01) for a in [i*math.pi/4 for i in range(8)]]
    text('LSF 50', .22, _c('1f7ae0'), F, (0, -.415, -.60), .01, bevel=.004)
    E = mat('8fd6ff', .04, coat=1, alpha=.24, emit=.12); o = box((1.95, 1.25, 2.15), E, B, (0, 0, -.34), (0, 0, 0), bev=.20); [box((d, .05, .05), mat('eaf8ff', .1, coat=1, alpha=.65), B, (x, -.64, z), (0, rad(r), 0), bev=.02) for x, z, d, r in ((-.62, .42, .5, 52), (-.50, .30, .30, 52), (.62, -.92, .42, 52))]
    S_ = _c('f6fbff', .75, .1, bump=.4, bscale=14); [_noisy(sph(r, S_, B, (x, y, z), (1.25, 1, .55), seg=40), .10, 3, i) for i, (x, y, z, r) in enumerate(((-.62, -.1, .74, .38), (.62, -.05, .74, .40), (0, .28, .76, .42), (.34, -.42, .72, .25), (-.28, -.44, .72, .24)))]; _noisy(sph(.30, S_, F, (0, 0, 1.24), (1.15, 1, .5), seg=40), .08, 3, 9)
    I_ = mat('c4e9ff', .05, coat=1, alpha=.80); [cone(.085*q, .0, .62*q, I_, B, (x, y, .60-.30*q), (rad(180), 0, 0), bev=0) for x, y, q in ((-.86, -.60, 1.0), (-.66, -.62, .62), (-.36, -.63, 1.15), (.10, -.64, .55), (.46, -.63, .95), (.78, -.60, 1.25), (.92, -.52, .7))]

@M('lagerfeuer', (3.4, 3.3, 0, .32), 10, anim='still_an', px=900, frames=20)
def _(J):
    H_ = _c('7a4a28', .85, .05, bump=.7, bscale=9); E_ = _c('e8b878', .7, .1); G_ = _c('8d92a6', .85, .1, bump=.4, bscale=8)
    for i in range(12):
        a = 2*math.pi*i/12+.2; _noisy(sph(.24+.05*(i % 3), G_, None, (1.28*cs(a), .85*sn(a), -1.08), (1.1, 1, .8), seg=32), .14, 2.4, i)
    for a, z, r in ((18, -.92, 5), (-24, -.80, -6), (80, -.86, 8), (128, -.70, -10)):
        e = empty(None, (0, 0, z)); e.rotation_euler = (0, rad(r), rad(a)); cyl(.17, 1.95, H_, e, (0, 0, 0), (0, rad(90), 0), bev=.03); [cyl(.145, .03, E_, e, (s*.985, 0, 0), (0, rad(90), 0), bev=.005) for s in (-1, 1)]
    [sph(.10, _c('ff5a14', .5, 0, emit=2.2), None, (.42*cs(i*2.3), .3*sn(i*2.3)-.15, -.92), seg=16) for i in range(9)]
    P_ = [empty(None, (x, y, -.82)) for x, y in ((0, 0), (-.46, -.10), (.46, -.08), (-.22, -.24), (.24, -.26), (0, -.36))]
    for e, (r_, h, c_, em) in zip(P_, ((.66, 2.35, 'ff4a08', .75), (.42, 1.45, 'ff6a10', .85), (.42, 1.6, 'ff6a10', .85), (.36, 1.25, 'ff9a18', .95), (.36, 1.1, 'ff9a18', .95), (.34, .85, 'ffd23e', 1.1))): lathe([(0, 0), (r_*.8, .08*h), (r_, .26*h), (r_*.74, .52*h), (r_*.32, .80*h), (0, h)], mat(c_, .6, emit=em, coat=0), e, sy=.7)
    def an(u): [(setattr(e, 'scale', (1-.05*sn(2*math.pi*(1+i % 3)*u+i), 1, 1+.13*sn(2*math.pi*(1+i % 3)*u+i))), setattr(e, 'rotation_euler', (0, rad(6*sn(2*math.pi*(1+i % 2)*u+i*2)), 0))) for i, e in enumerate(P_)]
    return an

def _daunen(col, pelz, zip_):
    m_ = _c(col, .55, .35, bump=.25, bscale=14); [torus(.44, .165, m_, None, (0, 0, z), scale=(1.08, .74, .95)) for z in (-.66, -.38, -.10, .18)]; lathe([(0, -.76), (.44, -.74), (.46, .1), (.36, .40), (.2, .48), (0, .48)], m_, None, sy=.7)
    for s in (-1, 1):
        P_ = [(s*.40, 0, .24), (s*.62, -.03, .08), (s*.78, -.06, -.16), (s*.86, -.08, -.42)]; tube(P_, .165, m_); [torus(.135, .075, m_, None, p, (0, rad(-s*r), 0)) for p, r in ((P_[1], 48), (P_[2], 30))]; torus(.13, .07, _c(pelz, .95, 0, bump=1., bscale=22), None, (s*.88, -.08, -.54), (0, rad(s*16), 0))
    _noisy(torus(.26, .15, _c(pelz, .95, 0, bump=1., bscale=22), None, (0, 0, .48), scale=(1.1, .9, .9)), .03, 6, 2); box((.05, .04, 1.0), _c(zip_, .3, .6), None, (0, -.455, -.18), bev=.01); [box((.26, .04, .05), _c(zip_, .3, .6), None, (s*.30, -.44, -.30), (0, rad(s*14), 0), bev=.01) for s in (-1, 1)]
M('daunen_blau', (2.5, 2.4, 0, 0), 4, amp=14, px=700, step=2, frames=40)(lambda J: _daunen('2f7fe8', 'f4ead8', 'ffd23f'))
M('daunen_rot', (2.5, 2.4, 0, 0), 4, amp=14, px=700, step=2, frames=40)(lambda J: _daunen('e8383a', 'f4ead8', 'ffd23f'))

@M('garderobe', (3.6, 1.2, 0, 0), 6, anim='still', px=1000)
def _(J):
    H_ = _c('b87a45', .6, .3, bump=.2, bscale=4); G_ = _c('ffc62e', .2, 1, metal=.4); box((3.3, .22, .62), H_, None, (0, 0, .12), bev=.10)
    for x in (-1.15, 0, 1.15): cyl(.13, .06, G_, None, (x, -.13, .15), (rad(90), 0, 0), bev=.02); tube([(x, -.14, .15), (x, -.36, .08), (x, -.42, -.10), (x, -.34, -.24), (x, -.24, -.20)], .045, G_); sph(.07, G_, None, (x, -.23, -.19), seg=20)
