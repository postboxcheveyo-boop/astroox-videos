"""Abend auf dem Mars (24.12.2026, Short mars-sonnenuntergang): Duenenlandschaft im Gale-Krater, Zuschauer im Campingstuhl von hinten, Curiosity,
Staubkorn mit Raeubermaske, Riesenhaar, Karamell, Farbeimer, Staubwedel, Stiefel und Fussabdruck, Tiefkuehler, Segelboot"""
def _ugitter(V_, nx, ny, m, parent=None, loc=(0, 0, 0)):
    import numpy as np; I = np.arange(nx*ny).reshape(ny, nx); f = np.stack([I[:-1, :-1], I[:-1, 1:], I[1:, 1:], I[1:, :-1]], -1).reshape(-1, 4); me = bpy.data.meshes.new('g'); me.from_pydata(V_, [], f.tolist()); o = bpy.data.objects.new('g', me); C.objects.link(o); return fin(o, m, parent, loc)
@M('marsduene', (5.4, 4.6, 0, -1.4), 12, anim='still', px=1500)
def _(J):     # Duenen mit Rippeln, Felsen und Kraterrand am Horizont; fuellt das Bild wie moonfloor (P.boden), Horizont fast gerade
    import numpy as np; from random import Random; R_ = Random(8); nx, ny = 760, 620; pi_ = rad(12); tief = 17.5
    X = np.linspace(-3.0, 3.0, nx); V_ = []; E_ = empty(None, (0, 0, -2.85))
    def hoch(x, t):     # t = 0 vorn, 1 am Horizont; Abstand nimmt perspektivisch zu
        d = 1/(1-.955*t); wx, wy = x*d, d*3.2; p = Vector((wx*.55, wy*.55, 1.3)); gr = noise.noise(p)*.55+noise.noise(p*2.1)*.20; ph = wy*7.5+wx*2.2+2.6*noise.noise(Vector((wx*.7, wy*.7, 5))); rip = (abs(((ph/6.283) % 1)*2-1)**1.5-.4)*.075*(.55+.45*noise.noise(Vector((wx*.4, wy*.4, 9)))); return (gr*.9+rip+.012*noise.noise(Vector((wx*9, wy*9, 2))))/d**.80
    for j in range(ny):
        t = j/(ny-1); y = -6.6+(tief+2.1)*t
        for x in X: V_.append((x, y, hoch(x, t)))
    _ugitter(V_, nx, ny, _c('b8552b', .9, .05, bump=.30, bscale=60), E_)
    def fels(x, t, s, c):
        d = 1/(1-.955*t); r = s/d**.75; o = _fels(r, c, E_, (x, -6.6+(tief+2.1)*t, hoch(x, t)+r*.25), R_.randint(1, 900), .45, 1.5, (1.25, 1, .72), .8, 40); return o
    for i in range(64):
        t = R_.uniform(.10, .93); x = R_.uniform(-2.8, 2.8)
        if t < .42 and abs(x) < .9: continue
        fels(x, t, R_.choice((.05, .07, .09, .13, .2)) if t < .5 else R_.choice((.12, .2, .32)), R_.choice(('8a3f24', '9c4a2a', '7a3a26', 'b06038')))
    for k, (yb, h, sd, c) in enumerate(((13.6, .50, 3, '9a5238'), (13.2, .22, 11, 'a4532f'))):     # Kraterrand, zwei Ketten
        n, m_ = 420, 60; W_ = []
        for j in range(m_):
            q = j/(m_-1)
            for x in np.linspace(-3.1, 3.1, n): e = .45+.55*noise.noise(Vector((x*.55, sd, 0)))+.28*noise.noise(Vector((x*1.6, sd, 2)))+.10*noise.noise(Vector((x*5, sd, 4))); e = max(.08, e+(.35 if k == 0 else 0)); g_ = (noise.noise(Vector((x*4, q*5, sd)))+.4*noise.noise(Vector((x*11, q*9, sd))))*.30; W_.append((x, yb+.5*q-g_*.35, -.25+(h*e+.25)*q))
        _ugitter(W_, n, m_, _c(c, .95, .03, bump=.4, bscale=20), E_)
def _ustuhl(par, S_, G_):     # Campingstuhl (Regiestuhl) mit Stofflehne
    box((1.30, .07, .62), S_, par, (0, .52, .02), (rad(-8), 0, 0), bev=.03); box((1.22, 1.0, .08), S_, par, (0, 0, -.62), bev=.03); [cyl(.055, 1.55, G_, par, (s*.68, .54, -.22), (rad(-8), 0, 0), bev=.02) for s in (-1, 1)]; [box((.16, 1.15, .07), _c('c98a4a', .5, .4), par, (s*.72, -.04, -.22), bev=.03) for s in (-1, 1)]
    [tube([(s*.70, y, -.60), (-s*.70, y, -1.62)], .045, G_, par) for s in (-1, 1) for y in (.46, -.46)]; [tube([(s*.72, y, -.25), (s*.72, y, -.62)], .045, G_, par) for s in (-1, 1) for y in (.46, -.46)]; [tube([(s*.70, -.5, -1.62), (s*.70, .5, -1.62)], .05, G_, par) for s in (-1, 1)]
def _usitz(rolle):
    globals()['A'] = 'idle'; an = human(dict(ROLLEN[rolle]), 'idle'); T_ = _tt(an); D_ = empty(None); _ustuhl(D_, _c('ff7a26', .8, .1, bump=.3, bscale=26), _c('c9cedb', .25, .8, metal=.5)); T_['b'].parent = D_; return an, T_, D_
@M('zuschauer', (2.9, 3.8, 0, .02), 8, anim='still_an', px=1000, step=2)
def _(J):     # Astronaut im Campingstuhl von hinten, schaut zum Horizont, Kopf bewegt sich leicht
    an, T_, D_ = _usitz('astronaut'); D_.rotation_euler = (0, 0, rad(180)); [setattr(q, 'hide_render', True) for q in T_['LG']+T_['FT']]
    def f(u): an(.1); w = 2*math.pi*u; T_['b'].location = (0, .04, .16+.012*sn(w)); T_['b'].rotation_euler = (rad(-4), 0, 0); T_['H'].rotation_euler = (rad(4+2*sn(w)), rad(5*sn(w)), rad(9*sn(w))); T_['arms'](((-.33, 0, .22), (-.62, .02, -.12), (-.70, -.36, -.26)), ((.33, 0, .22), (.62, .02, -.12), (.70, -.36, -.26)))
    return f
@M('zuschauer_zeigt', (3.5, 3.8, .3, .02), 8, anim='still_an', px=1000, step=2)
def _(J):     # gleich, zeigt aber mit dem Arm auf den Horizont (nach rechts oben)
    an, T_, D_ = _usitz('astronaut'); D_.rotation_euler = (0, 0, rad(180)); [setattr(q, 'hide_render', True) for q in T_['LG']+T_['FT']]
    def f(u): an(.1); w = 2*math.pi*u; T_['b'].location = (0, .04, .16+.012*sn(w)); T_['b'].rotation_euler = (rad(-4), 0, 0); T_['H'].rotation_euler = (rad(2+2*sn(2*w)), rad(4*sn(w)), rad(-10+4*sn(w))); T_['arms'](((-.33, 0, .22), (-.68, -.10, .38), (-1.08, -.24, .74+.05*sn(2*w))), ((.33, 0, .22), (.62, .02, -.12), (.70, -.36, -.26)))
    return f
@M('curiosity', (5.2, 4.4, .1, .15), 12, anim='sway', amp=5, px=1100)
def _(J):     # Rover Curiosity schraeg von vorn: Mast mit Kamerakopf, sechs Raeder, Atombatterie hinten, Arm vorn (Nase rechts)
    W_ = _c('eef0f4', .35, .5); G_ = _c('a9afc2', .3, .6, metal=.5); D_ = _c('2b2f45', .4, .6); K_ = _c('1d1f2e', .15, 1); O_ = _c('d9a441', .3, .7, metal=.5); T1 = _c('6c7288', .5, .3, metal=.3); e = empty(None, (0, 0, .1)); e.rotation_euler = (0, 0, rad(-24))
    box((2.0, 1.25, .52), W_, e, (0, 0, 0), bev=.07); box((2.1, 1.32, .07), G_, e, (0, 0, .29), bev=.02); [box((.42, .03, .26), G_, e, (x, -.64, -.02), bev=.02) for x in (-.62, -.10, .42)]; [cyl(.05, .05, D_, e, (x, -.67, .0), (rad(90), 0, 0), bev=.01) for x in (-.62, -.10, .42)]
    r = empty(e, (-1.25, 0, .18)); r.rotation_euler = (0, rad(-28), 0); cyl(.27, .72, D_, r, (0, 0, 0), (0, rad(90), 0), bev=.03); [box((.70, .03, .16), T1, r, (0, .34*cs(a), .34*sn(a)), (a-rad(90), 0, 0), bev=.005) for a in [i*math.pi/4 for i in range(8)]]     # Atombatterie
    cyl(.09, 1.15, W_, e, (.62, -.32, .88), bev=.02); cyl(.13, .16, G_, e, (.62, -.32, .36), bev=.03); cyl(.12, .14, G_, e, (.62, -.32, 1.44), bev=.03); h = empty(e, (.66, -.34, 1.66)); h.rotation_euler = (0, 0, rad(18)); box((.42, .72, .34), W_, h, (0, 0, 0), bev=.06); cyl(.13, .08, D_, h, (.22, .16, .02), (0, rad(90), 0), bev=.02); cyl(.10, .05, K_, h, (.26, .16, .02), (0, rad(90), 0), bev=.02)
    cyl(.135, .06, D_, h, (.03, -.36, .01), (rad(90), 0, 0), bev=.02); cyl(.10, .05, K_, h, (.03, -.39, .01), (rad(90), 0, 0), bev=.02); sph(.028, _c('ffffff', .1, emit=.8), h, (-.01, -.42, .05)); [cyl(.05, .05, K_, h, (x, -.37, -.09), (rad(90), 0, 0), bev=.01) for x in (-.14, .17)]
    cyl(.30, .05, W_, e, (-.35, .15, .52), (rad(24), rad(-18), 0), bev=.02, v=6); cyl(.05, .28, G_, e, (-.35, .15, .40), bev=.01); cyl(.045, .5, D_, e, (-.72, -.42, .52), bev=.01)
    tube([(1.0, -.25, -.02), (1.34, -.25, .12), (1.62, -.10, .30)], .07, G_, e); tube([(1.62, -.10, .30), (1.80, -.30, .02), (1.86, -.50, -.22)], .06, G_, e); sph(.10, O_, e, (1.62, -.10, .30)); cyl(.20, .20, D_, e, (1.88, -.54, -.30), (rad(70), 0, 0), bev=.03); [cyl(.05, .16, O_, e, (1.88+.14*cs(a), -.62, -.30+.14*sn(a)), (rad(90), 0, 0), bev=.01) for a in (0, 2.1, 4.2)]
    for s in (-1, 1):
        y = s*.82; tube([(-1.12, y, -.62), (-.62, y, -.22), (-.05, y, -.12)], .05, G_, e); tube([(-.05, y, -.12), (.55, y, -.18), (1.10, y, -.60)], .05, G_, e); tube([(-.62, y, -.22), (-.30, y, -.40), (-.05, y, -.62)], .05, G_, e); sph(.09, O_, e, (-.05, y, -.12))
        for x in (-1.12, -.02, 1.10):
            q = empty(e, (x, s*1.02, -.80)); cyl(.40, .34, T1, q, (0, 0, 0), (rad(90), 0, 0), bev=.03); cyl(.30, .36, D_, q, (0, 0, 0), (rad(90), 0, 0), bev=.02); cyl(.10, .40, O_, q, (0, 0, 0), (rad(90), 0, 0), bev=.02); [box((.05, .37, .05), G_, q, (.40*cs(a), 0, .40*sn(a)), (0, -a, 0), bev=.01) for a in [i*math.pi/10 for i in range(20)]]; [box((.03, .365, .30), G_, q, (.17*cs(a), 0, .17*sn(a)), (0, rad(90)-a, 0), bev=.005) for a in [i*2*math.pi/5 for i in range(5)]]
def _ukorn(froh):
    R1 = _noisy(_fels(.95, 'b4492a', None, (0, 0, 0), 31, .17, 1.3, (1.05, .92, .95), .7, 120), .035, 9, 3); K = _c('201420', .15, 1); W_ = _c('ffffff', .25, .8); [_fels(r_, c_, None, p_, sd, .4, 1.6, (1, 1, 1), .7, 40) for r_, c_, p_, sd in ((.26, 'd0603a', (-.80, -.10, .42), 4), (.20, '8f3520', (.82, -.15, -.40), 6), (.16, 'e07a4a', (.52, -.45, .72), 9), (.14, '9c3c22', (-.45, -.55, -.72), 12))]
    [(sph(.215, W_, None, (s*.29, -.98, .16), (1, .45, 1.12)), sph(.105, K, None, (s*.29+.035, -1.07, .13), (1, .5, 1.1)), sph(.032, W_, None, (s*.29+.0, -1.12, .19))) for s in (-1, 1)]
    if froh: tube([(-.26, -1.0, -.22), (0, -1.05, -.38), (.26, -1.0, -.22)], .045, K); [sph(.10, _c('ff9a72', .6), None, (s*.54, -.90, -.12), (1, .4, .7)) for s in (-1, 1)]
    else:     # Raeubermaske, schiefes Grinsen
        M_ = _c('2b2340', .5, .4); outline([(-.72, .22), (-.42, .34), (0, .22), (.42, .34), (.72, .22), (.62, -.14), (.34, -.20), (0, -.04), (-.34, -.20), (-.62, -.14)], .16, M_, None, (0, -.94, .14), .06); tube([(.70, -.82, .22), (1.0, -.2, .30), (1.18, -.1, .52)], .06, M_); tube([(.70, -.82, .20), (1.02, -.2, .16), (1.24, -.1, .10)], .06, M_)
        tube([(-.24, -1.0, -.34), (.02, -1.05, -.40), (.32, -1.0, -.24)], .042, K); [tube([(s*.46, -1.10, .50+.04*(s > 0)), (s*.17, -1.14, .37)], .04, K) for s in (-1, 1)]
@M('korn_dieb', (2.9, 2.6, .1, 0), 6, anim='sway', amp=12, px=900)
def _(J): _ukorn(False)
@M('korn_froh', (2.9, 2.6, .1, 0), 6, anim='sway', amp=12, px=900)
def _(J): _ukorn(True)
@M('staubkorn_klein', (2.4, 2.2, 0, 0), 6, anim='spin', px=300)
def _(J): _noisy(_fels(.9, 'c05a34', None, (0, 0, 0), 17, .36, 1.4, (1.1, .9, .95), .7, 60), .05, 8, 3)
@M('haar_riese', (2.6, 5.4, 0, 0), 8, anim='still', px=1500)
def _(J):     # ein Haar unter dem Mikroskop: Schaft mit Schuppen (1 Haar = 2,0 Einheiten breit)
    import numpy as np; n, m_ = 260, 900; V_ = []
    for j in range(m_):
        z = -3.1+6.2*j/(m_-1)
        for i in range(n):
            a = 2*math.pi*i/(n-1); w = z*2.2+.45*noise.noise(Vector((cs(a)*1.6, sn(a)*1.6, z*.8)))+.30*noise.noise(Vector((cs(a)*4, sn(a)*4, z*1.7))); fr = w % 1; r = .95+.034*fr**1.6+.008*noise.noise(Vector((cs(a)*9, sn(a)*9, z*3))); V_.append((r*cs(a), r*sn(a), z))
    _ugitter(V_, n, m_, _c('7a4526', .42, .6, bump=.10, bscale=30))
@M('karamell', (3.0, 2.5, 0, 0), 18, anim='sway', amp=12, px=800)
def _(J):     # zwei Karamellwuerfel, einer angebissen, ein Faden fliesst
    K_ = _c('c8812e', .22, .95, sss=.10); H_ = _c('e0a04a', .3, .8, sss=.10); a = box((1.15, 1.05, .95), K_, None, (-.42, .1, -.42), (0, 0, rad(16)), bev=.17); b = box((1.05, .98, .88), H_, None, (.36, -.10, .42), (rad(6), rad(-13), rad(-20)), bev=.17); c = box((.95, .9, .75), K_, None, (.82, .05, -.52), (0, 0, rad(-9)), bev=.15); [_noisy(o, .012, 6, i) for i, o in enumerate((a, b, c))]
def _ueimer(col, hell):
    G_ = _c('d5d8e2', .22, .8, metal=.6); F_ = _c(col, .12, 1); lathe([(0, -.95), (.70, -.95), (.74, -.90), (.90, .62), (.94, .66), (.90, .70), (.85, .66), (.80, .40), (0, .40)], G_, None, sy=1, n=96); cyl(.84, .03, F_, None, (0, 0, .50), bev=.01); torus(.905, .045, G_, None, (0, 0, .68)); tube([(-.92, 0, .55), (-.98, -.35, 1.0), (0, -.62, 1.36), (.98, -.35, 1.0), (.92, 0, .55)], .028, G_)
    for x, l, r_ in ((-.52, .75, .10), (-.22, 1.10, .13), (.12, .60, .10), (.40, .95, .12)): y = -(.90**2-x*x)**.5+.01; o = tube([(x, y, .70), (x*.97, y*.97, .70-l*.5), (x*.95, y*.93, .70-l)], r_, F_); o.data.splines[0].bezier_points[2].radius = 1.35
    o = torus(.86, .10, F_, None, (0, 0, .66), scale=(1, 1, .8)); p = empty(None, (.35, .1, .9)); p.rotation_euler = (rad(-6), rad(24), 0); cyl(.075, 1.1, _c('c98a4a', .4, .7), p, (0, 0, .75), bev=.03); box((.34, .16, .22), G_, p, (0, 0, .16), bev=.03); box((.36, .15, .36), _c(hell, .7, .2, bump=.6, bscale=30), p, (0, 0, -.10), bev=.04)
@M('farbeimer_blau', (2.7, 3.5, .1, .35), 14, anim='sway', amp=7, px=760)
def _(J): _ueimer('2f8df5', '6fb6ff')
@M('farbeimer_orange', (2.7, 3.5, .1, .35), 14, anim='sway', amp=7, px=760)
def _(J): _ueimer('f0682a', 'ff9a5a')
@M('staubwedel', (2.6, 4.2, 0, .1), 6, anim='sway', amp=14, px=820)
def _(J):     # Federwedel mit Holzgriff
    from random import Random; r = Random(5); cyl(.09, 1.6, _c('c98a4a', .35, .8), None, (0, 0, -1.10), bev=.04); sph(.13, _c('e8453f', .3, .8), None, (0, 0, -1.90)); torus(.12, .05, _c('ffc531', .3, .8), None, (0, 0, -.30)); cs_ = [_c(c, .85, .1, bump=.5, bscale=20) for c in ('ff6fae', 'ff9ac6', 'ffc6de', 'f0559a')]
    sph(1, cs_[3], None, (0, 0, .62), (.62, .62, .82), seg=48)
    for i in range(190):
        h = r.random(); a = r.uniform(0, 6.283); R1 = .30+.62*sn(math.pi*min(1, h*.92+.10))**.8; z = -.20+1.75*h; d = Vector((cs(a)*R1, sn(a)*R1, z)); o = sph(1, r.choice(cs_), None, d*1.0, (.115, .055, .36), seg=20); o.rotation_euler = Vector((d.x*1.0, d.y*1.0, .55+h*.6)).to_track_quat('Z', 'Y').to_euler()
def _ustiefel(par):
    W_ = _c('f0eee8', .5, .3, bump=.15, bscale=20); G_ = _c('8d93a8', .5, .3); B_ = _c('3f6fd8', .4, .5); S_ = _c('4a4f66', .6, .2); lathe([(0, -.1), (.46, -.1), (.50, .1), (.48, .8), (.54, 1.9), (0, 1.9)], W_, par, (-.32, 0, .1), 1); [torus(.50, .05, W_, par, (-.32, 0, z)) for z in (.55, .85, 1.15)]; torus(.52, .06, B_, par, (-.32, 0, 1.5)); sph(1, W_, par, (.12, 0, -.10), (.98, .50, .40), seg=64); box((2.0, .98, .20), S_, par, (.10, 0, -.42), bev=.09); [box((.12, 1.0, .12), S_, par, (-.75+.28*i, 0, -.55), bev=.03) for i in range(7)]; torus(.50, .05, G_, par, (.42, 0, -.05), (0, rad(62), 0), (1, .98, 1)); box((.14, 1.04, .10), B_, par, (-.1, 0, .16), bev=.03)
@M('stiefel', (2.9, 3.2, .05, .65), 8, anim='still', px=1000)
def _(J): _ustiefel(empty(None))
@M('fussabdruck', (4.1, 3.3, 0, -.05), 54, anim='still', px=1200)
def _(J):     # Abdruck einer Stiefelsohle im weichen Boden (Rand laeuft aus)
    import numpy as np; nx, ny = 520, 320; V_ = []
    for y in np.linspace(-1.9, 1.9, ny):
        for x in np.linspace(-1.95, 1.95, nx):
            el = lambda cx, rx, ry: ((((x-cx)/rx)**2+(y/ry)**2)**.5-1)*min(rx, ry); d = min(el(-.82, .46, .46), el(.42, .86, .60), max(abs(x+.30)-.42, abs(y)-.33)); i = min(1, max(0, -d/.05)); rl = .5+.5*math.tanh(6*sn(x*20)); rand_ = math.exp(-(d/.10)**2)*(d > -.02); re = max(0, 1-((x/1.95)**4+(y/1.9)**4)); z = -.13*i+.075*i*rl*(abs(d) > .07)+.07*rand_+.025*noise.noise(Vector((x*2, y*2, 1)))+.012*noise.noise(Vector((x*11, y*11, 4))); V_.append((x*(1-.05*(1-re)), y, z-.10*(1-re)))
    o = _ugitter(V_, nx, ny, _c('a85530', .92, .03, bump=.3, bscale=50)); import bmesh; bm = bmesh.new(); bm.from_mesh(o.data); bmesh.ops.delete(bm, geom=[v for v in bm.verts if (v.co.x/1.85)**2+(v.co.y/1.8)**2 > 1+.10*noise.noise(v.co*2.5)], context='VERTS'); bm.to_mesh(o.data); bm.free()
@M('tiefkuehler', (3.8, 3.4, .42, .1), 10, anim='sway', amp=7, px=900)
def _(J):     # Tiefkuehlschrank, Tuer offen, Eis und Erbsen
    W_ = _c('eef2f8', .25, .8); I_ = _c('bfe2ff', .2, .8, emit=.12); G_ = _c('aab0c4', .3, .6, metal=.4); e = empty(None); e.rotation_euler = (0, 0, rad(12)); box((1.7, .12, 2.6), W_, e, (0, .55, 0), bev=.05); [box((.14, 1.2, 2.6), W_, e, (s*.80, 0, 0), bev=.05) for s in (-1, 1)]; [box((1.7, 1.2, .14), W_, e, (0, 0, z), bev=.05) for z in (-1.25, 1.25)]; box((1.5, .02, 2.4), I_, e, (0, .47, 0), bev=0); [box((1.5, .95, .05), I_, e, (0, .02, z), bev=.01) for z in (-.40, .42)]
    d = empty(e, (.86, -.60, 0)); d.rotation_euler = (0, 0, rad(-68)); box((1.6, .14, 2.6), W_, d, (.80, 0, 0), bev=.06); box((1.35, .06, 2.3), I_, d, (.80, .08, 0), bev=.03); tube([(1.42, -.10, .5), (1.42, -.20, .3), (1.42, -.20, -.3), (1.42, -.10, -.5)], .045, G_, d)
    box((.62, .30, .56), _c('3fae6a', .4, .6), e, (-.36, -.15, -.08), (0, 0, rad(8)), bev=.05); [sph(.06, _c('9be86a', .3, .8), e, (-.52+.13*(i % 3), -.33, -.18+.13*(i//3)), seg=16) for i in range(6)]; box((.55, .34, .26), _c('ff7a26', .4, .6), e, (.36, -.10, -.22), bev=.04); [cone(.10, .15, .34, _c('ffd9a0', .5), e, (-.40+.36*i, -.12, .62), bev=.02) for i in range(3)]; [sph(.17, _c(c, .35, .7), e, (-.40+.36*i, -.12, .88)) for i, c in enumerate(('ff8fb0', 'fff2d8', '8a4a2a'))]; [box((.26, .26, .26), mat('cfeaff', .05, coat=1, alpha=.8), e, (-.42+.32*i, -.10+.05*(i % 2), -.98), (0, 0, rad(20*i)), bev=.05) for i in range(4)]; [cone(.05, .004, .26+.10*(i % 3), I_, e, (-.62+.155*i, -.42, 1.04-.05*(i % 3)), (rad(180), 0, 0), bev=.004) for i in range(9)]
@M('segelboot', (3.0, 3.8, 0, .55), 6, anim='sway', amp=7, px=800)
def _(J):     # kleines Segelboot, faehrt nach rechts
    H_ = _c('a8522e', .4, .7); W_ = _c('fff2e0', .7, .1); M_ = _c('7a4a2e', .4, .6); outline([(-1.05, .22), (1.25, .30), (.92, -.22), (.6, -.36), (-.75, -.36), (-.98, -.12)], .80, H_, None, (0, 0, -.55), .14); box((1.7, .5, .06), _c('d9a066', .5, .3), None, (0, 0, -.36), bev=.02); cyl(.045, 2.7, M_, None, (.05, 0, .85), bev=.01); outline([(0, 1.25), (0, -.95), (-1.05, -.95), (-.62, -.1)], .06, W_, None, (-.04, 0, .95), .02); outline([(0, 1.0), (.95, -.95), (0, -.85)], .06, _c('ff9a5a', .7, .1), None, (.14, -.02, .95), .02); outline([(0, .12), (.34, 0), (0, -.12)], .03, _c('e8453f', .5), None, (.05, 0, 2.18), .01)
