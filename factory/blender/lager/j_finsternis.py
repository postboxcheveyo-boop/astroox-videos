"""Sonnenfinsternis (22.12.2026, Short finsternis2027-3d): Finsternis-Brille, Sonnenbrille, Abreisskalender, spanisches Kuestendorf (Tag/Nacht), aegyptischer Tempel (Tag/Nacht), Palme, Kamel, Laubdach, Parkbank, Schweizer Fahne, Figuren mit Finsternis-Brille"""
def _fbrille(par=None, loc=(0, 0, 0), k=1., buegel=True):     # Kartonbrille mit Spezialfolie, Breite rund 2.7
    e = empty(par, loc); e.scale = (k,)*3; O_ = _c('ff8a1e', .55, .35, bump=.08, bscale=30); G_ = _c('ffd23e', .5, .4); F_ = mat('17131f', .06, metal=.35, coat=1); K_ = _c('fff6e2', .6, .1)
    P_ = [(-1.32, .46), (1.32, .46), (1.36, .30), (1.36, -.16), (1.16, -.50), (.48, -.54), (.22, -.34), (.12, -.06), (-.12, -.06), (-.22, -.34), (-.48, -.54), (-1.16, -.50), (-1.36, -.16), (-1.36, .30)]
    outline(P_, .10, O_, e, (0, 0, 0), .035); outline([(x*1.03, z*1.05) for x, z in P_], .05, K_, e, (0, .06, 0), .02)
    for s in (-1, 1):
        L = [(x+s*.72, z) for x, z in rrect(.88, .56, .20)]; outline(L, .05, G_, e, (0, -.045, -.03), .02); outline([(x+s*.72, z) for x, z in rrect(.76, .44, .15)], .05, F_, e, (0, -.075, -.03), .015)
        if buegel: outline([(0, .14), (1.25, .10), (1.62, -.24), (1.46, -.34), (1.16, -.08), (0, -.10)], .035, O_, e, (s*1.33, .02, .14), .012, (0, 0, rad(90)))
    sun = [(.105*(1 if i % 2 == 0 else .62)*sn(i*math.pi/8), .105*(1 if i % 2 == 0 else .62)*cs(i*math.pi/8)) for i in range(16)]; outline(sun, .03, G_, e, (0, -.065, .24), .008); return e
@M('finsternisbrille', (3.1, 1.75, 0, -.02), 5, amp=20, px=760)
def _(J): _fbrille()
@M('finsternisbrille_front', (2.95, 1.25, 0, -.03), 0, anim='still', px=640)
def _(J): _fbrille(buegel=False)
@M('sonnenbrille', (3.1, 1.75, 0, -.02), 5, amp=20, px=760)
def _(J):     # gewoehnliche Sonnenbrille, reicht nicht
    K_ = _c('e8357a', .2, 1); G_ = mat('5a4a86', .05, metal=.2, coat=1); tube([(-.26, -.02, .16), (0, -.03, .25), (.26, -.02, .16)], .07, K_)
    for s in (-1, 1): torus(.50, .085, K_, None, (s*.74, 0, 0), (rad(90), 0, 0), (1.12, .92, 1)); cyl(.49, .05, G_, None, (s*.74, 0, 0), (rad(90), 0, 0), bev=.01).scale = (1.12, .92, 1); tube([(s*1.28, 0, .18), (s*1.36, .3, .18), (s*1.34, 1.1, .14), (s*1.30, 1.5, -.15)], .055, K_)
@M('abreisskalender', (2.5, 3.1, 0, .08), 0, anim='still', px=1000)
def _(J):     # leere Seite: Schrift kommt in der Szenen-Datei darauf. Seite 1.98 x 2.05, Mitte z = -.30; roter Kopf Mitte z = 1.02
    H_ = _c('8a5230', .6, .25, bump=.3, bscale=9); W_ = _c('fffaf0', .75, .05); R_ = _c('e8353f', .35, .6); S_ = _c('c9cedb', .2, metal=.8)
    outline(rrect(2.3, 2.86, .12), .14, H_, None, (0, .22, -.0), .04); [box((1.98+.012*i, .035, 2.06+.012*i), W_, None, (.006*i, .10-.032*(5-i)+.0, -.30-.010*i), bev=.008) for i in range(6)]; box((2.10, .34, .58), R_, None, (0, .0, 1.02), bev=.07)
    [(cyl(.075, .06, S_, None, (x, -.19, 1.02), (rad(90), 0, 0), bev=.02)) for x in (-.84, .84)]; torus(.12, .035, S_, None, (0, .2, 1.50), (rad(90), 0, 0))
@M('kalenderblatt', (2.2, 2.3, 0, 0), 0, anim='still', px=520)
def _(J):     # abgerissenes, gewelltes Blatt
    n, m = 24, 24; v = [((i/n-.5)*1.96, -.16*sn(3.0*i/n+1.2*j/m)-.10*cs(4*j/m), (j/m-.5)*2.03+(.03*sn(i*2.7) if j == m else 0)) for j in range(m+1) for i in range(n+1)]; f = [(j*(n+1)+i, j*(n+1)+i+1, (j+1)*(n+1)+i+1, (j+1)*(n+1)+i) for j in range(m) for i in range(n)]
    me = bpy.data.meshes.new('kb'); me.from_pydata(v, [], f); o = bpy.data.objects.new('kb', me); C.objects.link(o); fin(o, _c('fffaf0', .75, .05)); q = o.modifiers.new('s', 'SOLIDIFY'); q.thickness = .02
def _palme(par, loc, h=1.5, k=1., neig=.25, seed=1):
    e = empty(par, loc); e.scale = (k,)*3; S_ = _c('a8743f', .8, .05, bump=.4, bscale=10); G_ = _c('3fa84f', .55, .25); G2 = _c('2f8f48', .55, .25); P_ = [(neig*(q/7)**2, 0, h*q/7) for q in range(8)]; tube(P_, .085, S_, e); [torus(.092, .018, _c('8a5a30', .8), e, p) for p in P_[1:-1]]; x, _y, z = P_[-1]; rr = _rnd.Random(seed)
    for i in range(11):      # Wedel: gebogenes Blatt mit gezacktem Rand
        a = 2*math.pi*i/11+rr.uniform(-.15, .15); L = rr.uniform(.82, 1.02); n = 16; V_ = []; F2 = []
        for j in range(n+1):
            u = j/n; r_ = L*(u-.12*u*u*u); h_ = z+.42*sn(math.pi*min(1, u*.92))*.72-.46*u*u; b = .235*(sn(math.pi*min(1, .08+u*.95))**.75)*(1 if j % 2 == 0 else .62)+.004
            for s in (-1, 0, 1): V_.append((x+cs(a)*r_-sn(a)*s*b+cs(a)*abs(s)*.05, sn(a)*r_+cs(a)*s*b+sn(a)*abs(s)*.05, h_-abs(s)*b*.55))
        for j in range(n): F2 += [(3*j, 3*j+1, 3*j+4, 3*j+3), (3*j+1, 3*j+2, 3*j+5, 3*j+4)]
        me = bpy.data.meshes.new('w'); me.from_pydata(V_, [], F2); o = bpy.data.objects.new('w', me); C.objects.link(o); fin(o, G_ if i % 2 else G2, e, smooth=False); q = o.modifiers.new('s', 'SOLIDIFY'); q.thickness = .022
    [sph(.085, _c('7a4a26', .5, .3), e, (x+.10*cs(b), .10*sn(b), z-.05)) for b in (3.9, 4.9, 5.8)]
def _kueste(nacht):
    S_ = _c('f0d09a', .9, .03, bump=.3, bscale=9); M_ = _c('1f8fd8', .08, 1, bump=.35, bscale=5); W_ = _c('fbf7ee', .75, .08, bump=.12, bscale=12); T_ = _c('d8643a', .6, .2, bump=.5, bscale=16); D_ = _c('2f7fc8', .4, .5); F_ = mat('ff9f2e', .3, emit=1.5) if nacht else _c('4a7fa8', .1, 1); E_ = _c('9a7a5a', .9, .03, bump=.6, bscale=5)
    o = _noisy(sph(1, E_, None, (0, .1, -.62), (2.55, 1.15, .55), seg=96), .10, 1.3, 4); o = _noisy(sph(1, S_, None, (.0, .0, -.42), (2.50, 1.12, .34), seg=96), .05, 1.8, 7); o = cyl(1.0, .10, M_, None, (0, -.28, -.52), bev=.03, v=96); o.scale = (2.95, 1.30, 1); torus(1.0, .02, _c('ffffff', .5), None, (0, -.02, -.44), scale=(2.44, 1.07, 1))
    def haus(x, y, w, h, z=-.18, flach=False, tur=True):
        box((w, .52, h), W_, None, (x, y, z+h/2), bev=.035)
        if flach: box((w+.07, .58, .07), W_, None, (x, y, z+h+.03), bev=.02)
        else: outline([(-w/2-.09, 0), (w/2+.09, 0), (0, .26)], .60, T_, None, (x, y, z+h-.01), .03)
        if tur: outline([(-.075, 0), (.075, 0), (.075, .22), (0, .31), (-.075, .22)], .04, D_, None, (x-w*.22, y-.265, z+.03), .012)
        n = max(1, int(w/.30)); [box((.12, .04, .15), F_, None, (x-w/2+w*(i+.5)/n+(.03 if n > 1 else .10), y-.265, z+h*r_), bev=.015) for i in range(n) for r_ in ((.72,) if h < .75 else (.80, .46)) if not (tur and r_ < .6 and i == 0)]
    haus(-1.30, .16, .62, .62); haus(-.62, .30, .70, .98, flach=True); haus(.08, .14, .66, .66); haus(.62, .42, .60, .98); haus(-.95, .62, .60, 1.25, flach=True, tur=False); haus(.02, .72, .56, 1.34, tur=False)
    box((.34, .34, 1.75), W_, None, (-.28, .62, .70), bev=.02); [outline([(-.07, 0), (.07, 0), (.07, .18), (0, .26), (-.07, .18)], .03, F_ if nacht else _c('3a3346'), None, (-.28, .44, z), .01) for z in (1.20,)]; cone(.27, 0, .34, T_, None, (-.28, .62, 1.74))
    cone(.21, .14, 1.35, _c('ffffff', .5, .4), None, (1.52, .10, .50)); [cone(.205-.05*i/2, .19-.05*i/2, .20, _c('e8353f', .5, .4), None, (1.52, .10, .22+.45*i)) for i in range(3)]; cyl(.19, .05, _c('2b2f45'), None, (1.52, .10, 1.20)); cyl(.11, .20, mat('ffd23e', .2, emit=2.2 if nacht else .3), None, (1.52, .10, 1.32)); cone(.17, .02, .17, _c('e8353f', .5, .4), None, (1.52, .10, 1.50))
    _palme(None, (-1.86, .02, -.22), 1.25, .85, -.22, 2); _palme(None, (1.05, -.28, -.18), .95, .72, .16, 5)
    [(outline([(-.26, .08), (.26, .08), (.17, -.07), (-.17, -.07)], .20, _c(c), None, (x, -1.05, -.40), .02), outline([(0, 0), (.24, 0), (0, .46)], .02, _c('fffaf0', .6), None, (x-.02, -1.05, -.28), .008)) for x, c in ((-.85, 'e8353f'), (.35, 'ff9a2a'))]
@M('kuestendorf', (6.2, 3.6, 0, .45), 12, anim='still', px=1240)
def _(J): _kueste(0)
@M('kuestendorf_nacht', (6.2, 3.6, 0, .45), 12, anim='still', px=1240)
def _(J): _kueste(1)
def _tempel(nacht):     # Pylon mit Tor, Obelisk, Sitzfiguren, Palmen; Vorbild Luxor, vereinfacht
    S_ = _c('e2b877', .85, .04, bump=.35, bscale=8); D_ = _c('c4935a', .85, .04, bump=.35, bscale=8); B_ = _c('f0c98a', .9, .03, bump=.35, bscale=5); K_ = _c('3a2a26', .8); L_ = mat('ff8a2a', .4, emit=1.3) if nacht else K_; R_ = _c('b8543a', .7); BL = _c('2f7fa8', .6)
    _noisy(sph(1, B_, None, (0, .1, -1.32), (2.75, 1.3, .30), seg=96), .06, 1.5, 3); _noisy(sph(1, D_, None, (0, .15, -1.50), (2.45, 1.1, .50), seg=96), .10, 1.3, 9)
    for s in (-1, 1):
        o = cone(1, 1, 1.9, S_, None, (0, 0, 0)); bpy.data.objects.remove(o); outline([(-.62, 0), (.62, 0), (.52, 1.92), (-.52, 1.92)], .52, S_, None, (s*.98, .25, -1.10), .03); box((1.18, .62, .10), D_, None, (s*.98, .25, .86), bev=.03); box((1.28, .70, .09), S_, None, (s*.98, .25, .96), bev=.03)
        [box((.075, .03, .62), D_, None, (s*.98+x, -.03, .02), bev=.01) for x in (-.24, .24)]; [box((.80-.05*i, .025, .035), D_, None, (s*.98, -.03, .48+.09*i), bev=.005) for i in range(3)]; sph(.12, R_, None, (s*.98, -.02, .20), (1, .25, 1)); [outline([(0, .05), (s_*.38, .10), (s_*.34, -.02), (0, -.05)][::s_], .03, BL, None, (s*.98+s_*.10, -.02, .20), .008) for s_ in (1, -1)]
        box((.36, .40, .34), D_, None, (s*.56, -.42, -.95), bev=.03); box((.30, .24, .44), S_, None, (s*.56, -.34, -.60), bev=.06); sph(.13, S_, None, (s*.56, -.38, -.28)); outline([(-.17, -.16), (.17, -.16), (.11, .12), (0, .17), (-.11, .12)], .16, BL, None, (s*.56, -.29, -.27), .03); [box((.10, .34, .10), S_, None, (s*.56+x, -.52, -.72), bev=.03) for x in (-.08, .08)]; [tube([(s*(.98+x), -.12, .0), (s*(.98+x), -.12, 1.55)], .022, D_) for x in (-.40, .40)]; [outline([(0, 0), (.24, -.05), (0, -.12)], .02, _c(c), None, (s*.98+x, -.12, 1.53), .005) for x, c in ((-.40, 'e8453f'), (.40, '35a4ff'))]
    box((.74, .44, 1.36), D_, None, (0, .30, -.42), bev=.02); box((.44, .50, 1.10), L_, None, (0, .27, -.55), bev=.01); box((.84, .54, .12), S_, None, (0, .27, .30), bev=.03); sph(.09, R_, None, (0, -.01, .30), (1, .3, 1))
    q = _c('e0a07a', .55, .2, bump=.2); o = cone(.17, .105, 1.75, q, None, (-1.92, -.38, -.22)); o.data.materials.clear(); bpy.data.objects.remove(o); outline([(-.16, 0), (.16, 0), (.10, 1.72), (0, 1.94), (-.10, 1.72)], .26, q, None, (-1.90, -.38, -1.08), .015); box((.46, .46, .14), D_, None, (-1.90, -.38, -1.08), bev=.03); [box((.07, .02, .09), D_, None, (-1.90, -.515, -.80+.18*i), bev=.005) for i in range(8)]
    _palme(None, (1.98, -.15, -1.12), 1.45, .95, .20, 3); _palme(None, (2.32, .25, -1.14), 1.05, .8, .15, 8)
@M('tempel', (6.5, 4.0, .1, -.10), 9, anim='still', px=1300)
def _(J): _tempel(0)
@M('tempel_nacht', (6.5, 4.0, .1, -.10), 9, anim='still', px=1300)
def _(J): _tempel(1)
def _kamel(brille):
    m_ = _c('d9a45e', .75, .08, bump=.2, bscale=14); d_ = _c('a8743f', .8, .05); K_ = _c('241a22', .1, 1); b = empty(None); sph(1, m_, b, (.12, 0, 0), (.82, .42, .44)); sph(.44, m_, b, (.16, 0, .34), (1.05, .80, 1.05))
    LG = [tube([(x, y, -.15), (x, y, -.55), (x, y, -1.02)], .085, m_, b) for x in (-.42, .66) for y in (-.20, .20)]; [sph(.12, d_, b, (x-.03, y, -1.06), (1.2, 1, .6)) for x in (-.42, .66) for y in (-.20, .20)]; tube([(-.52, 0, .02), (-.92, 0, .02), (-1.06, 0, .40), (-1.04, 0, .82)], .17, m_, b)
    H = empty(b, (-1.10, 0, .98)); sph(.25, m_, H, (0, 0, 0), (1.05, .9, .95)); sph(.20, m_, H, (-.28, 0, -.08), (1.25, .85, .80)); sph(.12, d_, H, (-.46, 0, -.12), (.7, 1.1, .7)); [sph(.075, m_, H, (.10, s*.20, .20), (.6, .6, 1.3), (rad(-s*24), 0, 0)) for s in (-1, 1)]; [sph(.12, d_, H, (.0+.08*i, 0, .24-.02*i)) for i in range(2)]
    [(sph(.062, K_, H, (-.13, s*.205, .06), (1, .5, 1.25)), sph(.02, _c('ffffff', emit=.5), H, (-.145, s*.238, .085))) for s in (-1, 1)]; tube([(-.52, -.10, -.17), (-.40, -.17, -.21), (-.26, -.17, -.19)], .014, K_, H)
    t_ = tube([(.92, 0, .10), (1.08, 0, -.10), (1.10, 0, -.38)], .035, m_, b); sph(.07, d_, b, (1.10, 0, -.42)); outline([(-.42, .10), (.66, .10), (.60, -.44), (-.36, -.44)], .03, _c('d8354a', .8), b, (.12, -.415, .06), .01); [box((1.02-.02*i, .02, .05), _c(c, .8), b, (.12, -.44, -.02-.16*i), bev=.005) for i, c in enumerate(('ffd23e', '35b4c8', 'ffd23e'))]; sph(.46, _c('d8354a', .8), b, (.16, 0, .36), (.80, .86, 1.06)); [torus(.345, .03, _c(c, .8), b, (.16+x, 0, .36), (0, rad(90), 0), (1.35, 1.0, 1)) for x, c in ((-.20, 'ffd23e'), (.20, '35b4c8'))]
    if brille: e = _fbrille(H, (-.21, 0, .07), .30, False); e.rotation_euler = (0, 0, rad(-52)); e.location = (-.20, -.23, .07); tube([(-.05, -.26, .10), (.12, -.24, .11), (.24, -.12, .12)], .02, _c('ff8a1e', .5), H)
    def an(u): w = 2*math.pi*u; H.rotation_euler = (0, rad(5*sn(w)+(12 if brille else 0)), rad(4*sn(2*w))); b.location.z = .012*sn(2*w)
    return an
@M('kamel_brille', (3.3, 2.9, -.18, .12), 5, anim='still_an', px=680)
def _(J): return _kamel(1)
@M('laubdach', (6.0, 2.6, 0, 0), 0, anim='still', px=1300)
def _(J):     # dichtes Laub von oben ins Bild, mit Luecken
    A_ = _c('7a5233', .85, .05, bump=.5, bscale=6); tube([(-3.4, .3, .95), (-1.6, .25, .62), (0, .2, .78), (1.4, .25, .50), (3.4, .3, .86)], .15, A_); [tube([(x, .22, .66), (x+d*.5, .1, .10), (x+d, 0, -.42)], .045, A_) for x, d in ((-2.4, .3), (-1.5, -.3), (-.5, .35), (.5, -.2), (1.4, .4), (2.3, -.3))]
    G_ = [_c(c, .5, .3) for c in ('4fae55', '3f9a4a', '6cc25e', '89d06a', '2f8a45')]; rr = _rnd.Random(7)
    for i in range(420):
        x = rr.uniform(-3.05, 3.05); z = rr.uniform(-.95, 1.35)-.0; u = .5+.5*sn(x*2.3+1)
        if z < -.35-.5*u and rr.random() < .75 or rr.random() < .06: continue
        a = rr.uniform(0, 360); L = rr.uniform(.20, .32); o = outline([(-L, 0), (-L*.5, L*.34), (0, L*.42), (L*.55, L*.28), (L, 0), (L*.55, -L*.28), (0, -L*.42), (-L*.5, -L*.34)], .03, G_[rr.randrange(5)], None, (x, rr.uniform(-.7, .3), z), .012); o.rotation_euler = (rad(90+rr.uniform(-38, 38)), rad(a), rad(rr.uniform(-35, 35)))
@M('parkbank', (3.2, 1.9, 0, 0), 10, anim='still', yaw=-10, px=720)
def _(J): H_ = _c('b5702f', .6, .3, bump=.3, bscale=10); E_ = _c('2b2f45', .4, .5); [box((2.6, .15, .06), H_, None, (0, -.30+.19*i, -.10), bev=.02) for i in range(3)]; [box((2.6, .06, .16), H_, None, (0, .22+.05*i, .20+.22*i), (rad(-10), 0, 0), bev=.02) for i in range(3)]; [(tube([(x, -.36, -.72), (x, -.32, -.16), (x, .18, -.16), (x, .36, .74)], .05, E_), tube([(x, .18, -.16), (x, .30, -.72)], .05, E_), tube([(x, -.32, -.14), (x, -.34, .16), (x, .22, .20)], .04, E_)) for x in (-1.05, 1.05)]
@M('flagge_ch', (2.2, 3.1, .30, .06), 2, anim='still_an', frames=40, px=520)
def _(J):     # Schweizer Fahne, quadratisch, weht
    cyl(.045, 2.8, _c('c9cedb', .25, .6, metal=.5), None, (-.55, 0, 0), bev=.01); sph(.09, _c('ffc02e', .25, .8, metal=.4), None, (-.55, 0, 1.42)); n = 40; k = 1.5; R_ = _c('e0202c', .6, .15); W_ = _c('ffffff', .6, .15); R_.use_backface_culling = False
    v = [(-.52+k*i/n, 0, 1.30-k*j/n) for j in range(n+1) for i in range(n+1)]; f = [(j*(n+1)+i, (j+1)*(n+1)+i, (j+1)*(n+1)+i+1, j*(n+1)+i+1) for j in range(n) for i in range(n)]; me = bpy.data.meshes.new('fl'); me.from_pydata(v, [], f); o = bpy.data.objects.new('fl', me); C.objects.link(o); fin(o, R_); me.materials.append(W_)
    for p in me.polygons:      # Kreuz 20/32 der Seite, Arme 6/32 breit (7:6)
        x = (p.index % n+.5)/n-.5; z = (p.index//n+.5)/n-.5; p.material_index = 1 if (abs(x) < .10 and abs(z) < .325) or (abs(z) < .10 and abs(x) < .325) else 0
    q = o.modifiers.new('s', 'SOLIDIFY'); q.thickness = .03
    def an(u):
        for i, w in enumerate(me.vertices): a = (i % (n+1))/n; w.co.y = .16*a*sn(7*a-2*math.pi*u*2); w.co.z = v[i][2]-.05*a*a+.03*a*sn(5*a-2*math.pi*u*2)
        me.update()
    return an
def _tt(an): return dict(zip(an.__code__.co_freevars, [c.cell_contents for c in an.__closure__]))
def _zusch(rolle, bew):     # Figur mit Finsternis-Brille, Kopf nach oben
    def f(J):
        R_ = dict(ROLLEN[rolle]); R_.pop('brille', None); globals()['A'] = bew; an = human(R_, bew); T_ = _tt(an); H = T_['H']; _fbrille(H, (0, -.56, .15), .40, False); [tube([(s*.52, -.50, .20), (s*.56, -.2, .20), (s*.52, .05, .16)], .02, _c('ff8a1e', .5), H) for s in (-1, 1)]
        def g(u): an(u); H.rotation_euler = (rad(-16+2*sn(2*math.pi*u)), 0, H.rotation_euler[2]*.4)
        return g
    return f
for r_ in ('frau', 'mann', 'junge', 'maedchen', 'oma'):
    for b_ in ('cheer', 'idle'): M(f'fb_{r_}_{b_}', (2.3, 3.2, 0, .27), 5, anim='person')(_zusch(r_, b_))
