"""Wasserspeicher im All: Trinkglas (fuellt sich), Trinkhalm, Olympiabecken (fuellt sich), uralter Tropfen mit Bart, Mount Everest, Wasserkarton, Nuggi (24.12.2026, Short wasserspeicher-3d)"""
@M('trinkglas', (2.3, 3.1, 0, 0), 9, anim='still_an', px=620, frames=40, step=1)
def _(J):     # Bild 0 leer, 39 voll
    G_ = mat('d8efff', .03, coat=1, alpha=.24); cone(.74, .97, 2.66, G_, None, (0, 0, 0), bev=0); cyl(.73, .14, mat('e4f4ff', .05, coat=1, alpha=.55, emit=.12), None, (0, 0, -1.25), bev=.03); torus(.95, .035, mat('f2fbff', .05, coat=1, alpha=.75, emit=.25), None, (0, 0, 1.31)); torus(.71, .05, mat('eaf7ff', .05, coat=1, alpha=.65, emit=.15), None, (0, 0, -1.31)); H_ = mat('ffffff', .1, emit=.5, alpha=.7); tube([(-.66, -.52, .95), (-.60, -.50, .1), (-.52, -.46, -.7)], .035, H_); tube([(-.50, -.70, .95), (-.47, -.66, .55)], .025, H_)
    W_ = mat('2f9bff', .05, coat=1, alpha=.90, emit=.18); T_ = mat('9adcff', .05, coat=1, emit=.30); alt = []; R = lambda z: .69+.21*(z+1.16)/2.44
    def an(u):
        [bpy.data.objects.remove(o) for o in alt]; alt.clear()
        if u < .012: return
        z = -1.14+2.08*u; alt.append(cone(R(-1.15), R(z), z+1.15, W_, None, (0, 0, (z-1.15)/2), bev=0)); alt.append(cyl(R(z)-.01, .02, T_, None, (0, 0, z+.012), bev=0))
    return an
@M('trinkhalm', (1.5, 4.3, .28, 0), 0, anim='still', px=520)
def _(J):     # gestreift, mit Knick nach rechts oben
    a, b = _c('ff5a2a', .3, .8), _c('fff8ec', .3, .8); P_ = [(0, 0, -2.0+.22*i) for i in range(15)]+[(.03, 0, 1.26), (.13, 0, 1.42), (.30, 0, 1.56), (.50, 0, 1.68), (.70, 0, 1.80), (.88, 0, 1.91)]
    for i in range(len(P_)-1): p, q = Vector(P_[i]), Vector(P_[i+1]); o = cyl(.105, (q-p).length*1.12, a if i % 2 else b, None, tuple((p+q)/2), bev=.01); o.rotation_mode = 'QUATERNION'; o.rotation_quaternion = (q-p).to_track_quat('Z', 'Y')
@M('olympiabecken', (4.5, 3.2, 0, -.05), 38, anim='still_an', px=1000, frames=20, step=1)
def _(J):     # 50 x 25 Meter, 8 Bahnen, schraeg von oben; Bild 0 leer, 19 voll
    e = empty(None); e.rotation_euler = (0, 0, rad(-24)); B_ = _c('eef4fa', .45, .4); T_ = _c('9fd4f4', .4, .5); D_ = _c('1f5fb8', .5, .3); O_ = _c('ff7a26', .35, .7); L, Q, H = 3.2, 1.6, .46
    [box(d, B_, e, l, bev=.03) for d, l in (((L+.6, .30, .60), (0, Q/2+.15, -.16)), ((L+.6, .30, .60), (0, -Q/2-.15, -.16)), ((.30, Q, .60), (L/2+.15, 0, -.16)), ((.30, Q, .60), (-L/2-.15, 0, -.16)))]; box((L, Q, .05), T_, e, (0, 0, -H+.02), bev=0); [box((L-.3, .035, .01), D_, e, (0, -Q/2+Q*(i+.5)/8, -H+.05), bev=0) for i in range(8)]
    [(box((.16, .13, .16), O_, e, (-L/2-.13, -Q/2+Q*(i+.5)/8, .22), bev=.025)) for i in range(8)]; W_ = mat('1f9cff', .06, coat=1, alpha=.86, emit=.16, bump=.25, bscale=7); w = box((L, Q, 1), W_, e, bev=0); r_ = [_c('ff4a3d', .4, .6), _c('fff6ea', .4, .6)]; le = [cyl(.020, L/20*.92, r_[j % 2], e, (0, 0, 0), (0, rad(90), 0), bev=.004) for i in range(7) for j in range(20)]
    def an(u):
        h = max(.01, u)*(H-.03); w.scale = (1, 1, h); w.location = (0, 0, -H+.04+h/2)
        for k, o in enumerate(le): i, j = divmod(k, 20); o.location = (-L/2+L*(j+.5)/20, -Q/2+Q*(i+1)/8, -H+.06+h)
    return an
@M('tropfen_alt', (2.9, 3.3, .06, .0), 4, anim='still_an', px=760, frames=60, step=2)
def _(J):     # uralter Wassertropfen: Bart, Brille, Gehstock, Pantoffeln
    B_ = mat('3fb0ff', .06, coat=1, emit=.10, sss=.2); D_ = mat('241a22', .2, coat=1); Wt = mat('ffffff', .2, coat=.6, emit=.2); H_ = mat('f7f5f0', .85, coat=.05, emit=.05, bump=.5, bscale=16); G_ = mat('e8b03a', .2, metal=.7, coat=.8); S_ = _c('8a4f26', .4, .7, bump=.3, bscale=14); P_ = _c('b8433c', .8, .1)
    e = empty(None, (0, 0, .06)); lathe([(0, -.86), (.40, -.80), (.66, -.55), (.72, -.26), (.62, .06), (.40, .42), (.20, .74), (.07, 1.02), (0, 1.12)], B_, e, sy=.92); sph(.10, Wt, e, (-.36, -.46, .16), (1, .4, 1.7), (0, rad(18), 0))
    EY = [sph(.075, D_, e, (s*.21, -.655, -.06), (.85, .5, 1.2)) for s in (-1, 1)]; [sph(.024, Wt, e, (s*.21-.02, -.70, -.02)) for s in (-1, 1)]; [torus(.17, .022, G_, e, (s*.21, -.71, -.07), (rad(90), 0, 0)) for s in (-1, 1)]; tube([(-.05, -.73, -.05), (0, -.75, -.02), (.05, -.73, -.05)], .018, G_, e); [tube([(s*.38, -.70, -.05), (s*.60, -.40, .0), (s*.68, -.1, .02)], .016, G_, e) for s in (-1, 1)]
    [[sph(.058, H_, e, (s*(.12+.075*i), -.665+.02*i, .17+.025*(1-abs(i-1.2))), (1.2, .7, .75)) for i in range(4)] for s in (-1, 1)]     # Brauen
    from random import Random; R_ = Random(6)
    for z, w_, r in ((-.24, .30, .12), (-.36, .40, .14), (-.50, .40, .15), (-.64, .34, .15), (-.78, .26, .14), (-.92, .16, .12), (-1.03, .06, .10)):
        n = max(1, int(w_/.085)); [sph(r*R_.uniform(.85, 1.1), H_, e, (x, -.60-.10*(1-abs(x)/.45)+.02*R_.random(), z+.10*(abs(x)/.4)**2), (1, .75, 1.1), seg=20) for x in ([0] if n == 1 else [w_*(2*i/(n-1)-1) for i in range(n)])]
    [sph(.10, H_, e, (s*.12, -.76, -.24), (1.5, .7, .7), (0, rad(18*s), 0)) for s in (-1, 1)]; sph(.055, mat('2a86d8', .2, coat=1), e, (0, -.80, -.17), (1.1, .8, .8))
    [(tube([(s*.22, 0, -.72), (s*.24, -.02, -1.02)], .085, B_, None), sph(.16, P_, None, (s*.26, -.10, -1.14), (1, 1.6, .62))) for s in (-1, 1)]; k = empty(None, (.98, -.42, -.30)); tube([(0, 0, -.92), (0, 0, .30), (-.02, 0, .46), (-.12, 0, .54), (-.24, 0, .50), (-.27, 0, .38)], .055, S_, k); cyl(.075, .10, D_, k, (0, 0, -.90))
    ar = tube([(.60, -.05, -.20), (.86, -.22, -.24), (.98, -.40, -.02)], .080, B_); sph(.125, B_, k, (-.02, -.02, .32)); tube([(-.62, -.05, -.18), (-.90, -.16, -.44), (-.66, -.34, -.60)], .080, B_, e); sph(.12, B_, e, (-.64, -.36, -.62))
    def f(u):
        w = 2*math.pi*u; e.rotation_euler = (rad(5+4*sn(w)), rad(3*sn(w)), rad(4*sn(w))); e.location = (0, 0, .06+.02*sn(2*w)); h = .10*max(0, sn(2*w)); k.location = (.98, -.42, -.30+h); k.rotation_euler = (0, rad(4*sn(2*w)), 0); setp(ar, [(.60, -.05, -.18), (.86, -.22, -.26+h*.4), (.96, -.42, h)]); bl = .12 if .45 < u < .50 else 1; [setattr(x, 'scale', (.85, .5, 1.2*bl)) for x in EY]
    return f
@M('everest', (5.2, 3.7, 0, 1.05), 5, anim='still', px=1100)
def _(J):     # Mount Everest (vereinfacht): dreikantige Pyramide mit Schnee, Felsbaendern und Vorbergen
    import numpy as np; N = 420; X = np.linspace(-3.3, 3.3, N); Y = np.linspace(-2.4, 2.4, N*2//3); v = []; al = [rad(a) for a in (-100, 25, 160)]
    def ho(x, y):
        x_ = x+.20*noise.noise(Vector((x*1.1, y*1.1, 4))); y_ = y*1.05+.16*noise.noise(Vector((x*1.1, y*1.1, 9))); d = max(x_*cs(a)+y_*sn(a) for a in al); d = .62*d+.38*math.hypot(x_, y_)*.85
        z = 2.75*max(0, 1-d/1.95)**1.18; r = 0; f = 1.5; a = .30
        for i in range(5): r += a*(1-2*abs(noise.noise(Vector((x*f, y*f, 3+i*2.7))))); f *= 2.1; a *= .48
        nb = 1.25*math.exp(-((x-1.62)**2+(y-.4)**2)/.34)+1.05*math.exp(-((x+1.75)**2+(y-.2)**2)/.42)
        return max(z, nb*.95)+(r-.22)*(.30+.36*min(1, z/1.2))*(1 if z < 2.45 else .25)-.85*max(0, math.hypot(x/3.1, y/2.3)-.78)*4
    v = [(x, y, ho(x, y)) for y in Y for x in X]; M_ = len(Y); f = [(j*N+i, j*N+i+1, (j+1)*N+i+1, (j+1)*N+i) for j in range(M_-1) for i in range(N-1)]; me = bpy.data.meshes.new('m'); me.from_pydata(v, [], f); o = bpy.data.objects.new('m', me); C.objects.link(o); fin(o, _c('5d6684', .85, .05, bump=.5, bscale=9)); o.data.materials.append(_c('f8fbff', .7, .2, emit=.06)); o.data.materials.append(_c('9a8f86', .85, .05, bump=.4, bscale=9))
    for p in me.polygons: c = p.center; s = p.normal.z+.34*(c.z-1.2)+.30*noise.noise(Vector((c.x*4, c.y*4, c.z*4))); p.material_index = 1 if s > .56 else (2 if 1.95 < c.z+.12*c.x < 2.12 else 0)
@M('wasserkarton', (2.0, 3.3, 0, .02), 9, amp=16, px=640)
def _(J):     # Getraenkekarton «WASSER»
    W_ = _c('f6f8fb', .4, .6); B_ = _c('2f8fe8', .35, .7); D_ = _c('1a5fb4', .4, .6); box((1.42, .92, 2.05), W_, None, (0, 0, -.45), bev=.05); box((1.44, .94, .62), B_, None, (0, 0, -1.18), bev=.05); o = outline([(-.46, .56), (.46, .56), (0, 1.12)], 1.40, W_, None, (0, 0, 0), .03, (0, 0, rad(90))); box((1.42, .07, .30), B_, None, (0, 0, 1.24), bev=.02); cyl(.17, .16, _c('ff7a26', .3, .8), None, (.32, -.30, .92), (rad(38), 0, 0), bev=.03)
    outline([(-.40*sn(a)*sn(a/2)**1.3, -.42+.50*cs(a)) for a in [2*math.pi*i/60 for i in range(60)]], .05, B_, None, (0, -.47, 0), .02); text('WASSER', .34, _c('ffffff', .4), None, (0, -.50, -1.20), .02)
@M('nuggi', (2.2, 1.9, 0, 0), 0, amp=10, px=460)
def _(J):     # Schnuller von vorn
    R_ = _c('ff8fc0', .25, .9); W_ = _c('fff6fa', .3, .8); outline([(.92*math.copysign(abs(cs(a))**.72, cs(a)), (.56-.10*cs(a)**2)*math.copysign(abs(sn(a))**.72, sn(a))+.05) for a in [2*math.pi*i/50 for i in range(50)]], .16, R_, None, (0, 0, 0), .06); cyl(.26, .20, W_, None, (0, -.14, .05), (rad(90), 0, 0), bev=.06); torus(.40, .075, _c('4fb8ff', .2, 1), None, (0, -.26, -.26), (rad(80), 0, 0)); [cyl(.06, .02, _c('c9508a', .5, .3), None, (s*.62, -.085, .05), (rad(90), 0, 0), bev=0) for s in (-1, 1)]
