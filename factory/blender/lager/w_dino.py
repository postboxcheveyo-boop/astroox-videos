"""Dino-Asteroid: Urzeitwiese, Triceratops, Langhals, Loeffelstoer (normal und Roentgen), Knochenring, Baumscheibe, Kraterblock (Deckel hebt sich), Riesenwelle, Spatz, Zimmerfenster, Deutschlandkarte (24.12.2026, Short dino-asteroid-3d)"""
_wz = lambda x, y: max(0, 49-x*x-y*y)**.5-7
def _urwiese(kahl):     # Fruehlingswiese der Kreidezeit: Moos, Farne, Blueten; fuellt das Bild als Boden. kahl = gleiche Wiese nach zwei Jahren ohne Licht
    _kfeld('7a6650' if kahl else '69a83f', 21); from random import Random; R_ = Random(5); F_ = [_c(c, .7, .1) for c in (('6a5138', '5a452f', '7a5f42') if kahl else ('4f9a3a', '3d8a3c', '7cbb45'))]; B_ = [_c(c, .45, .4) for c in ('ffffff', 'ff8fc0', 'ffd23e', 'ffb0d4')]; G_ = _c('ffb52e', .5, .3)
    for i in range(150):
        x, y = R_.uniform(-3, 3), R_.uniform(-3.2, 2.6); z = _wz(x, y)+.05; s = R_.uniform(.6, 1.1)
        if i % 3 == 0:     # Farn
            for k in range(7): a = k*.9+i; tube([(x, y, z-.04), (x+.13*s*cs(a), y+.10*s*sn(a), z+.20*s), (x+.28*s*cs(a), y+.20*s*sn(a), z+.10*s)], .020*s, F_[k % 3])
        elif kahl: tube([(x, y, z-.05), (x+.02, y, z+.10*s), (x+.09*s*(-1)**i, y, z+.07*s)], .013, F_[1]); sph(.030*s, F_[0], None, (x+.09*s*(-1)**i, y-.02, z+.055*s), (1, .8, 1.3), seg=12)     # welker Stengel
        else:     # Bluete
            c = B_[R_.randrange(4)]; tube([(x, y, z-.05), (x+.02, y, z+.13*s)], .012, F_[0]); [sph(.052*s, c, None, (x+.02+.060*s*cs(a), y-.02, z+.17*s+.060*s*sn(a)), (1, .5, 1), seg=14) for a in [q*2*math.pi/5+i for q in range(5)]]; sph(.036*s, G_, None, (x+.02, y-.05, z+.17*s), seg=14)
@M('urwiese', (5.4, 4.2, 0, -1.3), 9, anim='still', px=1500)
def _(J): _urwiese(False)
@M('urwiese_kahl', (5.4, 4.2, 0, -1.3), 9, anim='still', px=1500)
def _(J): _urwiese(True)
def _auge(par, x, y, z, r, s=1): W_ = _c('ffffff', .15, 1); sph(r, W_, par, (x, y, z)); sph(r*.55, _c('16161e', .1, 1), par, (x+s*r*.12, y-r*.62, z+.01)); sph(r*.17, mat('ffffff', .1, emit=.8), par, (x-r*.12, y-r*1.08, z+r*.28))
@M('trike', (3.7, 2.6, -.05, .0), 6, anim='still_an', px=760)
def _(J):     # Triceratops, schaut nach links
    G_ = _c('e08a3e', .55, .25, bump=.3, bscale=11); D_ = _c('b85f2a', .55, .25, bump=.3, bscale=11); Y_ = _c('ffdca6', .6, .1); H_ = _c('fff3dc', .3, .7); b = empty(None, (.25, 0, 0)); sph(.70, G_, b, (0, .10, -.05), (.88, 1.32, .88)); sph(.58, Y_, b, (0, .0, -.26), (.85, 1.2, .72))
    [cyl(.19, .62, G_, b, (s*.36, y, -.72), bev=.06) for s in (-1, 1) for y in (-.45, .62)]; [sph(.055, H_, b, (s*.36+q*.10, y-.17, -.98), (1, .8, .8), seg=16) for s in (-1, 1) for y in (-.45, .62) for q in (-1, 0, 1)]; T_ = empty(b, (0, .92, .05)); tube([(0, -.1, 0), (0, .35, -.02), (0, .72, -.20)], .17, G_, T_); [sph(.075, D_, b, (0, -.45+.24*i, .57-.03*abs(i-2)), (.7, 1.1, .8)) for i in range(6)]
    h = empty(b, (0, -.86, .30)); fr = empty(h, (0, .10, .16)); fr.rotation_euler = (rad(66), 0, 0); cyl(.70, .13, G_, fr, bev=.06); cyl(.55, .15, D_, fr, bev=.05); [sph(.10, H_, fr, (.70*cs(a), .70*sn(a), 0), (1, 1, .8), seg=20) for a in [rad(-20+22*i) for i in range(11)]]
    sph(.42, G_, h, (0, -.24, -.02), (.92, 1.15, .86)); sph(.29, G_, h, (0, -.62, -.14), (.88, 1.1, .82)); cone(.17, .02, .30, D_, h, (0, -.92, -.22), (rad(112), 0, 0), bev=.03); cone(.085, .008, .26, H_, h, (0, -.72, .20), (rad(14), 0, 0), bev=0)
    for s in (-1, 1): e = empty(h, (s*.21, -.40, .28)); e.rotation_euler = (rad(48), rad(s*9), 0); cone(.095, .008, .74, H_, e, (0, 0, .34), bev=0); _auge(h, s*.27, -.53, .06, .098, -s)
    [tube([(-.17, -.86, -.27), (0, -.92, -.33), (.17, -.86, -.27)], .018, _c('6a3418', .6), h)]
    def an(u): w = 2*math.pi*u; b.rotation_euler = (0, rad(1.2*sn(w)), rad(-50+3*sn(w))); h.rotation_euler = (rad(-4+6*sn(2*w)), rad(4*sn(w)), rad(10*sn(w+.6))); T_.rotation_euler.z = rad(14*sn(2*w)); b.location.z = .025*abs(sn(2*w))
    return an
@M('langhals', (5.5, 4.4, .42, .60), 5, anim='still_an', px=1000)
def _(J):     # Langhalsdinosaurier, schaut nach links
    G_ = _c('5b86d8', .55, .25, bump=.25, bscale=10); D_ = _c('3f62ae', .55, .25); Y_ = _c('dce8ff', .6, .1); b = empty(None, (.55, 0, -.15)); sph(.78, G_, b, (0, 0, 0), (1.25, .92, .90)); sph(.62, Y_, b, (-.02, -.20, -.20), (1.2, .85, .8)); [cyl(.20, .85, G_, b, (x, y, -.82), bev=.07) for x in (-.55, .52) for y in (-.32, .32)]; [sph(.05, Y_, b, (x+q*.10, y-.17, -1.20), seg=14) for x in (-.55, .52) for y in (-.32, .32) for q in (-1, 0, 1)]
    N = 11; ne = [sph(.30-.013*i, G_, b) for i in range(N)]; fl = [sph(.075, D_, b, seg=16) for i in range(N)]; h = empty(b); sph(.27, G_, h, (-.10, 0, .04), (1.25, .95, .85)); sph(.17, G_, h, (-.36, 0, -.03), (1.15, 1, .8)); [_auge(h, -.10+s*.0, -.22*1, .12, .085, -1) for s in (0,)]; tube([(-.52, -.10, -.08), (-.38, -.17, -.13), (-.20, -.20, -.10)], .015, _c('20386e', .6), h); [sph(.022, _c('20386e', .6), h, (-.51, -.07, .03), seg=12)]
    ta = [sph(.26-.028*i, G_, b) for i in range(9)]; [sph(r, D_, b, (x, -.60*(1-(x/1.1)**2)**.5-.08, z), (1, .4, 1), seg=20) for x, z, r in ((.1, .38, .10), (.42, .22, .08), (-.25, .28, .075), (.62, -.02, .06))]
    def an(u):
        w = 2*math.pi*u
        for i, o in enumerate(ne): q = i/(N-1); o.location = (-.72-.62*q-.10*sn(q*3)+.10*sn(w)*q*q, 0, .30+2.15*q**.9+.02*sn(2*w)*q); fl[i].location = o.location+Vector((.24-.01*i, -.02, .06))
        h.location = ne[-1].location+Vector((-.02, 0, .12)); h.rotation_euler = (0, rad(-6+6*sn(w)), 0); [setattr(o, 'location', (.92+.19*i, .04*i*sn(w+i*.3), -.02-.055*i+.06*sn(w+i*.4)*i/8)) for i, o in enumerate(ta)]; b.location.z = -.15+.012*sn(2*w)
    return an
def _stoer(xr):
    B_ = mat('4fa8ff', .15, coat=1, alpha=.20, emit=.35) if xr else _c('7f97ad', .25, .9, bump=.12, bscale=14); U_ = mat('4fa8ff', .15, coat=1, alpha=.12, emit=.3) if xr else _c('eef3f6', .35, .6); F_ = mat('7cc4ff', .15, coat=1, alpha=.26, emit=.4) if xr else _c('566c84', .3, .7); K_ = mat('f4fbff', .4, emit=.75)
    b = empty(None, (.25, 0, 0)); o = lathe([(0, -.98), (.30, -.92), (.42, -.62), (.45, -.25), (.40, .25), (.28, .75), (.15, 1.15), (0, 1.25)], B_, b, sy=.72); o.rotation_euler = (0, rad(90), 0); xr or sph(.40, U_, b, (-.30, -.06, -.13), (1.6, .74, .72))
    r = outline([(-.80, .12), (-1.3, .09), (-1.75, .12), (-2.10, .17), (-2.28, .10), (-2.30, 0), (-2.22, -.08), (-1.75, -.05), (-1.3, -.06), (-.80, -.14)], .10, B_ if xr else F_, b, (0, 0, .06), .045)
    k = outline([(-.62, .24), (-.35, .22), (-.05, .06), (.30, -.16), (.02, -.24), (-.35, -.27), (-.60, -.18)], .05, F_, b, (0, -.33, -.02), .02) if not xr else None
    [outline(p, .05, F_, b, (0, y, 0), .02) for p, y in (([(.42, .32), (.72, .78), (.86, .74), (.86, .22)], 0), ([(.05, -.36), (.30, -.70), (.44, -.64), (.36, -.32)], -.12), ([(.62, -.22), (.86, -.52), (.98, -.44), (.92, -.14)], 0))]
    T_ = empty(b, (1.10, 0, 0)); outline([(-.06, .11), (.34, .34), (.62, .84), (.80, .86), (.66, .30), (.56, .08), (.62, -.24), (.54, -.36), (.30, -.14), (-.06, -.11)], .07, F_, T_, (0, 0, 0), .03); _auge(b, -.86, -.27, .10, .062, -1) if not xr else sph(.05, K_, b, (-.86, -.2, .10)); xr or tube([(-1.0, -.22, -.10), (-.78, -.32, -.17), (-.56, -.33, -.12)], .018, _c('33475c'), b)
    if xr:
        tube([(-.55, 0, .13), (0, 0, .12), (.6, 0, .07), (1.3, 0, .04)], .030, K_, b); [sph(.055-.0015*i, K_, b, (-.5+.095*i, 0, .13-.005*i), (.6, 1, 1.25), seg=16) for i in range(18)]; tube([(-.6, 0, .13), (-1.3, 0, .10), (-2.15, 0, .12)], .022, K_, b); [tube([(-.02+.12*i, 0, .10), (.03+.12*i, -.06, -.06), (.10+.12*i, -.04, -.24+.022*i)], .014, K_, b) for i in range(8)]
        for i in range(5):     # Kiemenboegen mit Kamm
            x = -.66+.105*i; tube([(x, -.05, .20), (x+.09, -.08, 0), (x+.02, -.05, -.22)], .020, K_, b); [tube([(x+.075-abs(q)*.15, -.06, q), (x+.135-abs(q)*.15, -.07, q-.03)], .008, K_, b) for q in [-.15+.05*j for j in range(7)]]
        from random import Random; R_ = Random(4); O_ = mat('ff8a1e', .1, coat=1, emit=1.1); [sph(R_.uniform(.022, .036), O_, b, (R_.uniform(-.64, -.12), -.16, R_.uniform(-.19, .17)), seg=16) for _ in range(20)]
    def an(u): w = 2*math.pi*u; b.rotation_euler = (0, rad(2*sn(w)), rad(5*sn(w))); T_.rotation_euler = (0, 0, rad(26*sn(w+.8)))
    return an
@M('loeffelstoer', (4.9, 2.2, -.05, .06), 0, anim='still_an', px=1000)
def _(J): return _stoer(False)
@M('loeffelstoer_xray', (4.9, 2.2, -.05, .06), 0, anim='still_an', px=1000)
def _(J): return _stoer(True)     # gleiche Bewegung, Roentgenbild mit Kiemen und Glaskuegelchen
def _ringe(R, cols, naht, form, n=120):     # Scheibe von vorn mit Jahresringen: R = Radien aussen -> innen
    for i, r in enumerate(R): P_ = [(r*form(a)*cs(a), r*form(a)*sn(a)) for a in [2*math.pi*k/n for k in range(n)]]; outline(P_, .30, cols[i % len(cols)], None, (0, -.012*i, 0), .02 if i else .05); i and outline([(x*1.028, z*1.028) for x, z in P_], .30, naht, None, (0, -.012*i+.006, 0), .01)
@M('baumscheibe', (2.6, 2.6, 0, 0), 0, amp=14, px=620)
def _(J): _ringe([1.12, 1.00, .84, .67, .50, .33, .16], [_c('e8b878', .7, .15, bump=.15, bscale=20)], _c('8a4f26', .7, .1), lambda a: 1+.03*sn(3*a+1)+.015*sn(7*a)); n = 90; [sph(.075, _c('6a4326', .9, 0, bump=.6, bscale=16), None, (1.14*(1+.03*sn(3*a+1)+.015*sn(7*a))*cs(a), .02, 1.14*(1+.03*sn(3*a+1)+.015*sn(7*a))*sn(a)), (1, 2.2, 1), seg=12) for a in [2*math.pi*k/n for k in range(n)]]
@M('knochenring', (2.6, 2.6, 0, 0), 0, amp=14, px=620)
def _(J):     # Knochen im Querschnitt; aussen der letzte, noch duenne Fruehlingsring
    f = lambda a: 1+.10*cs(2*a+.5)+.05*sn(3*a); _ringe([1.10, 1.04, .88, .71, .54, .37], [_c('fff4dc', .45, .6, bump=.1, bscale=22)], _c('b98a5a', .6, .3), f); sph(.17, _c('c9784a', .7, .2, bump=.6, bscale=20), None, (0, -.24, 0), (1.15, .3, .9)); from random import Random; R_ = Random(2)
    for i in range(110): a = R_.uniform(0, 6.28); r = R_.uniform(.26, 1.0)*f(a); sph(.012, _c('a8794e', .8, 0), None, (r*cs(a), -.215, r*sn(a)), (1, .4, 1), seg=8)
@M('krater_block', (6.2, 5.6, 0, .36), 34, anim='still_an', px=1080, frames=40, step=1)
def _(J):     # Yucatan im Schnitt: hinten Meer, vorne Land. Bild 0 = Deckel aus Kalkstein zu (Wasserloecher im Bogen), 38 = Deckel offen, Krater frei. 180 km = 3.0 Einheiten
    import numpy as np; W, D = 5.2, 3.7; RK = 1.5; G_ = [_c(c, .85, .05, bump=.4, bscale=8) for c in ('7a4a3a', '5c3648')]; box((W, D, .36), G_[1], None, (0, 0, -1.27), bev=.04); n = 270; m = 192; X = np.linspace(-W/2, W/2, n); Y = np.linspace(-D/2, D/2, m)
    def ho(x, y): r = math.hypot(x, y)/RK; z = .10*noise.noise(Vector((x*2.2, y*2.2, 1)))+.03*noise.noise(Vector((x*8, y*8, 2))); return z*(.6 if r < 1 else 1)+(-.52*(1-r**4)+.20*math.exp(-((r-.45)/.12)**2) if r < 1 else 0)+.17*math.exp(-((r-1.03)/.10)**2)
    v = [(x, y, ho(x, y)-.45) for y in Y for x in X]; f = [(j*n+i, j*n+i+1, (j+1)*n+i+1, (j+1)*n+i) for j in range(m-1) for i in range(n-1)]; b0 = len(v); 
    for e_ in ([(i, 0) for i in range(n)], [(n-1, j) for j in range(m)], [(n-1-i, m-1) for i in range(n)], [(0, m-1-j) for j in range(m)]):     # Seitenwaende
        s0 = len(v); v += [(X[i], Y[j], -1.12) for i, j in e_]; f += [(e_[k][1]*n+e_[k][0], s0+k, s0+k+1, e_[k+1][1]*n+e_[k+1][0]) for k in range(len(e_)-1)]
    me = bpy.data.meshes.new('k'); me.from_pydata(v, [], f); o = bpy.data.objects.new('k', me); C.objects.link(o); fin(o, _c('b0714e', .85, .05, bump=.4, bscale=9)); o.data.materials.append(_c('ff7a2e', .6, .3, emit=.35)); o.data.materials.append(_c('e2a878', .85, .05, bump=.4, bscale=9))
    for p in me.polygons: c = p.center; r = math.hypot(c.x, c.y)/RK; p.material_index = 1 if r < .97 and c.z < -.70 else (2 if .93 < r < 1.14 else 0)
    L = empty(None); K_ = [_c('fff0d2', .8, .1, bump=.3, bscale=10), _c('ecd3a4', .8, .1, bump=.3, bscale=10)]; [box((W, D, .13), K_[i % 2], L, (0, 0, -.13+.13*i), bev=.02) for i in range(3)]; ku = lambda x: .12+.10*sn(x*1.7+.4)+.05*sn(x*4+1)     # Kueste
    xs = [-W/2+W*i/60 for i in range(61)]
    def platte(P_, col, z, h): o = outline(P_, h, col, L, (0, 0, z), .015); o.rotation_euler = (0, 0, 0); return o
    platte([(-W/2, -D/2)]+[(W/2, -D/2)]+[(x, ku(x)) for x in xs[::-1]], _c('62b04a', .85, .05, bump=.4, bscale=12), .24, .14); platte([(x, ku(x)-.10) for x in xs]+[(x, ku(x)+.12) for x in xs[::-1]], _c('ffe3a4', .8, .1), .225, .13); platte([(x, ku(x)+.02) for x in xs]+[(W/2, D/2), (-W/2, D/2)], mat('1fa4e8', .08, coat=1, bump=.4, bscale=5, emit=.10), .215, .11)
    Wa = mat('0a5fc0', .05, coat=1, emit=.55); Ra = _c('fff6e2', .7, .1); from random import Random; R_ = Random(3)
    for i in range(15): a = rad(196+148*i/14); r = 1.47+R_.uniform(-.05, .05); q = R_.uniform(.075, .11); x, y = r*cs(a), r*sn(a); torus(q, .020, Ra, L, (x, y, .315)); cyl(q, .02, Wa, L, (x, y, .312), bev=0)
    for i in range(34):
        x, y = R_.uniform(-2.5, 2.5), R_.uniform(-1.75, -.1); d = math.hypot(x, y)
        if abs(d-1.47) < .20 or y > ku(x)-.25: continue
        sph(.075, _c('2f8a3e', .8, .05), L, (x, y, .36), (1, 1, 1.15), seg=16)
    def an(u): k = u*u*(3-2*u); L.location = (0, .15*k, 2.02*k); L.rotation_euler = (rad(-3*k), 0, 0)
    return an
@M('riesenwelle', (5.0, 5.0, .1, .1), 4, anim='still_an', px=1080, frames=40, step=1)
def _(J):     # haushohe Welle, bricht nach links
    from random import Random; R_ = Random(7); C_ = ('0b4fa8', '1674d8', '2f9cf2'); S_ = _c('ffffff', .6, .3, emit=.12); front = [(-2.3, -2.3), (-1.5, -2.12), (-.75, -1.75), (-.22, -1.10), (.0, -.35), (-.02, .45), (-.28, 1.05), (-.72, 1.42), (-1.12, 1.40), (-1.36, 1.12)]; rueck = [(-1.44, 1.32), (-1.30, 1.72), (-.85, 2.05), (-.25, 2.16), (.38, 1.98), (.92, 1.50), (1.32, .72), (1.72, -.35), (2.15, -1.35), (2.6, -1.95), (2.6, -2.3)]
    def glatt(P_, n=8):
        o = []
        for i in range(len(P_)-1):
            p0, p1, p2, p3 = P_[max(0, i-1)], P_[i], P_[i+1], P_[min(len(P_)-1, i+2)]
            for k in range(n): t = k/n; o.append(tuple(.5*(2*p1[j]+(p2[j]-p0[j])*t+(2*p0[j]-5*p1[j]+4*p2[j]-p3[j])*t*t+(3*p1[j]-p0[j]-3*p2[j]+p3[j])*t**3) for j in (0, 1)))
        return o+[P_[-1]]
    F_, B_ = glatt(front), glatt(rueck)
    for i, c in enumerate(C_): k = i*.20; outline([(x+k*(.9-.6*max(0, min(1, (x-.2)/2.0))), max(-2.3, z-k*.45)) for x, z in F_+B_], .55, _c(c, .10, 1, bump=.12, bscale=4), None, (0, .30-.34*i, 0), .13)
    for j in range(5): tube([(x+.42+.19*j+.04*sn(z*3+j), -.72, z*.90-.16-.02*j) for x, z in F_[12+3*j:62-4*j:6]], .024, mat('bfe6ff', .3, emit=.35, coat=.8), None)
    sc = [(sph(R_.uniform(.12, .24), S_, None, seg=24), x+R_.uniform(-.10, .10), z+R_.uniform(-.06, .14), R_.uniform(-.75, .35), R_.uniform(0, 6.28)) for x, z in (F_[-14:]+B_[:26])[::1] for _ in (0, 1)]; un = [(sph(R_.uniform(.10, .22), S_, None, seg=20), x, R_.uniform(-2.35, -2.15), R_.uniform(-.8, .2), R_.uniform(0, 6.28)) for x in [-2.3+.11*i for i in range(44)]]
    tr = [(sph(R_.uniform(.03, .07), mat('dff3ff', .1, coat=1, emit=.3), None, seg=14), R_.uniform(-1.9, -.9), R_.uniform(0, 1), R_.uniform(-.7, .2)) for _ in range(22)]
    def an(u):
        w = 2*math.pi*u; [setattr(o, 'location', (x+.05*sn(w+p), y, z+.05*cs(w+p))) for o, x, z, y, p in sc]; [setattr(o, 'location', (x+.07*sn(w+p), y, z+.07*max(0, sn(w+p)))) for o, x, z, y, p in un]
        for o, x, q, y in tr: v_ = (u+q) % 1; o.location = (x-.25*v_, y, 1.25-3.1*v_*v_)
    return an
@M('spatz', (2.5, 2.3, .0, .02), 4, anim='still_an', px=760)
def _(J):     # Haussperling (Maennchen), schaut nach links; huepft bei Bild 12-22
    B_ = _c('a8683a', .7, .15, bump=.25, bscale=18); D_ = _c('5f3820', .7, .15, bump=.25, bscale=18); G_ = _c('9aa0aa', .7, .15); W_ = _c('f2e6d4', .75, .1, bump=.15, bscale=20); K_ = _c('241c1c', .4, .4); Be = _c('e0a48a', .5, .3); b = empty(None); sph(.58, B_, b, (0, .08, -.10), (.92, 1.12, .94)); sph(.50, W_, b, (0, -.13, -.18), (.94, 1.05, .92))
    for s in (-1, 1):
        e = empty(b, (s*.46, .14, -.04)); e.rotation_euler = (rad(-16), 0, rad(-s*5)); sph(.36, D_, e, (0, .06, 0), (.34, 1.25, .72)); [sph(.30-.05*i, _c(c, .7, .1), e, (s*.05, .02+.16*i, .04-.10*i), (.34, 1.1, .34)) for i, c in enumerate(('c98a50', 'f2e6d4', 'a8683a'))]; [(tube([(s*.17, -.06, -.56), (s*.18, -.10, -.84)], .032, Be, b), [tube([(s*.18, -.10, -.84), (s*.18+q, -.27, -.88)], .024, Be, b) for q in (-.09, 0, .09)])]
    t = empty(b, (0, .60, -.10)); [box((.15, .66, .05), D_ if i % 2 else B_, t, (-.10+.10*i, .28, .01*i), (rad(8), 0, rad(-(i-1)*7)), bev=.02) for i in range(3)]
    h = empty(b, (0, -.24, .50)); sph(.40, B_, h, (0, 0, 0), (.98, 1, .92)); sph(.36, G_, h, (0, -.03, .10), (.90, 1.02, .86)); [sph(.21, W_, h, (s*.22, -.18, -.09), (.8, .8, .75)) for s in (-1, 1)]; sph(.21, K_, h, (0, -.25, -.20), (.85, .75, 1.0)); cone(.105, .008, .27, _c('3a3230', .35, .6), h, (0, -.49, .0), (rad(97), 0, 0), bev=.01); A_ = [sph(.072, K_, h, (s*.225, -.315, .07)) for s in (-1, 1)]; [sph(.024, mat('ffffff', .1, emit=1), h, (s*.225-.02, -.378, .10), seg=14) for s in (-1, 1)]
    def an(u):
        w = 2*math.pi*u; q = max(0, min(1, (u-.2)/.17)); hp = sn(math.pi*q); k = 1 if u < .45 else -1; r = max(0, min(1, (u-.45)/.06))*max(0, min(1, (.95-u)/.06))
        b.location = (0, 0, .24*hp); b.rotation_euler = (rad(-10*hp), 0, rad(-42)); h.rotation_euler = (rad(3*sn(2*w)), rad(20*r), rad(16*r-4*sn(w))); t.rotation_euler = (rad(8*sn(4*w)+14*hp), 0, 0)
    return an
@M('zimmerfenster', (5.4, 9.6, 0, 0), 0, anim='still', px=1920)
def _(J):     # Zimmerwand mit Fensterloch (x 200-880, y 380-1080 von 1080 x 1920 bei Groesse 1), Fensterbrett, Vorhaenge
    W_ = _c('f2b27a', .85, .05); P_ = _c('f8c896', .85, .05); H_ = _c('fff6ea', .4, .5); x0, x1, z0, z1 = -1.7, 1.7, -.60, 2.90; box((5.6, .2, 9.8-z1-4.9+.1), W_, None, (0, .2, (z1+4.95)/2), bev=0); box((5.6, .2, z0+4.95), W_, None, (0, .2, (z0-4.95)/2), bev=0); [box((2.8-1.7, .2, z1-z0+.02), W_, None, (s*(1.7+.55), .2, (z0+z1)/2), bev=0) for s in (-1, 1)]
    [box((.16, .04, 9.8), P_, None, (x, .09, 0), bev=0) for x in (-2.45, -2.0, 2.0, 2.45)]; [box((.16, .04, z0+4.95), P_, None, (x, .09, (z0-4.95)/2), bev=0) for x in [-1.55+.45*i for i in range(8)]]; [box((.16, .04, 2.1), P_, None, (x, .09, 3.95), bev=0) for x in [-1.55+.45*i for i in range(8)]]
    [box((.20, .34, z1-z0+.36), H_, None, (s*1.72, .02, (z0+z1)/2), bev=.04) for s in (-1, 1)]; [box((3.64, .34, .20), H_, None, (0, .02, z), bev=.04) for z in (z0-.02, z1+.02)]; box((4.3, .75, .16), H_, None, (0, -.25, z0-.14), bev=.05); box((4.0, .30, .16), _c('e8d6c0', .6, .2), None, (0, -.05, z0-.30), bev=.04)
    cyl(.055, 5.2, _c('c98a3a', .3, .7, metal=.3), None, (0, -.42, 3.36), (0, rad(90), 0)); [sph(.13, _c('c98a3a', .3, .7, metal=.3), None, (s*2.62, -.42, 3.36)) for s in (-1, 1)]; V_ = _c('ff7a3a', .8, .05, bump=.1, bscale=20)
    for s in (-1, 1): [tube([(s*(1.72+.13*i), -.42-.05*(i % 2), 3.40), (s*(1.70+.13*i), -.42-.05*(i % 2), 1.6), (s*(1.92+.085*i), -.42, .55), (s*(1.80+.115*i), -.42-.05*(i % 2), -.95)], .095, V_) for i in range(7)]; box((.78, .30, .13), _c('ffd23e', .5, .3), None, (s*2.18, -.46, .55), bev=.05)
@M('karte_de', (3.7, 4.6, -.1, .02), 0, anim='still', px=1100)
def _(J):     # Deutschland mit Brandenburger Tor und Frauenkirche; Einheit: 1 Breitengrad = .5, x = (Laenge-10.4)*.32, z = (Breite-51.1)*.5
    U = [(8.6, 54.9), (9.4, 54.8), (10.0, 54.5), (10.9, 54.4), (10.8, 54.0), (11.5, 54.0), (12.3, 54.3), (13.0, 54.45), (13.7, 54.3), (14.2, 53.9), (14.4, 53.3), (14.2, 52.9), (14.6, 52.6), (14.7, 52.1), (14.6, 51.8), (15.0, 51.3), (14.8, 50.9), (14.3, 51.0), (13.5, 50.7), (12.9, 50.4), (12.3, 50.2), (12.1, 50.3), (12.5, 49.9), (12.4, 49.7), (12.8, 49.3), (13.4, 49.0), (13.8, 48.75), (13.5, 48.55), (13.0, 48.25), (12.8, 48.1), (13.0, 47.7), (13.0, 47.5), (12.2, 47.65), (11.6, 47.55), (11.2, 47.4), (10.5, 47.5), (10.2, 47.35), (10.0, 47.5), (9.5, 47.6), (8.9, 47.65), (8.6, 47.8), (8.4, 47.6), (7.6, 47.6), (7.6, 48.1), (7.8, 48.6), (8.2, 49.0), (7.4, 49.2), (6.7, 49.2), (6.4, 49.5), (6.15, 50.1), (6.0, 50.7), (6.0, 51.3), (6.2, 51.5), (6.0, 51.85), (6.8, 51.95), (7.05, 52.3), (7.0, 52.6), (7.2, 53.2), (7.05, 53.4), (8.0, 53.7), (8.5, 53.5), (8.7, 53.9), (9.0, 53.9), (8.9, 54.2), (8.6, 54.4)]; X = lambda lo, la: ((lo-10.4)*.32, (la-51.1)*.5)
    P_ = [X(*p) for p in U][::-1]; outline(P_, .30, _c('fff4dc', .5, .4), None, (0, .06, 0), -.045 if False else .02); outline([(x*.972, z*.978) for x, z in P_], .30, _c('5fb04c', .75, .15, bump=.3, bscale=9), None, (0, -.03, 0), .03); r = lambda P: tube([(*((X(*p)[0], -.19)), X(*p)[1]) for p in P], .018, mat('3fa9f5', .2, coat=1, emit=.3)); r([(7.7, 47.7), (7.8, 48.6), (8.4, 49.6), (7.6, 50.4), (6.9, 51.2), (6.3, 51.8)]); r([(14.3, 51.0), (13.2, 51.4), (12.0, 52.0), (11.6, 52.9), (10.0, 53.5), (9.0, 53.85)])
    S_ = _c('f0d6a4', .6, .3); g = empty(None, (X(13.4, 52.52)[0], -.30, X(13.4, 52.52)[1]+.10)); g.rotation_euler = (rad(8), 0, rad(-10)); [box((.065, .16, .34), S_, g, (-.30+.12*i, 0, 0), bev=.012) for i in range(6)]; box((.76, .22, .10), S_, g, (0, 0, .21), bev=.015); box((.46, .18, .10), S_, g, (0, 0, .30), bev=.015); box((.80, .24, .05), S_, g, (0, 0, -.19), bev=.012); q = _c('3fae94', .4, .6, metal=.3); [sph(.032, q, g, (-.09+.06*i, -.02, .39), (1, 1.2, 1.4), seg=14) for i in range(4)]
    Z_ = _c('c8643c', .7, .2); D_ = _c('3fae94', .4, .6); k = empty(None, (X(11.58, 48.14)[0], -.30, X(11.58, 48.14)[1]+.02)); k.rotation_euler = (rad(8), 0, rad(-10)); [(box((.15, .15, .52), Z_, k, (s*.14, 0, .06), bev=.015), sph(.088, D_, k, (s*.14, 0, .34), (1, 1, 1.15)), sph(.022, _c('ffc531', .2, 1), k, (s*.14, 0, .46), seg=12)) for s in (-1, 1)]; box((.16, .22, .24), Z_, k, (0, .04, -.08), bev=.012); outline([(-.09, 0), (.09, 0), (0, .12)], .2, _c('a8442c', .7, .2), k, (0, .04, .04), .01)
@M('ammonit', (3.7, 2.4, -.28, .08), 0, amp=16, px=600)
def _(J):     # Ammonit mit Gesicht, schaut nach links
    A_ = _c('f0a85a', .35, .8, bump=.15, bscale=10); B_ = _c('b8642e', .4, .7); K_ = _c('ff9aa8', .4, .6); n = 74
    for i in range(n): a = 2*math.pi*2.45*i/(n-1); r = .10+.70*(i/(n-1))**1.15; q = .10+.30*(i/(n-1))**1.05; o = sph(q, B_ if i % 5 == 0 else A_, None, (.30+r*cs(a+rad(18)), .10*(1-i/n), .12-r*sn(a+rad(18))), (1, .82, 1), seg=26)
    e = Vector((.30+.80*cs(2*math.pi*2.45+rad(18)), 0, .12-.80*sn(2*math.pi*2.45+rad(18)))); h = empty(None, tuple(e+Vector((-.30, 0, -.02)))); sph(.36, K_, h, (0, 0, 0), (1.15, .85, .95)); [_auge(h, -.12+.26*k, -.27, .12, .10, -1) for k in (0, 1)]; tube([(-.10, -.32, -.10), (0, -.34, -.15), (.10, -.32, -.10)], .016, _c('8a3a4a'), h)
    [tube([(-.28, -.08+.05*k, .10-.09*k), (-.50, -.10, .10-.12*k), (-.66, -.10, .16-.16*k)], .052, K_, h) for k in range(5)]
