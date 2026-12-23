"""Heissester Planet (23.12.2026, Short heissester-planet-3d): Bratpfanne schmilzt, alte Gluehbirne mit Wolframdraht, Keramikblock schmilzt,
Atome mit Gesicht (H, O), Schlauchspritze, Sauna (innen), halbe Pfanne (pfanne_rest). (Eiffelturm: p_apollo12.py)"""
def _qglut(ms):
    """Leuchtstoffe: g(k) faerbt von kalt (0) ueber rot und orange nach gelbweiss (1)"""
    S0 = [m.node_tree.nodes['Principled BSDF'].inputs for m in ms]; c0 = [tuple(i['Base Color'].default_value) for i in S0]; st = [(0, None, 0), (.25, 'a01400', .30), (.55, 'f03c04', .42), (.8, 'ff8410', .50), (1, 'ffb428', .58)]
    def g(k):
        for i, c in zip(S0, c0):
            for (a, ca, ea), (b, cb, eb) in zip(st, st[1:]):
                if k <= b: q = (k-a)/(b-a); A_ = c if ca is None else srgb(ca); B_ = srgb(cb); col = tuple(x+(y-x)*q for x, y in zip(tuple(A_)[:3], tuple(B_)[:3]))+(1,); i['Base Color'].default_value = col; i['Emission Color'].default_value = col; i['Emission Strength'].default_value = ea+(eb-ea)*q; break
    return g
def _qschmelz(z0, H0, P_, breit=1.5, r1=1.3, tief=.9, puffer=.2):
    """alle Netze sacken zu einer Pfuetze zusammen: f(m), m = 0..1"""
    import numpy as np; B = _vnbacken(); pf = sph(1, P_, None, (0, 0, z0), seg=64); pco = np.array([v.co[:] for v in pf.data.vertices]); w = np.arctan2(pco[:, 1], pco[:, 0]); rand = 1+.13*np.sin(3*w+.6)+.08*np.sin(5*w)
    def f(m):
        for q, co in B:
            h = np.clip((co[:, 2]-z0)/H0, 0, 1.2); c = co.copy(); sack = 1-.985*m**1.2*(1-.10*h); br = 1+m*(breit-1)*(1-h)**2; zieh = m*(1-m)*4
            c[:, 0] = co[:, 0]*(br*(1-.55*m*m)+.10*zieh*np.sin(h*7))+.05*zieh*np.sin(h*9+co[:, 1]*3); c[:, 1] = co[:, 1]*(1-.45*m*m); c[:, 2] = z0+(co[:, 2]-z0)*sack-.16*zieh*h*np.abs(np.sin(co[:, 0]*5.5+1)); _vnsetz(q, c)
        r = .02+r1*max(0, m-.06); c = pco.copy(); c[:, 0] *= r*rand; c[:, 1] *= r*rand*tief; c[:, 2] *= .001+.10*min(1, m*3); _vnsetz(pf, c)
    return f
_qm = lambda u, a=.30, b=.95: (lambda x: x*x*(3-2*x))(min(1, max(0, (u-a)/(b-a))))
def _qpfanne(ms, stiel=True):
    A, I, H_ = ms; e = empty(None, (-.55, 0, -.45)); lathe([(0, -.16), (.98, -.16), (1.06, -.10), (1.24, .20), (1.27, .24), (1.21, .26), (1.17, .22), (1.0, -.06), (.96, -.08), (0, -.08)], A, e, sy=1, n=96); cyl(.94, .02, I, e, (0, 0, -.075), bev=0)
    if stiel: tube([(1.18, 0, .16), (1.55, 0, .27), (2.35, 0, .42), (2.72, 0, .46)], .105, A, e); torus(.13, .055, A, e, (2.88, 0, .48), (rad(78), 0, 0)); tube([(1.75, 0, .305), (2.55, 0, .445)], .150, H_, e)
    outline([(-.16, -.02), (.16, -.02), (.09, -.18), (-.09, -.18)], .10, A, e, (0, -1.19, .24), .02, (rad(20), 0, 0)); return e
@M('pfanne', (4.7, 2.7, .30, -.10), 26, anim='still_an', px=900, frames=39)
def _(J):     # Gusseisen-Pfanne: Bild 0 kalt, 12 rotgluehend, 38 leuchtende Pfuetze
    A = mat('4b5268', .34, metal=.35, coat=.7, bump=.05, bscale=60); I = mat('343a4c', .30, metal=.3, coat=.8); H_ = mat('4b5268', .4, metal=.2, coat=.5); L_ = mat('5a6078', .15, coat=1); _qpfanne((A, I, H_)); g = _qglut((A, I, H_, L_)); f = _qschmelz(-.63, .9, L_, 1.25, 1.55, .8)
    def an(u): g(min(1, u/.62)); f(_qm(u, .34, .97))
    return an
@M('pfanne_ei', (4.7, 2.7, .30, -.10), 30, anim='sway', amp=7, px=900)
def _(J):     # Pfanne mit Spiegelei und lachendem Gesicht im Ei
    A = mat('4b5268', .34, metal=.35, coat=.7, bump=.05, bscale=60); I = mat('343a4c', .30, metal=.3, coat=.8); H_ = _c('c8703a', .4, .7, bump=.1); e = _qpfanne((A, I, H_)); W_ = _c('fffdf6', .25, .9); K = _c('2b1a12', .2, 1)
    sph(1, W_, e, (-.05, .02, -.04), (.72, .66, .06), seg=64); sph(.34, W_, e, (.42, -.32, -.04), (1, 1, .16)); sph(.30, W_, e, (-.50, .34, -.04), (1, 1, .18)); sph(.32, _c('ffb21e', .12, 1, emit=.12), e, (-.02, .02, .02), (1, 1, .55))
    [sph(.045, K, e, (-.02+s*.11, -.10, .175), (1, 1, .7)) for s in (-1, 1)]; tube([(-.10, -.20, .135), (-.02, -.245, .110), (.06, -.20, .135)], .018, K, e)
@M('pfanne_rest', (4.1, 3.3, .70, -.35), 24, anim='still_an', px=820, frames=24)
def _(J):     # halbe Pfanne: links weggeschmolzen, gluehender, tropfender Rand
    import bmesh; A = mat('4b5268', .34, metal=.35, coat=.7, bump=.05, bscale=60); I = mat('343a4c', .30, metal=.3, coat=.8); H_ = _c('c8703a', .4, .7, bump=.1); G_ = mat('ffa21e', .25, coat=.6, emit=.55); R_ = mat('e23a06', .3, coat=.5, emit=.35); _qpfanne((A, I, H_)); xs = -.50
    for q, co in _vnbacken():
        bm = bmesh.new(); bm.from_mesh(q.data); bmesh.ops.bisect_plane(bm, geom=bm.verts[:]+bm.edges[:]+bm.faces[:], plane_co=(xs, 0, 0), plane_no=(-1, .12, .15), clear_outer=True); bm.to_mesh(q.data); bm.free()
    z = lambda y: -.53+.32*max(0, (abs(y)-.92)/.30); ys = [-1.27+.195*i for i in range(14)]; o = tube([(xs+.05*sn(y*7), y, z(y)) for y in ys], .10, G_); [setattr(b, 'radius', 1+.45*sn(i*2.3)) for i, b in enumerate(o.data.splines[0].bezier_points)]; o = tube([(xs+.13+.04*sn(y*9), y, z(y)+.02) for y in ys], .085, R_)
    D_ = [(sph(.105, G_, None, (0, 0, -9)), y, k) for y, k in ((-1.05, 0), (-.62, .36), (-.2, .7))]; [tube([(xs, y, -.55), (xs-.02, y-.01, -.78), (xs-.01, y, -1.0+.12*i)], .055, G_) for i, y in enumerate((-1.05, -.62, -.2))]
    def an(u):
        for i, (o, y, k) in enumerate(D_): q = (u+k) % 1; o.location = (xs-.01, y, -.98+.12*i-1.0*q*q); r = min(1, q*6)*min(1, (1-q)*5); o.scale = (r, r, r*(1.15+.4*q))
    return an
def _qbirne():
    """Edison-Birne; gibt Drahtstoff, Drahtteile und Glasstoff zurueck"""
    G_ = mat('ffeccc', .03, coat=1, alpha=.13, emit=.10); M_ = _c('d6a24a', .22, .8, metal=.6); D = _c('2b2f45', .3, .8); W_ = mat('6d7488', .3, metal=.5, coat=.6); S_ = _c('aeb6c8', .3, .6, metal=.5)
    lathe([(0, 1.72), (.10, 1.66), (.34, 1.56), (.68, 1.28), (.88, .88), (.92, .50), (.82, .10), (.60, -.32), (.42, -.70), (.38, -.86)], G_, None, sy=1, n=96); lathe([(.38, -.80), (.44, -.84), (.44, -1.50), (.30, -1.62), (0, -1.62)], M_, None, sy=1); [torus(.445, .045, M_, None, (0, 0, -.94-.13*i), (rad(4), 0, 0)) for i in range(5)]; cone(.26, .10, .16, D, None, (0, 0, -1.70), (math.pi, 0, 0))
    lathe([(0, .10), (.09, .08), (.10, -.10), (.13, -.60), (.24, -.86), (0, -.86)], mat('d8ecff', .05, coat=1, alpha=.40, emit=.15), None, sy=1); [tube([(s*.05, 0, -.1), (s*.10, 0, .10), (s*.46, 0, .42)], .018, S_) for s in (-1, 1)]; tube([(0, 0, .05), (0, 0, .92)], .014, S_)
    n = 90; x = lambda i: -.46+.92*i/n; z = lambda i: .42+.62*sn(math.pi*i/n)**.8; seg = []
    for a, b in ((0, 45), (45, 90)): seg.append(tube([(x(i)+.03*cs(i*1.35), -.02+.045*sn(i*1.35), z(i)+.02*sn(i*1.35)) for i in range(a, b+1)], .019, W_))
    o = tube([(-.62, -.62, .30), (-.70, -.58, .62), (-.60, -.60, .98)], .03, mat('ffffff', .2, coat=1, alpha=.75, emit=1.0)); return W_, seg, G_
@M('birne_alt', (2.9, 4.0, 0, 0), 5, anim='still_an', px=840, frames=39)
def _(J):     # Bild 0 kalt, 12 glueht gelb, 24 weiss, danach reisst der Wolframdraht und tropft, 38 = kaputt
    W_, seg, _g = _qbirne(); g = _qglut((W_,)); P0 = [[tuple(p.co) for p in s.data.splines[0].bezier_points] for s in seg]; T_ = [sph(.055, W_, None, (0, 0, -9)) for _ in range(5)]
    def an(u):
        g(min(1, u/.5)); k = min(1, max(0, (u-.60)/.34))
        for s, pts, vz in zip(seg, P0, (-1, 1)):
            q = []
            for i, (x, y, z) in enumerate(pts): d = (i/(len(pts)-1) if vz < 0 else 1-i/(len(pts)-1)); f = k*k*(d**1.5); q.append((x+vz*.16*f, y-.05*f, z-.75*f*(.6+.4*sn(3*d))))
            setp(s, q)
        for i, o in enumerate(T_): f = k*1.5-.18*i; o.location = (-.12+.06*i, -.05, .98-1.75*max(0, f)**2) if 0 < f < .98 else (0, 0, -9); o.scale = (1, 1, 1.35)
    return an
@M('keramik', (3.9, 3.0, 0, -.17), 14, anim='still_an', px=860, frames=39)
def _(J):     # Hochleistungs-Keramik aus dem Labor: Sechseck-Block; Bild 0 kalt, 38 Pfuetze
    A = mat('5b6484', .30, metal=.15, coat=.8, bump=.12, bscale=30); D = mat('3c4360', .35, metal=.1, coat=.6); R_ = mat('8b97c0', .25, metal=.2, coat=.9); L_ = mat('5b6484', .15, coat=1); hx = lambda r: [(r*cs(math.pi/6+i*math.pi/3), r*sn(math.pi/6+i*math.pi/3)) for i in range(6)]
    e = empty(None, (0, 0, .02)); e.rotation_euler = (0, 0, rad(-12))
    for x, z in ((0, 0), (-.86, 0), (.86, 0), (-.43, .745), (.43, .745), (-.43, -.745), (.43, -.745)): outline(hx(.47), .80, A, e, (x, 0, z), .05); outline(hx(.30), .84, D, e, (x, 0, z), .03); outline(hx(.13), .90, R_, e, (x, 0, z), .03)
    g = _qglut((A, D, R_, L_)); f = _qschmelz(-1.22, 2.5, L_, 1.45, 1.55, .75)
    def an(u): g(min(1, u/.66)); f(_qm(u, .38, .97))
    return an
def _qgesicht(r, z=0, mund='shock'):
    W_ = _c('ffffff', .2, .8); K = _c('1d1420', .1, 1)
    for s in (-1, 1): sph(r*.24, W_, None, (s*r*.34, -r*.86, z+r*.20), (1, .5, 1.15)); sph(r*.12, K, None, (s*r*.33, -r*.985, z+r*.20), (1, .5, 1.1)); sph(r*.035, W_, None, (s*r*.33-r*.04, -r*1.04, z+r*.25)); tube([(s*r*.16, -r*.86, z+r*(.62 if mund == 'shock' else .54)), (s*r*.34, -r*.80, z+r*(.60 if mund == 'shock' else .61)), (s*r*.52, -r*.74, z+r*(.48 if mund == 'shock' else .55))], r*.035, K)
    if mund == 'shock': sph(r*.17, _c('7a1524', .3, .8), None, (0, -r*.93, z-r*.30), (.85, .4, 1.2))
    else: tube([(-r*.22, -r*.93, z-r*.22), (0, -r*.96, z-r*.36), (r*.22, -r*.93, z-r*.22)], r*.045, K)
for _qn, _qc, _qr in (('o', 'ff4238', 1.0), ('h', 'dfeaff', .68)):
    for _qa in ('froh', 'shock'):
        M(f'atom_{_qn}_{_qa}', (2*_qr+.3, 2*_qr+.3, 0, 0), 2, amp=10, px=460)(lambda J, c=_qc, r=_qr, a=_qa: (sph(r, _c(c, .16, 1), None, seg=80), _qgesicht(r, 0, a), None)[2])
@M('spritze', (3.2, 1.6, 0, 0), 6, anim='still', px=700, yaw=6)
def _(J):     # Feuerwehr-Strahlrohr, Muendung rechts, Schlauch links
    R_ = _c('e8303a', .25, 1); G = _c('e2b23c', .2, .9, metal=.6); H_ = _c('e9dfc8', .7, .1, bump=.4, bscale=30); D = _c('2b2f45', .35, .7); q = (0, rad(90), 0); cone(.30, .16, 1.0, G, None, (.95, 0, 0), q); torus(.17, .05, D, None, (1.46, 0, 0), q); cyl(.32, .34, R_, None, (.32, 0, 0), q, bev=.06); [torus(.33, .03, G, None, (x, 0, 0), q) for x in (.18, .46)]; cyl(.25, .42, D, None, (-.02, 0, 0), q, bev=.04); tube([(-.2, 0, 0), (-.7, 0, -.04), (-1.2, 0, -.28), (-1.75, 0, -.62)], .22, H_); tube([(.32, 0, .30), (.24, 0, .60), (.02, 0, .66)], .07, R_)
@M('sauna', (5.6, 4.6, 0, .05), 6, anim='still', px=1500)
def _(J):     # Sauna von innen: Holzwaende, zwei Baenke, Ofen mit Steinen, Lampe; Oxi davor zeichnen
    from random import Random; R_ = Random(3); H1 = [_c(c, .55, .25, bump=.10, bscale=9) for c in ('d99a58', 'cf8c4c', 'e2a868')]; H2 = _c('b8743a', .5, .3, bump=.1); D = _c('3a3f55', .4, .5); St = [_c(c, .9, .05, bump=.4, bscale=8) for c in ('8d8a92', '75727c', 'a5a0a6')]
    for i in range(18): box((6.4, .10, .33), H1[i % 3], None, (0, 1.6, -2.7+.335*i), bev=.03)
    box((6.4, 3.2, .12), H2, None, (0, .2, -2.30), bev=.02)
    for z, y in ((-.62, 1.05), (-1.45, .35)):
        for k in range(4): box((4.6 if z > -1 else 4.6, .22, .10), H1[(k+1) % 3], None, (-.75, y-.36+.25*k, z), bev=.03)
        [box((.14, .8, .9), H2, None, (x, y, z-.48), bev=.03) for x in (-2.9, -.8, 1.35)]
    e = empty(None, (2.05, .25, -1.55)); box((1.05, .85, 1.25), D, e, (0, 0, 0), bev=.06); box((.62, .05, .50), mat('ff8a20', .3, coat=.6, emit=1.4), e, (0, -.43, -.12), bev=.04); [box((.66, .06, .035), D, e, (0, -.455, z), bev=.01) for z in (-.24, -.12, 0)]; [sph(R_.uniform(.13, .20), St[i % 3], e, (R_.uniform(-.42, .42), R_.uniform(-.34, .30), .68+R_.uniform(0, .20)), (1.2, 1, .85)) for i in range(30)]; cyl(.10, 2.6, D, e, (.2, .3, 1.9))
    lathe([(0, -.20), (.24, -.20), (.30, .20), (.27, .20), (.22, -.14), (0, -.14)], H1[0], None, (1.12, -.45, -2.02), sy=1); torus(.30, .02, D, None, (1.12, -.45, -1.90)); tube([(1.12, -.45, -1.95), (1.30, -.5, -1.35)], .035, H2)
    box((.50, .22, .62), mat('ffd890', .5, coat=.2, emit=1.0), None, (-2.15, 1.40, 1.35), bev=.05); [box((.54, .26, .035), H2, None, (-2.15, 1.38, 1.12+.155*i), bev=.01) for i in range(4)]
