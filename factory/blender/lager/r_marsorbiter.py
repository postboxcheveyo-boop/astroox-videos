"""Mars Climate Orbiter (23.12.2026, Short mars-einheiten-3d): Sonde mit einseitigem Solarfluegel, Einzelteile, Taschenrechner, Geldpalette, Delta II mit Startturm, Firmenhaus, NASA-Zentrum, Messblatt, Pfundgewicht, Apfelstueck, Kueche, Zucker, Kontrollraum, Koch"""
def _mcof(): return dict(go=mat('e8a52c', .28, metal=.85, coat=.4, bump=.9, bscale=9), sw=mat('2a2738', .35, metal=.5, coat=.6, bump=.9, bscale=8), W=_c('f6f4ee', .35, .6), D=_c('2b2f45', .4, .5, metal=.4), G=_c('b9bed2', .3, .6, metal=.55), Z=_c('1b3f9e', .16, 1), L=_c('7fa8ff', .3, .6), K=_c('101322', .4), O=_c('ff7a26', .35, .7))
def _mco_rumpf(e, F, tanks=1):     # goldener Kasten, unten das Antriebsmodul mit vier Duesenbloecken
    box((1.50, 1.30, 1.25), F['go'], e, (0, 0, .35), bev=.06); box((1.58, 1.38, .12), F['G'], e, (0, 0, -.32), bev=.03); box((1.36, 1.2, .86), F['sw'], e, (0, 0, -.80), bev=.06); box((1.58, 1.38, .10), F['G'], e, (0, 0, .99), bev=.03)
    box((.52, .10, .52), F['W'], e, (-.36, -.68, .50), bev=.05); cyl(.17, .14, F['K'], e, (-.36, -.77, .50), (rad(90), 0, 0), bev=.03); cyl(.13, .02, _c('49b4ff', .05, 1, emit=.4), e, (-.36, -.845, .50), (rad(90), 0, 0), bev=0); box((.46, .12, .34), F['D'], e, (.36, -.69, .14), bev=.04); [box((.30, .02, .035), F['L'], e, (.36, -.757, .22-.08*i), bev=0) for i in range(3)]; box((.26, .10, .20), F['W'], e, (.40, -.68, .66), bev=.03)
    cone(.17, .33, .42, F['D'], e, (0, 0, -1.40)); torus(.33, .03, F['G'], e, (0, 0, -1.61)); [sph(.24, F['G'], e, (s*.40, -.62, -.82), seg=32) for s in (-1, 1)] if tanks else [box((.96, .06, .06), F['G'], e, (0, -.62, -.62-.13*i), bev=.01) for i in range(4)]
    for sx in (-1, 1):
        for sz in (.80, -1.05): box((.20, .20, .20), F['W'], e, (sx*.84, -.52, sz), bev=.03); cone(.085, .04, .16, F['D'], e, (sx*1.01, -.52, sz), (0, rad(-90*sx), 0), bev=.005)
def _mco_antenne(e, F, z=1.0):
    cyl(.06, .62, F['G'], e, (-.10, 0, z+.30)); k = empty(e, (-.10, -.05, z+.78)); k.rotation_euler = (rad(38), rad(-20), 0); lathe([(0, 0), (.30, .03), (.60, .14), (.82, .30), (.86, .32), (.82, .35), (.58, .19), (.28, .08), (0, .05)], F['W'], k, sy=1); torus(.84, .03, F['O'], k, (0, 0, .32)); [tube([(.55*cs(a), .55*sn(a), .16), (.22*cs(a), .22*sn(a), .46), (0, 0, .58)], .016, F['G'], k) for a in (.4, 2.5, 4.6)]; cyl(.09, .10, F['D'], k, (0, 0, .58), bev=.02)
def _mco_fluegel(e, F, n=3, x0=.80, z=.45):
    tube([(x0-.05, 0, z), (x0+.42, 0, z)], .055, F['G'], e); tube([(x0+.40, 0, z+.55), (x0+.40, 0, z-.55)], .035, F['G'], e)
    for i in range(n):
        x = x0+.44+1.02*i+.49; box((.97, .06, 1.62), F['Z'], e, (x, 0, z), bev=.015); [box((.94, .02, .018), F['L'], e, (x, -.038, z-.81+.27*j), bev=0) for j in range(7)]; [box((.018, .02, 1.58), F['L'], e, (x-.475+.19*j, -.038, z), bev=0) for j in range(6)]
        if i: [cyl(.05, .16, F['G'], e, (x-.51, 0, z+q*.5), bev=.01) for q in (-1, 1)]
def _mco(e):
    F = _mcof(); _mco_rumpf(e, F); _mco_antenne(e, F); _mco_fluegel(e, F)
@M('mco', (7.0, 5.0, 0, 0), 10, amp=11, px=1250, yaw=-8)
def _(J): e = empty(None, (-1.65, 0, -.1)); _mco(e)
@M('mco_still', (7.0, 5.0, 0, 0), 10, anim='still', px=1250)
def _(J): e = empty(None, (-1.65, 0, -.1)); e.rotation_euler = (0, 0, rad(-8)); _mco(e)
@M('mco_rumpf', (3.0, 3.8, 0, -.2), 10, anim='still', px=600)
def _(J): e = empty(None); e.rotation_euler = (0, 0, rad(14)); _mco_rumpf(e, _mcof(), 0)
@M('mco_antenne', (2.4, 2.2, 0, 0), 10, anim='still', px=420)
def _(J): _mco_antenne(empty(None, (.1, 0, -.7)), _mcof(), 0)
@M('mco_fluegel', (3.9, 2.0, 0, 0), 10, anim='still', px=700)
def _(J): _mco_fluegel(empty(None, (-2.5, 0, -.45)), _mcof())
# ------------------------------------------------ Taschenrechner: Anzeige leer, Mitte (0, 1.52), 2.5 x .86 Einheiten; Tasten x = -1.02+.68*i, z = .42-.62*j
@M('taschenrechner', (3.6, 5.2, 0, 0), 6, anim='still', px=1200)
def _(J):
    outline(rrect(3.3, 4.9, .34), .5, _c('3b4470', .35, .8), None, (0, .1, 0), .12); outline(rrect(3.0, 4.6, .24), .06, _c('2a3056', .45, .5), None, (0, -.17, 0), .02); outline(rrect(2.76, 1.12, .14), .10, _c('10142a', .4, .6), None, (0, -.21, 1.52), .03); outline(rrect(2.56, .92, .08), .04, _c('bfe3c4', .25, .8, emit=.25), None, (0, -.27, 1.52), .01)
    T = [['C', '±', '%', '÷'], ['7', '8', '9', 'x'], ['4', '5', '6', '-'], ['1', '2', '3', '+'], ['0', ',', '', '=']]; box((.7, .02, .12), _c('4c5a96', .15, 1), None, (.95, -.21, 2.19), bev=.02); text('RECHNER 2000', .15, _c('c9d1f2', .5), None, (-.62, -.21, 2.19), .006, bevel=0)
    for j, r_ in enumerate(T):
        for i, c_ in enumerate(r_):
            if c_ == '': continue
            col = 'ff5a3a' if c_ == 'C' else 'ff9a2a' if i == 3 else '6c78b4' if j == 0 else 'f2f3fa'; z = .56-.64*j; w = .56 if c_ != ',' else .56; outline(rrect(w, .50, .12), .26, _c(col, .3, .8), None, (-1.02+.68*i, -.24, z), .06); text(c_+' ' if c_ == '4' else c_, .36, _c('ffffff' if col != 'f2f3fa' else '2a3056', .5), None, (-1.02+.68*i+(.04 if c_ == '4' else 0), -.375, z), .008, bevel=0)
# ------------------------------------------------ Geld
@M('geldpalette', (4.3, 4.0, 0, .1), 14, amp=9, px=900)
def _(J):
    import random; r = random.Random(3); H_ = _c('b8803f', .6, .2, bump=.3, bscale=5); G1, G2 = _c('6fc06a', .6, .15), _c('5aa958', .6, .15); B_ = _c('fff6e2', .6, .1); D = _c('3f8f4a', .6)
    [box((3.4, .34, .10), H_, None, (0, -1.0+.5*i, -1.28), bev=.02) for i in range(5)]; [box((.34, 2.3, .26), H_, None, (x, 0, -1.46), bev=.02) for x in (-1.5, 0, 1.5)]; [box((3.4, .34, .08), H_, None, (0, y, -1.62), bev=.02) for y in (-1.0, 1.0)]
    for k in range(7):
        for i in range(3):
            for j in range(2 if k < 6 else 1):
                if k == 6 and i == 2: continue
                x, y, z = -1.06+1.06*i+r.uniform(-.03, .03), -.54+1.06*j+r.uniform(-.03, .03), -1.02+.37*k; a = rad(r.uniform(-3, 3)); box((.98, .96, .34), G1 if (i+j+k) % 2 else G2, None, (x, y, z), (0, 0, a), bev=.02); box((.24, .98, .35), B_, None, (x, y, z), (0, 0, a), bev=.01)
                if k >= 5: cyl(.17, .01, D, None, (x-.32, y, z+.175), bev=0); cyl(.17, .01, D, None, (x+.32, y, z+.175), bev=0)
                if j == 0: text('$', .22, B_, None, (x-.32, y-.505, z), .006, bevel=0); text('$', .22, B_, None, (x+.32, y-.505, z), .006, bevel=0)
# ------------------------------------------------ Delta II und Startturm
@M('delta2', (2.9, 9.6, 0, -.2), 3, anim='still_an', frames=20, px=1500)
def _(J):
    W = _c('f4f2ec', .35, .6); T = _c('2f9aa0', .4, .5); D = _c('2b2f45', .4, .5, metal=.4); O = _c('ff7a26', .4); F1 = mat('ff7a20', .5, emit=3.2); F2 = mat('ffe07a', .5, emit=5)
    cyl(.50, 3.7, T, None, (0, 0, -.6), bev=.04); [torus(.505, .022, W, None, (0, 0, z)) for z in (-1.7, -.6, .5)]; cyl(.50, .8, W, None, (0, 0, 1.65), bev=.02); lathe([(.50, 2.05), (.66, 2.30), (.66, 3.35), (.55, 3.85), (.32, 4.22), (.10, 4.42), (0, 4.45)], W, sy=1); torus(.665, .025, O, None, (0, 0, 2.42)); text('NASA', .30, _c('1f4fb0', .4), None, (0, -.675, 2.86), .012, bevel=0); torus(.505, .03, O, None, (0, 0, 1.28))
    cone(.36, .22, .4, D, None, (0, 0, -2.62)); FL = []
    for x, y in ((-.72, -.12), (-.30, -.62), (.30, -.62), (.72, -.12)):
        cyl(.215, 2.3, W, None, (x, y, -1.45), bev=.02); lathe([(.215, -.30), (.19, -.12), (.10, .10), (0, .19)], O, None, (x, y, 0), sy=1); torus(.218, .015, D, None, (x, y, -2.1)); cone(.17, .10, .2, D, None, (x, y, -2.68))
        a = lathe([(.10, 0), (.21, -.35), (.17, -1.1), (.06, -1.75), (0, -1.9)], F1, None, (x, y, -2.75), sy=1); b = lathe([(.06, 0), (.12, -.25), (.08, -.75), (0, -1.15)], F2, None, (x, y-.12, -2.75), sy=1); FL += [a, b]
    a = lathe([(.18, 0), (.30, -.35), (.22, -1.1), (0, -2.1)], F2, None, (0, 0, -2.75), sy=1); FL.append(a)
    def an(u):
        for i, f in enumerate(FL): f.scale = (1+.06*sn(4*math.pi*u+i*2), 1, 1+.10*sn(4*math.pi*u+i*1.7)+.05*cs(6*math.pi*u+i))
    return an
@M('startturm', (3.6, 9.4, 0, .15), 3, anim='still', px=1460)
def _(J):
    R_ = _c('d8453a', .45, .4); G = _c('b9bed2', .4, .5, metal=.4); D = _c('3a3f58', .5, .3); H = 8.0
    [box((.12, .12, H), R_, None, (sx*.6, sy*.45, 0), bev=.01) for sx in (-1, 1) for sy in (-1, 1)]
    for i in range(10):
        z = -4+.8*i; [box((1.3, .07, .07), R_, None, (0, sy*.45, z), bev=.005) for sy in (-1, 1)]; [tube([(-q*.6, -.45, z), (q*.6, -.45, z+.8)], .03, G) for q in ((-1) ** i,)]; box((1.24, .9, .04), D, None, (0, 0, z), bev=0)
    [box((1.25, .22, .16), G, None, (1.15, 0, z), bev=.02) for z in (2.8, 1.0, -.9)]; box((1.7, 1.3, .3), D, None, (0, 0, -4.1), bev=.04); cyl(.05, .8, G, None, (0, 0, 4.3), bev=.01); sph(.10, _c('ff4a3a', .3, 1, emit=2), None, (0, 0, 4.72-.3))
# ------------------------------------------------ zwei Haeuser (ohne Firmenlogo)
def _fenster(x0, x1, z0, z1, nx, nz, y, F, r, gl): [box(((x1-x0)/nx*.72, .04, (z1-z0)/nz*.62), gl[r.choice((0, 0, 1))], None, (x0+(i+.5)*(x1-x0)/nx, y, z0+(j+.5)*(z1-z0)/nz), bev=.012) for i in range(nx) for j in range(nz)]
@M('firmenhaus', (4.6, 4.7, 0, .55), 12, amp=9, px=800)
def _(J):     # Raumfahrtfirma: Buerohaus aus Glas mit Montagehalle
    import random; r = random.Random(2); W = _c('e9ecf5', .4, .5); B = _c('3f74c9', .3, .8); D = _c('2f3a66', .4, .5); gl = [_c('8fd0ff', .12, 1, emit=.15), _c('ffe39a', .2, .8, emit=.8)]; G = _c('b9bed2', .3, .6, metal=.5)
    box((1.8, 1.5, 3.0), B, None, (-1.05, 0, .25), bev=.06); _fenster(-1.86, -.24, -1.0, 1.62, 5, 6, -.77, None, r, gl); box((1.95, 1.65, .16), W, None, (-1.05, 0, 1.80), bev=.04); box((2.2, 1.7, 1.7), W, None, (1.0, .05, -.40), bev=.05); o = cyl(.86, 2.2, D, None, (1.0, .05, .42), (0, rad(90), 0), bev=.03); o.scale = (.62, 1, 1); box((1.35, .06, 1.15), D, None, (1.0, -.82, -.64), bev=.02); [box((1.28, .03, .03), G, None, (1.0, -.86, -1.05+.2*i), bev=0) for i in range(5)]
    outline(rrect(1.9, .52, .1), .12, _c('ff9a2a', .3, .8), None, (1.0, -.86, .32), .03); text('DENVER', .34, _c('fffaf0', .5), None, (1.0, -.93, .32), .01, bevel=0); cyl(.03, .9, G, None, (-1.5, 0, 2.3), bev=.005); k = empty(None, (-.65, 0, 2.05)); k.rotation_euler = (rad(40), rad(25), 0); lathe([(0, 0), (.26, .06), (.42, .2), (.40, .22), (.24, .10), (0, .05)], W, k, sy=1)
@M('nasahaus', (4.6, 4.7, 0, .55), 12, amp=9, px=800)
def _(J):     # Kontrollzentrum mit grosser Funkschuessel
    import random; r = random.Random(4); W = _c('f4f1ea', .4, .5); T = _c('d8d3c6', .5, .3); D = _c('2b2f45', .4, .5); gl = [_c('8fd0ff', .12, 1, emit=.15), _c('ffe39a', .2, .8, emit=.8)]; G = _c('b9bed2', .3, .6, metal=.5)
    box((3.9, 1.5, 1.5), W, None, (0, .1, -.50), bev=.06); box((4.0, 1.6, .14), _c('e8453f', .4, .6), None, (0, .1, .30), bev=.03); _fenster(-1.85, 1.85, -.62, .16, 9, 2, -.67, None, r, gl); box((.7, .1, .62), D, None, (-1.2, -.66, -.95), bev=.03); outline(rrect(2.35, .50, .1), .12, _c('2f6fd8', .3, .8), None, (.60, -.72, -.94), .03); text('PASADENA', .31, _c('fffaf0', .5), None, (.60, -.79, -.94), .01, bevel=0)
    cone(.42, .20, .7, T, None, (.55, .1, .68)); k = empty(None, (.55, .02, 1.22)); k.rotation_euler = (rad(42), rad(-24), 0); lathe([(0, 0), (.55, .07), (1.02, .30), (1.26, .54), (1.30, .56), (1.25, .60), (.98, .37), (.52, .14), (0, .08)], W, k, sy=1); torus(1.28, .035, G, k, (0, 0, .56)); [tube([(.9*cs(a), .9*sn(a), .28), (.3*cs(a), .3*sn(a), .85), (0, 0, 1.02)], .025, G, k) for a in (.5, 2.6, 4.7)]; sph(.12, _c('ff7a26', .3, .8), k, (0, 0, 1.0)); cyl(.03, .8, G, None, (-1.5, .1, .7), bev=.005); sph(.07, _c('ff4a3a', .3, 1, emit=1.5), None, (-1.5, .1, 1.12))
# ------------------------------------------------ Messblatt: Zahl kommt auf (0, -.05), Einheit auf (0, -1.0)
@M('messblatt', (3.5, 4.4, 0, 0), 5, anim='still', px=1000)
def _(J):
    outline(rrect(3.2, 4.1, .16), .16, _c('c98a4a', .5, .4), None, (0, .06, 0), .04); outline(rrect(2.86, 3.66, .06), .05, _c('fffcf2', .7, .1), None, (0, -.06, -.08), .01); outline(rrect(1.3, .40, .12), .26, _c('9aa2bd', .25, .8, metal=.6), None, (0, -.12, 1.86), .06); K = _c('2a3056', .6); text('DÜSENSTOSS', .36, K, None, (0, -.10, 1.24), .008, bevel=0); box((2.4, .02, .035), _c('ff7a26', .5), None, (0, -.095, .94), bev=0); L_ = _c('c4cbe0', .7, .1); outline(rrect(2.4, 1.0, .1), .02, _c('e6ecfb', .7, .1), None, (0, -.09, .28), .004); [box((w, .02, .04), L_, None, (x, -.095, z), bev=0) for x, z, w in ((-.72, -1.52, .96), (.62, -1.52, 1.1))]
@M('pfundgewicht', (2.4, 2.7, 0, .15), 8, amp=14, px=640)
def _(J):     # Eisengewicht mit Griff, 1 Pfund
    K = _c('3a4060', .3, .8, metal=.35); lathe([(0, -1.0), (.86, -1.0), (.94, -.92), (.92, -.75), (.70, .28), (.62, .38), (.30, .46), (.24, .60), (0, .62)], K, sy=1); torus(.32, .10, K, None, (0, 0, .92), (rad(90), 0, 0)); torus(.90, .03, _c('ffc02e', .25, .9, metal=.4), None, (0, 0, -.72)); text('1', .74, _c('ffc93c', .3, .8), None, (0, -.86, -.12), .05, bevel=.01); text('PFUND', .27, _c('ffc93c', .3, .8), None, (0, -.93, -.54), .04, bevel=.008)
@M('apfelstueck', (1.6, 1.8, 0, 0), 4, anim='still', px=520)
def _(J):     # .45 eines Apfels (Volumen), Schnittflaeche nach rechts vorn
    import bmesh; R_ = _c('e8302e', .18, 1); C_ = _c('fff6d8', .55, .3, emit=.22); n = 72; prof = [(0, -.52), (.10, -.59), (.24, -.61), (.42, -.53), (.57, -.33), (.66, -.06), (.67, .16), (.60, .36), (.45, .49), (.26, .51), (.11, .44), (0, .34)]; import numpy as np
    q = np.array(prof); s_ = np.linspace(0, len(q)-1, 60); pr = np.c_[np.interp(s_, range(len(q)), q[:, 0]), np.interp(s_, range(len(q)), q[:, 1])]; from scipy.ndimage import gaussian_filter1d as gf; pr = np.c_[gf(pr[:, 0], 2.2), gf(pr[:, 1], 2.2)]; pr[0, 0] = pr[-1, 0] = 0; v = [(max(a, .0005)*cs(2*math.pi*k/n), max(a, .0005)*sn(2*math.pi*k/n), b) for a, b in pr for k in range(n)]; f = [(i*n+k, i*n+(k+1) % n, (i+1)*n+(k+1) % n, (i+1)*n+k) for i in range(59) for k in range(n)]
    bm = bmesh.new(); V_ = [bm.verts.new(p) for p in v]; [bm.faces.new([V_[i] for i in g]) for g in f]; bmesh.ops.remove_doubles(bm, verts=bm.verts[:], dist=.002); d = Vector((.80, -.60, 0)).normalized(); g_ = bmesh.ops.bisect_plane(bm, geom=bm.verts[:]+bm.edges[:]+bm.faces[:], plane_co=d*-.055, plane_no=d, clear_outer=True); ed = [x for x in g_['geom_cut'] if isinstance(x, bmesh.types.BMEdge)]; fs = bmesh.ops.contextual_create(bm, geom=ed)['faces']
    me = bpy.data.meshes.new('a'); 
    for x in bm.faces: x.smooth = True; x.material_index = 0
    for x in fs: x.material_index = 1; x.smooth = False
    bm.to_mesh(me); o = bpy.data.objects.new('a', me); C.objects.link(o); o.parent = ROOT; me.materials.append(R_); me.materials.append(C_); o.location = (.2, 0, 0); tube([(.14, -.02, .30), (.12, -.02, .55), (.18, 0, .74)], .035, _c('6a4226')); [sph(.05, _c('4a2a1a', .4, .8), None, (.2+d.x*-.04+px_, d.y*-.04+px_*1.33-.02, z), (.6, .6, 1.2)) for px_, z in ((-.07, .02), (.09, -.04))]
# ------------------------------------------------ Kueche und Zucker
@M('kuechenwand', (5.2, 9.1, 0, 0), 0, anim='still', px=1960)
def _(J):     # fuellt das ganze Bild; Arbeitsplatte oben bei z = -1.35
    import random; r = random.Random(8); T1, T2, T3 = _c('8fdcd2', .25, .8), _c('7fd0c8', .25, .8), _c('a6e6dc', .25, .8); H_ = _c('c98a4a', .5, .4, bump=.15, bscale=4); W = _c('fff6e6', .45, .4); K = _c('e07a4a', .4, .6)
    box((5.6, .1, 9.4), _c('e9f7f2', .7, .1), None, (0, .35, 0), bev=0); [box((.56, .08, .56), r.choice((T1, T1, T2, T3)), None, (-2.7+.60*i, .28, -1.2+.60*j), bev=.02) for i in range(10) for j in range(10)]
    box((5.6, 1.4, .22), H_, None, (0, -.4, -1.46), bev=.05); box((5.6, 1.1, 3.4), K, None, (0, -.3, -3.2), bev=0); [(outline(rrect(1.56, 1.95, .10), .10, _c('ee8f5c', .4, .6), None, (x, -.88, -2.72), .03), sph(.09, _c('ffd98a', .2, .9, metal=.5), None, (x+.55*(1 if x <= 0 else -1), -1.0, -2.1), seg=24)) for x in (-1.75, 0, 1.75)]; box((5.6, 1.2, .5), _c('8a4630', .6), None, (0, -.35, -4.3), bev=0)
    for z in (2.35,): box((5.6, .7, .14), H_, None, (0, -.02, z), bev=.03)
    q = [('ff7a5a', .30, .62), ('ffd23e', .24, .50), ('6aa8ff', .32, .74), ('b48cff', .25, .46), ('7fd46a', .29, .60), ('ff9ac0', .23, .52), ('fff6e6', .31, .68)]
    for i, (c_, w, h) in enumerate(q): x = -2.2+.74*i; cyl(w, h, _c(c_, .3, .8), None, (x, -.05, 2.42+h/2), bev=.05); cyl(w*1.04, .10, W, None, (x, -.05, 2.47+h), bev=.03); sph(.07, W, None, (x, -.05, 2.56+h), seg=24)
    [(tube([(x, -.1, 1.95), (x, -.12, 1.10)], .035, _c('c4cadb', .25, .8, metal=.6)), sph(.17, _c('c4cadb', .25, .8, metal=.6), None, (x, -.14, .98), (1, .4, 1.25), seg=32)) for x in (-2.05, -1.65)]; tube([(-2.4, -.06, 1.95), (-1.3, -.06, 1.95)], .03, _c('8a5a3a', .5))
@M('zuckerschale', (2.6, 2.2, 0, .1), 12, anim='still', px=640)
def _(J):     # 200 Gramm: kleine Schale
    Z_ = _c('ffffff', .7, .3, bump=.8, bscale=60); lathe([(0, -.70), (.46, -.70), (.50, -.62), (.82, -.32), (1.02, .06), (1.05, .10), (.98, .10), (.7, -.2), (0, -.4)], _c('3fa4ff', .2, 1), sy=1); torus(1.03, .045, _c('eaf6ff', .3, .8), None, (0, 0, .09)); lathe([(0, .62), (.18, .56), (.50, .28), (.82, .08), (.96, .02), (0, .0)], Z_, sy=1); [box((.07, .07, .07), Z_, None, (.8*cs(i*2.1), -.7+.1*sn(i*3), -.66), (i, i*2, i), bev=.01) for i in range(7)]
@M('zuckerberg', (8.4, 6.0, 0, .2), 9, anim='still', px=1500)
def _(J):     # 200 Pfund: Berg aus Saecken und losem Zucker
    import random; r = random.Random(6); Z_ = _c('ffffff', .75, .2, bump=.9, bscale=22); S_ = _c('f3dcae', .75, .1, bump=.5, bscale=14); B_ = _c('3f74c9', .5, .3); K = _c('8a6a3a', .6)
    lathe([(0, 2.35), (.25, 2.22), (.9, 1.45), (1.9, .30), (2.9, -.95), (3.7, -1.85), (3.95, -2.15), (3.9, -2.3), (0, -2.35)], Z_, None, (0, .4, 0), sy=.7); [sph(r.uniform(.35, .62), Z_, None, (r.uniform(-3.1, 3.1), r.uniform(-1.6, -.9), -2.15+r.uniform(-.1, .2)), (1.3, 1, .8), seg=32) for _ in range(9)]
    for x, y, z, a, s in ((-2.7, -1.2, -1.40, 5, 1.0), (2.75, -1.25, -1.40, -6, 1.0), (-1.15, -1.75, -1.55, -4, .92), (1.25, -1.8, -1.55, 7, .92), (-3.35, .2, -1.2, 16, .9), (3.4, .2, -1.2, -15, .9)):
        e = empty(None, (x, y, z)); e.rotation_euler = (rad(-6), rad(a), rad(a*2)); e.scale = (s,)*3; lathe([(0, -.95), (.62, -.95), (.80, -.80), (.86, -.2), (.80, .45), (.52, .82), (.30, .96), (.36, 1.12), (.42, 1.22), (0, 1.16)], S_, e, sy=.66); torus(.31, .05, K, e, (0, 0, .96), scale=(1, .7, 1)); outline(rrect(1.06, .58, .1), .05, B_, e, (0, -.585, -.12), .01, (rad(-3), 0, 0)); text('ZUCKER', .235, _c('fffaf0', .5), e, (0, -.63, -.12), .008, bevel=0)
    [box((.12, .12, .12), Z_, None, (r.uniform(-3.8, 3.8), r.uniform(-2.3, -1.9), -2.4+r.uniform(0, .1)), (r.uniform(0, 3), r.uniform(0, 3), 0), bev=.02) for _ in range(22)]
@M('rezeptkarte', (3.7, 4.0, 0, 0), 5, anim='still', px=900)
def _(J):
    outline(rrect(3.4, 3.7, .16), .10, _c('fff3d6', .7, .1), None, (0, 0, 0), .03); outline(rrect(3.4, .92, .16), .12, _c('ff7a5a', .5, .4), None, (0, -.01, 1.39), .03); text('KUCHEN', .52, _c('fffaf0', .5), None, (0, -.08, 1.38), .01, bevel=0); K = _c('5a3a2a', .7); L_ = _c('e6cfa2', .7)
    text('3 Eier', .30, K, None, (-1.3, -.06, .62), .006, None, 'LEFT', 0); text('1 Prise Salz', .30, K, None, (-1.3, -.06, .16), .006, None, 'LEFT', 0); outline(rrect(3.0, .82, .14), .03, _c('ffe08a', .6, .2), None, (0, -.055, -.56), .008); text('200 Zucker', .46, _c('c2281e', .6), None, (0, -.085, -.56), .01, bevel=0); [box((w, .02, .035), L_, None, (-1.3+w/2, -.055, z), bev=0) for w, z in ((2.4, -1.22), (1.8, -1.50))]
# ------------------------------------------------ Kontrollraum: fuellt das Bild; Bildschirm Mitte (0, 1.55), 4.5 x 3.5 Einheiten
@M('kontrollraum', (5.2, 9.1, 0, 0), 0, anim='still', px=1960)
def _(J):
    import random; r = random.Random(9); A = _c('2a3563', .6, .3); B_ = _c('1b2347', .6, .3); K = _c('0a1226', .2, 1); G = _c('8d97bd', .35, .6, metal=.4); q = ['ffb52e', '35b4ff', '35c96a', 'ff5a4a', 'e9ecf5']; box((5.6, .1, 9.4), A, None, (0, .5, 0), bev=0); [box((.05, .06, 9.4), B_, None, (-2.6+.65*i, .43, 0), bev=0) for i in range(9)]
    outline(rrect(4.86, 3.86, .22), .24, G, None, (0, .30, 1.55), .07); outline(rrect(4.52, 3.52, .14), .08, K, None, (0, .16, 1.55), .02)
    for i in range(3): outline(rrect(1.5, .62, .08), .10, G, None, (-1.7+1.7*i, .32, 3.95), .03); outline(rrect(1.36, .48, .05), .04, K, None, (-1.7+1.7*i, .25, 3.95), .01)
    text('BODEN', .22, mat('6fd0ff', .4, emit=1.2), None, (-1.7, .22, 3.95), .006, bevel=0); text('SONDE', .22, mat('7dff9a', .4, emit=1.2), None, (0, .22, 3.95), .006, bevel=0); text('MARS', .22, mat('ff9a5a', .4, emit=1.2), None, (1.7, .22, 3.95), .006, bevel=0)
    box((5.6, 1.4, .16), _c('55639a', .4, .5), None, (0, -.6, -1.35), bev=.04); box((5.6, 1.2, 3.2), B_, None, (0, -.5, -3.0), bev=0); e = empty(None, (0, -1.0, -1.62)); e.rotation_euler = (rad(35), 0, 0); box((5.6, .12, .62), _c('3a4678', .4, .5), e, bev=.02)
    [box((.17, .06, .13), _c(r.choice(q), .3, .8, emit=.5), e, (-2.45+.26*i, -.08, -.18+.18*j), bev=.02) for i in range(20) for j in range(3)]; [box((1.5, .04, 1.9), _c('27315c', .5, .4), None, (-1.8+1.8*i, -1.12, -3.2), bev=.03) for i in range(3)]; [box((.9, .03, .03), G, None, (-1.8+1.8*i, -1.16, -2.5), bev=0) for i in range(3)]
# ------------------------------------------------ Koch
ROLLEN['koch'] = dict(skin='hell', hair='6b3a20', style='kurz', top='ffffff', innen='ffffff', leg='4a5570', shoe='241c1c', out='hemd', tie='e8453f', bart='schnauz', h=1.12)
def _koch(bew):
    f = human(ROLLEN['koch'], bew); b = ROOT.children[0]; H = max([o for o in b.children if o.type == 'EMPTY'], key=lambda o: len(o.children)); W = _c('ffffff', .6, .2); cyl(.47, .30, W, H, (0, .03, .58), (rad(-6), 0, 0), bev=.03); [sph(.27, W, H, (.30*cs(a), .06+.28*sn(a), .84), (1, 1, .85), seg=32) for a in [i*math.pi/3 for i in range(6)]]; sph(.34, W, H, (0, .06, .94), (1, 1, .8), seg=32); return f
for b_ in ('think', 'shock', 'hold', 'cheer'): M(f'koch_{b_}', (2.7, 3.95, 0, .55), 5, anim='person', px=620)(lambda J, b_=b_: _koch(b_))
