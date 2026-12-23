"""Komet Tschuri (23.12.2026, Short komet-huepfen): Komet in Entenform, Kometenboden, genauer Philae-Lander mit Harpunen, dunkle Spalte, Huepfer im Raumanzug,
Digitalwaage, Bueroklammer, Lineal, Cappuccino mit Eispickel, aufgeschnittener Eisbrocken, Schaumberg, kleines Raumschiff mit Winde, Verbotsschild."""
from random import Random as _oR
def _otschuri(par=None):
    """zwei Knollen und ein Hals als EIN Koerper: Radius je Richtung aus verschmolzenen Ellipsoiden, danach Klippen, Mulden, Brocken. Kopf links oben, wie eine Badeente"""
    K_ = [((.28, 0, -.38), (1.16, .92, .74)), ((-.62, 0, .62), (.72, .62, .60)), ((-.26, 0, .16), (.50, .46, .52))]
    import bmesh; meta = bpy.data.metaballs.new('m'); mo = bpy.data.objects.new('m', meta); C.objects.link(mo); meta.resolution = .055; meta.render_resolution = .055; meta.threshold = .32
    for l, s in K_: e = meta.elements.new(); e.type = 'ELLIPSOID'; e.co = l; e.radius = 1.55; e.size_x, e.size_y, e.size_z = s; e.stiffness = 2.2
    bpy.context.view_layer.update(); dg = bpy.context.evaluated_depsgraph_get(); me = bpy.data.meshes.new_from_object(mo.evaluated_get(dg)); bpy.data.objects.remove(mo); o = bpy.data.objects.new('t', me); C.objects.link(o)
    bm = bmesh.new(); bm.from_mesh(me); bmesh.ops.subdivide_edges(bm, edges=bm.edges, cuts=2, use_grid_fill=True, smooth=.6); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.normal_update(); R_ = _oR(6); vs = list(bm.verts); mu = [(R_.choice(vs).co.copy(), R_.uniform(.10, .30)) for _ in range(26)]; D_ = []
    for v in bm.verts:
        p = v.co; h = .10*noise.noise(p*2.1+Vector((3, 1, 0)))+.055*noise.noise(p*5)+.022*noise.noise(p*13); t = noise.noise(p*1.7+Vector((0, 5, 2)))*4; h += .055*(math.floor(t)+ss_(t-math.floor(t)))/2
        for c_, r_ in mu:
            d = (p-c_).length/r_
            if d < 1.3: h += r_*(-.26*(1-d*d) if d < 1 else .05*(1-abs(d-1.1)/.2))
        D_.append(h)
    for v, h in zip(bm.verts, D_): v.co += v.normal*h
    bm.normal_update(); st_ = [(v.co.copy(), v.normal.copy()) for v in R_.sample(list(bm.verts), 90)]; bm.to_mesh(me); bm.free(); fin(o, _c('77727f', .95, .02, bump=.75, bscale=11), par); m2 = [_c(h, .92, .04, bump=.6, bscale=12) for h in ('858090', '6a6572', '9994a4')]
    for i, (p, n_) in enumerate(st_): r_ = R_.choice((.022, .03, .045, .07)); bpy.ops.mesh.primitive_ico_sphere_add(radius=r_, subdivisions=2); q = fin(bpy.context.object, m2[i % 3], par, tuple(p+n_*r_*.35), (R_.random()*3, R_.random()*3, 0), (1.2, 1, .85), smooth=False)
    return o
def ss_(x): x = max(0., min(1., (x-.72)/.28)); return x*x*(3-2*x)
@M('tschuri', (3.5, 3.1, -.05, .0), 4, anim='sway', amp=24, px=1050, frames=60)
def _(J): _otschuri()
@M('kometfeld', (5.4, 4.2, 0, -1.6), 11, anim='still', px=1500)
def _(J):     # dunkler Kometenboden mit Staubmulden, Klippen und Brocken bis zum Horizont; fuellt das Bild wie moonfloor
    import numpy as np; R_ = _oR(12); RR = 7.0; nx, nt = 900, 900; X = np.linspace(-.44, .44, nx); T_ = np.linspace(-.12, 1.05, nt); V_ = []
    def ho(v):
        a = noise.noise(v*3.1+Vector((2, 0, 7))); fels = max(0, min(1, (a+.02)*5)); t = noise.noise(v*5+Vector((9, 1, 3)))*3.5; kl = math.floor(t)+ss_(t-math.floor(t)); r_ = abs(noise.noise(v*13)); return .05*noise.noise(v*2)+fels*(.055*kl+.07*(.4-r_)+.03*noise.noise(v*30))+(1-fels)*(.012*noise.noise(v*9)+.006*sn(v.z*60+v.x*90+3*noise.noise(v*5)))+.006*noise.noise(v*55)
    for t in T_:
        for x in X: q = (1-x*x)**.5; d = Vector((x, -sn(t)*q, cs(t)*q)); r = RR+ho(d); V_.append((d.x*r, d.y*r, d.z*r))
    I = np.arange(nx*nt).reshape(nt, nx); f = np.stack([I[:-1, :-1], I[1:, :-1], I[1:, 1:], I[:-1, 1:]], -1).reshape(-1, 4); me = bpy.data.meshes.new('b'); me.from_pydata(V_, [], f.tolist()); o = bpy.data.objects.new('b', me); C.objects.link(o); fin(o, _c('6f6a7a', .96, .0, bump=.5, bscale=24), None, (0, 0, -RR))
    K_ = [_c(c, .92, .03, bump=.6, bscale=12) for c in ('7d7888', '625d6c', '8e8999')]; E_ = _c('a3bcd2', .35, .6)
    for i in range(230):
        x, t = R_.uniform(-.40, .40), R_.uniform(-.02, .62); q = (1-x*x)**.5; d = Vector((x, -sn(t)*q, cs(t)*q)); r_ = R_.choice((.02, .03, .03, .05, .08, .13))*(1+.8*t)
        if abs(x) < .12 and t < .22 and r_ > .05: continue
        bpy.ops.mesh.primitive_ico_sphere_add(radius=r_, subdivisions=3); k = _noisy(fin(bpy.context.object, E_ if i % 23 == 0 else K_[i % 3], None, tuple(d*(RR+ho(d)+r_*.25)-Vector((0, 0, RR))), (R_.random()*3, R_.random()*3, 0), (1.25, 1.05, .85)), .45, 1.1/r_, i)
# ------------------------------------------------ Philae genau
def _ophilae(par=None, bein=(-.55, 1.55, 3.65)):
    F = _farben(); e = empty(par); S2 = _c('24439a', .16, 1, metal=.3); n = 6
    for i in range(n):     # Solarwaende
        a = rad(30+60*i); q = empty(e, (.60*cs(a), .60*sn(a), .12)); q.rotation_euler = (0, 0, a+math.pi/2); box((.66, .05, .80), F['G'], q, (0, 0, 0), bev=.02)
        for j in range(3):
            for k in range(4): box((.185, .03, .165), S2, q, (-.205+.205*j, -.035, -.28+.187*k), bev=.008); 
    cyl(.66, .06, F['W'], e, (0, 0, .55), (0, 0, rad(0)), v=6, bev=.02); cyl(.60, .10, F['go'], e, (0, 0, -.33), v=6, bev=.02); box((.62, .40, .09), S2, e, (0, .05, .60), bev=.02)
    cyl(.10, .42, F['D'], e, (-.30, -.42, .74), bev=.03); sph(.09, F['O'], e, (-.30, -.42, .98)); [tube([(s*.36, .1, .58), (s*.46, .1, .95), (s*.62, .1, 1.35)], .018, F['G'], e) for s in (-1, 1)]; [sph(.035, F['O'], e, (s*.62, .1, 1.36)) for s in (-1, 1)]; [(cyl(.105, .10, F['D'], e, (x, -.62, .22), (rad(90), 0, 0), bev=.02), sph(.08, F['B'], e, (x, -.68, .22), (1, .5, 1)), sph(.022, F['W'], e, (x-.025, -.725, .25))) for x in (-.14, .14)]
    cyl(.15, .34, F['G'], e, (0, 0, -.52), bev=.03); sph(.17, F['D'], e, (0, 0, -.68), (1, 1, .6))
    for a in bein:
        p = lambda r_, z: (cs(a)*r_, sn(a)*r_, z); tube([p(.12, -.62), p(.62, -.62), p(1.10, -.98), p(1.28, -1.36)], .048, F['G'], e); tube([p(.15, -.46), p(.45, -.54), p(.72, -.66)], .028, F['D'], e); [cyl(.15, .07, F['go'], e, (cs(a)*1.28+q*.17*sn(a), sn(a)*1.28-q*.17*cs(a), -1.40), bev=.02) for q in (-1, 1)]; cone(.012, .05, .22, F['G'], e, p(1.28, -1.49))
    for s in (-1, 1):     # zwei Harpunen unten
        h = empty(e, (s*.30, -.30, -.52)); cyl(.085, .34, F['O'], h, (0, 0, 0), bev=.02); torus(.085, .02, F['D'], h, (0, 0, -.15)); cone(.075, .0, .24, F['W'], h, (0, 0, -.30), (math.pi, 0, 0), bev=.005); cyl(.03, .16, F['G'], h, (0, 0, -.2))
    return e
@M('philae_genau', (3.5, 3.4, 0, -.08), 9, amp=13, yaw=0, px=1000)
def _(J): _ophilae()
@M('harpune', (1.7, 3.9, 0, -.15), 4, amp=14, px=900)
def _(J):     # gross: Abschussrohr mit Seilrolle, Pfeil mit Widerhaken zeigt nach unten
    F = _farben(); W_ = _c('dfe4f0', .2, .9, metal=.7); cyl(.36, 1.5, F['O'], None, (0, 0, .75), bev=.05); [torus(.365, .045, F['D'], None, (0, 0, z)) for z in (.05, 1.45)]; box((.30, .06, .55), F['W'], None, (0, -.35, .80), bev=.03); [box((.20, .02, .045), F['R'], None, (0, -.39, .95-.13*i), bev=0) for i in range(3)]; cyl(.10, 1.2, W_, None, (0, 0, -.45)); cone(.26, .0, .62, W_, None, (0, 0, -1.30), (math.pi, 0, 0), bev=.02); [outline([(0, 0), (.05, .0), (.34, .36), (.24, .36), (0, .12)], .09, W_, None, (0, 0, -1.12), .02, (0, 0, a)) for a in (0, math.pi/2, math.pi, -math.pi/2)]
    [torus(.17, .03, _c('ffc531', .6), None, (0, 0, -.02-.055*i)) for i in range(7)]; cyl(.42, .16, F['D'], None, (0, 0, 1.58), bev=.04)
@M('philae_spalte', (5.4, 5.8, 0, 0), 6, anim='still', px=1600)
def _(J):     # tiefe Felsspalte, Philae liegt schraeg eingeklemmt, ein Bein in der Luft; im Video dunkel zeichnen
    R_ = _oR(4); M_ = [_c(h, .95, 0, bump=.8, bscale=9) for h in ('726d7c', '625d6b', '7f7a8a')]
    for s in (-1, 1):
        for i in range(7): z = -3.0+1.0*i; o = _fels(1.25+.2*R_.random(), '726d7c', None, (s*(2.35+.28*sn(i*1.9+s)), .25*sn(i*2.3), z), 40+i+10*(s > 0), .55, 1.3, (1, .9, .85), .8, 80); o.data.materials[0] = M_[i % 3]
    [setattr(_fels(1.3, '4b4756', None, (x, 1.7, z), 70+i, .5, 1.2, (1, .5, 1)).data.materials[0], 'use_backface_culling', False) for i, (x, z) in enumerate(((-.9, -1.6), (.9, -.6), (-.7, .6), (.8, 1.7), (0, 2.8), (0, -2.7), (.1, .1)))]
    [_noisy(sph(r_, M_[i % 3], None, (x, -.5, z)), .4, 1.2/r_, i) for i, (x, z, r_) in enumerate(((-.8, -1.75, .42), (-.1, -2.1, .55), (.75, -1.9, .48), (1.15, -1.35, .30), (-1.25, -1.2, .33), (.35, -1.55, .22)))]
    e = empty(None, (0, -.55, -.35)); e.rotation_euler = (rad(14), rad(62), rad(8)); e.scale = (1.0,)*3; _ophilae(e)
# ------------------------------------------------ Astronaut huepft, klammert, Fussgaenger
@M('astronaut_huepft', (3.4, 4.1, 0, .30), 5, anim='still_an', px=900, frames=48, step=2)
def _(J):     # Bild 0-6 in die Knie, 6-14 Absprung, 16-46 rudert schwebend (Schleife, 46 = 16)
    an, T_ = _whfig(); b = T_['b']; H = T_['H']; kn = lambda x: max(0., min(1., x)); g = lambda x: x*x*(3-2*x)
    def f(u):
        i = u*48; an(.1); d = g(kn(i/6))*(1-g(kn((i-6)/5))); fl = g(kn((i-9)/7)); w = 2*math.pi*(i-16)/30; b.location = (0, 0, -.42*d*1.06+.05*fl*sn(2*w)); b.rotation_euler = (rad(10*d-6*fl), rad(6*fl*sn(w)), rad(12*fl*sn(w+.7))); H.rotation_euler = (rad(-8*d+(10+4*sn(2*w))*fl), 0, rad(8*fl*sn(w)))
        for k, s in enumerate((-1, 1)):
            c_ = sn(w*2+(0 if s < 0 else 2.6)); hu = Vector((s*.17, 0, -.5)); kn_ = Vector((s*(.17+.10*d), -.02-.34*d, -.75+.30*d)); fu = Vector((s*(.17+.04*d), 0, -.98+.42*d)); k2 = Vector((s*.20, -.16-.12*c_, -.74)); f2 = Vector((s*.26, .12+.20*c_, -.96+.06*c_)); p = [tuple(hu), tuple(kn_.lerp(k2, fl)), tuple(fu.lerp(f2, fl))]; setp(T_['LG'][k], p); T_['FT'][k].location = Vector(p[2])+Vector((s*.01, -.07, -.07)); T_['FT'][k].rotation_euler = (rad(26*fl), 0, 0)
        L = []
        for s in (-1, 1):
            a_ = sn(w+(0 if s < 0 else 1.9)); r = [Vector((.33, 0, .22)), Vector((.50, .10, -.04)), Vector((.46, .30, -.30))]; h_ = [Vector((.32, 0, .24)), Vector((.60, -.10, .34+.10*a_)), Vector((.86+.05*a_, -.18, .58+.26*a_))]; re_ = [Vector((.33, 0, .22)), Vector((.52, -.06, -.02)), Vector((.50, -.14, -.30))]
            q = [re_[j].lerp(r[j], d).lerp(h_[j], fl) for j in range(3)]; L.append(tuple((s*v.x, v.y, v.z) for v in q))
        T_['arms'](L[0], L[1]); _tmund(T_, .9*fl if fl > .3 else 0); [setattr(e, 'scale', (1+.12*fl,)*3) for e in T_['EY']]; [setattr(e, 'location', (e.location.x, e.location.y, .295+.07*fl)) for e in T_['BR']]
    return f
@M('astronaut_klammert', (3.6, 4.4, 0, .1), 5, anim='still_an', px=900, frames=40, step=2)
def _(J):     # kopfueber: haelt sich mit beiden Haenden an einem Felsen fest, die Beine strampeln in der Luft
    an, T_ = _whfig(); b = T_['b']; H = T_['H']; k_ = empty(None, (0, 0, .15)); b.parent = k_; _fels(.62, '7d7888', None, (0, -.12, -1.72), 9, .4, 1.2, (1.7, .9, .55)); _fels(.30, '8e8999', None, (-.75, -.35, -1.78), 5, .4)
    def f(u):
        w = 2*math.pi*u; an(.1); b.location = (0, 0, 0); b.rotation_euler = (rad(-6), 0, rad(14*sn(w)*.4)); k_.rotation_euler = (0, rad(166+4*sn(w)), 0); H.rotation_euler = (rad(16+3*sn(2*w)), 0, rad(6*sn(w)))
        T_['arms'](((-.33, -.05, .24), (-.80, -.40, .75), (-.42, -.50, 1.50)), ((.33, -.05, .24), (.84, -.40, .75), (.50, -.50, 1.46)))
        for k, s in enumerate((-1, 1)): c_ = sn(2*w+(0 if s < 0 else 2.8)); p = [(s*.17, 0, -.5), (s*.24, -.14-.16*c_, -.74), (s*.30, .10+.22*c_, -.97)]; setp(T_['LG'][k], p); T_['FT'][k].location = (p[2][0], p[2][1]-.05, p[2][2]-.07); T_['FT'][k].rotation_euler = (rad(24*c_), 0, 0)
        _tmund(T_, .9); [setattr(e, 'scale', (1.12,)*3) for e in T_['EY']]
    return f
@M('spaziergaenger', (2.4, 3.3, 0, .27), 5, anim='person', px=640, frames=40)
def _(J):
    f = human(ROLLEN['frau'], 'walk'); b = ROOT.children[0]
    def an(u): f(u); b.rotation_euler = (0, 0, rad(58+3*sn(2*math.pi*u)))
    return an
# ------------------------------------------------ Messen
@M('waage_digital', (3.2, 1.7, 0, 0), 16, anim='still', px=900)
def _(J):     # flache Waage, leere Anzeige vorn (Zahl mit P.count darauf)
    box((2.7, 1.7, .34), _c('35b9a4', .3, .8), None, (0, .1, -.1), bev=.14); box((2.3, 1.25, .08), _c('eefaf7', .35, .6), None, (0, .30, .12), bev=.05); q = box((1.5, .12, .52), _c('f4f1ea', .3, .7), None, (0, -.86, -.12), (rad(-20), 0, 0), bev=.06); box((1.28, .05, .38), _c('0f1a22', .12, 1), None, (0, -.925, -.10), (rad(-20), 0, 0), bev=.03); [cyl(.13, .10, _c('2b2f45', .7), None, (x, y, -.32)) for x in (-1.1, 1.1) for y in (-.5, .8)]
@M('bueroklammer', (1.6, 2.7, 0, 0), 4, amp=30, px=700)
def _(J):
    P_ = []; bog = lambda cx, cz, r_, a0, a1: [P_.append((cx+r_*cs(rad(a0+(a1-a0)*i/8)), .0, cz+r_*sn(rad(a0+(a1-a0)*i/8)))) for i in range(9)]
    P_.append((-.30, 0, -.55)); P_.append((-.30, 0, .1)); bog(0, .55, .30, 180, 0); P_.append((.30, 0, 0)); bog(-.04, -.70, .34, 0, -180); P_.append((-.38, 0, 0)); bog(.02, .68, .42, 180, 0); P_.append((.44, 0, -.45)); [P_.__setitem__(i, (p[0], -.05+.10*i/len(P_), p[2])) for i, p in enumerate(P_)]; o = tube(P_, .062, _c('ff7a26', .2, 1, metal=.45))
@M('lineal', (1.5, 4.0, 0, 0), 3, anim='still', px=1000)
def _(J):     # stehendes Lineal 0-10 cm; 0 bei z = -1.75, 1 cm = .35
    D_ = _c('2b2f45', .5); box((1.05, .14, 3.85), _c('ffd24a', .35, .8), None, (0, 0, 0), bev=.05)
    for i in range(101): z = -1.75+.035*i; L = .42 if i % 10 == 0 else .30 if i % 5 == 0 else .17; box((L, .02, .016 if i % 10 else .026), D_, None, (-.52+L/2, -.075, z), bev=0)
    [text(str(i), .24 if i != 4 else .155, D_, None, (.22-.06*(i == 4), -.08, -1.75+.35*i-.085+(.05 if i == 0 else -.0)), .01) for i in range(0, 11)]
# ------------------------------------------------ Schaum
def _oblasen(par, n, R_, box_, r0, r1, m_):
    for i in range(n): p = [R_.uniform(a, b) for a, b in box_]; sph(R_.uniform(r0, r1), m_, par, p, seg=20)
@M('cappuccino', (3.6, 3.7, .12, .30), 24, anim='still_an', px=1000, frames=40, step=2)
def _(J):     # Eispickel faellt in den Schaum und versinkt: Bild 0 oben, ab 14 im Schaum, 38 fast weg
    T1 = _c('f4f1ea', .2, 1); lathe([(0, -.95), (.55, -.95), (.80, -.70), (1.10, .10), (1.16, .40), (1.09, .42), (1.0, .1), (.7, -.6), (0, -.7)], T1, None, (0, 0, 0), 1); torus(1.12, .055, T1, None, (0, 0, .41)); torus(.36, .10, T1, None, (1.36, 0, -.02), (rad(90), 0, 0)); lathe([(0, -1.02), (.8, -1.02), (1.55, -.88), (1.62, -.80), (1.5, -.80), (.8, -.92), (0, -.94)], _c('ff7a26', .25, 1), None, sy=1)
    S_ = _c('fff6e6', .75, .25, bump=.25, bscale=20); o = _noisy(sph(1.06, S_, None, (0, 0, .36), (1, 1, .34), seg=96), .05, 3, 3); [torus(r_, .055, _c('b9743c', .8, .05), None, (.02, -.02, z_), scale=(1, 1, .7)) for r_, z_ in ((.40, .705), (.66, .655), (.88, .565))]; [sph(.03+.02*(i % 3), S_, None, (.92*cs(i*1.7), .92*sn(i*1.7), .50), seg=16) for i in range(16)]
    e = empty(None); cyl(.055, 1.7, _c('d8893a', .45, .5), e, (0, 0, .85)); W_ = _c('c9d0e0', .2, .9, metal=.7); kopf = outline([(-.62, .02), (-.30, .20), (.0, .24), (.34, .16), (.42, .04), (.30, .04), (0, .08), (-.30, .06), (-.58, -.04)], .10, W_, e, (0, 0, .0), .02); [torus(.062, .02, _c('e8302c', .5), e, (0, 0, z)) for z in (1.35, 1.45, 1.55)]; Ri = [_noisy(torus(.30+.05*k, .07, S_, None, (.05, -.12, .60)), .04, 5, k) for k in range(2)]
    def an(u):
        i = u*48/1.2; q = max(0, min(1, i/12)); z = 2.0-1.35*q*q if i < 12 else .65-1.85*(1-math.exp(-(i-12)/8)); e.location = (.05, -.12, z); e.rotation_euler = (0, rad(14-6*q), rad(20)); kopf.hide_render = z < .25; k = max(0, min(1, (i-12)/6)); [setattr(o_, 'scale', (.5+.8*k, .5+.8*k, .2+1.2*k*(1-.3*j))) for j, o_ in enumerate(Ri)]
    return an
@M('brocken_ganz', (3.2, 2.7, 0, 0), 8, anim='still', px=900)
def _(J): o = _noisy(_krater(_fels(1.12, '77727f', None, (0, 0, 0), 23, .32, 1.1, (1.1, .9, .85), .8, 160), 1.12, 14, 5, tiefe=.35), .05, 7, 3); [_noisy(sph(r_, _c('dcefff', .2, .8, emit=.10), None, l), .3, 6, i) for i, (l, r_) in enumerate((((-.45, -.86, .25), .10), ((.35, -.92, -.1), .13), ((.70, -.70, .35), .08), ((-.1, -.98, -.35), .07)))]
@M('brocken_schaum', (3.2, 2.7, 0, 0), 8, anim='still', px=900)
def _(J):     # derselbe Brocken aufgeschnitten: innen weisser, luftiger Schaum
    import bmesh; o = _krater(_fels(1.12, '77727f', None, (0, 0, 0), 23, .32, 1.1, (1.1, .9, .85), .8, 110), 1.12, 9, 5, tiefe=.25); bm = bmesh.new(); bm.from_mesh(o.data); bmesh.ops.bisect_plane(bm, geom=bm.verts[:]+bm.edges[:]+bm.faces[:], plane_co=(0, -.12, 0), plane_no=(0, -1, 0), clear_outer=True); bm.to_mesh(o.data); bm.free(); q = o.modifiers.new('s', 'SOLIDIFY'); q.thickness = .10; R_ = _oR(3); S_ = [_c(h, .5, .5, emit=.05) for h in ('ffffff', 'eaf4ff', 'dbeafa')]; box((1.7, .06, 1.2), _c('bcd3ea', .7), None, (0, .05, 0), bev=.3)
    n = 0
    while n < 330:
        x, z = R_.uniform(-1.15, 1.15), R_.uniform(-.92, .92); k = (x/1.08)**2+(z/.83)**2
        if k > 1.12: continue
        sph(R_.choice((.05, .07, .09, .13)), S_[n % 3], None, (x, -.02-.10*(1-k)*R_.random(), z), seg=20); n += 1
@M('schaumberg', (3.4, 1.7, 0, 0), 6, anim='still', px=900)
def _(J):
    R_ = _oR(8); S_ = [_c(h, .45, .6, emit=.05) for h in ('ffffff', 'fff6e6', 'f4ead8')]
    for i in range(240): x = R_.uniform(-1.5, 1.5); h = .62*(1-(x/1.6)**2)**.8+.06*sn(x*7); z = R_.uniform(-.75, max(-.7, h-.15)); sph(R_.choice((.09, .13, .18, .23)), S_[i % 3], None, (x*(1-.05*z), R_.uniform(-.4, .3), z), seg=20)
# ------------------------------------------------ Raumschiff und Schild
@M('leinenschiff', (4.4, 2.7, .05, -.05), 6, amp=10, px=1000)
def _(J):     # freundliches kleines Raumschiff, Nase rechts, Winde unten in der Mitte (Seil bei x = 0, z = -.98)
    F = _farben(); W_ = _c('f4f1ea', .25, .9); O_ = _c('ff7a26', .25, .9); o = sph(1, W_, None, (0, 0, 0), (1.55, .74, .72), seg=80); sph(1, O_, None, (.62, 0, -.02), (1.02, .60, .56), seg=64); torus(.71, .05, O_, None, (-.35, 0, 0), (0, rad(90), 0), scale=(1.0, 1.02, 1)); [(cyl(.23, .08, F['G'], None, (x, -.665+.05*abs(x), .10), (rad(84), 0, 0), bev=.03), sph(.18, F['B'], None, (x, -.69+.05*abs(x), .10), (1, .35, 1)), sph(.035, F['W'], None, (x-.06, -.76+.05*abs(x), .17), (1, .5, 1))) for x in (-.62, -.02, .55)]
    for z in (-.30, .30): cyl(.20, .75, F['D'], None, (-1.38, -.12, z), (0, rad(90), 0), bev=.05); cone(.27, .17, .22, F['G'], None, (-1.80, -.12, z), (0, rad(90), 0)); sph(.15, mat('5fd0ff', .3, emit=1.6), None, (-1.90, -.12, z), (.5, 1, 1))
    outline([(-.95, 0), (-.20, 0), (-.75, .52), (-1.10, .52)], .12, O_, None, (0, 0, .62), .04); box((.52, .42, .20), F['D'], None, (0, -.05, -.76), bev=.05); cyl(.15, .36, F['G'], None, (0, -.05, -.90), (0, rad(90), 0)); [torus(.155, .028, _c('ffc531', .6), None, (-.12+.06*i, -.05, -.90), (0, rad(90), 0)) for i in range(5)]; tube([(.30, .1, .66), (.36, .1, .95)], .02, F['G']); sph(.05, mat('ff4a3a', .2, emit=1.6), None, (.37, .1, .99))
@M('huepfverbot', (2.6, 3.9, 0, -.45), 4, amp=10, px=900)
def _(J):     # rundes Verbotsschild mit huepfendem Maennchen auf einem Pfosten
    F = _farben(); D_ = _c('20222f', .5); R_ = _c('e8302c', .3, .9); cyl(.075, 2.4, F['G'], None, (0, .10, -1.2)); cyl(1.0, .10, _c('fbfaf6', .35, .6), None, (0, 0, .35), (rad(90), 0, 0), bev=.02, v=96); e = empty(None, (.02, -.09, .38)); sph(.15, D_, e, (0, 0, .46), (1, .4, 1))
    [setattr(tube(p, .062, D_, e), 'scale', (1, .5, 1)) for p in ([(0, 0, .28), (0, 0, .08), (0, 0, -.10)], [(0, 0, .22), (-.20, 0, .30), (-.32, 0, .50)], [(0, 0, .22), (.20, 0, .30), (.32, 0, .50)], [(0, 0, -.10), (-.18, 0, -.16), (-.12, 0, -.38)], [(0, 0, -.10), (.18, 0, -.14), (.26, 0, -.34)])]; [tube([(x, 0, -.50), (x, 0, -.66)], .028, D_, e) for x in (-.18, 0, .18)]
    torus(.96, .115, R_, None, (0, -.05, .35), (rad(90), 0, 0)); box((1.80, .09, .17), R_, None, (0, -.14, .35), (0, rad(45), 0), bev=.03)
@M('turnschuhe', (3.5, 2.6, 0, .35), 7, anim='still', px=1000)
def _(J):     # zwei Turnschuhe von der Seite mit Hosenbeinen; ein Schuh ist 2.8 Einheiten lang (= 28 cm), Sohle bei z = -.80
    R_ = _c('e8302c', .45, .5, bump=.15, bscale=20); W_ = _c('fbfaf6', .4, .6); H_ = _c('34507a', .85, .05, bump=.35, bscale=26)
    for y, x in ((.62, .16), (-.45, -.16)):
        e = empty(None, (x, y, 0)); box((2.74, .92, .22), W_, e, (0, 0, -.68), bev=.10); o = sph(1, R_, e, (.45, 0, -.42), (.90, .43, .44)); sph(1, R_, e, (-.55, 0, -.22), (.78, .43, .62)); box((1.5, .80, .40), R_, e, (-.35, 0, -.42), bev=.12); sph(1, W_, e, (1.0, 0, -.50), (.38, .42, .27)); [tube([(-.02+.21*i, -.36, .22-.14*i), (.06+.21*i, 0, .30-.14*i), (-.02+.21*i, .36, .22-.14*i)], .045, W_, e) for i in range(4)]; outline([(-.75, -.30), (-.35, -.42), (.25, -.05), (.12, .06), (-.35, -.22)], .05, W_, e, (0, -.43, .02), .015); torus(.42, .10, W_, e, (-.62, 0, .34), scale=(1.05, .85, .8)); cyl(.40, 1.5, H_, e, (-.62, 0, 1.12), (0, rad(2), 0), bev=.05); torus(.41, .06, H_, e, (-.62, 0, .46))
@M('wiesenfeld', (5.4, 4.2, 0, -1.6), 11, anim='still', px=1500)
def _(J):     # gruene Wiese bis zum Horizont, fuellt das Bild wie moonfloor
    import numpy as np; R_ = _oR(3); RR = 7.0; nx, nt = 420, 420; X = np.linspace(-.44, .44, nx); T_ = np.linspace(-.12, 1.05, nt); V_ = []; ho = lambda v: .10*noise.noise(v*2.2)+.02*noise.noise(v*9)
    for t in T_:
        for x in X: q = (1-x*x)**.5; d = Vector((x, -sn(t)*q, cs(t)*q)); r = RR+ho(d); V_.append((d.x*r, d.y*r, d.z*r))
    I = np.arange(nx*nt).reshape(nt, nx); f = np.stack([I[:-1, :-1], I[1:, :-1], I[1:, 1:], I[:-1, 1:]], -1).reshape(-1, 4); me = bpy.data.meshes.new('b'); me.from_pydata(V_, [], f.tolist()); o = bpy.data.objects.new('b', me); C.objects.link(o); fin(o, _c('57b84a', .9, .05, bump=.7, bscale=30), None, (0, 0, -RR)); G_ = [_c(c, .7, .1) for c in ('3f9a3c', '6fcf55', '2f8536')]; B_ = [_c(c, .4, .5) for c in ('ffd23e', 'ffffff', 'ff7ab0')]; ye = _c('ffb020', .5)
    P_ = lambda: (lambda x, t: (Vector((x, -sn(t)*(1-x*x)**.5, cs(t)*(1-x*x)**.5)), t))(R_.uniform(-.41, .41), R_.uniform(-.03, .75))
    gv = [[], [], []]; gf = [[], [], []]
    for i in range(5200):
        d, t = P_(); p = d*(RR+ho(d)-.01)-Vector((0, 0, RR)); a = R_.uniform(-.7, .7); hh = R_.uniform(.05, .13)*(1+.5*t); w_ = .012*(1+.5*t); k = i % 3; n0 = len(gv[k]); gv[k] += [tuple(p+Vector((-w_, 0, 0))), tuple(p+Vector((w_, 0, 0))), tuple(p+d*hh+Vector((a*hh*.7, -.02, 0)))]; gf[k].append((n0, n0+1, n0+2))
    for k in range(3): me = bpy.data.meshes.new('g'); me.from_pydata(gv[k], [], gf[k]); o = bpy.data.objects.new('g', me); C.objects.link(o); fin(o, G_[k], None, smooth=False)
    for i in range(46):
        d, t = P_(); p = d*(RR+ho(d)+.09)-Vector((0, 0, RR)); r_ = .030*(1+.6*t); [sph(r_, B_[i % 3], None, tuple(p+Vector((r_*1.25*cs(a), -.01, r_*1.25*sn(a)))), (1, .5, 1), seg=12) for a in [2*math.pi*j/5 for j in range(5)]]; sph(r_*.8, ye, None, tuple(p+Vector((0, -.02, 0))), seg=12)
