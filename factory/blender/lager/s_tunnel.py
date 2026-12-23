"""Tunnel durch die Erde (23.12.2026, Short tunnel-erde-3d): Springer (Overall, Fliegerkappe) in vielen Lagen, aufgeschnittener Boden mit Schacht (Spanien, Neuseeland),
halbe Erde als Schnittscheibe mit echten Schichten, Windmuehle, Schaf, Kiwi, Baumfarn, Pizzaroller, Standuhr, Bohrturm, schmelzender Bohrkopf, Flugsitz, Krake, Staubsauger."""
ROLLEN['springer'] = dict(skin='hell', hair='6b4a2c', style='kurz', top='1f9bff', leg='1f9bff', shoe='f4f1ea', out='pulli', hut='flieger', schal='e8453f', h=1.08)
def _tuspr():
    globals()['A'] = 'idle'; an = human(dict(ROLLEN['springer']), 'idle'); T_ = _tteile(an); b = T_['b']; P_ = _c('ffb52e', .5, .4, bump=.2); D = _c('7a4a1e', .5, .3)
    box((.56, .30, .66), P_, b, (0, .44, .06), bev=.12); box((.40, .14, .28), _c('ff9320', .5, .4), b, (0, .62, -.06), bev=.06); [tube([(s*.17, -.33, -.15), (s*.22, -.34, .12), (s*.23, -.12, .37), (s*.22, .26, .34)], .04, D, b) for s in (-1, 1)]
    G_ = _c('ffd23e', .3, .6, metal=.4); torus(.375, .035, D, b, (0, 0, -.36), scale=(1, .88, 1)); box((.13, .05, .10), G_, b, (0, -.335, -.36), bev=.02); return an, T_
def _tubein(T_, i, sd, knie, fuss, dreh=0.):
    setp(T_['LG'][i], [(sd*.17, 0, -.5), knie, fuss]); T_['FT'][i].location = (fuss[0], fuss[1]-.06, fuss[2]-.07); T_['FT'][i].rotation_euler = (rad(dreh), 0, 0)
def _tufall(bart=0):
    an, T_ = _tuspr(); m_ = T_['m']; B = []
    if bart:
        W_ = _c('f6f6fa', .7, .1, bump=.5, bscale=16); H = T_['H']; B = [sph(r, W_, H, (x, y, z), (1, .7, 1.25)) for x, y, z, r in ((-.26, -.36, -.22, .16), (.26, -.36, -.22, .16), (0, -.44, -.30, .20), (-.14, -.46, -.46, .19), (.14, -.46, -.46, .19), (0, -.46, -.68, .20), (.03, -.44, -.92, .15), (.06, -.40, -1.10, .10))]; [sph(.11, W_, H, (s*.10, -.485, -.045), (1.3, .45, .55), (0, s*rad(16), 0)) for s in (-1, 1)]
    def f(u):
        an(.1); w = 2*math.pi*u; fl = lambda p: sn(3*w+p); T_['b'].location = (0, 0, .04*sn(w)+.05); T_['b'].rotation_euler = (rad(-14+3*sn(w)), rad(5*sn(w+1)), rad(12+6*sn(w))); T_['H'].rotation_euler = (rad(9+3*sn(2*w)), rad(4*sn(w)), rad(-6))
        ar = lambda p: ((.32, 0, .24), (.62, -.10+.03*fl(p), .44+.05*fl(p)), (.86+.03*fl(p), -.12, .84+.07*fl(p+.6))); T_['arms'](m_(ar(0)), ar(2.2))
        for i, sd in enumerate((-1, 1)): k = fl(1+i*2.4); _tubein(T_, i, sd, (sd*.33, -.20-.04*k, -.66), (sd*(.46+.03*k), .10+.08*k, -.94+.04*k), 28)
        _tmund(T_, .95 if not bart else .5); [setattr(e, 'scale', (1.1,)*3) for e in T_['EY']]
        for i, o in enumerate(B[2:]): o.location.x = (0, -.14, .14, 0, .03, .06)[i]+.02*(i+1)*sn(2*w+i*.5)*.8
    return f
@M('sp_faellt', (3.5, 3.7, 0, .28), 4, anim='still_an', px=1000, step=2)
def _(J): return _tufall()
@M('sp_bart', (3.5, 3.7, 0, .28), 4, anim='still_an', px=900, step=2)
def _(J): return _tufall(1)
def _tuhaengt(bart=0):     # haengt an beiden Haenden, Beine strampeln, blickt zur Seite
    an, T_ = _tuspr()
    if bart: W_ = _c('f6f6fa', .7, .1, bump=.5, bscale=16); H = T_['H']; [sph(r_, W_, H, (x, y, z), (1, .7, 1.25)) for x, y, z, r_ in ((-.26, -.36, -.22, .16), (.26, -.36, -.22, .16), (0, -.44, -.30, .20), (-.14, -.46, -.46, .19), (.14, -.46, -.46, .19), (0, -.46, -.68, .20), (.03, -.44, -.92, .15), (.06, -.40, -1.10, .10))]; [sph(.11, W_, H, (s*.10, -.485, -.045), (1.3, .45, .55), (0, s*rad(16), 0)) for s in (-1, 1)]
    def f(u):
        an(.1); w = 2*math.pi*u; T_['b'].location = (0, 0, -.10); T_['b'].rotation_euler = (rad(-4), rad(5*sn(w)), rad(10+4*sn(w))); T_['H'].rotation_euler = (rad(-10+4*sn(2*w)), rad(-5*sn(w)), rad(10*sn(w)))
        T_['arms'](((-.32, 0, .24), (-.70, -.12, .80), (-.52, -.16, 1.62)), ((.32, 0, .24), (.70, -.12, .80), (.52, -.16, 1.62)))
        for i, sd in enumerate((-1, 1)): c_ = sn(2*w+(0 if sd < 0 else 2.9)); _tubein(T_, i, sd, (sd*.20, -.16-.14*c_, -.76), (sd*.22, .05+.20*c_, -1.02), 20*c_)
        _tmund(T_, .6 if not bart else .1)
    return f
@M('sp_haengt', (2.6, 4.7, 0, .42), 4, anim='still_an', px=1100, step=2)
def _(J): return _tuhaengt()
@M('sp_haengt_bart', (2.6, 4.7, 0, .42), 4, anim='still_an', px=900, step=2)
def _(J): return _tuhaengt(1)
@M('sp_steigt', (3.0, 3.9, 0, .38), 4, anim='still_an', px=1000, step=2)
def _(J):     # schwebt oben an: Arme leicht offen, Beine locker, staunt
    an, T_ = _tuspr(); m_ = T_['m']
    def f(u):
        an(.1); w = 2*math.pi*u; T_['b'].location = (0, 0, .05*sn(w)); T_['b'].rotation_euler = (rad(3*sn(w)), rad(4*sn(w+1)), rad(-10+8*sn(w))); T_['H'].rotation_euler = (rad(-4), rad(5*sn(w)), rad(8*sn(w+1)))
        ar = lambda p: ((.33, 0, .22), (.62, -.10, .16+.05*sn(w+p)), (.92, -.20, .22+.10*sn(w+p))); T_['arms'](m_(ar(0)), ar(1.2))
        for i, sd in enumerate((-1, 1)): c_ = sn(w+i*2); _tubein(T_, i, sd, (sd*.20, -.10-.05*c_, -.76), (sd*.24, .06+.08*c_, -1.0), 24)
        _tmund(T_, .55); [setattr(e, 'scale', (1.1,)*3) for e in T_['EY']]
    return f
@M('sp_schlaeft', (3.1, 4.0, 0, -.05), 6, anim='still_an', px=1000, step=2)
def _(J):     # sitzt mit Schlafmaske im Flugsitz, Decke ueber den Beinen, Kopf nickt
    an, T_ = _tuspr(); S_ = _c('2d3f74', .6, .25, bump=.2); K = _c('f4f1ea', .5, .3); G_ = _c('b9bed0', .35, .6, metal=.3); D_ = _c('e8453f', .75, .1, bump=.4, bscale=14); b = T_['b']; H = T_['H']
    box((1.50, .42, 2.25), S_, None, (0, .62, .05), (rad(-6), 0, 0), bev=.18); box((1.0, .30, .55), K, None, (0, .52, 1.12), (rad(-6), 0, 0), bev=.12); [sph(.26, S_, None, (s*.66, .46, 1.02), (.7, 1, 1.35)) for s in (-1, 1)]; box((1.46, 1.35, .40), S_, None, (0, -.15, -1.02), bev=.14)
    [(box((.24, 1.25, .16), S_, None, (s*.86, -.14, -.42), bev=.06), box((.16, .9, .52), G_, None, (s*.86, -.10, -.74), bev=.05)) for s in (-1, 1)]; [box((.12, .9, .55), G_, None, (s*.5, -.05, -1.46), bev=.04) for s in (-1, 1)]
    box((1.36, 1.0, .40), D_, None, (0, -.55, -.66), (rad(8), 0, 0), bev=.18); box((1.36, .46, 1.12), D_, None, (0, -.98, -1.02), (rad(-5), 0, 0), bev=.21); [box((1.365, .47, .045), K, None, (0, -.98, z), (rad(-5), 0, 0), bev=.02) for z in (-.95, -1.10, -1.25)]; [cyl(.022, .13, K, None, (-.55+.10*i, -1.16, -1.62), bev=.005, v=12) for i in range(12)]
    M_ = _c('5a35c8', .5, .5); outline([(-.44, .03), (-.36, .17), (-.10, .18), (0, .12), (.10, .18), (.36, .17), (.44, .03), (.36, -.12), (.12, -.13), (0, -.05), (-.12, -.13), (-.36, -.12)], .12, M_, H, (0, -.50, .12), .05); [tube([(s*(.05+.06*0)+s*.10, -.575, .13), (s*.20, -.585, .09), (s*.29, -.565, .13)], .018, K, H) for s in (-1, 1)]
    [sph(.15, _c('f4f1ea', .4), None, (s*.24, -1.20, -1.62), (.95, 1.5, .7)) for s in (-1, 1)]
    def f(u):
        an(.1); w = 2*math.pi*u; b.location = (0, .10, .22+.015*sn(w)); b.rotation_euler = (rad(-5), 0, 0); H.rotation_euler = (rad(14+4*sn(w)), rad(13+3*sn(w)), rad(6)); T_['arms'](((-.33, 0, .22), (-.56, -.16, -.12), (-.18, -.50, -.34)), ((.33, 0, .22), (.56, -.16, -.12), (.18, -.52, -.32)))
        for q in T_['LG']+T_['FT']: q.hide_render = True
        _tmund(T_, .28+.30*max(0, sn(w)))
    return f

# ------------------------------------------------------------------ aufgeschnittener Boden mit Schacht
def _tuboden(gras, halm, erde, stein, fels, seed):
    import bmesh, random; r = random.Random(seed); R0 = .92; Wd = 6.4; dep = 3.4; E_ = _c(erde, .85, .05, bump=.8, bscale=9); lag = [(0, -.34, gras), (-.34, -1.5, erde), (-1.5, -3.1, stein), (-3.1, -6.6, fels)]
    for i, (z1, z0, col) in enumerate(lag):
        m = _c(col, .85, .05, bump=.9 if i else .5, bscale=(20, 8, 6, 5)[i]); bm = bmesh.new(); N = 120; ring = []     # Umriss: Platte mit halbrunder Nut vorn
        pts = [(-Wd/2, 0)]+[(-Wd/2+(Wd/2-R0)*k/14, 0) for k in range(1, 15)]+[(-R0*cs(math.pi*k/40), R0*sn(math.pi*k/40)) for k in range(1, 40)]+[(R0+(Wd/2-R0)*k/14, 0) for k in range(0, 15)]+[(Wd/2, dep), (-Wd/2, dep)]
        nz = 8; V_ = []
        for j in range(nz+1):
            z = z1+(z0-z1)*j/nz; row = []
            for k, (x, y) in enumerate(pts):
                wx = .05*sn(z*5+i)+.03*sn(z*11+2); zz = z+((.10*sn(x*2.3+i*1.7)+.05*sn(x*5.1+i)) if (j == nz or (j == 0 and i > 0)) and i < 3 or (j == 0 and i == 3) else 0)
                if j == 0 and i > 0: zz = z+(.10*sn(x*2.3+(i-1)*1.7)+.05*sn(x*5.1+i-1))
                row.append(bm.verts.new((x+(wx if abs(x) < R0+.01 else 0), y+(.03*sn(x*4+z*6) if y == 0 else 0), zz)))
            V_.append(row)
        for a, c in zip(V_, V_[1:]): [bm.faces.new((a[k], a[(k+1) % len(pts)], c[(k+1) % len(pts)], c[k])) for k in range(len(pts))]
        if i == 0: bm.faces.new(V_[0][::-1])
        bmesh.ops.recalc_face_normals(bm, faces=bm.faces); me = bpy.data.meshes.new('b'); bm.to_mesh(me); bm.free(); o = bpy.data.objects.new('b', me); C.objects.link(o); fin(o, m, None, smooth=False)
    S1, S2 = _c('b9ac9c', .7, .1, bump=.4, bscale=5), _c('8c8074', .7, .1, bump=.4, bscale=5)
    for _ in range(46):
        s = r.choice((-1, 1)); x = s*r.uniform(R0+.22, Wd/2-.1); z = r.uniform(-6.2, -.7); q = r.uniform(.07, .22); sph(q, r.choice((S1, S2)), None, (x, -.02, z), (r.uniform(1, 1.7), .5, r.uniform(.6, .95)), (0, r.uniform(-.5, .5), 0), seg=16)
    G2 = [_c(h, .7, .1) for h in halm]; g = []
    for k in range(3):     # Grashalme als wenige grosse Netze
        bm = bmesh.new()
        for _ in range(1500):
            x, y = r.uniform(-Wd/2, Wd/2), dep*r.random()**1.4
            if x*x+y*y < (R0+.04)**2: continue
            h_ = r.uniform(.07, .17)*(1.25 if abs(math.hypot(x, y)-R0) < .15 else 1); a = r.uniform(-.6, .6); w_ = .018; v = [bm.verts.new(q) for q in ((x-w_, y, 0), (x+w_, y, 0), (x+a*h_, y-.04, h_))]; bm.faces.new(v)
        me = bpy.data.meshes.new('g'); bm.to_mesh(me); bm.free(); o = bpy.data.objects.new('g', me); C.objects.link(o); fin(o, G2[k], None, smooth=False)
    W1 = _c('8a5a34', .7, .1); [tube([(s*(R0+.35+.3*i), -.03, -.32), (s*(R0+.42+.3*i), -.06, -.62), (s*(R0+.30+.36*i), -.04, -.95-.1*i)], .028, W1) for s in (-1, 1) for i in range(4)]
@M('erdschnitt_es', (5.6, 7.2, 0, -2.75), 13, anim='still', px=1600)
def _(J):     # trockene Wiese in Spanien, roetliche Erde, Schacht vorn aufgeschnitten (Schachtbreite 1.84 von 5.6)
    _tuboden('c9b24a', ('d8c25a', 'b7a03c', 'a9b04a'), 'b5653a', '96492e', '6d3a32', 3); K = _c('f2e9da', .5, .3); [sph(.10, K, None, (-1.9+.24*i, -.05, -2.2+.05*sn(i*2)), (1.3, .5, .6), (0, .4*sn(i), 0), seg=20) for i in range(5)]; sph(.24, K, None, (-2.25, -.05, -2.25), (1.2, .5, .9)); sph(.05, _c('2b1a12'), None, (-2.30, -.18, -2.20))
@M('erdschnitt_nz', (5.6, 7.2, 0, -2.75), 13, anim='still', px=1600)
def _(J):     # saftige Wiese in Neuseeland, dunkle Erde
    _tuboden('4fae3a', ('63c848', '3f9a34', '86d65a'), '7a5236', '5c4438', '45383c', 8); P_ = _c('ff8fa8', .5, .4); tube([(1.75+.13*i, -.06, -1.15+.10*sn(i*1.5)) for i in range(7)], .065, P_); [sph(.018, _c('2b1a12'), None, (2.55, -.12, -1.15+.10*sn(9)+k)) for k in (.02,)]
def _tuhuegel(cols, tup):
    import random; r = random.Random(5); [sph(q, _c(cols[i % len(cols)], .8, .05, bump=.4, bscale=10), None, (x, 1.2+.5*(i % 3), -q+h_), (1.5, .6, 1), seg=64) for i, (x, q, h_) in enumerate(((-3.0, 1.9, .55), (-1.2, 1.5, .95), (.9, 1.9, .70), (2.9, 1.7, 1.05), (-2.2, 1.4, .20), (1.9, 1.5, .25)))]
    [tup(r.uniform(-2.7, 2.7), r.uniform(-.1, .45), r) for _ in range(12)]
@M('huegel_es', (5.6, 1.7, 0, .42), 6, anim='still', px=1200)
def _(J): _tuhuegel(('d9b85a', 'c9a048', 'b98e44'), lambda x, z, r: (sph(r.uniform(.10, .16), _c('6d8a4a', .8, .05, bump=.8, bscale=12), None, (x, -.2, z), (1.1, 1, .9), seg=24), cyl(.025, .16, _c('6b4a2c'), None, (x, -.2, z-.15))))
@M('huegel_nz', (5.6, 1.7, 0, .42), 6, anim='still', px=1200)
def _(J): _tuhuegel(('58b848', '3f9f42', '78cc54'), lambda x, z, r: (sph(.075, _c('fbf7ee', .8, .05, bump=.8, bscale=20), None, (x, -.3, z), (1.4, 1, 1), seg=20), sph(.04, _c('3a3034'), None, (x-.11, -.32, z+.02), seg=12)))

# ------------------------------------------------------------------ halbe Erde von vorn: echte Schichten (Radius 1 = Erdradius): 0.191 innerer Kern, 0.546 aeusserer Kern, 0.895 Unterkante oberer Mantel
@M('erdhaelfte', (4.3, 4.3, 0, 0), 0, anim='still', px=1500)
def _(J):
    import random; r = random.Random(12); R_ = 2.0; B = _c('2a86dc', .25, .9); G_ = [_c('4fae3a', .6, .2, bump=.5, bscale=8), _c('8fbf4a', .6, .2, bump=.5, bscale=8), _c('d8b45a', .6, .2, bump=.5, bscale=8)]; W_ = _c('fbfdff', .5, .3)
    import bmesh; o = sph(R_, B, None, (0, .02, 0), (1, .5, 1), seg=128); bm = bmesh.new(); bm.from_mesh(o.data); bmesh.ops.delete(bm, geom=[v for v in bm.verts if v.co.y < -.03], context='VERTS'); bm.to_mesh(o.data); bm.free(); torus(R_*.992, .055, B, None, (0, .0, 0), (rad(90), 0, 0)); lay = [(.985, 'b2381c', .02, 0), (.895, 'd9501c', .05, .06), (.546, 'ff9a1f', .08, .55), (.191, 'fff0a8', .13, 1.5)]
    for i, (q, col, d, em) in enumerate(lay): m = _c(col, .55, .25, bump=.55 if i < 3 else .1, bscale=(5, 3.5, 4, 6)[i], emit=em); cyl(q*R_, .5, m, None, (0, -.02-d+.25, 0), (rad(90), 0, 0), bev=.035, v=160)
    for a, w_, c_ in ((62, 15, 0), (95, 24, 2), (140, 18, 0), (188, 13, 1), (225, 20, 0), (281, 10, 1), (318, 16, 0), (12, 12, 2)):     # Kontinente am Rand
        n = max(5, int(w_/3)); A = [rad(a+(k/(n-1)-.5)*w_*1.25) for k in range(n)]; o = tube([((R_-.005)*cs(q), -.04, (R_-.005)*sn(q)) for q in A], .085, G_[c_]); [setattr(b, 'radius', (1-abs(2*k/(n-1)-1)**3)**.5*(.85+.35*r.random())+.12) for k, b in enumerate(o.data.splines[0].bezier_points)]
@M('bohrkopf', (3.0, 3.7, 0, -.1), 6, anim='still_an', px=800, frames=39)
def _(J):     # Bohrkopf: Bild 0 kalt, 12 rotgluehend, 38 Pfuetze
    A = mat('9aa2b8', .28, metal=.5, coat=.6); D = mat('5c647c', .3, metal=.45, coat=.5); Y = _c('ffb52e', .35, .6); cyl(.34, 1.3, A, None, (0, 0, 1.0)); [torus(.35, .05, D, None, (0, 0, .55+.32*i)) for i in range(4)]; cone(.86, .38, .5, D, None, (0, 0, .15), (math.pi*0, 0, 0)); cyl(.86, .16, Y, None, (0, 0, -.16), bev=.04)
    for a in (-90, 30, 150): x, y = .42*cs(rad(a)), .42*sn(rad(a)); e = empty(None, (x, y, -.52)); e.rotation_euler = (0, 0, rad(a)); c = cone(.46, .12, .56, A, e, (0, 0, -.02), (rad(180), 0, 0)); [sph(.075, Y, e, (.40*(1-.35*j)*cs(2*math.pi*k/9), .40*(1-.35*j)*sn(2*math.pi*k/9), .10-.22*j), (1, 1, 1.2), seg=16) for j in range(3) for k in range(9)]
    g = _qglut((A, D, Y)); f = _qschmelz(-1.35, 2.6, D, 1.3, 1.35, .8)
    def an(u): g(min(1, u/.6)); f(_qm(u, .36, .97))
    return an
@M('bohrturm', (3.6, 5.2, 0, .1), 6, anim='sway', amp=8, px=1100, step=2)
def _(J):
    R_ = _c('e8453f', .4, .5, metal=.2); G_ = _c('c9cedb', .35, .5, metal=.4); D = _c('3b3f55', .4, .5); Y = _c('ffb52e', .4, .5); box((2.9, 1.7, .28), G_, None, (0, 0, -1.95), bev=.05); [box((.22, .22, .5), D, None, (x, y, -2.25), bev=.03) for x in (-1.25, 1.25) for y in (-.65, .65)]
    co = lambda s, q, k: (s*(.85-.60*k), q*(.62-.42*k), -1.8+3.9*k); [tube([co(s, q, 0), co(s, q, .5), co(s, q, 1)], .055, R_) for s in (-1, 1) for q in (-1, 1)]
    for k in range(6):
        a, b = k/6, (k+1)/6
        for q in (-1, 1): tube([co(-1, q, a), co(1, q, b)], .028, R_); tube([co(1, q, a), co(-1, q, b)], .028, R_); tube([co(-1, q, b), co(1, q, b)], .03, R_)
        for s in (-1, 1): tube([co(s, -1, a), co(s, 1, b)], .025, R_); tube([co(s, -1, b), co(s, 1, b)], .03, R_)
    box((.75, .6, .16), Y, None, (0, 0, 2.15), bev=.04); cyl(.16, .3, D, None, (0, 0, 2.34)); cyl(.075, 4.2, G_, None, (0, 0, -.2)); box((.42, .36, .38), Y, None, (0, 0, .4), bev=.07); box((.75, .8, .65), Y, None, (1.02, -.3, -1.5), bev=.07); box((.5, .03, .26), _c('9fd8ff', .1, 1, emit=.2), None, (1.02, -.71, -1.42), bev=.01); sph(.09, _c('ff3a2a', .1, 1, emit=1.5), None, (0, 0, 2.56))

# ------------------------------------------------------------------ Spanien und Neuseeland
@M('windmuehle', (3.4, 4.0, 0, .25), 6, anim='still_an', px=800, step=2)
def _(J):     # weisse Windmuehle wie in La Mancha, Fluegel drehen
    W_ = _c('faf6ea', .7, .1, bump=.35, bscale=7); K = _c('4a3226', .6, .2); H_ = _c('8a5a34', .6, .2); lathe([(0, -1.7), (.84, -1.7), (.80, -1.2), (.72, 0), (.70, .55), (0, .55)], W_, None, sy=1); cone(.86, .04, .85, K, None, (0, 0, .95)); box((.42, .1, .72), H_, None, (0, -.80, -1.35), bev=.04); [box((.18, .1, .22), _c('2f6fe0', .4), None, (x, -.71, z), bev=.03) for x, z in ((-.28, -.25), (.28, -.25), (0, -.72))]; lathe([(0, -1.72), (.90, -1.72), (.88, -1.5), (0, -1.5)], _c('2f6fe0', .6), None, sy=1)
    e = empty(None, (0, -.86, .62)); cyl(.10, .5, H_, e, (0, .12, 0), (rad(90), 0, 0))
    for k in range(4): q = empty(e); q.rotation_euler = (0, rad(90*k), 0); box((.055, .05, 1.42), H_, q, (0, -.05, .72), bev=.01); box((.34, .02, 1.02), _c('fff3dc', .8, .05), q, (.18, -.04, .88), bev=.005); [box((.40, .04, .03), H_, q, (.17, -.06, .42+.23*j), bev=.005) for j in range(5)]
    def f(u): e.rotation_euler = (0, rad(90)*u, 0)
    return f
@M('schaf', (3.0, 2.6, -.1, .02), 6, anim='still_an', px=640, step=2)
def _(J):     # Schaf kaut
    W_ = _c('fbf7ee', .85, .05, bump=.7, bscale=12); D = _c('3a3034', .5, .3); import random; r = random.Random(3); sph(.70, W_, None, (.12, 0, .05), (1.25, .95, .92))
    for i in range(60): a, z = r.uniform(0, 6.28), r.uniform(-.8, .95); q = math.sqrt(1-z*z*.98); sph(r.uniform(.17, .25), W_, None, (.12+.84*q*cs(a), .62*q*sn(a), .05+.62*z), seg=18)
    B = [cyl(.085, .62, D, None, (x, y, -.82), bev=.02) for x in (-.36, .60) for y in (-.26, .26)]; H = empty(None, (-.86, -.20, .42)); sph(.33, D, H, (0, -.02, -.02), (.92, .9, 1.15)); [sph(.13, D, H, (s*.34, .02, .10), (1.6, .5, .6), (0, s*rad(20), 0)) for s in (-1, 1)]; [sph(.19, W_, H, (x, -.02, .32), seg=20) for x in (-.16, 0, .16)]
    E_ = [(sph(.085, _c('ffffff', .2, 1), H, (s*.13, -.27, .08)), sph(.045, _c('17121a', .1, 1), H, (s*.12, -.345, .08))) for s in (-1, 1)]; Mo = empty(H, (0, -.27, -.18)); sph(.13, _c('5a4a4e', .5), Mo, (0, 0, 0), (1.1, .7, .62)); tube([(.10, -.09, 0), (.22, -.14, .05), (.33, -.12, .16)], .014, _c('63c848'), Mo)
    def f(u): w = 2*math.pi*u; H.rotation_euler = (rad(4*sn(w)), rad(3*sn(w)), rad(-18+8*sn(w))); Mo.location = (.035*sn(4*w), -.27, -.18+.02*cs(8*w))
    return f
@M('kiwi', (3.2, 2.4, -.32, .0), 6, anim='still_an', px=640, step=2)
def _(J):     # Kiwi (Vogel): pickt, nickt
    F_ = _c('8a5a34', .9, .02, bump=1.0, bscale=22); F2 = _c('a8733f', .9, .02, bump=1.0, bscale=22); S_ = _c('f0cf9d', .4, .5); sph(.78, F_, None, (.18, 0, .0), (1.15, .92, .92)); H = empty(None, (-.55, -.12, .42)); sph(.36, F2, H, (0, 0, .12)); sph(.30, F2, H, (.18, .05, -.12)); tube([(-.24, -.10, .08), (-.62, -.20, -.02), (-1.02, -.26, -.24)], .042, S_, H)
    [(sph(.062, _c('17121a', .1, 1), H, (-.17+.13*(s > 0), -.31, .20)), sph(.02, _c('ffffff', .1, 1), H, (-.19+.13*(s > 0), -.365, .225))) for s in (-1, 1)]
    for s, x in ((-1, .02), (1, .42)): cyl(.06, .42, S_, None, (x, .1*s, -.82), bev=.02); [tube([(x, .1*s, -1.0), (x-.12, .1*s-.05, -1.03), (x-.26, .1*s+.10*q-.05, -1.05)], .035, S_) for q in (-1, 0, 1)]
    def f(u): w = 2*math.pi*u; k = max(0, sn(w))**2; H.rotation_euler = (0, rad(-26*k+3*sn(3*w)), rad(8*sn(w))); ROOT.rotation_euler = (0, rad(-4*k), rad(6*sn(w)))
    return f
@M('baumfarn', (3.4, 3.8, 0, .15), 5, anim='sway', amp=5, px=760, step=2)
def _(J):     # Baumfarn aus Neuseeland
    T1 = _c('5a3f2c', .9, .05, bump=1., bscale=14); G_ = [_c('3f9f42', .6, .2), _c('66bf4c', .6, .2)]; tube([(0, 0, -1.7), (.06, 0, -.5), (0, 0, .75)], .16, T1)
    for k in range(13):
        a = 2*math.pi*k/13; L = 1.5+.12*(k % 2); P_ = [(L*q*cs(a), L*q*sn(a)*.9, .78+.75*sn(q*2.0)-.80*q*q*(1+.25*(k % 2))) for q in [i/7 for i in range(8)]]; tube(P_, .028, G_[k % 2])
        for i in [q*.5 for q in range(1, 15)]:
            i0 = int(i); x, y, z = [(P_[i0][j]+P_[min(7, i0+1)][j])/2 if i % 1 else P_[i0][j] for j in range(3)]; l_ = .30*(1.05-abs(i/7-.40)*1.15)
            for s in (-1, 1): sph(l_, G_[(k+i0) % 2], None, (x-s*l_*.75*sn(a), y+s*l_*.75*cs(a), z-.06), (.34, 1, .26), (s*rad(-28), 0, a), seg=12)
def _tuschild(z1, z2):
    H_ = _c('a86a3c', .6, .2, bump=.4, bscale=6); cyl(.09, 3.0, H_, None, (0, .08, -.5), bev=.03); W_ = _c('fff3dc', .5); B = _c('1f7ae0', .35, .7); outline([(-1.30, .36), (1.30, .36), (1.30, -.36), (.42, -.36), (0, -.86), (-.42, -.36), (-1.30, -.36)], .16, W_, None, (0, -.02, .72), .05); outline([(-1.21, .27), (1.21, .27), (1.21, -.27), (.38, -.27), (0, -.71), (-.38, -.27), (-1.21, -.27)], .10, B, None, (0, -.09, .72), .03)
    o, w_ = text(z1, .34, W_, None, (0, -.16, .84), .02, bevel=.006); o.scale = (min(1, 2.2/w_),)*3; o, w_ = text(z2, .30, _c('ffd23e', .4), None, (0, -.16, .52), .02, bevel=.006); o.scale = (min(1, 1.5/w_),)*3
@M('wegweiser_nz', (3.0, 3.6, 0, -.25), 4, anim='sway', amp=9, px=760, step=2)
def _(J): _tuschild('NEUSEELAND', '38 MIN')
@M('wegweiser_es', (3.0, 3.6, 0, -.25), 4, anim='sway', amp=9, px=760, step=2)
def _(J): _tuschild('SPANIEN', '38 MIN')

# ------------------------------------------------------------------ Dinge
@M('pizzaroller', (4.0, 3.9, 0, .25), 5, anim='still_an', px=900, step=2)
def _(J):     # Pizzakurier auf dem Roller, faehrt nach links, Schachteln wippen
    R_ = _c('e8453f', .25, .9); D = _c('2b2f45', .4, .5); G_ = _c('c9cedb', .3, .6, metal=.4); K = _c('d8a868', .7, .1, bump=.2); an = human(dict(ROLLEN['springer'], top='3fae6a', leg='3b3f55', shoe='241c1c', hut=None, schal='ffd23e', skin='mittel', hair='24160f', style='lang', h=.86), 'idle'); T_ = _tteile(an); b = T_['b']; RA = [empty(None, (x, 0, -1.15)) for x in (-1.12, 1.02)]
    for e in RA: cyl(.42, .22, D, e, (0, 0, 0), (rad(90), 0, 0), bev=.09); cyl(.22, .25, G_, e, (0, 0, 0), (rad(90), 0, 0), bev=.03); [box((.05, .27, .38), D, e, (0, 0, 0), (0, rad(60*i), 0), bev=.01) for i in range(3)]
    outline([(-1.02, -.55), (-.88, .30), (-.70, .34), (-.62, -.30), (-.50, -.66), (.25, -.66), (.40, -.20), (1.25, -.12), (1.46, -.50), (1.20, -.72), (.72, -.86), (-.60, -.92), (-.95, -.80)], .52, R_, None, (0, 0, 0), .12); sph(.40, R_, None, (-1.10, 0, -.88), (1.25, .62, .62)); box((.82, .50, .16), D, None, (.68, 0, -.06), bev=.07); tube([(-.80, 0, .30), (-.90, 0, .62)], .06, G_); tube([(-.84, -.46, .60), (-.92, 0, .66), (-.84, .46, .60)], .05, D); sph(.17, _c('fff3b0', .1, 1, emit=1.2), None, (-1.03, 0, .36), (.6, 1, 1))
    BX = empty(None, (1.30, 0, .10)); box((.82, .78, .74), _c('fff3dc', .5, .3), BX, (0, 0, .36), bev=.05); box((.86, .82, .08), R_, BX, (0, 0, .76), bev=.03); text('PIZZA', .24, R_, BX, (0, -.41, .38), .01, bevel=.004); [box((.70, .70, .10), K, BX, (0, 0, .87+.12*i), (0, 0, rad(4*sn(i*2))), bev=.015) for i in range(3)]
    H_ = _c('e8453f', .25, .9); capmesh(.62, lambda v: v.z < .10 or (v.y < -.30 and v.z < .26), H_, T_['H'], (0, .02, .10)); torus(.60, .035, _c('fff3dc'), T_['H'], (0, .02, .20))
    def f(u):
        an(.1); w = 2*math.pi*u; b.location = (.42, 0, .42+.02*sn(3*w)); b.rotation_euler = (0, 0, rad(-52)); T_['H'].rotation_euler = (0, 0, rad(26+5*sn(w))); T_['arms'](((-.33, 0, .22), (-.42, -.42, .02), (-.30, -.98, -.06)), ((.33, 0, .22), (.52, -.40, .02), (.50, -.92, -.10)))
        for i, sd in enumerate((-1, 1)): _tubein(T_, i, sd, (sd*.20, -.42, -.52), (sd*.22, -.60, -1.12))
        _tmund(T_, .5); BX.rotation_euler = (0, rad(2.5*sn(3*w)), 0)
        for e in RA: e.rotation_euler = (0, -math.pi/3*(u*18 % 1)-.0, 0)
    return f
@M('standuhr', (2.6, 5.6, 0, 0), 4, anim='still', px=1300)
def _(J):     # Standuhr, Pendelkasten offen (Oeffnung 1.32 x 2.55, Mitte z = -.55), Drehpunkt des Pendels z = .78
    H_ = _c('8a4a22', .35, .7, bump=.3, bscale=5); D = _c('5a2c14', .4, .6); I_ = _c('2a1420', .8, .05); G_ = _c('ffc02e', .2, .8, metal=.6); box((1.9, .8, 3.0), I_, None, (0, .55, -.55), bev=.02); [box((.30, .95, 3.05), H_, None, (s*.81, 0, -.55), bev=.05) for s in (-1, 1)]; box((2.10, 1.1, .62), H_, None, (0, 0, -2.28), bev=.07); box((2.30, 1.2, .20), D, None, (0, 0, -2.62), bev=.05); box((2.10, 1.05, .22), D, None, (0, 0, .92), bev=.05); box((1.95, 1.0, 1.30), H_, None, (0, 0, 1.62), bev=.08)
    outline([(-1.12, 2.25), (1.12, 2.25), (.95, 2.46), (.45, 2.50), (0, 2.76), (-.45, 2.50), (-.95, 2.46)], 1.1, D, None, (0, 0, 0), .05); cyl(.58, .10, _c('fff3dc', .4), None, (0, -.50, 1.60), (rad(90), 0, 0)); torus(.59, .055, G_, None, (0, -.53, 1.60), (rad(90), 0, 0)); K = _c('2b1a12', .4)
    [box((.045, .03, .13), K, None, (.46*sn(a), -.57, 1.60+.46*cs(a)), (0, a, 0), bev=.005) for a in [i*math.pi/6 for i in range(12)]]; box((.06, .03, .36), K, None, (.13, -.59, 1.70), (0, rad(52), 0), bev=.01); box((.045, .03, .46), K, None, (-.10, -.60, 1.78), (0, rad(-28), 0), bev=.01); sph(.06, G_, None, (0, -.60, 1.60)); sph(.09, G_, None, (0, -.1, 2.80))
@M('krake', (3.2, 2.9, 0, .0), 6, anim='still_an', px=700, step=2)
def _(J):     # ueberraschte Krake
    L_ = _c('ff6f91', .3, .8, sss=.1); S_ = _c('ffc2cf', .4, .6); sph(.72, L_, None, (0, .05, .52), (1, .95, 1.12)); [(sph(.20, _c('ffffff', .15, 1), None, (s*.26, -.58, .52)), sph(.10, _c('17121a', .1, 1), None, (s*.24, -.745, .53))) for s in (-1, 1)]; torus(.10, .045, _c('b8324f'), None, (0, -.70, .16), (rad(90), 0, 0)); [sph(.07+.02*i, _c('ff9ab0', .4), None, (-.36+.2*i, -.35, 1.05-.05*i), (1, .6, 1)) for i in range(3)]
    T_ = [(tube([(0, 0, 0)]*4, .125, L_), 2*math.pi*k/8+.35) for k in range(8)]
    def f(u):
        w = 2*math.pi*u
        for i, (o, a) in enumerate(T_): k = sn(w+i*1.7); c_, s_ = cs(a), sn(a); setp(o, [(.30*c_, .28*s_, .05), (.72*c_, .55*s_, -.42+.08*k), (1.10*c_, .75*s_-.05, -.62+.12*k), (1.32*c_, .80*s_-.08, -.30+.22*k)])
        for o, _a in T_: [setattr(b, 'radius', (1.2, 1.05, .8, .42)[j]) for j, b in enumerate(o.data.splines[0].bezier_points)]
    return f
@M('staubsauger', (3.9, 3.0, -.2, .1), 6, anim='still_an', px=760, step=2)
def _(J):     # Staubsauger, ruettelt; Schlauch endet links unten bei (-1.55, -1.0)
    R_ = _c('8a4ad8', .22, .9); D = _c('2b2f45', .4, .5); G_ = _c('dfe2ea', .3, .7); Y = _c('ffd23e', .3, .8); e = empty(None, (.55, 0, -.45)); sph(.80, R_, e, (0, 0, 0), (1.15, .85, .82)); box((1.9, 1.2, .24), D, e, (0, 0, -.52), bev=.10); [cyl(.32, .16, D, e, (x, -.62, -.45), (rad(90), 0, 0), bev=.05) for x in (-.6, .62)]; [cyl(.16, .18, Y, e, (x, -.63, -.45), (rad(90), 0, 0), bev=.03) for x in (-.6, .62)]; torus(.52, .07, G_, e, (.12, 0, .42), (rad(90), 0, 0), (1, 1, .8)); cyl(.17, .10, _c('ff3a2a', .2, .9, emit=.4), e, (.45, -.42, .48), (rad(35), 0, 0))
    [(sph(.13, _c('ffffff', .15, 1), e, (-.42+.34*i, -.66, .12)), sph(.065, _c('17121a', .1, 1), e, (-.44+.34*i, -.775, .11))) for i in range(2)]; S_ = tube([(-.25, -.05, -.10), (-.85, -.05, .70), (-1.45, -.05, .55), (-1.55, -.05, -.95)], .13, G_); T_ = [torus(.14, .03, D, None, (-1.55, -.05, -.05-.14*i)) for i in range(6)]; cone(.42, .16, .34, D, None, (-1.55, -.05, -1.06))
    def f(u): w = 2*math.pi*u; e.location = (.55+.02*sn(9*w), 0, -.45+.02*cs(11*w)); e.scale = (1+.02*sn(6*w), 1, 1-.02*sn(6*w))
    return f
@M('sonnencreme', (1.7, 3.0, 0, 0), 5, anim='sway', amp=16, px=640, step=2)
def _(J):
    Y = _c('ffb21e', .25, .9); W_ = _c('fffdf6', .3, .8); lathe([(0, -1.05), (.58, -1.05), (.64, -.95), (.62, .35), (.40, .72), (.30, .78), (0, .78)], Y, None, sy=.62); cyl(.30, .48, W_, None, (0, 0, 1.0), bev=.05); outline(rrect(.94, .98, .12), .06, W_, None, (0, -.375, -.30), .02); sph(.20, _c('ff8410', .3), None, (0, -.41, -.12), (1, .3, 1)); [box((.05, .04, .12), _c('ff8410', .3), None, (.30*sn(a), -.41, -.12+.30*cs(a)), (0, a, 0), bev=.01) for a in [i*math.pi/4 for i in range(8)]]; text('LSF 50', .22, _c('1f7ae0'), None, (0, -.415, -.60), .01, bevel=.004)
@M('spucktuete', (1.9, 2.5, 0, 0), 6, anim='sway', amp=12, px=560, step=2)
def _(J):
    P_ = _c('f6f1e4', .8, .05, bump=.35, bscale=5); outline([(-.62, -1.0), (.62, -1.0), (.70, .82), (.52, .90), (.35, .80), (.17, .92), (0, .80), (-.17, .92), (-.35, .80), (-.52, .90), (-.70, .82)], .62, P_, None, (0, 0, 0), .06); G_ = _c('58b848', .4, .5); sph(.36, G_, None, (0, -.32, -.10), (1, .22, 1)); K = _c('1e4a20', .4); [tube([(s*.13-.05, -.405, .02), (s*.13, -.41, -.02), (s*.13+.05, -.405, .02)], .018, K) for s in (-1, 1)]; tube([(-.15, -.405, -.24), (-.05, -.41, -.17), (.05, -.41, -.24), (.15, -.405, -.17)], .02, K)
@M('stopknopf', (2.4, 2.6, 0, 0), 5, anim='still_an', px=620, frames=20)
def _(J):     # Halteknopf wie im Bus: Bild 0 los, 10 gedrueckt
    Y = _c('ffd23e', .3, .8); R_ = _c('ff3524', .15, 1, emit=.15); D = _c('2b2f45', .4, .5); outline(rrect(1.9, 2.1, .36), .40, Y, None, (0, .1, 0), .08); cyl(.70, .14, D, None, (0, -.12, .22), (rad(90), 0, 0)); b = cyl(.58, .30, R_, None, (0, -.24, .22), (rad(90), 0, 0), bev=.12); e = empty(None, (0, -.40, .22)); text('STOP', .33, _c('ffffff', .3), e, (0, 0, 0), .01, bevel=.005); text('AUSSTEIGEN', .20, D, None, (0, -.11, -.76), .01, bevel=.004)
    def f(u): k = sn(math.pi*min(1, u*1.02)); b.location.y = -.24+.13*k; e.location.y = -.40+.13*k
    return f
@M('haltestange', (4.6, 1.9, 0, -.05), 6, anim='still', px=1100)
def _(J):     # rot-weisse Haltestange auf zwei Pfosten, quer ueber das Loch (Stange auf z = .55)
    R_, W_, D = _c('e8453f', .25, .9), _c('fffdf6', .25, .9), _c('3b3f55', .4, .5, metal=.3); n = 12; [cyl(.105, 3.9/n+.002, (R_, W_)[i % 2], None, (-1.95+3.9*(i+.5)/n, 0, .55), (0, rad(90), 0), bev=.004) for i in range(n)]
    for s in (-1, 1): cyl(.10, 1.35, D, None, (s*1.72, 0, -.08), bev=.02); box((.62, .5, .14), D, None, (s*1.72, 0, -.76), bev=.04); sph(.15, _c('ffd23e', .2, .9), None, (s*1.99, 0, .55))
