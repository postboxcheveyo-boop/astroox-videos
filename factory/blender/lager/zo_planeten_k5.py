"""planeten k5 (2.1.2027): «du» im geheizten Anzug mit Atemmaske (Titan), mit Fluegeln, als Taucher, im gelben T-Shirt (faellt, sitzt auf der Schaukel unter dem Ballon, atmet aus dem Schlauch);
Riesenballon mit Seilnetz und derselbe aufgeschnitten, goldenes Wolkenmeer, CO2- und Luftteilchen mit Gesicht, scharfes Haus."""
ROLLEN['du_kalt'] = dict(ROLLEN['du'], top='ff8a24', leg='ff8a24', shoe='2b2f45', out='hemdlos')
ROLLEN['du_neopren'] = dict(ROLLEN['du'], top='22304f', leg='22304f', shoe='ffc62e', out='pulli')
ROLLEN['du_gelb'] = dict(ROLLEN['du'], top='ffc928', leg='2f7fe8', out='hemdlos')
def _k5brau(T, k): [(setattr(e, 'rotation_euler', (0, rad(k*sd), 0)), setattr(e.location, 'z', .315)) for e, sd in zip(T['BR'], (-1, 1))]     # k > 0 = freundlich bis besorgt
def _k5fig(rolle, bew, brau=9):
    an = _k1fig(rolle, bew); T = _k1teile(an)
    def f(u): an(u); _k5brau(T, brau)
    return f, T
def _k5maske(H, schlauch=None, col='2f8fff'):
    """durchsichtige Maske ueber Mund und Nase mit Ventil und Band"""
    G_ = mat('9fe6ff', .06, coat=1, alpha=.50, emit=.16); W_ = _c('f4f1ea', .3, .8); K = _c('2b2f45', .4, .5); q = empty(H, (0, -.44, -.08)); lathe([(.235, .02), (.245, -.03), (.21, -.13), (.13, -.20), (0, -.22)], G_, q, sy=1.05).rotation_euler = (rad(-90)+math.pi, 0, 0); torus(.24, .035, W_, q, (0, .0, 0), (rad(90), 0, 0), (1, 1, 1.05)); cyl(.075, .10, K, q, (0, -.23, 0), (rad(90), 0, 0)); cyl(.05, .04, _c('e8453f', .3, .8), q, (0, -.29, 0), (rad(90), 0, 0))
    [tube([(s*.22, .0, .02), (s*.44, .18, .08), (s*.52, .44, .14)], .030, _c('ff7a26', .6), q) for s in (-1, 1)]; return q
# ---------------------------------------------------------------- Titan
def _k5kalt(bew):
    an, T = _k5fig('du_kalt', bew); b, H = T['b'], T['H']; O_ = _c('ff8a24', .55, .25, bump=.15, bscale=20); D_ = _c('e06a10', .6, .2); F_ = _c('fff6e6', .95, .02, bump=.7, bscale=14); K = _c('2b2f45', .4, .6); GL = mat('ff5a1a', .4, emit=1.5, coat=0); B_ = _c('2f8fff', .25, 1)
    [torus(r, .125, O_, b, (0, 0, z), scale=(1, .90, .95)) for z, r in ((-.52, .30), (-.34, .325), (-.16, .33), (.02, .325), (.19, .29))]; torus(.24, .10, F_, b, (0, 0, .37), scale=(1, .95, .8))
    [torus(.17, .075, O_, b, (s*.17, 0, z), scale=(1, 1, .9)) for s in (-1, 1) for z in (-.66, -.80, -.92)] if bew != 'walk' else None
    for a in T['AR']: a.data.bevel_depth = .165; a.data.materials[0] = O_
    for l_ in T['LG']: l_.data.bevel_depth = .185; l_.data.materials[0] = O_
    for h in T['HA']: h.scale = (1.45, 1.45, 1.45); h.data.materials.clear(); h.data.materials.append(K)
    for f_ in T['FT']: f_.scale = (1.35, 1.75, .95)
    capmesh(.60, lambda v: v.y < -.06 and (v.x/.46)**2+((v.z+.0)/.47)**2 < 1 or v.z < -.46, O_, H, (0, .04, .10), thick=.10); torus(.475, .095, F_, H, (0, -.33, .10), (rad(90), 0, 0), (1.02, 1.02, 1))
    _k5maske(H); tube([(0, -.72, -.08), (.16, -.84, -.30), (.34, -.62, -.62), (.52, -.10, -.66), (.34, .34, -.60)], .045, K, H)
    lathe([(0, -.42), (.17, -.40), (.20, -.30), (.20, .22), (.13, .34), (0, .38)], B_, b, (.24, .50, .10), sy=1); lathe([(0, -.42), (.17, -.40), (.20, -.30), (.20, .22), (.13, .34), (0, .38)], B_, b, (-.24, .50, .10), sy=1)
    [tube([(s*.06, -.455, .20), (s*.27, -.38, .11), (s*.07, -.465, .02), (s*.28, -.385, -.07), (s*.07, -.465, -.16), (s*.28, -.38, -.25), (s*.07, -.45, -.34)], .026, GL, b) for s in (-1, 1)]; box((.05, .03, .74), K, b, (0, -.455, -.08), bev=.01)
    return an
for _b in ('idle', 'walk'):
    def _mk5(b):
        @M(f'du_kalt_{b}', (2.6, 3.55, 0, .37), 5, anim='person', px=1040)
        def _(J): return _k5kalt(b)
    _mk5(_b)
@M('du_flug', (6.6, 4.8, 0, .22), 6, anim='still_an', px=1400, step=2)
def _(J):     # «du» fliegt mit grossen Fluegeln (Bewegung wie flieger_flug_gross)
    an, T_, fl, be = _tflieger(1.73, 'du')
    def f(u):
        an(.1); w = 2*math.pi*u; T_['b'].location = (-.05, 0, .05*sn(w)+.25); T_['b'].rotation_euler = (rad(54+4*sn(w)), rad(-9+6*sn(w+1)), rad(40+3*sn(w))); T_['H'].rotation_euler = (rad(-44+3*sn(w)), rad(4*sn(w)), rad(-16)); fl(14+13*sn(2*w), 4); be(.10*sn(3*w), .02, 1.); _tmund(T_, .85); _k5brau(T_, 9)
    return f
@M('du_taucht', (3.3, 3.9, 0, .25), 5, anim='still_an', px=980, frames=60, step=2)
def _(J):     # Taucher: Neopren, Maske, Flasche, Flossen, schwebt
    an, T = _k5fig('du_neopren', 'float'); b, H = T['b'], T['H']; Y_ = _c('ffc62e', .25, 1); K = _c('1d2438', .4, .5); V = mat('a8ecff', .05, coat=1, alpha=.35, emit=.15)
    torus(.30, .055, Y_, H, (0, -.40, .15), (rad(90), 0, 0), (1.12, .74, 1)); sph(.30, V, H, (0, -.41, .15), (1.1, .25, .72)); [tube([(s*.34, -.38, .15), (s*.56, -.05, .15), (s*.50, .34, .15)], .035, K, H) for s in (-1, 1)]
    cyl(.11, .12, K, H, (0, -.50, -.14), (rad(90), 0, 0)); tube([(.08, -.52, -.14), (.50, -.52, -.12), (.66, -.10, -.34), (.30, .42, -.40)], .040, K, H); lathe([(0, -.62), (.20, -.60), (.24, -.50), (.24, .30), (.15, .44), (0, .48)], Y_, b, (0, .50, .0), sy=1); torus(.245, .03, K, b, (0, .50, -.25)); torus(.245, .03, K, b, (0, .50, .15)); torus(.375, .045, K, b, (0, 0, -.42), scale=(1, .87, 1)); [box((.13, .07, .16), _c('8d93a8', .4, .5), b, (s*.22, -.33, -.42), bev=.02) for s in (-1, 1)]
    FL_ = []
    for s, f_ in zip((-1, 1), T['FT']): e = empty(b, f_.location); FL_.append((e, f_)); outline([(-.13, .10), (.13, .10), (.22, -.55), (.10, -.62), (-.10, -.62), (-.22, -.55)], .05, Y_, e, (0, -.02, 0), .02, (rad(-62), 0, 0)); [tube([(x, -.02, .05), (x*1.5, -.50, -.26)], .018, K, e) for x in (-.09, .09)]
    def f(u):
        an(u); w = 2*math.pi*u; T['smile'].hide_render = True; T['MO'].hide_render = True
        for i, (e, f_) in enumerate(FL_): e.location = f_.location; e.rotation_euler = (rad(14*sn(2*w+i*math.pi)), 0, 0)
    return f
# ---------------------------------------------------------------- T-Shirt
def _k5gelb(bew, brau=9):
    """gelbes T-Shirt mit kurzen Aermeln; gibt (an, Teile, nach) zurueck, nach() nach jeder Armbewegung aufrufen"""
    an, T = _k5fig('du_gelb', bew, brau); S_ = T['HA'][0].data.materials[0]; Y_ = _c('ffc928', .75, .08, bump=.12, bscale=30); b = T['b']; AE = []
    for a in T['AR']: a.data.materials[0] = S_; a.data.bevel_depth = .088; AE.append(tube([(0, 0, 0)]*3, .135, Y_, b))
    torus(.155, .035, _c('fff6e6', .6), b, (0, 0, .385), scale=(1, .9, .8)); sun = _c('ff7a26', .5, .3, emit=.15); cyl(.10, .03, sun, b, (0, -.345, .02), (rad(90), 0, 0), bev=.01); [box((.022, .02, .07), sun, b, (.155*sn(a), -.34, .02+.155*cs(a)), (0, a, 0), bev=.005) for a in [i*math.pi/4 for i in range(8)]]
    [tube([(s*.17, 0, -.50), (s*.17, -.01, -.62), (s*.17, -.01, -.72)], .165, T['LG'][0].data.materials[0], b) for s in (-1, 1)] if bew != 'sitz' else None
    for l_ in T['LG']: l_.data.materials[0] = S_; l_.data.bevel_depth = .115
    def nach():
        for a, e in zip(T['AR'], AE): p = [Vector(q.co) for q in a.data.splines[0].bezier_points]; setp(e, [p[0], p[0].lerp(p[1], .5), p[0].lerp(p[1], .98)])
    return an, T, nach
@M('du_shirt', (2.6, 3.55, 0, .37), 5, anim='still_an', px=1040, frames=60, step=2)
def _(J):     # steht im T-Shirt und freut sich, leichtes Winken
    an, T, nach = _k5gelb('wave')
    def f(u): an(u); T['b'].rotation_euler = (0, 0, rad(6*sn(2*math.pi*u))); nach()
    return f
@M('du_faellt', (3.1, 3.7, 0, .37), 5, anim='still_an', px=1080, frames=40, step=2)
def _(J):     # faellt: Arme hoch, zappelt, Haare und Shirt flattern
    an, T, nach = _k5gelb('shock', 15)
    def f(u):
        an(u); w = 2*math.pi*u; L = [((s*.32, 0, .24), (s*.58, -.10, .46+.06*sn(3*w+s)), (s*(.72+.05*sn(3*w)), -.16, .80+.07*sn(3*w+s))) for s in (-1, 1)]; T['arms'](L[0], L[1]); nach(); T['b'].rotation_euler = (rad(-10+5*sn(w)), rad(8*sn(w)), rad(10*sn(w+1)))
        for i, sd in enumerate((-1, 1)): k = sn(3*w)*sd; setp(T['LG'][i], [(sd*.17, 0, -.5), (sd*.26, -.10-.16*k, -.72), (sd*.33, .10-.10*k, -.92)]); T['FT'][i].location = (sd*.34, .06-.12*k, -1.0)
    return f
SEIL = 'd9b98a'
@M('du_schaukel', (2.9, 4.9, 0, .95), 5, anim='still_an', px=1420, frames=60, step=3)
def _(J):     # sitzt auf einer Holzschaukel, haelt beide Seile, Maske mit blauem Schlauch hinauf zum Ring (Ring = oberes Ende, Mitte x 0, z 3.1)
    an, T, nach = _k5gelb('sitz'); b, H = T['b'], T['H']; R_ = _c(SEIL, .8, .05, bump=.5, bscale=40); H_ = _c('c98a48', .45, .5, bump=.12); G = _c('c9cedb', .25, .7, metal=.7); B_ = _c('2f9fff', .3, .9, emit=.10); hk = T['LG'][0].data.materials[0]
    [tube([(s*.17, 0, -.50), (s*.18, -.16, -.55), (s*.19, -.34, -.56)], .170, _c('2f7fe8', .6, .1), b) for s in (-1, 1)]; E = empty(None, (0, 0, 0))
    box((1.72, .50, .09), H_, E, (0, -.08, -.74), bev=.03); [tube([(s*.74, -.05, -.78), (s*.74, -.05, .8), (s*.74, -.05, 2.05)], .032, R_, E) for s in (-1, 1)]; cyl(.065, 1.74, H_, E, (0, -.05, 2.08), (0, rad(90), 0)); [torus(.09, .035, G, E, (s*.74, -.05, 2.08), (0, rad(90), 0)) for s in (-1, 1)]; [tube([(s*.74, -.05, 2.10), (s*.36, -.05, 2.60), (0, -.05, 3.06)], .032, R_, E) for s in (-1, 1)]; torus(.13, .045, G, E, (0, -.05, 3.10), (rad(90), 0, 0))
    _k5maske(H); HZ = tube([(0, 0, 0)]*6, .052, B_, E)
    def f(u):
        an(.1); w = 2*math.pi*u; b.location = (0, 0, 0); b.rotation_euler = (rad(2*sn(w)), 0, rad(4*sn(w))); H.rotation_euler = (rad(-5+3*sn(w)), rad(4*sn(w+1)), rad(7*sn(w))); q = b.scale[0]; T['arms'](((-.32, 0, .24), (-.60, -.10, .30), (-.70/q+.0, -.13, .58)), ((.32, 0, .24), (.60, -.10, .30), (.70/q, -.13, .58))); nach(); T['smile'].hide_render = True; T['MO'].hide_render = True
        for i, sd in enumerate((-1, 1)): k = .10*sn(w*2+i*1.6); setp(T['LG'][i], [(sd*.18, -.10, -.55), (sd*.20, -.50, -.58), (sd*.20, -.52-k, -1.02)]); T['FT'][i].location = (sd*.20, -.58-k*1.15, -1.10)
        for e in T['EY']: e.scale = (1.05, 1, 1.1*(.12 if .47 < u < .52 else 1))
        bpy.context.view_layer.update(); p = H.matrix_world @ Vector((0, -.74, -.08)); setp(HZ, [tuple(p), (.26, -.86, .46+.02*sn(w)), (.62, -.60, .52+.03*sn(w)), (.95+.02*sn(w), -.22, 1.20), (.62, -.16, 2.30), (.05, -.14, 3.10)])
    return f
# ---------------------------------------------------------------- Ballon
def _k5ballon(schnitt):
    Rr = _c('f2302c', .16, 1); Rr2 = _c('d01c22', .22, 1); S_ = _c('ffe9c4', .7, .1, bump=.3, bscale=40); G = _c('c9cedb', .25, .7, metal=.7); z0 = .35; sz = 1.08; R0 = 2.0
    form = lambda z: 1-.10*max(0, -z/R0)**2
    if schnitt:
        W_ = _c('fff1e2', .35, .8); I_ = mat('a9dcff', .6, coat=.1, emit=.18); loch = lambda k: (lambda v: v.y < 0 and (v.x/(1.50*k))**2+((v.z+.0)/(1.42*k))**2 < 1)
        o = capmesh(R0, loch(1), Rr, None, (0, 0, z0), (1, 1, sz), thick=.10, sub=1); o.modifiers['g'].iterations = 2
        i_ = capmesh(R0-.09, loch(1.02), I_, None, (0, 0, z0), (1, 1, sz), thick=.03, sub=1); i_.modifiers['g'].iterations = 2
        A = [(1.50*cs(a), 1.42*sn(a)) for a in [2*math.pi*i/40 for i in range(40)]]; cu = tube([(x, -math.sqrt(max(.05, (R0-.05)**2-x*x-z*z)), z0+z*sz) for x, z in A], .075, W_); cu.data.splines[0].use_cyclic_u = True
    else: sph(R0, Rr, None, (0, 0, z0), (1, 1, sz), seg=128)
    for i in range(10):      # Naehte
        a = 2*math.pi*(i+.5)/10; P_ = [((R0+.005)*cs(q)*cs(a), (R0+.005)*cs(q)*sn(a), z0+sz*(R0+.005)*sn(q)) for q in [rad(-86+172*j/16) for j in range(17)]]
        if schnitt and sn(a) < -.1: continue
        tube(P_, .016, Rr2)
    zr = z0-R0*sz-1.30      # Ring der Last
    cone(.30, .15, .30, Rr2, None, (0, 0, z0-R0*sz-.10)); torus(.17, .06, Rr2, None, (0, 0, z0-R0*sz-.27)); tube([((R0+.02)*cs(w), (R0+.02)*sn(w), z0-.10) for w in [rad((-18 if schnitt else 0)+(216 if schnitt else 360)*j/24) for j in range(25)]], .035, S_)
    for i in range(12):      # Seile vom Guertel zum Ring, beruehren den Ballon unten
        a = 2*math.pi*(i+.5)/12; q = [((R0+.03)*cs(w), z0+sz*(R0+.03)*sn(w)) for w in (rad(-3), rad(-22), rad(-42))]
        if schnitt and sn(a) < -.2 and abs(cs(a)) < .8: continue
        tube([(r*cs(a), r*sn(a), z) for r, z in q]+[(.10*cs(a), .10*sn(a), zr)], .022, S_)
        tube([((R0+.03)*cs(w)*cs(a), (R0+.03)*cs(w)*sn(a), z0+sz*(R0+.03)*sn(w)) for w in [rad(-3+93*j/8) for j in range(9)]], .020, S_) if not (schnitt and sn(a) < 0) else None
    torus(.15, .05, G, None, (0, 0, zr), (rad(90), 0, 0))
@M('riesenballon', (4.3, 6.0, 0, -.35), 4, anim='still', px=1900)
def _(J): _k5ballon(False)     # Ballon 4 Einheiten breit, Mitte z .35, Ring bei z -3.11
@M('riesenballon_offen', (4.3, 6.0, 0, -.35), 4, anim='still', px=1900)
def _(J): _k5ballon(True)     # derselbe, vorn aufgeschnitten: Oeffnung 3.0 x 3.07 um (0, .35)
# ---------------------------------------------------------------- Teilchen
def _k5gesicht(e, r, boese=False):
    D_ = _c('241a22', .2, 1); W_ = _c('ffffff', .3, .5); M_ = _c('4d1220', .5); y = -r*.93
    for s in (-1, 1): sph(.105*r/.5, D_, e, (s*r*.34, y, r*.10), (.85, .45, 1.2)); sph(.034*r/.5, W_, e, (s*r*.34-.03*r, y-.05*r/.5, r*.10+.05*r/.5)); boese and tube([(s*r*.14, y-.03, r*.32), (s*r*.34, y-.04, r*.42), (s*r*.56, y+.05, r*.52)], .030, D_, e); sph(.09*r/.5, _c('ff8f86', .6), e, (s*r*.60, y+.13*r, -r*.14), (1, .35, .7), (0, 0, s*rad(30)))
    tube([(-r*.18, y-.01, -r*(.34 if boese else .22)), (0, y-.03, -r*(.24 if boese else .34)), (r*.18, y-.01, -r*(.34 if boese else .22))], .026, D_, e)
@M('teil_co2', (4.3, 2.0, 0, 0), 4, anim='sway', amp=10, px=760)
def _(J):     # schweres CO2-Teilchen: dunkler Kern, zwei rote Kugeln, schaut grimmig
    sph(.66, _c('4a4f66', .22, 1), None); _k5gesicht(ROOT, .66, True); [sph(.72, _c('e8413c', .2, 1), None, (s*1.10, .06, 0)) for s in (-1, 1)]
@M('teil_luft', (3.0, 1.9, 0, 0), 4, anim='sway', amp=10, px=620)
def _(J):     # leichtes Luftteilchen: zwei hellblaue Kugeln, lacht
    sph(.66, _c('6fc8ff', .15, 1), None, (-.40, 0, 0)); sph(.66, _c('8fd8ff', .15, 1), None, (.46, .04, 0)); e = empty(None, (0.02, -.06, .02)); _k5gesicht(e, .64)
# ---------------------------------------------------------------- Wolken, Haus
@M('goldwolken', (4.4, 1.5, 0, -.24), 9, anim='still', px=2600)
def _(J):     # Wolkenmeer zum Anreihen (links = rechts): grosse Tuerme hinten, feiner Blumenkohl vorn; unten geschlossen
    from random import Random; R_ = Random(5); W_ = mat('fff0cc', .95, coat=0, sss=.25, bump=.25, bscale=6); B = 11.0; Q = .4
    bpy.ops.mesh.primitive_uv_sphere_add(radius=1, segments=28, ring_count=14); P0 = bpy.context.object; ME = P0.data; ME.polygons.foreach_set('use_smooth', [True]*len(ME.polygons)); ME.materials.append(W_); bpy.data.objects.remove(P0)
    def kugel(x, y, z, r):
        for dx in (-B, 0, B):
            if -B*.5-r*1.3 < x+dx < B*.5+r*1.3: o = bpy.data.objects.new('w', ME); C.objects.link(o); o.parent = ROOT; o.location = ((x+dx)*Q, y*Q, z*Q); o.scale = (r*1.06*Q, r*Q, r*.94*Q)
    hoehe = lambda x, y: .42*sn(2*math.pi*x/B+y*.9)+.26*sn(4*math.pi*x/B+1.7+y*1.6)+.16*sn(6*math.pi*x/B+4-y)
    def blume(x, y, z, r, st):
        kugel(x, y, z, r)
        if st == 0: return
        for j in range(9 if st == 2 else 7): a, e = R_.uniform(0, 6.283), R_.uniform(.0, 1.45); blume(x+r*.90*cs(a)*cs(e), y+r*.90*sn(a)*cs(e), z+r*.86*sn(e), r*R_.uniform(.30, .50), st-1)
    for i in range(150): x, y = R_.uniform(-B/2, B/2), R_.uniform(-2.2, 2.6); h = hoehe(x, y)*(.60+.25*(y+2)/2)-.34*max(0, -y)+.10*y; r = R_.uniform(.36, .66); blume(x, y, h-r*.5, r, 2)
    box(((B+1)*Q, 2.0*Q, 3.0*Q), W_, None, (0, .2*Q, -2.0*Q), bev=.0)
@M('haus_gross', (2.4, 2.4, 0, .05), 8, anim='still', yaw=-24, px=1100)
def _(J): REG['haus'][0](J)
