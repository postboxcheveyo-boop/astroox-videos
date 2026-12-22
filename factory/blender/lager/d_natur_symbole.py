"""Natur, Tiere, Boeden/Buehnen, Himmelskoerper-Brocken und Symbole"""
import random as _rnd
def _noisy(o, amp, sc, seed=0, octs=3):
    """Oberflaeche verbeulen (Felsen, Berge)"""
    for v in o.data.vertices:
        n_ = sum(noise.noise(v.co*sc*2**k+Vector((seed*7.1, seed*3.3, k*5))) / 2**k for k in range(octs)); v.co = v.co*(1+amp*n_)
    return o
def _fels(r, col, par=None, loc=(0, 0, 0), seed=1, amp=.35, sc=1.1, scale=(1, 1, 1), bump=.7, seg=64): return _noisy(sph(r, _c(col, .85, .05, bump=bump, bscale=7), par, loc, scale, seg=seg), amp, sc/r*.7, seed)
def _krater(o, R, n, seed, rmin=.08, rmax=.26, tiefe=.35):
    rr = _rnd.Random(seed); K_ = []
    for _ in range(n): z = rr.uniform(-1, 1); a = rr.uniform(0, 6.283); q = math.sqrt(1-z*z); K_.append((Vector((q*cs(a), q*sn(a), z)), rr.uniform(rmin, rmax)))
    for v in o.data.vertices:
        d0 = v.co.normalized(); h = 0
        for c_, r_ in K_:
            d = (d0-c_).length/r_
            if d < 1.35: h += r_*tiefe*((d*d-1)*.9 if d < 1 else .25*(1-abs(d-1.05)/.30) if d < 1.35 else 0)
        v.co += d0*h*R
    return o
@M('asteroid', (2.6, 2.4, 0, 0), 0, anim='spin', tilt=12)
def _(J): _krater(_fels(.95, '8d7a6e', seed=3, scale=(1, 1, 1), seg=128), 1, 14, 5)
@M('asteroid_glut', (2.6, 2.4, 0, 0), 0, anim='spin', tilt=12)
def _(J): _krater(_fels(.95, '4a3a3c', seed=6, seg=128), 1, 10, 8); _noisy(sph(.86, mat('ff4a00', .6, emit=.6, coat=0), None, seg=48), .1, 1.2, 2)
@M('kometenkern', (3.0, 2.2, 0, 0), 0, anim='spin', tilt=8)
def _(J): _krater(_fels(.80, '6d6a78', None, (-.42, 0, 0), 4, .3, seg=96), .8, 9, 4); _krater(_fels(.55, '7a7684', None, (.68, 0, .12), 9, .3, seg=96), .55, 6, 6); _fels(.34, '6d6a78', None, (.2, 0, .02), 2, .2)
@M('fels', (2.9, 2.2, 0, 0), 4, amp=18)
def _(J): _fels(.8, '8d8a94', seed=12, amp=.5, scale=(1.1, 1, .8))
@M('mondgestein', (1.6, 1.3, 0, 0), 4, amp=22, px=340)
def _(J): _fels(.55, 'b4b2ba', seed=21, amp=.5, scale=(1.1, 1, .8))
def _boden(col, seite, seed, kr=9, hoehe=.10, rand=None):
    """runde Insel-Buehne mit Relief: Figuren stehen auf z=0"""
    n = 150; v = []; f = []; rr = _rnd.Random(seed); K_ = [(rr.uniform(-1.5, 1.5), rr.uniform(-1.1, 1.3), rr.uniform(.14, .42)) for _ in range(kr)]
    rad_ = 26
    for j in range(rad_+1):
        for i in range(n):
            a = 2*math.pi*i/n; r_ = 1.75*j/rad_; x, y = r_*cs(a), r_*sn(a); z = hoehe*noise.noise(Vector((x*1.6, y*1.6, seed)))+.04*noise.noise(Vector((x*5, y*5, seed)))
            for cx, cy, cr in K_:
                d = math.hypot(x-cx, y-cy)/cr
                if d < 1.4: z += cr*(.32*(d*d-1) if d < 1 else .12*(1-abs(d-1.08)/.32))
            e = max(0, (r_-1.45)/.3); v.append((x, y, z-.16*e*e))
    f = [(j*n+i, j*n+(i+1) % n, (j+1)*n+(i+1) % n, (j+1)*n+i) for j in range(rad_) for i in range(n)]; me = bpy.data.meshes.new('b'); me.from_pydata(v, [], f); o = bpy.data.objects.new('b', me); C.objects.link(o); fin(o, _c(col, .9, .03, bump=.5, bscale=9))
    q = cone(.55, 1.76, .75, _c(seite, .85, .05, bump=.9, bscale=4), None, (0, 0, -.52), bev=.02); q2 = _noisy(q, .10, 1.4, seed)
@M('boden_mond', (3.95, 2.1, 0, -.22), 16, anim='still', px=1000)
def _(J): _boden('c9c7d0', '7d7a8a', 3)
@M('boden_mars', (3.95, 2.1, 0, -.22), 16, anim='still', px=1000)
def _(J): _boden('d9703f', '8a3a2a', 8, 5); [_fels(.14+.05*i, 'a8502f', None, (x, y, .06), i) for i, (x, y) in enumerate(((-1.1, .5), (1.2, .3), (.9, -.7)))]
@M('boden_eis', (3.95, 2.1, 0, -.22), 16, anim='still', px=1000)
def _(J): _boden('dff2ff', '6fb4e8', 5, 0, .14); [cone(.16, .02, .5+.15*i, mat('bfe6ff', .1, coat=1, alpha=.9), None, (x, y, .22), (0, rad(r_), 0)) for i, (x, y, r_) in enumerate(((-1.2, .4, -10), (-1.0, .7, 8), (1.25, .5, 12)))]
@M('boden_lava', (3.95, 2.1, 0, -.22), 16, anim='still', px=1000)
def _(J): _boden('4a3638', '2e2226', 11, 6); [torus(r_, .035, mat('ff5a00', .5, emit=.7, coat=0), None, (x, y, .02), (0, 0, 0), (1, .7, .5)) for x, y, r_ in ((-.9, -.4, .3), (.8, .3, .42), (.2, -.9, .22))]; [sph(r_, mat('ff6a00', .4, emit=.7, coat=0), None, (x, y, -.02), (1, .7, .12)) for x, y, r_ in ((-.9, -.4, .28), (.8, .3, .4), (.2, -.9, .2))]
@M('boden_wiese', (3.95, 2.1, 0, -.22), 16, anim='still', px=1000)
def _(J): _boden('6fc05a', '8a5a3a', 2, 0, .10); rr = _rnd.Random(3); [cone(.03, .0, .14, _c('58a848', .8, 0), None, (rr.uniform(-1.4, 1.4), rr.uniform(-1.2, 1.2), .08), bev=0) for _ in range(60)]; [sph(.05, _c(c), None, (x, y, .14)) for x, y, c in ((-1.0, -.5, 'ffffff'), (.9, -.7, 'ffd23e'), (1.2, .1, 'ff8fb0'), (-.5, .7, 'ffd23e'))]
@M('boden_wueste', (3.95, 2.1, 0, -.22), 16, anim='still', px=1000)
def _(J): _boden('f0c47a', 'b8783f', 9, 0, .16); g_ = _c('4f9a55', .6, .2); tube([(1.1, .4, 0), (1.1, .4, .7)], .11, g_); tube([(1.1, .4, .3), (1.35, .4, .35), (1.36, .4, .6)], .07, g_)
@M('boden_metall', (3.95, 2.1, 0, -.22), 16, anim='still', px=1000)
def _(J): cyl(1.7, .16, _c('8d93a8', .35, .6, metal=.3), None, (0, 0, -.08), bev=.05, v=96); cyl(1.55, .02, _c('5b6178', .5, .2), None, (0, 0, .01), v=96); torus(1.7, .035, mat('35b4ff', .2, emit=1.2), None, (0, 0, -.02)); cone(1.0, 1.6, .5, _c('4a4f66', .5), None, (0, 0, -.40))
@M('berg', (3.4, 2.8, 0, .05), 8, amp=10, px=620)
def _(J):
    n = 120; v = []; f = []; S_ = _c('7d86a8', .8, .05, bump=.4)
    for j in range(41):
        for i in range(n): a = 2*math.pi*i/n; r_ = 1.45*j/40; h = 2.1*(1-j/40)**1.25; q = 1+.26*noise.noise(Vector((cs(a)*1.6, sn(a)*1.6, 2+j*.04))); v.append((r_*q*cs(a), r_*q*sn(a)*.8, h-1.05+.18*noise.noise(Vector((cs(a)*r_*3, sn(a)*r_*3, 1)))*(j/40)))
    f = [(j*n+i, j*n+(i+1) % n, (j+1)*n+(i+1) % n, (j+1)*n+i) for j in range(40) for i in range(n)]; me = bpy.data.meshes.new('m'); me.from_pydata(v, [], f); o = bpy.data.objects.new('m', me); C.objects.link(o); fin(o, S_); o.data.materials.append(_c('fafcff', .6, .2))
    for p in me.polygons: p.material_index = 1 if p.center.z > .28+.22*sn(math.atan2(p.center.y, p.center.x)*7) else 0
@M('vulkan', (3.2, 3.7, 0, .55), 8, anim='still_an', px=620)
def _(J):
    lathe([(1.45, -1.05), (1.05, -.65), (.7, -.05), (.46, .5), (.38, .55), (.30, .45), (0, .35)], _c('6a4a48', .85, .05, bump=.9, bscale=5), None, (0, 0, 0), 1); L_ = mat('ff4a00', .5, emit=.6, coat=0); cyl(.33, .05, L_, None, (0, 0, .47)); [tube([(x*.35, -.36, .5), (x*.6, -.62, .0), (x*.8+.1, -.86, -.45), (x*.95, -1.12, -.85)], .075, L_) for x in (-.6, .15, .9)]; B_ = [sph(.12+.03*(i % 3), L_, None) for i in range(7)]; Q_ = [sph(.2, _c('5a5560', .9, 0), None) for _ in range(6)]
    def an(u):
        for i, o in enumerate(B_): q = (u*2+i/7) % 1; a = i*2.4; o.location = (cs(a)*.75*q, sn(a)*.4*q-.1, .5+2.0*q-2.1*q*q); o.scale = (1-.5*q,)*3
        for i, o in enumerate(Q_): q = (u+i/6) % 1; o.location = (.25*sn(i*2+q*2), .15*cs(i), .6+1.25*q); s_ = (.7+1.5*q)*min(1, (1-q)*5)*min(1, q*8); o.scale = (max(.01, s_),)*3
    return an
@M('wolke', (2.8, 1.8, 0, 0), 0, anim='sway', amp=8)
def _(J): W_ = _c('ffffff', .7, .15); [sph(r_, W_, None, (x, 0, z)) for x, z, r_ in ((-.75, -.15, .42), (-.25, .1, .55), (.35, .05, .5), (.82, -.18, .36), (0, -.25, .45))]
@M('gewitterwolke', (3.0, 3.0, 0, -.28), 0, anim='still_an', step=1)
def _(J):
    W_ = _c('6a6f8a', .7, .15); [sph(r_, W_, None, (x, 0, z)) for x, z, r_ in ((-.75, .25, .42), (-.25, .5, .55), (.35, .45, .5), (.82, .22, .36), (0, .15, .45))]; B_ = outline([(.05, .1), (-.38, -.62), (-.05, -.62), (-.22, -1.4), (.42, -.42), (.08, -.42), (.32, .1)], .18, mat('ffd21e', .3, emit=1.0), None, (0, -.1, 0), .04)
    def an(u): B_.hide_render = not (u % .5 < .10 or .16 < u % .5 < .34)
    return an
@M('blitz', (1.6, 2.4, 0, 0), 0, amp=16)
def _(J): outline([(.10, 1.0), (-.55, -.12), (-.08, -.12), (-.30, -1.0), (.55, .22), (.10, .22), (.45, 1.0)], .3, mat('ffd21e', .2, coat=1, emit=.35), None, (0, 0, 0), .09)
@M('feuer', (1.8, 2.3, 0, .05), 0, anim='still_an')
def _(J):
    E_ = [empty(None, (x, y, -.85)) for x, y in ((0, 0), (-.34, -.05), (.34, -.05), (0, -.25))]
    for e, (r_, h, c_, em) in zip(E_, ((.62, 1.75, 'ff4a08', .7), (.4, 1.1, 'ff6a10', .8), (.4, 1.2, 'ff6a10', .8), (.36, .85, 'ffc81e', 1.0))): lathe([(0, 0), (r_*.8, .08*h), (r_, .28*h), (r_*.72, .55*h), (r_*.3, .82*h), (0, h)], mat(c_, .6, emit=em, coat=0), e, sy=.7)
    def an(u): [(setattr(e, 'scale', (1-.05*sn(2*math.pi*(3+i)*u+i), 1, 1+.12*sn(2*math.pi*(3+i)*u+i))), setattr(e, 'rotation_euler', (0, rad(6*sn(2*math.pi*(2+i % 2)*u+i*2)), 0))) for i, e in enumerate(E_)]
    return an
@M('explosion', (2.8, 2.8, 0, 0), 0, anim='sway', amp=10)
def _(J): [outline([((r_ if i % 2 == 0 else r_*.62)*(1+.16*sn(i*2.3))*sn(i*math.pi/9), (r_ if i % 2 == 0 else r_*.62)*(1+.16*sn(i*2.3))*cs(i*math.pi/9)) for i in range(18)], .16, mat(c_, .4, emit=e_), None, (0, -y, 0), .05) for r_, c_, y, e_ in ((1.15, 'ff4a18', 0, .4), (.82, 'ff9a1e', .16, .6), (.5, 'ffe04a', .32, .9))]
@M('tropfen', (1.4, 2.0, 0, 0), 0, amp=18)
def _(J): lathe([(0, -.7), (.32, -.64), (.52, -.32), (.42, .1), (.18, .5), (0, .88)], mat('2f9fff', .05, coat=1, emit=.12), None, (0, 0, 0), 1); sph(.09, _c('ffffff', emit=.6), None, (-.18, -.44, -.1), (.7, .4, 1.4), (0, rad(18), 0))
@M('schneeflocke', (2.2, 2.2, 0, 0), 0, amp=26)
def _(J):
    I_ = mat('bfe8ff', .08, coat=1, emit=.25)
    for i in range(6): e = empty(None); e.rotation_euler = (0, i*math.pi/3, 0); cyl(.06, .92, I_, e, (0, 0, .46)); [cyl(.045, .3, I_, e, (s*.10, 0, z+.09), (0, rad(s*48), 0)) for s in (-1, 1) for z in (.42, .66)]
@M('baum', (2.1, 3.0, 0, .05), 4, amp=12)
def _(J): cone(.2, .13, 1.0, _c('8a5a3a', .8), None, (0, 0, -.75)); G_ = _c('4fae55', .75, .1, bump=.5, bscale=8); [_noisy(sph(r_, G_, None, (x, y, z)), .14, 3, i) for i, (x, y, z, r_) in enumerate(((0, 0, .45, .68), (-.4, -.1, .1, .42), (.42, -.05, .15, .42), (0, -.1, .85, .45)))]
@M('tannenbaum', (2.0, 2.8, 0, 0), 4, amp=12)
def _(J): cyl(.14, .4, _c('8a5a3a'), None, (0, 0, -1.15)); [cone(r_, .06, .95, _c('2f8f55', .75, .1, bump=.5, bscale=8), None, (0, 0, z), bev=.05) for r_, z in ((.85, -.55), (.66, .02), (.46, .55))]; outline([(.2*(1 if i % 2 == 0 else .45)*sn(i*math.pi/5), .2*(1 if i % 2 == 0 else .45)*cs(i*math.pi/5)) for i in range(10)], .1, _c('ffd23e', emit=.5), None, (0, 0, 1.12), .03)
@M('welle', (3.2, 2.5, 0, .1), 6, anim='still_an', px=600)
def _(J):
    E_ = empty(None); outline([(-1.35, -.8), (1.35, -.8), (1.3, -.5), (.9, -.3), (.62, .1), (.55, .5), (.2, .92), (-.4, .98), (-.86, .62), (-.92, .22), (-.68, .42), (-.35, .45), (-.12, .1), (-.35, -.3), (-.9, -.5), (-1.35, -.55)], .9, mat('2f8fe8', .1, coat=1), E_, (0, 0, 0), .05); [sph(r_, _c('ffffff', .5), E_, (x, y, z)) for x, z, r_, y in ((-.9, .28, .14, -.1), (-.72, .72, .17, .1), (-.42, .98, .17, -.15), (0, 1.0, .15, .1), (-.95, .5, .12, .2))]
    def an(u): E_.rotation_euler.y = rad(4*sn(2*math.pi*u)); E_.location.z = .04*sn(2*math.pi*u+1)
    return an
@M('tornado', (2.6, 3.0, 0, .02), 4, anim='still_an')
def _(J):
    T_ = [torus(.12+.085*i, .10+.012*i, _c('8d93b0' if i % 2 else 'aeb4cc', .7, .1), None, (0, 0, -1.1+.25*i), scale=(1, .8, .8)) for i in range(10)]
    def an(u): [(setattr(o.location, 'x', .12*sn(2*math.pi*u*2+i*.7)), setattr(o, 'rotation_euler', (rad(8*sn(2*math.pi*u*2+i)), rad(8*cs(2*math.pi*u*2+i)), 0))) for i, o in enumerate(T_)]
    return an
# ------------------------------------------------ Tiere
def _tier(col, bauch=None, kopf=(0, -.30, .55), r_=.42, koerper=(.46, .62, .44), augen=.055, z0=-.1):
    m_ = _c(col, .65, .12, bump=.15, bscale=18); b_ = empty(None); o = sph(1, m_, b_, (0, .25, z0), koerper); H_ = empty(b_, kopf); sph(r_, m_, H_, (0, 0, 0), (1, .95, .92)); [(sph(augen, _c('241a22', .1, 1), H_, (s*.16, -r_*.90, .07), (.9, .5, 1.25)), sph(augen*.33, _c('ffffff', emit=.5), H_, (s*.16-.015, -r_*.90-.03, .10))) for s in (-1, 1)]; return m_, b_, H_
def _beine(m_, b_, xs=(-.24, .24), ys=(-.12, .62), r_=.11, z=-.55, h=.5): return [cyl(r_, h, m_, b_, (x, y, z), bev=.05) for x in xs for y in ys]
def _tieran(b_, H_, sw=None, hop=.05):
    def an(u):
        w = 2*math.pi*u; b_.location.z = hop*max(0, sn(2*w)); b_.rotation_euler = (0, 0, rad(-24+5*sn(w))); H_.rotation_euler = (rad(4*sn(2*w)), rad(9*sn(w)), 0)
        if sw: sw.rotation_euler = (0, rad(24*sn(4*w)), 0)
    return an
@M('hund', (2.3, 2.5, 0, .12), 6, anim='still_an')
def _(J):     # Laika-artig
    W_ = _c('f4ead6', .65); m_, b_, H_ = _tier('8a5a3a'); sph(.20, W_, H_, (0, -.34, -.12), (1, .9, .75)); sph(.06, _c('241a22', .1, 1), H_, (0, -.53, -.06), (1.2, .7, .8)); [cone(.15, .03, .34, m_, H_, (s*.25, 0, .40), (0, rad(s*16), 0), bev=.03) for s in (-1, 1)]; sph(.3, W_, b_, (0, -.12, -.08), (.9, .7, 1.1)); _beine(W_, b_); S_ = empty(b_, (0, .8, .05)); tube([(0, 0, 0), (0, .18, .22), (0, .1, .48)], .07, m_, S_); torus(.29, .045, _c('e8453f'), b_, (0, -.22, .28), (rad(20), 0, 0)); return _tieran(b_, H_, S_)
@M('katze', (2.3, 2.5, 0, .12), 6, anim='still_an')
def _(J): m_, b_, H_ = _tier('5a5f78', koerper=(.38, .58, .40)); W_ = _c('f4f1ea'); sph(.13, W_, H_, (0, -.36, -.12), (1.2, .7, .7)); sph(.035, _c('ff8fa0'), H_, (0, -.455, -.07)); [cone(.15, .02, .28, m_, H_, (s*.25, 0, .38), (0, rad(s*14), 0), bev=.02) for s in (-1, 1)]; [tube([(s*.14, -.40, -.12+.05*k), (s*.4, -.38, -.13+.11*k)], .008, W_, H_) for s in (-1, 1) for k in (0, 1)]; _beine(m_, b_, r_=.09); S_ = empty(b_, (0, .75, 0)); tube([(0, 0, 0), (.02, .22, .2), (.0, .18, .62), (.12, .1, .78)], .06, m_, S_); return _tieran(b_, H_, S_)
@M('affe', (2.2, 2.6, 0, .08), 6, anim='still_an')
def _(J): m_, b_, H_ = _tier('7a4a2e', koerper=(.40, .36, .48), kopf=(0, 0, .68), z0=-.05); F_ = _c('f0b894', .6); sph(.33, F_, H_, (0, -.14, -.06), (.95, .8, .85)); [(sph(.13, m_, H_, (s*.43, 0, .02), (.6, 1, 1)), sph(.085, F_, H_, (s*.46, -.06, .02), (.6, .8, 1)), sph(.05, _c('241a22', .1, 1), H_, (s*.13, -.40, .04), (.9, .5, 1.25))) for s in (-1, 1)]; tube([(-.1, -.41, -.16), (0, -.43, -.20), (.1, -.41, -.16)], .015, _c('4d1220'), H_); [(tube([(s*.34, .2, .2), (s*.62, .1, .0), (s*.6, -.1, -.3)], .085, m_, b_), sph(.11, F_, b_, (s*.6, -.12, -.36)), cyl(.11, .5, m_, b_, (s*.2, .2, -.62)), sph(.14, F_, b_, (s*.2, .1, -.86), (1, 1.5, .6))) for s in (-1, 1)]; return _tieran(b_, H_)
@M('wolf', (2.3, 2.6, 0, .15), 6, anim='still_an')
def _(J): m_, b_, H_ = _tier('7d86a0'); W_ = _c('eef0f6'); cone(.21, .10, .34, W_, H_, (0, -.46, -.10), (rad(90), 0, 0), bev=.05); sph(.06, _c('241a22', .1, 1), H_, (0, -.64, -.07)); [cone(.15, .02, .38, m_, H_, (s*.24, 0, .42), (0, rad(s*12), 0), bev=.02) for s in (-1, 1)]; [box((.16, .03, .035), _c('2b2f45'), H_, (s*.17, -.40, .19), (0, rad(s*22), 0), bev=.01) for s in (-1, 1)]; _beine(m_, b_); S_ = empty(b_, (0, .8, .05)); tube([(0, 0, 0), (0, .25, -.1), (0, .42, -.35)], .11, m_, S_); return _tieran(b_, H_, S_, .02)
@M('kuh', (2.4, 2.4, 0, .08), 6, anim='still_an')
def _(J): m_, b_, H_ = _tier('fafafa', koerper=(.52, .78, .48)); D_ = _c('2b2832', .65); P_ = _c('ffb0a8', .5); sph(.24, P_, H_, (0, -.33, -.16), (1.15, .75, .75)); [sph(.035, D_, H_, (s*.09, -.50, -.13)) for s in (-1, 1)]; [(sph(.13, m_, H_, (s*.46, .05, .10), (1.3, .5, .7)), cone(.06, .015, .22, _c('e8d8a8'), H_, (s*.22, 0, .44), (0, rad(s*18), 0))) for s in (-1, 1)]; [sph(r_, D_, b_, (x, y, z), (.5, 1, 1)) for x, y, z, r_ in ((-.42, .1, .05, .26), (.42, .5, .1, .28), (-.38, .75, -.1, .2))]; _beine(D_, b_, (-.28, .28), (-.2, .75), .12); return _tieran(b_, H_, None, .02)
@M('fisch', (2.6, 1.8, .05, 0), 0, anim='still_an')
def _(J):
    E_ = empty(None); O_ = _c('ff7a26', .25, .9); sph(.6, O_, E_, (-.1, 0, 0), (1.25, .6, .9)); T_ = empty(E_, (.55, 0, 0)); outline([(0, 0), (.5, .42), (.42, 0), (.5, -.42)], .12, O_, T_, (0, 0, 0), .04); outline([(-.3, .45), (.25, .42), (.2, .78), (-.05, .7)], .1, O_, E_, (0, 0, 0), .03); [sph(.1, _c('ffffff'), E_, (-.55, s*.27, .1), (.9, .5, 1)) for s in (-1, 1)]; [sph(.055, _c('241a22', .1, 1), E_, (-.58, s*.32, .1), (.9, .5, 1)) for s in (-1, 1)]; [torus(.52, .045, _c('ffffff'), E_, (x, 0, 0), (0, rad(90), 0), (1, .62, 1)) for x in (-.15,)]
    def an(u): T_.rotation_euler.z = rad(26*sn(6*math.pi*u)); E_.rotation_euler.z = rad(10*sn(6*math.pi*u-1)); E_.location.z = .06*sn(2*math.pi*u)
    return an
@M('wal', (3.7, 2.0, .15, 0), 4, anim='still_an', px=640)
def _(J):
    E_ = empty(None); B_ = _c('3f7fc8', .3, .8); lathe([(0, -1.35), (.42, -1.2), (.62, -.7), (.6, 0), (.36, .75), (.14, 1.2), (0, 1.3)], B_, E_, sy=1).rotation_euler = (0, rad(90), 0); sph(.58, _c('dbeaf6', .5), E_, (-.45, 0, -.12), (1.45, .92, .85)); T_ = empty(E_, (1.2, 0, .02)); outline([(0, 0), (.45, .5), (.62, .42), (.36, 0), (.62, -.42), (.45, -.5)], .1, B_, T_, (0, 0, .05), .03, (rad(-90), 0, 0)); [sph(.05, _c('16161e', .1, 1), E_, (-.9, s*.50, .05)) for s in (-1, 1)]; [sph(.24, B_, E_, (-.35, s*.6, -.3), (1.1, .5, .22), (rad(s*28), 0, rad(-s*30))) for s in (-1, 1)]
    def an(u): T_.rotation_euler.y = rad(20*sn(2*math.pi*u)); E_.rotation_euler = (0, rad(5*sn(2*math.pi*u-1)), rad(-14))
    return an
@M('dino', (3.0, 2.8, .1, .1), 4, anim='still_an', px=600)
def _(J):     # T-Rex
    G_ = _c('5fae5a', .6, .2, bump=.3, bscale=12); Y_ = _c('e6e8a8', .6); b_ = empty(None); lathe([(0, -.55), (.36, -.5), (.46, -.1), (.34, .35), (.2, .6), (0, .62)], G_, b_, sy=1.05); sph(.33, Y_, b_, (0, -.22, -.08), (.85, .8, 1.25)); H_ = empty(b_, (0, -.10, .82)); box((.52, .85, .46), G_, H_, (0, -.22, .04), bev=.2); box((.44, .62, .16), G_, H_, (0, -.28, -.24), bev=.07); [cone(.035, .0, .09, _c('ffffff'), H_, (x, -.62, -.17), (math.pi, 0, 0), bev=0) for x in (-.15, -.05, .05, .15)]; [(sph(.085, _c('ffffff'), H_, (s*.2, -.34, .26)), sph(.045, _c('16161e', .1, 1), H_, (s*.21, -.41, .27)), sph(.03, _c('2f5f30'), H_, (s*.09, -.65, .14)), tube([(s*.3, -.25, .18), (s*.42, -.42, .08), (s*.36, -.55, .16)], .055, G_, b_), cyl(.17, .5, G_, b_, (s*.27, .08, -.68)), sph(.2, G_, b_, (s*.27, -.05, -.92), (.9, 1.4, .5))) for s in (-1, 1)]; T_ = empty(b_, (0, .4, -.35)); tube([(0, 0, 0), (.15, .4, -.2), (.45, .75, -.28), (.85, .85, -.15)], .17, G_, T_)
    def an(u): w = 2*math.pi*u; b_.rotation_euler = (0, rad(3*sn(w)), rad(-32+4*sn(w))); H_.rotation_euler = (rad(-6+7*sn(2*w)), 0, rad(8*sn(w))); T_.rotation_euler.z = rad(10*sn(w)); b_.location.z = .03*abs(sn(2*w))
    return an
@M('baertierchen', (2.6, 2.0, 0, 0), 6, anim='still_an')
def _(J):
    m_ = _c('d9b48a', .5, .4, bump=.25, bscale=8); b_ = empty(None); [sph(.45-.03*abs(i-1.5), m_, b_, (-.55+.38*i, 0, .05), (1, 1, 1)) for i in range(4)]; H_ = empty(b_, (-.95, 0, .02)); sph(.33, m_, H_); cyl(.1, .18, _c('b8845a'), H_, (-.32, 0, -.03), (0, rad(90), 0)); [sph(.05, _c('16161e', .1, 1), H_, (-.2, s*.24, .12)) for s in (-1, 1)]; L_ = [(sph(.13, m_, b_, (-.6+.38*i, s*.32, -.42), (.8, .8, 1.3)), i, s) for i in range(4) for s in (-1, 1)]
    def an(u): w = 2*math.pi*u; b_.rotation_euler = (0, 0, rad(28+4*sn(w))); H_.rotation_euler.y = rad(8*sn(w)); [setattr(o.location, 'x', -.6+.38*i+.07*sn(2*w+i*1.6+s)) for o, i, s in L_]
    return an
@M('vogel', (2.6, 2.0, 0, 0), 4, anim='still_an', step=1)
def _(J):
    m_ = _c('2fa7ff', .5, .4); b_ = empty(None); sph(.42, m_, b_, (0, 0, 0), (.85, 1.2, .85)); sph(.3, m_, b_, (0, -.42, .26)); cone(.09, .0, .24, _c('ffb52e'), b_, (0, -.78, .22), (rad(90), 0, 0)); [sph(.05, _c('16161e', .1, 1), b_, (s*.14, -.66, .34)) for s in (-1, 1)]; sph(.3, _c('ffffff'), b_, (0, -.12, -.12), (.85, 1, .8)); F_ = [empty(b_, (s*.3, 0, .1)) for s in (-1, 1)]; [sph(.42, _c('1f7fd8', .5, .4), e, (s*.42, .05, 0), (1.05, .62, .14)) for e, s in zip(F_, (-1, 1))]; box((.3, .4, .06), m_, b_, (0, .6, .05), bev=.02)
    def an(u): q = sn(2*math.pi*u*4); F_[0].rotation_euler.y = rad(34*q); F_[1].rotation_euler.y = rad(-34*q); b_.location.z = -.07*q; b_.rotation_euler = (rad(4), 0, rad(-20))
    return an
@M('roboter', (2.5, 3.0, 0, .05), 4, anim='still_an', px=560)
def _(J):
    W_ = _c('dfe4f0', .25, .9); O_ = _c('ff7a26', .3, .8); D_ = _c('2b2f45'); b_ = empty(None); box((.85, .6, .8), W_, b_, (0, 0, -.25), bev=.16); cyl(.16, .05, mat('35b4ff', .1, emit=1.0), b_, (0, -.31, -.15), (rad(90), 0, 0)); H_ = empty(b_, (0, 0, .58)); box((.95, .72, .68), W_, H_, bev=.2); box((.74, .05, .42), D_, H_, (0, -.35, 0), bev=.1); EY_ = [sph(.09, mat('5ff0ff', .2, emit=1.6), H_, (s*.18, -.38, .02), (1, .4, 1.1)) for s in (-1, 1)]; cyl(.03, .25, D_, H_, (0, 0, .45)); sph(.08, mat('ff4a3a', .3, emit=.8), H_, (0, 0, .62)); [(cyl(.1, .16, O_, H_, (s*.52, 0, 0), (0, rad(90), 0)), cyl(.13, .35, D_, b_, (s*.22, 0, -.82)), box((.32, .46, .16), O_, b_, (s*.22, -.05, -1.02), bev=.06)) for s in (-1, 1)]; A_ = [empty(b_, (s*.5, 0, .02)) for s in (-1, 1)]; [(tube([(0, 0, 0), (s*.2, -.02, -.2), (s*.18, -.12, -.45)], .07, D_, e), sph(.12, O_, e, (s*.18, -.13, -.5))) for e, s in zip(A_, (-1, 1))]
    def an(u): w = 2*math.pi*u; b_.rotation_euler.z = rad(8*sn(w)); H_.rotation_euler = (0, rad(8*sn(w+1)), rad(10*sn(2*w))); A_[1].rotation_euler.y = rad(-125+18*sn(4*w)); A_[0].rotation_euler.y = rad(8*sn(2*w)); [setattr(e, 'scale', (1, .4, .15 if .46 < u < .52 else 1.1)) for e in EY_]
    return an
@M('ufo', (3.2, 2.0, 0, .05), 8, anim='still_an', px=620)
def _(J):
    E_ = empty(None); lathe([(0, -.28), (.5, -.26), (1.0, -.12), (1.35, .0), (1.0, .12), (.55, .22), (0, .24)], _c('aab0c4', .15, 1, metal=.5), E_, sy=1); sph(.55, mat('8ff5c0', .05, coat=1, emit=.2, alpha=.75), E_, (0, 0, .22), (1, 1, .85)); L_ = [sph(.09, mat(('ffd23e', 'ff6a4a', '5ff0ff')[i % 3], .3, emit=1.0), E_, (1.12*cs(a), 1.12*sn(a), -.04)) for i, a in enumerate([k*math.pi/6 for k in range(12)])]
    def an(u): w = 2*math.pi*u; E_.rotation_euler = (rad(5*sn(w)), rad(6*cs(w)), math.pi/6*3*u); E_.location.z = .05*sn(2*w)
    return an
# ------------------------------------------------ Symbole
@M('fragezeichen', (1.7, 2.2, 0, 0), 0, amp=24)
def _(J): text('?', 2.4, _c(J.get('farbe', 'ff7a26'), .2, .9), None, (0, 0, 0), .16, bevel=.03)
@M('ausrufezeichen', (1.3, 2.2, 0, 0), 0, amp=24)
def _(J): text('!', 2.4, _c('e8302e', .2, .9), None, (0, 0, 0), .16, bevel=.03)
@M('haken', (2.2, 2.0, 0, 0), 0, amp=20)
def _(J): outline([(-.85, .05), (-.55, .35), (-.2, 0), (.62, .85), (.9, .55), (-.2, -.62)], .34, _c('3fbf5a', .2, 1), None, (0, 0, -.05), .1)
@M('kreuz', (2.0, 2.0, 0, 0), 0, amp=20)
def _(J): [box((1.9, .32, .4), _c('e8302e', .2, 1), None, (0, 0, 0), (0, rad(a), 0), bev=.12) for a in (45, -45)]
@M('verbot', (2.2, 2.2, 0, 0), 0, amp=18)
def _(J): R_ = _c('e8302e', .2, 1); torus(.82, .14, R_, None, (0, 0, 0), (rad(90), 0, 0)); box((1.6, .22, .22), R_, None, (0, 0, 0), (0, rad(45), 0), bev=.08)
@M('warnung', (2.3, 2.1, 0, 0), 0, amp=18)
def _(J): outline([(-1.0, -.75), (1.0, -.75), (0, .95)], .3, _c('ffc81e', .25, .9), None, (0, 0, 0), .1); box((.17, .1, .62), _c('22242f'), None, (0, -.17, .0), bev=.05); sph(.11, _c('22242f'), None, (0, -.16, -.48), (1, .6, 1))
@M('pfeil', (2.4, 1.6, 0, 0), 0, amp=18)
def _(J): outline([(-1.0, .22), (.15, .22), (.15, .58), (1.0, 0), (.15, -.58), (.15, -.22), (-1.0, -.22)], .34, _c('ff7a26', .2, 1), None, (0, 0, 0), .1)
@M('unendlich', (2.8, 1.5, 0, 0), 0, amp=20)
def _(J): tube([(0, 0, 0), (.45, -.02, .42), (.95, 0, .3), (1.05, 0, -.12), (.6, .02, -.42), (0, .06, 0), (-.45, .02, .42), (-.95, 0, .3), (-1.05, 0, -.12), (-.6, -.02, -.42), (0, -.06, 0)], .14, _c('8f6aff', .2, 1))
@M('krone', (2.0, 1.6, 0, 0), 8, amp=20)
def _(J): g_ = _c('ffc02e', .16, 1, metal=.22, emit=.1); lathe([(.72, -.5), (.75, -.45), (.80, .0), (.76, .0), (.70, -.45)], g_, None, (0, 0, 0), 1); [(cone(.19, .02, .55, g_, None, (.78*cs(a), .78*sn(a), .2)), sph(.08, _c('ffffff', .2, 1), None, (.80*cs(a), .80*sn(a), .5)), sph(.075, _c(('e8302e', '2fa7ff')[i % 2], .05, 1), None, (.80*cs(a), .80*sn(a), -.22))) for i, a in enumerate([k*math.pi/4 for k in range(8)])]
@M('daumen', (1.7, 2.0, 0, 0), 0, amp=18)
def _(J): S_ = _c('ffc531', .3, .8); box((.85, .5, .85), S_, None, (.1, 0, -.3), bev=.2); tube([(-.05, -.02, .05), (-.02, -.02, .4), (-.10, -.02, .78)], .2, S_); [box((.3, .56, .2), S_, None, (.42, -.02, -.0-.21*i), bev=.09) for i in range(4)]; box((.32, .58, .82), _c('2fa7ff', .3, .8), None, (-.52, 0, -.32), bev=.06)
@M('atom', (2.6, 2.4, 0, 0), 0, anim='still_an')
def _(J):
    [sph(.2, _c(('e8453f', '2fa7ff')[i % 2], .25, 1), None, p_) for i, p_ in enumerate(((0, -.1, .15), (.18, 0, -.05), (-.18, 0, -.02), (0, .15, -.12), (.05, -.15, -.18), (-.1, .1, .2)))]; E_ = [empty(None) for _ in range(3)]; EL = []
    for e, a in zip(E_, (0, 60, 120)): e.rotation_euler = (rad(20), rad(a), 0); torus(1.0, .025, _c('dfe4f0', .2, .9, emit=.2), e); EL.append(sph(.1, _c('ffd23e', .2, 1, emit=.5), e))
    def an(u): [setattr(o, 'location', (cs(2*math.pi*u*2+i*2), sn(2*math.pi*u*2+i*2), 0)) for i, o in enumerate(EL)]
    return an
@M('dna', (1.4, 3.2, 0, 0), 0, anim='spin', px=560)
def _(J):
    for k in range(2): tube([(.42*cs(i*.55+k*math.pi), .42*sn(i*.55+k*math.pi), -1.3+.2*i) for i in range(14)], .07, _c(('ff7a26', '2fa7ff')[k], .25, 1))
    [tube([(.42*cs(i*.55), .42*sn(i*.55), -1.3+.2*i), (0, 0, -1.3+.2*i), (-.42*cs(i*.55), -.42*sn(i*.55), -1.3+.2*i)], .035, _c('f4f1ea')) for i in range(14)]
@M('sonne_comic', (3.0, 3.0, 0, 0), 0, anim='still_an')
def _(J):
    Y_ = mat('ffc21e', .3, coat=.7, emit=.35); sph(.72, Y_, None, seg=64); E_ = empty(None); [cone(.16, .02, .38, _c('ff8a1e', .3, emit=.3), E_, (sn(a)*1.02, 0, cs(a)*1.02), (0, a, 0)) for a in [i*math.pi/6 for i in range(12)]]; [(sph(.09, _c('3a1a12', .1, 1), None, (s*.23, -.66, .10), (.9, .5, 1.3)), sph(.03, _c('ffffff', emit=.5), None, (s*.23-.02, -.705, .15)), sph(.1, _c('ff7a4a'), None, (s*.42, -.57, -.1), (1, .4, .7))) for s in (-1, 1)]; tube([(-.16, -.69, -.12), (0, -.71, -.2), (.16, -.69, -.12)], .03, _c('3a1a12'))
    def an(u): E_.rotation_euler.y = math.pi/6*2*u
    return an
