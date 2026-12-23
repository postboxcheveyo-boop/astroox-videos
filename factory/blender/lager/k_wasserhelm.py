"""Wasser im Helm (EVA-23, 22.12.2026, Short wasser-im-helm): Helm mit steigendem Wasser, Raumanzug-Technik, Luftschleuse, Schnorchel.
_whkopf + _whwasser: Kopf im Helm, um den eine Wasserschicht kriecht (Hoehe pro Bild waehlbar, frame=...)."""
def _whkopf(par, haar='4a3020', nass=0):
    sk = 'f6c3a0'; skin = mat(sk, .5, coat=.1, sss=.12); hair = mat(haar, .5, coat=.3, bump=.25, bscale=14); dark = mat('241a22', .2, coat=1); white = mat('ffffff', .3, coat=.4); pink = mat('ff8f86', .6, coat=0); mm = mat('4d1220', .5, coat=0)
    H = empty(par); sph(.5, skin, H, (0, 0, 0), (1, .94, .98), seg=80); sph(.062, mat(sk, .45, coat=.2, sss=.2), H, (0, -.485, -.06), (1, .9, .85)); [sph(.1, skin, H, (s*.49, .02, -.04), (.55, .9, 1.1)) for s in (-1, 1)]
    EY = []; BR = []
    for s in (-1, 1):
        e = empty(H, (s*.17, -.44, .05)); sph(.066, dark, e, (0, 0, 0), (.88, .45, 1.25)); sph(.021, white, e, (-.018, -.030, .036)); EY.append(e)
        b = empty(H, (s*.17, -.45, .21)); tube([(-.075, .005, -.01), (0, -.008, .015), (.075, .01, -.01)], .019, hair, b); BR.append(b)
        sph(.075, pink, H, (s*.29, -.375, -.12), (1, .35, .7), (0, 0, s*rad(34)))
    MO = sph(.075, mm, H, (0, -.435, -.225), (1, .4, .8)); capmesh(.545, lambda v: (v.y < .10 and v.z < .27+.10*v.x) or v.z < -.14, hair, H, (0, .02, .01))
    if nass: [tube([(x, -.40-.02*abs(x), .34), (x*1.05+.01, -.485, .24), (x*1.1, -.475, .13+.05*(i % 2))], .030, hair, H) for i, x in enumerate((-.24, -.12, .0, .13, .25))]
    return H, EY, BR, MO
def _whwasser(H, n=144, m=84):
    """Wasserschicht auf dem Kopf; setze(level, dicke, phase): level = Winkel in Grad ab Hinterkopf (90 Ohren, 158 Augen, 176 Nase, der Mund bleibt frei)"""
    M_ = mat('4db8ff', .03, coat=1, alpha=.50, emit=.12); v = []; f = []; D = []
    for i in range(m+1):
        th = math.pi*i/m
        for j in range(n): ph = 2*math.pi*j/n; D.append(Vector((sn(th)*cs(ph), cs(th), sn(th)*sn(ph)))); v.append((0, 0, 0))
    for i in range(m):
        for j in range(n): f.append((i*n+j, i*n+(j+1) % n, (i+1)*n+(j+1) % n, (i+1)*n+j))
    me = bpy.data.meshes.new('w'); me.from_pydata(v, [], f); o = bpy.data.objects.new('w', me); C.objects.link(o); fin(o, M_, H)
    mund = Vector((0, -.86, -.46)).normalized(); W = [math.degrees(math.acos(max(-1, min(1, d.y)))) for d in D]; B = [70*math.exp(-((d-mund).length/.34)**2) for d in D]; A_ = [math.atan2(d.z, d.x) for d in D]
    def setze(level, dicke=.13, ph=0., rund=30.):
        for k, d in enumerate(D):
            L = level+6*sn(3*A_[k]+1.1+.5*sn(ph))+3.5*sn(5*A_[k]+ph)+(7*sn(A_[k]*2-.6)); s = (L-W[k]-B[k])/rund; q = math.sqrt(1-(1-min(1, s))**2) if s > 0 else 0
            r = .5*(1+(-.12 if s <= 0 else -.02+(dicke*2)*q*(1+.10*sn(ph+4*d.x+3*d.z)))); me.vertices[k].co = (d.x*r, d.y*r*.96, d.z*r)
        me.update()
    return o, setze
def _whkragen(par, z=-.66): torus(.60, .11, mat('aab0c4', .3, metal=.5), par, (0, .02, z), scale=(1, .95, .9)); torus(.62, .045, mat('e8453f', .35, coat=.7), par, (0, .02, z-.10), scale=(1, .95, 1)); lathe([(0, z-.67), (.55, z-.665), (.84, z-.60), (.94, z-.46), (.91, z-.30), (.78, z-.18), (.58, z-.08), (0, z-.06)], mat('f4f1ea', .6, coat=.25, bump=.18, bscale=26), par, sy=.72)
def _whlampen(par): [(box((.20, .26, .26), mat('dfe2ea', .35, coat=.6), par, (s*.86, -.10, .42), (0, rad(s*28), 0), bev=.05), cyl(.085, .05, mat('fff3c0', .2, emit=2.2), par, (s*.86, -.25, .42), (rad(90), 0, 0), bev=.01)) for s in (-1, 1)]
def _whlid(EY, BR, auf, schreck):
    for e in EY: e.scale = (1+.10*schreck, 1, max(.10, auf*(1+.32*schreck)))
    for b, s in zip(BR, (-1, 1)): b.rotation_euler = (0, rad(13*s), 0); b.location.z = .215+.045*schreck-.05*(1-auf)
@M('helm_wasser', (2.5, 2.55, 0, -.20), 0, anim='still_an', px=860, frames=60, step=2)
def _(J):     # von vorn: Bild 0 trocken, 20 Ohren, 38 Augen, 58 Nase (der Mund bleibt frei)
    e = empty(None); H, EY, BR, MO = _whkopf(e); w, setze = _whwasser(H); W_ = mat('f4f1ea', .25, coat=.8); sph(.735, mat('343a52', .7), e, (0, .52, .02), (1.05, .7, 1.03)); capmesh(.86, lambda v: v.y < -.06 and (v.x/.655)**2+((v.z-.0)/.635)**2 < 1 or v.z < -.70, W_, e, (0, .06, .02), thick=.09); torus(.70, .088, mat('3f6fd8', .35, coat=.6), e, (0, -.465, .02), (rad(90), 0, 0), (1.0, .97, 1)); _whkragen(e, -.74); _whlampen(e)
    tube([(-.50, -.44, .34), (-.40, -.50, .47), (-.24, -.53, .56)], .020, mat('ffffff', .2, emit=.9), e)
    def an(u):
        L = 58+128*u; setze(L, .10+.05*u, 2*math.pi*u*4); zu = max(0., min(1., (L-136)/14)); _whlid(EY, BR, 1-zu*.93, 1-.6*zu); MO.scale = (1.1+.25*sn(2*math.pi*u*3), .4, 1.0+.45*sn(2*math.pi*u*3)); H.rotation_euler = (rad(-3+3*sn(2*math.pi*u*1.5)), rad(3*sn(2*math.pi*u)), rad(7*sn(2*math.pi*u*1.5+.5)))
    return an
@M('helm_seite', (2.7, 2.55, .05, -.20), 0, anim='still_an', px=820, frames=48, step=2)
def _(J):     # von seiner linken Seite, Blick nach links; Wasser waechst am Hinterkopf; rotes Ventil beim Ohr
    e = empty(None); e.rotation_euler = (0, 0, rad(-66)); H, EY, BR, MO = _whkopf(e); w, setze = _whwasser(H); [bpy.data.objects.remove(q, do_unlink=True) for x in (EY[0], BR[0]) for q in list(x.children)]; _whkragen(e, -.74); sph(.84, mat('dff0ff', .03, coat=1, alpha=.13), e, (0, .06, .02), (1, 1, 1), seg=80); capmesh(.875, lambda v: v.z < .52, mat('f4f1ea', .25, coat=.8), e, (0, .06, .02), thick=.06); torus(.835, .035, mat('3f6fd8', .35, coat=.6), e, (0, .06, .02), (0, rad(90), 0), (1, 1, .9)).scale = (.001,)*3
    R_ = mat('e8453f', .3, coat=.8, emit=.15); G_ = mat('c9cedb', .3, metal=.6); cyl(.15, .14, G_, e, (.86, .02, -.08), (0, rad(90), 0)); cyl(.095, .22, R_, e, (.92, .02, -.08), (0, rad(90), 0)); box((.06, .30, .07), R_, e, (1.03, .02, -.08), bev=.02); box((.42, .10, .30), mat('8d93a8', .4), e, (0, .82, -.10), bev=.04); [cyl(.03, .04, mat('2b2f45', .5), e, (x, .76, z), (rad(90), 0, 0), bev=0) for x in (-.12, 0, .12) for z in (-.17, -.05)]
    def an(u):
        setze(14+88*u, .13+.17*u, 2*math.pi*u*3, 34); _whlid(EY, BR, 1, .2+.8*u); BR[1].rotation_euler = (0, rad(34), rad(20)); BR[1].location = (.20, -.44, .27+.03*u); MO.scale = (.95, .4, .55+.7*u); H.rotation_euler = (rad(-2+3*sn(2*math.pi*u*2)), 0, rad(6*sn(2*math.pi*u*1.5)))
    return an
# ------------------------------------------------ Figuren im Anzug
def _whfig(rolle='astronaut', bew='idle', **neu): globals()['A'] = bew; an = human(dict(ROLLEN[rolle], **neu), bew); return an, _tteile(an)
def _whohnehelm(T_):     # Helm der Figur abnehmen (Teile an ihrer Groesse und Lage erkannt)
    bpy.context.view_layer.update()
    for o in list(T_['H'].children):
        if o.type != 'MESH': continue
        g = max(v.co.length for v in o.data.vertices); l = o.location
        if (abs(g-.66) < .03 and abs(l.y-.04) < .01) or abs(g-.553) < .012 and abs(l.y+.375) < .01 or (abs(g-.60) < .01 and abs(l.y-.14) < .01) or abs(abs(l.x)-.66) < .01: bpy.data.objects.remove(o)
def _whnass(rolle, bew):
    an, T_ = _whfig(rolle, bew); _whohnehelm(T_); H = T_['H']; Wm = mat('6fc4ff', .03, coat=1, alpha=.75, emit=.12); hair = mat('4a3020', .3, coat=.8); [sph(.1, mat('f6c3a0', .5, sss=.12), H, (s*.49, .02, .06), (.55, .9, 1.1)) for s in (-1, 1)]; [tube([(x*.9, -.36, .50), (x*1.02, -.475, .38), (x*1.12+.02, -.475, z)], .060, hair, H) for x, z in ((-.30, .36), (-.22, .27), (-.14, .33), (-.06, .23), (.02, .30), (.10, .25), (.18, .33), (.26, .28), (.32, .37))]; cyl(.12, .2, mat('f6c3a0', .5, sss=.12), H, (0, 0, -.40), bev=.02)
    TR_ = [sph(r_, Wm, H, l_, (1, .7, 1.2)) for r_, l_ in ((.055, (-.30, -.42, .22)), (.045, (.33, -.36, .05)), (.05, (.12, -.50, -.02)), (.04, (-.16, -.47, -.17)), (.06, (.40, -.18, .38)))]
    return an
@M('astronaut_nass', (2.6, 3.55, 0, .37), 5, anim='still_an', px=620)
def _(J): return _whnass('astronaut', 'cheer')
@M('astronaut_nass_shock', (2.6, 3.55, 0, .37), 5, anim='still_an', px=620)
def _(J): return _whnass('astronaut', 'laugh')
@M('astronaut_ruecken', (2.6, 3.55, 0, .37), 5, anim='still_an', px=760)
def _(J):
    an, T_ = _whfig(); b = T_['b']; G_ = mat('c9cedb', .35, coat=.5); box((.60, .05, .44), G_, b, (0, .625, .14), bev=.04); [cyl(.05, .04, mat(c, .3, emit=.4), b, (x, .66, .24), (rad(90), 0, 0), bev=.01) for x, c in ((-.16, 'e8453f'), (0, 'ffc531'), (.16, '3fae6a'))]; box((.44, .03, .05), mat('2b2f45', .4), b, (0, .655, .08), bev=.01); tube([(-.20, .62, .42), (-.12, .62, .60), (-.10, .55, .74)], .045, mat('35a7e8', .3, coat=.8), b)
    def f(u): an(u); w = 2*math.pi*u; b.rotation_euler = (0, rad(3*sn(w)), rad(196+7*sn(w)))
    return f
@M('astronaut_leine', (4.1, 2.7, 0, 0), 0, anim='still_an', px=1000, frames=60, step=2)
def _(J):     # gleitet waagrecht nach rechts, Hand ueber Hand; das Seil liegt 0.62 Einheiten (151 px) ueber der Bildmitte
    an, T_ = _whfig(); b = T_['b']; EY = T_['EY']; e = b.parent; k_ = empty(None); b.parent = k_
    def f(u):
        an(.1); w = 2*math.pi*u; b.location = (.0, 0, 0); b.rotation_euler = (0, 0, rad(38)); T_['H'].rotation_euler = (rad(-8+3*sn(w)), rad(-26), rad(-8)); k_.rotation_euler = (0, rad(76+2*sn(w)), 0); k_.location = (-.10, 0, .02*sn(2*w)-.05)
        p = sn(w); T_['arms'](((-.33, 0, .22), (-.34, -.50, .02), (.36, -.62, .16-.20*p)), ((.33, 0, .22), (.60, -.26, .34), (.56, -.46, .66+.22*p)))
        for i, sd in enumerate((-1, 1)): g = .10*sn(w*2+i*math.pi); setp(T_['LG'][i], [(sd*.17, 0, -.5), (sd*.18, -.03-g, -.75), (sd*.18, .10+g, -.98)]); T_['FT'][i].location = (sd*.19, .05+g, -1.05); T_['FT'][i].rotation_euler = (rad(28), 0, 0)
        for x in EY: x.scale = (1.1, 1, .16)
        T_['MO'].scale = (1.1, .4, .75+.25*sn(3*w)); T_['smile'].hide_render = True
    return f
@M('kuehlanzug', (2.6, 3.55, 0, .37), 5, anim='still_an', px=1000)
def _(J):     # Unterwaesche mit Kuehlschlaeuchen (LCVG)
    ROLLEN['_kuehl'] = dict(skin='hell', hair='4a3020', style='kurz', top='eceef4', leg='eceef4', shoe='c9cedb', out='anzugfrei', h=1.06); an, T_ = _whfig('_kuehl'); b = T_['b']; B_ = mat('1f9dff', .2, coat=1, emit=.35); AR_ = _tteile(T_['arms'])['AR']; SL = [[tube([(0, 0, 0)]*3, .020, B_, b) for _ in range(2)] for _ in range(2)]
    R_ = lambda z: .36 if z < .15 else .36-.5*(z-.15)
    for i, x0 in enumerate((-.26, -.16, -.06, .06, .16, .26)):
        P_ = []
        for j in range(7): z = -.50+.13*j; r_ = R_(z)+.012; x = x0*(r_/.36); P_.append((x+.02*sn(j*2.6+i), -.85*math.sqrt(max(.01, r_*r_-x*x))-.012, z))
        tube(P_, .021, B_, b)
    [torus(.372, .020, B_, b, (0, 0, z), scale=(1, .85, 1)) for z in (-.50, -.22, .06)]; [[tube([(s*(.17+dx), -.125, -.55), (s*(.17+dx), -.14, -.78), (s*(.17+dx), -.13, -.94)], .019, B_, b) for dx in (-.07, 0, .07)] for s in (-1, 1)]; torus(.16, .035, mat('c9cedb', .4), b, (0, 0, .39), scale=(1, .9, .8))
    def f(u):
        an(u); b.rotation_euler = (0, 0, rad(12*sn(2*math.pi*u))); 
        for a, S_ in zip(AR_, SL): P_ = [Vector(p.co) for p in a.data.splines[0].bezier_points]; [setp(t_, [p+Vector((dx, -.095, 0)) for p in P_]) for t_, dx in zip(S_, (-.035, .035))]
    return f
@M('anzug_schnorchel', (2.6, 3.55, 0, .37), 5, anim='still_an', px=1150, frames=60, step=2)
def _(J):     # Anzug mit Schnittfenster: Schlauch vom Mund bis zum Bauch, bleibt ganz innen
    an, T_ = _whfig(bew='idle'); b = T_['b']; H = T_['H']; bpy.context.view_layer.update()
    K_ = mat('27304e', .7); G_ = mat('ffb52e', .3, coat=.7); outline(rrect(.60, .80, .16), .05, G_, b, (0, -.455, -.04), .02); outline(rrect(.52, .72, .13), .05, K_, b, (0, -.475, -.04), .02)
    for o in list(b.children):
        if o.type == 'MESH' and o.data.vertices and o.location.y < -.36 and o.location.y > -.44 or o.type == 'MESH' and abs(o.location.y+.475) < .02 and abs(o.location.z-.10) < .02 or o.type == 'MESH' and abs(o.location.y+.468) < .003: bpy.data.objects.remove(o)
    S_ = mat('2fd0a8', .2, coat=1, emit=.25); D_ = mat('178f74', .3, coat=.6); WK = mat('ffffff', .3, coat=.6)
    for P_ in ([(.02, -.50, .69), (.05, -.50, .60), (.06, -.40, .46), (.06, -.34, .36)], [(.06, -.515, .315), (.12, -.535, .16), (.04, -.535, .02), (-.08, -.535, -.12), (.0, -.535, -.30)]):
        tube(P_, .052, S_, b); cu = [Vector(p) for p in P_]; [sph(.060, D_, b, cu[i].lerp(cu[i+1], q), (1, 1, .28)) for i in range(len(cu)-1) for q in (.2, .5, .8)]
    [sph(.075, WK, b, p, (1, .8, .8)) for p in ((.02, -.50, .69), (0, -.535, -.30))]
    def f(u): an(u); w = 2*math.pi*u; b.rotation_euler = (0, 0, rad(5*sn(w))); T_['MO'].scale = (1.1, .4, .7); H.rotation_euler = (rad(-4), 0, rad(3*sn(w)))
    return f
# ------------------------------------------------ Dinge
@M('trinkbeutel', (1.7, 2.5, 0, .10), 0, amp=14, px=640)
def _(J):
    P_ = mat('d8ecff', .05, coat=1, alpha=.38); W_ = mat('3fb0ff', .05, coat=1, alpha=.80, emit=.12); outline(rrect(1.24, 1.60, .26), .40, P_, None, (0, 0, -.20), .17); outline(rrect(1.06, 1.16, .22), .30, W_, None, (0, 0, -.34), .13); box((1.16, .10, .16), mat('f4f1ea', .4, coat=.6), None, (0, 0, .56), bev=.04); cyl(.10, .16, mat('3f6fd8', .3, coat=.8), None, (0, 0, .70)); tube([(0, 0, .74), (.02, -.02, .98), (.20, -.05, 1.14)], .05, mat('dff0ff', .1, coat=1), None); sph(.085, mat('ff7a26', .3, coat=.8), None, (.24, -.055, 1.17), (1.3, .9, .9), (0, rad(-35), 0))
@M('petflasche', (1.3, 3.5, 0, .0), 0, anim='still_an', px=940, frames=40, step=1)
def _(J):     # grosse PET-Flasche, Bild 0 leer, 39 voll
    pr = [(0, -1.55), (.40, -1.54), (.50, -1.44), (.52, -1.1), (.47, -1.0), (.52, -.9), (.52, -.3), (.47, -.2), (.52, -.1), (.52, .45), (.46, .72), (.26, 1.02), (.17, 1.14), (.17, 1.34)]; lathe(pr, mat('cfeaff', .03, coat=1, alpha=.26), None, sy=1); cyl(.22, .24, mat('3f6fd8', .35, coat=.8), None, (0, 0, 1.42), bev=.03); lathe([(.533, -.86), (.540, -.84), (.540, -.26), (.533, -.24)], mat('ff7a26', .4, coat=.6), None, sy=1); W_ = mat('3fb0ff', .04, coat=1, alpha=.82, emit=.14); alt = []; text('1,5 L', .42, mat('ffffff', .4), None, (0, -.56, -.69))
    def an(u):
        [bpy.data.objects.remove(o) for o in alt]; alt.clear(); z = -1.50+2.62*max(.02, u); q = [(max(0, r-.03), min(zz, z)) for r, zz in pr if zz < z]; r1 = q[-1][0]
        for (ra, za), (rb, zb) in zip(pr, pr[1:]):
            if za < z <= zb: r1 = ra+(rb-ra)*(z-za)/(zb-za)-.03
        alt.append(lathe(q+[(max(.02, r1), z), (0, z+.01)], W_, None, sy=1))
    return an
@M('gelee', (2.7, 2.3, 0, .05), 14, anim='still_an', px=700)
def _(J):     # Wackelpudding auf Teller
    cyl(1.05, .08, _c('ffffff', .25, .9), None, (0, 0, -.78), bev=.03); torus(1.02, .05, _c('5fc8e8', .3, .8), None, (0, 0, -.73)); e = empty(None, (0, 0, -.72)); G_ = mat('ff3f6a', .06, coat=1, alpha=.86, emit=.12, sss=.2)
    n = 96; v = []; f = []; PR = [(0, 0), (.80, .02), (.84, .10), (.78, .40), (.66, .80), (.55, 1.06), (.40, 1.16), (0, 1.12)]
    for i, (r, z) in enumerate(PR):
        for k in range(n): a = 2*math.pi*k/n; q = r*(1+(.07*abs(cs(4*a)) if 0 < i < 6 else 0)); v.append((max(q, .001)*cs(a), max(q, .001)*sn(a), z))
    for i in range(len(PR)-1):
        for k in range(n): f.append((i*n+k, i*n+(k+1) % n, (i+1)*n+(k+1) % n, (i+1)*n+k))
    me = bpy.data.meshes.new('g'); me.from_pydata(v, [], f); o = bpy.data.objects.new('g', me); C.objects.link(o); fin(o, G_, e); s_ = o.modifiers.new('s', 'SUBSURF'); s_.levels = s_.render_levels = 2; B0 = [x.co.copy() for x in me.vertices]; sph(.12, _c('ffffff', .5, .3), e, (0, 0, 1.18), (1.4, 1.4, .8)); k_ = sph(.13, _c('e8453f', .1, 1), e, (0, 0, 1.33)); kk = e.children
    def an(u):
        w = 2*math.pi*u
        for x, p in zip(me.vertices, B0): h = (p.z/1.15)**1.6; x.co = (p.x*(1+.05*h*sn(4*w+1))+.13*h*sn(4*w), p.y, p.z*(1-.04*sn(4*w+1)))
        me.update(); k_.location = (.13*1.2*sn(4*w), 0, 1.33-.05*sn(4*w+1)); [setattr(q, 'location', (.13*sn(4*w), 0, 1.17-.045*sn(4*w+1))) for q in kk if q not in (o, k_)]
    return an
@M('wasserhahn', (2.3, 2.1, .0, .1), 6, amp=10, px=620)
def _(J): C_ = mat('c9cedb', .15, metal=.85, coat=.6); cyl(.30, .16, C_, None, (-.80, 0, .35), (0, rad(90), 0)); tube([(-.78, 0, .35), (-.2, 0, .37), (.35, 0, .34), (.55, 0, .05), (.55, 0, -.28)], .16, C_); cyl(.20, .14, C_, None, (.55, 0, -.34)); cyl(.09, .34, C_, None, (-.10, 0, .60)); [sph(.13, mat('3f9fff', .3, coat=1), None, (-.10+.24*cs(a), .24*sn(a), .80)) for a in [i*math.pi/2 for i in range(4)]]; sph(.13, C_, None, (-.10, 0, .80))
@M('trommel', (2.5, 2.5, 0, 0), 0, anim='still_an', px=1000, frames=60, step=2)
def _(J):     # Trommel des Wasserabscheiders von vorn: 8 kleine Loecher auf Radius .72 (288 px bei Groesse 1)
    M_ = mat('b9bfd2', .22, metal=.75, coat=.5); D_ = mat('10131f', .6); cyl(1.08, .5, mat('8087a0', .3, metal=.6, coat=.4), None, (0, .10, 0), (rad(90), 0, 0), bev=.06); cyl(.98, .2, M_, None, (0, -.12, 0), (rad(90), 0, 0), bev=.05); e = empty(None, (0, 0, 0)); torus(1.0, .05, mat('3f6fd8', .3, coat=.8), None, (0, -.20, 0), (rad(90), 0, 0))
    [(cyl(.105, .03, D_, None, (.72*cs(a), -.225, .72*sn(a)), (rad(90), 0, 0), bev=0), torus(.115, .026, mat('e8ecf6', .2, metal=.8), None, (.72*cs(a), -.235, .72*sn(a)), (rad(90), 0, 0))) for a in [i*math.pi/4 for i in range(8)]]; [box((.62, .10, .10), mat('ff7a26', .35, coat=.7), e, (.24*cs(a), -.27, .24*sn(a)), (0, -a, 0), bev=.03) for a in [i*2*math.pi/3 for i in range(3)]]; sph(.17, mat('ff7a26', .3, coat=.8), e, (0, -.30, 0), (1, .6, 1))
    def an(u): e.rotation_euler = (0, 2*math.pi*u/3, 0)
    return an
@M('kruemel', (1.2, 1.2, 0, 0), 0, anim='spin', px=260)
def _(J): _fels(.46, 'c79a5a', None, (0, 0, 0), 5, amp=.45)
@M('schleuse_innen', (3.6, 4.7, 0, 0), 0, anim='still_an', px=1300, frames=30, step=1)
def _(J):     # Luftschleuse von innen; Luke schwingt zu: Bild 0 offen, 29 zu
    W_ = mat('cfd5e4', .55, coat=.2); D_ = mat('9aa3bd', .5, coat=.2); Y_ = mat('ffc531', .3, coat=.8); G_ = mat('c9cedb', .3, metal=.5)
    [box((1.16, .1, 1.14), mat(('d6dbe8', 'c3cadb')[(i+j) % 2], .6, coat=.15), None, (-1.2+1.2*i, .5, -1.8+1.2*j), bev=.05) for i in range(3) for j in range(4)]; cyl(1.30, .16, D_, None, (0, .38, .25), (rad(90), 0, 0), bev=.05); torus(1.18, .085, Y_, None, (0, .26, .25), (rad(90), 0, 0)); cyl(1.10, .04, mat('0b1030', .5, coat=0, emit=.25), None, (0, .285, .25), (rad(90), 0, 0), bev=0); rr = __import__('random').Random(3)
    for _ in range(46): a, r = rr.uniform(0, 6.28), 1.02*math.sqrt(rr.random()); sph(rr.uniform(.007, .018), mat('ffffff', emit=2.), None, (r*cs(a), .255, .25+r*sn(a)), seg=8)
    [torus(1.22, .02, G_, None, (0, .27, .25), (rad(90), 0, 0))]; [tube([(s*1.55, .42, -1.9), (s*1.55, .10, -1.8), (s*1.55, .10, -.6), (s*1.55, .42, -.5)], .055, Y_) for s in (-1, 1)]; [tube([(-.9, .42, 2.05), (-.85, .12, 2.05), (.85, .12, 2.05), (.9, .42, 2.05)], .055, Y_)]
    [box((.55, .30, .62), mat(c, .8, coat=.05, bump=.3), None, (x, .32, -1.75), bev=.10) for x, c in ((-.85, '6f86c9'), (.85, 'ff9a4a'))]; box((.62, .2, .5), mat('2b2f45', .4), None, (0, .36, -1.68), bev=.04); [sph(.04, mat(c, .3, emit=1.), None, (x, .25, -1.58), (1, .5, 1)) for x, c in ((-.18, 'e8453f'), (0, 'ffc531'), (.18, '3fae6a'))]
    h = empty(None, (1.14, .12, .25)); cyl(1.12, .13, mat('e6eaf3', .4, coat=.4), h, (-1.14, 0, 0), (rad(90), 0, 0), bev=.05); torus(.80, .05, D_, h, (-1.14, -.08, 0), (rad(90), 0, 0)); cyl(.26, .05, mat('0b1030', .1, coat=1), h, (-1.14, -.08, .42), (rad(90), 0, 0), bev=.01); torus(.27, .045, G_, h, (-1.14, -.09, .42), (rad(90), 0, 0)); k_ = empty(h, (-1.14, -.14, -.22)); torus(.24, .04, mat('e8453f', .3, coat=.8), k_, rot=(rad(90), 0, 0)); [box((.46, .05, .05), mat('e8453f', .3, coat=.8), k_, rot=(0, a, 0), bev=.02) for a in (0, 1.05, 2.09)]
    def an(u): q = min(1, u/.75*30/30); q = q*q*(3-2*q); h.rotation_euler = (0, 0, rad(-104*(1-q))); k_.rotation_euler = (0, 3.2*max(0, u-.7)/.3, 0)
    return an
@M('schleuse_aussen', (4.1, 3.3, .35, .1), 6, anim='still', px=1000, yaw=-24)
def _(J):     # Ausstieg von aussen: Modul mit offener Luke, warmes Licht
    W_ = mat('eef0f5', .5, coat=.3, bump=.15, bscale=12); G_ = mat('c9cedb', .3, metal=.5); Y_ = mat('ffc531', .3, coat=.8); cyl(1.30, 2.2, W_, None, (0, 1.0, 0), (rad(90), 0, 0), bev=.10); [torus(1.31, .045, G_, None, (0, y, 0), (rad(90), 0, 0)) for y in (.1, .8, 1.5)]; cyl(.98, .16, mat('9aa3bd', .4, metal=.3), None, (0, -.12, 0), (rad(90), 0, 0), bev=.04); torus(.86, .09, Y_, None, (0, -.20, 0), (rad(90), 0, 0)); cyl(.80, .04, mat('ffb868', .5, coat=0, emit=1.5), None, (0, -.205, 0), (rad(90), 0, 0), bev=0); [box((.5, .02, .06), mat('ff8a3a', .5, emit=.8), None, (0, -.235, z), bev=.01) for z in (-.3, 0, .3)]
    [tube([(1.16*cs(a), -.02, 1.16*sn(a)), (1.18*cs(a), -.30, 1.18*sn(a)), (1.18*cs(a+.5), -.30, 1.18*sn(a+.5)), (1.16*cs(a+.5), -.02, 1.16*sn(a+.5))], .045, Y_) for a in (.55, 2.1, 3.7, 5.2)]
@M('anklagebank', (3.0, 1.9, 0, 0), 5, anim='still', px=820)
def _(J): H_ = _c('8a5230', .45, .4, bump=.25, bscale=6); D_ = _c('6a3c22', .5, .4); box((2.6, .5, 1.05), H_, None, (0, 0, -.30), bev=.05); [box((.68, .06, .72), D_, None, (-.84+.84*i, -.25, -.32), bev=.04) for i in range(3)]; [box((.54, .05, .58), H_, None, (-.84+.84*i, -.28, -.32), bev=.05) for i in range(3)]; box((2.8, .62, .14), D_, None, (0, 0, .27), bev=.05); box((2.8, .6, .12), D_, None, (0, 0, -.84), bev=.04); [cyl(.05, .5, _c('d8a531', .25, .6, metal=.7), None, (x, -.10, .55), bev=.01) for x in (-1.3, 1.3)]; [sph(.09, _c('d8a531', .25, .6, metal=.7), None, (x, -.10, .82)) for x in (-1.3, 1.3)]
# ------------------------------------------------ Nachgebaut nach der Bildpruefung (23.12.2026)
@M('astronaut_leine_nass', (4.1, 2.7, 0, 0), 0, anim='still_an', px=1000, frames=60, step=2)
def _(J):     # wie astronaut_leine, aber mit Wasser im Helm (Augen zugekniffen) und beiden Haenden auf einer Seilhoehe; schreibt die Lage der Haende nach /tmp/leine_hand.json
    an, T_ = _whfig(); b = T_['b']; EY = T_['EY']; e = b.parent; k_ = empty(None); b.parent = k_; w_, setze = _whwasser(T_['H']); L_ = {}
    def f(u):
        an(.1); w = 2*math.pi*u; b.location = (0, 0, 0); b.rotation_euler = (0, 0, rad(38)); T_['H'].rotation_euler = (rad(-8+3*sn(w)), rad(-26), rad(-8)); k_.rotation_euler = (0, rad(76+2*sn(w)), 0); k_.location = (-.10, 0, .02*sn(2*w)-.05)
        p = sn(w); h1, h2 = (.50, -.66, .20-.17*p), (.58, -.46, .70+.17*p); T_['arms'](((-.33, 0, .22), (-.20, -.56, .06), h1), ((.33, 0, .22), (.62, -.24, .36), h2)); setze(163, .085, w*2)
        for i, sd in enumerate((-1, 1)): g = .10*sn(w*2+i*math.pi); setp(T_['LG'][i], [(sd*.17, 0, -.5), (sd*.18, -.03-g, -.75), (sd*.18, .10+g, -.98)]); T_['FT'][i].location = (sd*.19, .05+g, -1.05); T_['FT'][i].rotation_euler = (rad(28), 0, 0)
        for x in EY: x.scale = (1.15, 1, .16)
        T_['MO'].scale = (1.1, .4, .75+.25*sn(3*w)); T_['smile'].hide_render = True; bpy.context.view_layer.update(); m = b.matrix_world; L_[round(u*60)] = [[round(c, 3) for c in (m @ Vector(h))] for h in (h1, h2)]; __import__('json').dump(L_, open('/tmp/leine_hand.json', 'w'))
    return f
@M('siebtrommel', (2.5, 3.0, 0, 0), 14, anim='still', px=1200)
def _(J):     # Trommel des Wasserabscheiders: viele winzige Loecher (Radius .30: 6, .56: 12, .82: 18; Groesse 1: 400 px pro Einheit), kein Zeiger
    M_ = mat('c3cadb', .22, metal=.7, coat=.5); D_ = mat('0b0e18', .7); G_ = mat('8087a0', .3, metal=.6, coat=.4); cyl(1.12, .9, G_, None, (0, .42, 0), (rad(90), 0, 0), bev=.06); [torus(1.12, .035, mat('3f6fd8', .3, coat=.8), None, (0, y, 0), (rad(90), 0, 0)) for y in (.0, .42)]; cyl(1.02, .16, M_, None, (0, -.08, 0), (rad(90), 0, 0), bev=.05)
    for r, n in ((.30, 6), (.56, 12), (.82, 18)):
        for i in range(n): a = 2*math.pi*i/n+.2*r; cyl(.052, .03, D_, None, (r*cs(a), -.155, r*sn(a)), (rad(90), 0, 0), bev=0); torus(.056, .013, mat('eef1f8', .2, metal=.8), None, (r*cs(a), -.162, r*sn(a)), (rad(90), 0, 0))
    sph(.12, mat('3f6fd8', .3, coat=.8), None, (0, -.16, 0), (1, .5, 1))
@M('petflasche_offen', (1.3, 3.5, 0, .0), 0, anim='still_an', px=940, frames=40, step=2)
def _(J): an = REG['petflasche'][0](J); [bpy.data.objects.remove(o, do_unlink=True) for o in list(bpy.data.objects) if o.type == 'MESH' and abs(o.location.z-1.42) < .01 and abs(o.location.x) < .01]; return an
@M('flaschendeckel', (.62, .42, 0, 0), 0, anim='still', px=170)
def _(J): cyl(.22, .24, mat('3f6fd8', .35, coat=.8), None, (0, 0, 0), bev=.03); [box((.02, .02, .18), mat('2f55b8', .4), None, (.22*cs(a), .22*sn(a), 0), (0, 0, a), bev=.005) for a in [i*math.pi/8 for i in range(16)]]
