"""Golf auf dem Mond: Golfer im Raumanzug (einhaendiger Schwung), Stiel des Gesteinsgreifers mit zwei Koepfen (Schaufel / Eisen 6), Golfball mit Dellen, Mondkrater-Insel, Rollmassband, Golffahne, 50-m-Becken (30.12.2026, Short mond-golf-3d)"""
import numpy as _np
def _alu(): return mat('c9cfde', .22, metal=.75, coat=.6)
def _eisen(par, s=1., nr=True):     # Eisen 6: Ansatz bei (0,0,0), Blatt nach +x
    A_ = mat('e6eaf4', .2, metal=.45, coat=1); D_ = _c('2b2f45', .4); cyl(.085*s, .42*s, A_, par, (0, 0, .02*s), bev=.01)
    outline([(x*s, z*s) for x, z in ((-.10, -.10), (.10, -.10), (.34, .06), (.66, .24), (.84, .22), (.92, .04), (.88, -.20), (.70, -.34), (.10, -.36), (-.08, -.28))], .15*s, A_, par, (0, 0, -.12*s), .035*s)
    [box((.42*s, .02, .016*s), D_, par, ((.40)*s, -.115*s, (-.36+.06*i)*s), bev=0) for i in range(5)]
    if nr: text('6', .22*s, D_, par, (.72*s, -.125*s, -.30*s), .008)
@M('golfer_mond', (4.5, 4.2, .05, .22), 5, anim='still_an', px=1000, frames=48, step=1)
def _(J):     # 0-6 zielt, 6-20 holt aus, 20-24 haelt, 27.6 = Treffer, 34-47 Ausschwung. Schlaegt nach rechts, nur mit einer Hand
    an, T_ = _whfig('ev1'); b = T_['b']; H = T_['H']; kn = lambda x: max(0., min(1., x)); g = lambda x: x*x*(3-2*x); K = empty(b); A_ = _alu(); D_ = _c('2b2f45', .5)
    cyl(.036, 1.02, A_, K, (0, 0, -.40), bev=.005); [cyl(.048, .05, D_, K, (0, 0, -.16-.20*i), bev=.01) for i in range(4)]; cyl(.055, .26, D_, K, (0, 0, .02), bev=.02); e = empty(K, (0, 0, -.88)); _eisen(e, .36, False)
    def f(u):
        i = u*48; an(.1); a = 8+3*sn(i*1.0)*(1-g(kn(i/6)))
        a = a+(-112-a)*g(kn((i-6)/14)); 
        if i > 22: q = kn((i-22)/12); a = -112+(120+112)*(q*q*(3-2*q)*.55+.45*min(1, (i-22)/9)); a = min(a, 118)-(2*sn((i-34)*.4) if i > 34 else 0)
        ph = a*1.42; ar_ = rad(a); C0 = Vector((-.16+.40*max(0, min(1, a/115)), -.40, .20)); h_ = C0+Vector((sn(ar_), 0, -cs(ar_)))*.56; S0 = Vector((-.33, 0, .22)); m_ = (S0+h_)/2+Vector((-.10*cs(ar_), .02, -.05)); w = a/115
        L = (tuple(S0), tuple(m_), tuple(h_)); R_ = ((.33, 0, .22), (.56, .06-.10*w, .02+.14*max(0, -w)), (.70, -.04-.14*w, -.18+.42*max(0, -w)+.10*max(0, w)))
        T_['arms'](L, R_); K.location = h_+Vector((0, -.05, 0)); K.rotation_euler = (rad(-4), -rad(ph), 0); b.location = (.05*w, 0, 0); b.rotation_euler = (rad(7), rad(3*w), rad(10*w)); H.rotation_euler = (rad(10-14*max(0, w)), 0, rad(6+26*max(0, w)-10*w))
        for k, s in enumerate((-1, 1)): p = [(s*.17, 0, -.5), (s*.22, -.04, -.75), (s*.27, 0, -.98)]; setp(T_['LG'][k], p); T_['FT'][k].location = (s*.29, -.07, -1.05); T_['FT'][k].rotation_euler = (0, 0, rad(12*s))
        _tmund(T_, .75 if i > 27 else 0)
    return f
def _stiel_rahmen(): return empty(None, (0, 0, 0))
@M('mondstiel', (2.6, 4.9, .25, 0), 4, anim='still', px=1000)
def _(J):     # zusammensteckbarer Stiel aus 5 Teilen; Kopf sitzt bei z = -1.75
    A_ = _alu(); D_ = _c('2b2f45', .5); O_ = _c('ff7a26', .35, .8); cyl(.085, 3.6, A_, None, (0, 0, .15), bev=.01); [(cyl(.115, .16, D_, None, (0, 0, -1.05+.62*i), bev=.03), torus(.118, .018, O_, None, (0, 0, -1.05+.62*i))) for i in range(4)]; cyl(.13, .75, D_, None, (0, 0, 1.75), bev=.05); [torus(.132, .016, A_, None, (0, 0, 1.5+.12*i)) for i in range(5)]
@M('schaufelkopf', (2.6, 4.9, .25, 0), 4, anim='still', px=1000)
def _(J):     # Schaufel mit Beutelring fuer Mondgestein, gleicher Ausschnitt wie mondstiel
    A_ = _alu(); W_ = _c('f4f1ea', .7, .1); cyl(.11, .34, A_, None, (0, 0, -1.70), bev=.02); torus(.42, .045, A_, None, (0, -.05, -1.90), (rad(74), 0, 0)); o = lathe([(.42, 0), (.40, -.14), (.30, -.34), (.12, -.44), (0, -.45)], W_, None, (0, -.05, -1.92), sy=.7); _noisy(o, .06, 3, 2); _fels(.20, 'b9b6c4', None, (.05, -.12, -1.84), 4, .4)
@M('eisenkopf', (2.6, 4.9, .25, 0), 4, anim='still', px=1000)
def _(J): _eisen(empty(None, (0, 0, -1.78)), 1.15)
@M('golfball_neu', (2.2, 2.2, 0, 0), 0, anim='still_an', px=700, frames=24)
def _(J):     # mit echten Dellen, dreht sich
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=7, radius=1.0); o = bpy.context.object; n = len(o.data.vertices); co = _np.empty(n*3, _np.float32); o.data.vertices.foreach_get('co', co); co = co.reshape(-1, 3); N = 260; k = _np.arange(N)+.5; z = 1-2*k/N; ph = math.pi*(1+5**.5)*k; D = _np.stack([_np.sqrt(1-z*z)*_np.cos(ph), _np.sqrt(1-z*z)*_np.sin(ph), z], 1)
    best = _np.concatenate([(c @ D.T).max(1) for c in _np.array_split(co, 40)]); d = _np.arccos(_np.clip(best, -1, 1))/.098; h = _np.where(d < 1, -.030*(1-d**2), 0); co *= (1+h)[:, None]; o.data.vertices.foreach_set('co', co.ravel()); o.data.update(); fin(o, _c('fbfbff', .28, 1), None)
    def f(u): o.rotation_euler = (rad(25), 0, 2*math.pi*u)
    return f
@M('kraterinsel', (6.6, 4.3, 0, -.35), 32, anim='still', px=1400)
def _(J):     # Mondboden als Insel mit einem tiefen Krater in der Mitte (Loch rund 2.4 breit)
    n, m = 260, 150; R0 = 3.05; V_, F_ = [(0, 0, 0)], []; P = []
    for j in range(1, m+1):
        for i in range(n): a = 2*math.pi*i/n; r = R0*j/m*(1+.05*noise.noise(Vector((cs(a)*1.6, sn(a)*1.6, 3)))*(j/m)); P.append((r*cs(a), r*sn(a), 0))
    def hh(x, y):
        d = math.hypot(x, y*1.0)/1.22; h = (-.62*(1-d**2.2)+.17*d**6) if d < 1 else .17*math.exp(-((d-1)/.24)**2); h += .06*noise.noise(Vector((x*1.3, y*1.3, 1)))+.022*noise.noise(Vector((x*5, y*5, 2)))
        for cx, cy, r in ((-2.2, .5, .34), (2.1, -1.0, .30), (1.7, 1.55, .40), (-1.5, -1.75, .28), (-.6, 2.3, .26), (2.45, .5, .18), (-2.5, -.7, .17)): q = math.hypot(x-cx, y-cy)/r; h += r*(-.30*(1-q*q)+.10*q**6 if q < 1 else .10*math.exp(-((q-1)/.25)**2))
        return h
    V_ = [(0, 0, hh(0, 0))]+[(x, y, hh(x, y)) for x, y, _z in P]
    F_ = [(0, 1+i, 1+(i+1) % n) for i in range(n)]+[(1+(j-1)*n+i, 1+j*n+i, 1+j*n+(i+1) % n, 1+(j-1)*n+(i+1) % n) for j in range(1, m) for i in range(n)]
    base = 1+(m-1)*n; prev = base
    for j, (s, z) in enumerate(((1.0, -.16), (.93, -.42), (.74, -.85), (.48, -1.25), (.2, -1.5))):
        st = len(V_)
        for i in range(n): x, y, _z = P[(m-1)*n+i]; q = 1+.12*noise.noise(Vector((x*1.5, y*1.5, z*2+j))); V_.append((x*s*q, y*s*q, z+.12*noise.noise(Vector((x*2, y*2, j)))))
        F_ += [(prev+i, st+i, st+(i+1) % n, prev+(i+1) % n) for i in range(n)]; prev = st
    me = bpy.data.meshes.new('ki'); me.from_pydata(V_, [], F_); o = bpy.data.objects.new('ki', me); C.objects.link(o); fin(o, mat('b3b1c0', .95, coat=0, bump=.35, bscale=26), None)
@M('massband', (2.6, 2.4, 0, 0), 6, amp=10, px=700, frames=40)
def _(J):     # Rollmassband, Band kommt rechts unten heraus (Band im Code zeichnen)
    G_ = _c('ffc62e', .25, .9); D_ = _c('2b2f45', .4); box((1.9, .85, 1.75), G_, None, (0, 0, .05), bev=.32); box((1.94, .60, .30), D_, None, (.02, 0, -.72), bev=.08); cyl(.58, .08, D_, None, (0, -.44, .15), (rad(90), 0, 0), bev=.03); cyl(.46, .10, _c('ff7a26', .3, .9), None, (0, -.45, .15), (rad(90), 0, 0), bev=.03); text('m', .74, _c('fffaf0', .4), None, (0, -.52, .02), .03); box((.34, .30, .14), D_, None, (.55, 0, .98), bev=.05); box((.12, .40, .30), mat('d5dae8', .2, metal=.7), None, (1.04, 0, -.66), bev=.03)
@M('golffahne', (2.2, 4.4, .55, 0), 4, anim='still_an', px=800, frames=48, step=2)
def _(J):     # weht (auf dem Mond Bild 0 stehen lassen: dort gibt es keinen Wind)
    cyl(.045, 4.0, _c('f4f4fa', .3, .7), None, (0, 0, 0)); [cyl(.047, .4, _c('e8383a', .3, .7), None, (0, 0, -1.6+.8*i)) for i in range(4)]; sph(.09, _c('ffc62e', .2, 1), None, (0, 0, 2.03)); n, m = 28, 10; V0 = [(x/n, y/m) for x in range(n+1) for y in range(m+1)]
    me = bpy.data.meshes.new('gf'); me.from_pydata([(0, 0, 0)]*len(V0), [], [(x*(m+1)+y, (x+1)*(m+1)+y, (x+1)*(m+1)+y+1, x*(m+1)+y+1) for x in range(n) for y in range(m)]); o = bpy.data.objects.new('gf', me); C.objects.link(o); fin(o, _c('e8302e', .5, .3), None); q = o.modifiers.new('s', 'SOLIDIFY'); q.thickness = .03
    def f(u): me.vertices.foreach_set('co', [c for a, b in V0 for c in (.04+1.5*a, .10*a*sn(5*a-2*math.pi*u), 1.92-1.05*b-.0*a)]); me.update()
    return f
@M('becken50', (11.4, 5.0, 0, 0), 42, anim='still', px=1500)
def _(J):     # Schwimmbecken laengs, Wasser genau 10.0 breit = 50 m (Massstab im Code)
    W_ = _c('eef3fb', .4, .5); B_ = mat('2aa6e8', .06, coat=1, bump=.35, bscale=5); D_ = _c('1f7fc0', .3, .6); O_ = _c('ff7a26', .3, .8); R_ = _c('e8383a', .35, .8)
    for s in (-1, 1): box((11.1, .55, .5), W_, None, (0, s*2.37, -.05), bev=.07); box((.56, 4.30, .49), W_, None, (s*5.275, 0, -.055), bev=.01)
    box((10.05, 4.25, .3), B_, None, (0, 0, -.12), bev=0)
    for k in range(1, 6):
        y = -2.1+4.2*k/6
        [sph(.062, R_ if (i//5) % 2 else W_, None, (-4.95+.11*i, y, .05), seg=12) for i in range(91)]
    [box((.42, .40, .30), O_, None, (-5.28, -2.1+4.2*(k+.5)/6, .33), bev=.05) for k in range(6)]
