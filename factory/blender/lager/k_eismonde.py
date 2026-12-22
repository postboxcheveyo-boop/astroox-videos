"""Eismonde: undichter Mond (Pflaster, Korken), Eisspalten, Eisdecke, Sprungbecken, Schlauchboot, Badehose, Sonden Clipper und Juice, Eisbohrer, Haustuer (22.12.2026, Short eismonde-3d)"""
@M('pflaster', (2.7, 1.3, 0, 0), 0, amp=12, px=560)
def _(J):
    H_ = _c('e8a878', .6, .25, bump=.25, bscale=30); outline(rrect(2.4, .82, .40), .10, H_, None, (0, 0, 0), .045); outline(rrect(.86, .70, .10), .07, _c('f7d2ae', .7, .1, bump=.4, bscale=45), None, (0, -.045, 0), .03)
    d = _c('b87850', .8, 0); [sph(.032, d, None, (s*(.62+.17*i), -.052, z), (1, .4, 1), seg=16) for s in (-1, 1) for i in range(3) for z in (-.2, 0, .2)]
@M('korken', (1.5, 1.9, 0, 0), 14, amp=16, px=440)
def _(J): K = _c('c9935a', .85, .05, bump=.9, bscale=14); lathe([(0, -.72), (.40, -.72), (.45, -.66), (.58, .60), (.55, .68), (0, .68)], K, None, sy=1); D_ = _c('7d5230', .9, 0); from random import Random; R_ = Random(4); [sph(R_.uniform(.02, .05), D_, None, ((.50+.05*z)*cs(a), (.50+.05*z)*sn(a), z), (1, 1, 1.6), seg=12) for a, z in [(R_.uniform(0, 6.28), R_.uniform(-.55, .5)) for _ in range(46)]]
@M('badehose', (2.5, 2.1, 0, -.02), 4, amp=20, px=560)
def _(J):
    B_ = _c('1fa8e8', .6, .3, bump=.15, bscale=26); P_ = [(-.78, .72), (.78, .72), (.86, .20), (1.04, -.80), (.18, -.86), (0, -.22), (-.18, -.86), (-1.04, -.80), (-.86, .20)]; outline(P_, .62, B_, None, (0, 0, 0), .17); outline(rrect(1.60, .22, .10), .68, _c('fff4dc', .5, .4), None, (0, 0, .70), .09)
    W_ = _c('fff4dc', .5, .4); G_ = _c('ffc62e', .5, .4)
    for x, z, r_ in ((-.50, .15, .17), (.42, .30, .14), (.66, -.40, .19), (-.62, -.46, .15), (.10, .05, .10)): [sph(r_*.52, W_, None, (x+r_*.8*cs(a), -.325, z+r_*.8*sn(a)), (1, .3, 1), seg=20) for a in [i*2*math.pi/5+x for i in range(5)]]; sph(r_*.45, G_, None, (x, -.345, z), (1, .4, 1), seg=20)
    [tube([(0, -.36, .70), (s*.17, -.42, .62), (s*.20, -.42, .34)], .035, W_) for s in (-1, 1)]
@M('schlauchboot', (4.0, 2.4, 0, .12), 20, anim='still_an', px=760, step=2)
def _(J):     # rotes Schlauchboot mit Paddeln, schaukelt
    R_ = _c('ff4a3d', .3, .9); W_ = _c('fff6ea', .4, .6); D_ = _c('8f2a26', .6, .2); e = empty(None); torus(1.0, .27, R_, e, (0, 0, 0), scale=(1.28, .74, 1.05)); torus(1.0, .06, W_, e, (0, 0, .02), scale=(1.55, 1.0, 1)); cyl(1.0, .06, D_, e, (0, 0, -.12)).scale = (1.25, .7, 1); [cyl(.12, 1.3, W_, e, (x, 0, .16), (rad(90), 0, 0), bev=.05) for x in (-.42, .42)]
    for s in (-1, 1): p = empty(e, (0, s*.62, .25)); p.rotation_euler = (0, rad(-22*s), rad(16)); cyl(.045, 2.1, _c('d9a35c', .5), p, (s*.35, 0, 0), (0, rad(90), 0)); outline(rrect(.56, .30, .13), .07, _c('ffc62e', .35, .7), p, (s*1.55, 0, 0), .03)
    def f(u): w = 2*math.pi*u; e.rotation_euler = (rad(3*sn(w)), rad(4*sn(w+1.2)), rad(-14+2*cs(w))); e.location = (0, 0, .04*sn(2*w))
    return f
def _eisfeld(seed):      # Horizont aus Eis mit den vier blauen Spalten des Enceladus-Suedpols
    from random import Random; import numpy as np
    R_ = Random(seed); RR = 7.0; bpy.ops.mesh.primitive_uv_sphere_add(radius=RR, segments=720, ring_count=360); o = bpy.context.object; me = o.data; n = len(me.vertices); co = np.empty(n*3); me.vertices.foreach_get('co', co); co = co.reshape(-1, 3); u_ = co/RR; h = np.full(n, .03)
    sp = lambda k, v: (v.x+.10*sn((math.atan2(-v.y, v.z))*7+k*1.7)+.03*sn(math.atan2(-v.y, v.z)*23+k)-(-.27+.18*k)*(1+.9*max(0, math.atan2(-v.y, v.z))))
    def ho(v):
        z = .04+.07*noise.noise(v*4+Vector((seed, 0, 0)))+.05*abs(noise.noise(v*11))
        for k in range(4): d = abs(sp(k, v)); w_ = .006+.006*max(0, math.atan2(-v.y, v.z)); z += .075*math.exp(-((d-2.4*w_)/(1.6*w_))**2)-(.26*(1-(d/(1.5*w_))**2) if d < 1.5*w_ else 0)
        return z
    for i in np.nonzero(co[:, 2] > 4.2)[0]: v = Vector(u_[i]); h[i] = ho(v)+.012*noise.noise(v*34)
    co += u_*h[:, None]; me.vertices.foreach_set('co', co.ravel()); me.update(); fin(o, _c('dfeefb', .55, .35, bump=.35, bscale=16), None, (0, 0, -RR)); sph(RR-.045, mat('0f86f0', .3, emit=.8), None, (0, 0, -RR), seg=360)
    E_ = [_c(c, .35, .6, bump=.2, bscale=8) for c in ('f2f9ff', 'cfe6f8', 'e2f1fd')]
    for i in range(170):
        x = R_.uniform(-.40, .40); t = R_.uniform(.03, .58); d_ = Vector((x, -sn(t)*(1-x*x)**.5, cs(t)*(1-x*x)**.5))
        if min(abs(sp(k, d_)) for k in range(4)) < .035+.03*t: continue
        r_ = R_.choice((.03, .045, .06, .09))*(1+t); bpy.ops.mesh.primitive_ico_sphere_add(radius=r_, subdivisions=1); fin(bpy.context.object, E_[i % 3], None, tuple(d_*(RR+ho(d_)+r_*.3)-Vector((0, 0, RR))), (R_.random()*3, R_.random()*3, 0), (1, 1, .8), bev=r_*.12, smooth=False)
@M('eisfeld', (5.4, 4.2, 0, -1.6), 11, anim='still', px=1500)
def _(J): _eisfeld(3)
@M('eisdecke', (5.4, 2.6, 0, 0), 0, anim='still', px=1400)
def _(J):     # Eispanzer im Schnitt: oben Schnee, unten zerkluefteter Rand, zum Aufhaengen ueber das Wasser
    n = 200; from random import Random; R_ = Random(2); u_ = [(-3+6*i/n, -.62+.34*noise.noise(Vector((i*.045, 3, 0)))+.13*noise.noise(Vector((i*.16, 9, 0)))) for i in range(n+1)]; P_ = [(3, 1.05), (-3, 1.05)]
    outline([(x, z) for x, z in u_]+P_, 1.2, _c('a9d8f7', .18, .9, bump=.2, bscale=3, emit=.10), None, (0, 0, 0), .06); outline([(-3+6*i/n, .72+.10*noise.noise(Vector((i*.06, 1, 0)))) for i in range(n+1)]+[(3, 1.22), (-3, 1.22)], 1.5, _c('f6fbff', .7, .2, bump=.4, bscale=14), None, (0, 0, 0), .07)
    A_ = _c('f2faff', .2, .8, emit=.25); [tube([(x, -.61, .62), (x+R_.uniform(-.1, .1), -.62, .2), (x+R_.uniform(-.25, .25), -.61, -.10-R_.uniform(0, .35))], R_.uniform(.010, .024), A_) for x in [-2.5+.42*i for i in range(13)]]
    I_ = mat('d2ecff', .08, coat=1, emit=.12); [cone(.02, .13*q, .75*q, I_, None, (x, -.15, u_[int((x+3)/6*n)][1]-.24*q)) for x, q in [(-2.3+.52*i, R_.uniform(.45, 1.1)) for i in range(10)]]
@M('sprungbecken', (4.9, 4.9, .12, .20), 6, anim='still', px=1300)
def _(J):     # Becken im Schnitt, 5 m tief, mit Sprungturm; Wasser wird in der Szene darueber gezeichnet
    F = _farben(); T_ = _c('3f9fe0', .3, .8); B_ = _c('d8e6f2', .5, .4); W_ = _c('f4f8fc', .4, .5); x0, x1, z0, z1 = -1.45, 1.85, -1.95, .55
    box((x1-x0, .08, z1-z0), T_, None, ((x0+x1)/2, .75, (z0+z1)/2), bev=.01); G_ = _c('8fcdf5', .5, .3); [box((x1-x0, .02, .018), G_, None, ((x0+x1)/2, .70, z0+i*.25), bev=0) for i in range(1, 10)]; [box((.018, .02, z1-z0), G_, None, (x0+i*.275, .70, (z0+z1)/2), bev=0) for i in range(1, 12)]
    box((x1-x0+.5, 1.7, .22), B_, None, ((x0+x1)/2, 0, z0-.11), bev=.04); [box((.25, 1.7, z1-z0+.12), B_, None, (x, 0, (z0+z1)/2+.06), bev=.04) for x in (x0-.12, x1+.12)]; [box((.55, 1.7, .14), W_, None, (x, 0, z1+.12), bev=.04) for x in (x0-.32, x1+.28)]
    for i in range(6): z = z1-.15-(z1-.15-z0-.05)*i/5; box((.22, .03, .05), F['O'], None, (x1+.12, -.87, z), bev=.01)
    K_ = _c('5a6a8a', .4, .6); [cyl(.06, 1.45, K_, None, (x, y, z1+.85)) for x in (x0-.45, x0-.10) for y in (-.3, .3)]; box((1.25, .75, .10), F['O'], None, (x0+.12, 0, z1+1.58), bev=.03); [tube([(x0-.45, y, z1+1.6), (x0-.45, y, z1+2.0), (x0+.12, y, z1+2.0), (x0+.14, y, z1+1.6)], .03, K_) for y in (-.33, .33)]; [cyl(.03, .5, K_, None, (x0-.28, -.34, z1+.3+.22*i), (0, rad(90), 0)) for i in range(6)]
@M('clipper', (5.4, 2.5, 0, .05), 12, anim='sway', amp=12, px=1000)
def _(J):     # Europa Clipper (vereinfacht): langer Koerper, zwei riesige Solarfluegel aus je fuenf Feldern, Schuessel
    F = _farben(); go = mat('d9a03c', .3, metal=.7, coat=.4, bump=.7, bscale=9); cyl(.30, 1.25, go, None, (0, 0, 0), bev=.04); cyl(.33, .18, F['K'], None, (0, 0, -.68)); cone(.22, .11, .2, F['G'], None, (0, 0, -.84)); box((.62, .52, .42), F['W'], None, (0, 0, .62), bev=.05); _dish(None, (0, -.36, .18), .44, F, (rad(78), 0, 0))
    for s in (-1, 1): cyl(.035, .5, F['G'], None, (s*.5, 0, -.1), (0, rad(90), 0)); [_panel(None, (s*(.92+.385*i), 0, -.1), .37, .98, F, (rad(-6), 0, 0), 2, 4) for i in range(5)]
    [tube([(s*.2, 0, .8), (s*.75, 0, 1.08)], .014, F['G']) for s in (-1, 1)]; tube([(0, .2, .7), (.3, .3, 1.2)], .02, F['W']); sph(.05, F['O'], None, (.3, .3, 1.2))
@M('juice', (5.0, 3.2, 0, .05), 12, anim='sway', amp=12, px=1000)
def _(J):     # Juice (vereinfacht): Kasten, Solarfluegel in Kreuzform, grosse Schuessel
    F = _farben(); K_ = mat('26283a', .35, metal=.3, coat=.6, bump=.5, bscale=9); box((.78, .68, .95), K_, None, (0, 0, 0), bev=.06); _dish(None, (0, -.38, .06), .50, F, (rad(80), 0, 0)); cone(.18, .10, .2, F['G'], None, (0, 0, -.56))
    for s in (-1, 1): cyl(.035, .5, F['G'], None, (s*.5, 0, 0), (0, rad(90), 0)); [_panel(None, (s*(.94+.60*i), 0, 0), .57, .62, F, (rad(-6), 0, 0), 3, 3) for i in range(3)]; [_panel(None, (s*1.54, 0, z), .57, .62, F, (rad(-6), 0, 0), 3, 3) for z in (-.66, .66)]
    tube([(.2, .2, .45), (.7, .3, 1.45)], .022, F['G']); sph(.06, F['O'], None, (.7, .3, 1.45)); tube([(-.3, .2, .45), (-.75, .3, 1.2)], .012, F['G'])
@M('eisbohrer', (2.6, 3.8, 0, 0), 8, anim='still_an', px=760, frames=30, step=1)
def _(J):     # Bohrturm mit drehender Schnecke
    F = _farben(); [tube([(x, y, -1.05), (x*.62, y*.62, .3), (x*.22, y*.22, 1.62)], .06, F['O']) for x in (-.95, .95) for y in (-.5, .5)]; [box((1.9*q, .07, .07), F['O'], None, (0, y*q, z), bev=.02) for y in (-.5, .5) for z, q in ((-.45, .85), (.35, .60))]; box((.72, .56, .50), F['W'], None, (0, 0, 1.05), bev=.07); box((.30, .03, .16), F['B'], None, (0, -.29, 1.08), bev=.02); cyl(.12, .2, F['D'], None, (0, 0, .72)); sph(.10, mat('ff3a2a', .2, emit=1.2, coat=1), None, (0, 0, 1.72))
    box((.62, .30, .12), F['O'], None, (0, 0, 1.62), bev=.04); [box((.10, 1.0, .08), F['O'], None, (q*.22, 0, 1.55), bev=.02) for q in (-1, 1)]
    e = empty(None); cyl(.075, 2.1, F['G'], e, (0, 0, -.45)); M_ = mat('cdd3e2', .22, metal=.8, coat=.6); import bmesh; v = []; f = []; N = 150
    for i in range(N+1): a = i/N*2*math.pi*5; z = -1.45+1.75*i/N; r_ = .30*min(1, .25+i/22); [v.append((q*cs(a), q*sn(a), z)) for q in (.06, r_)]
    f = [(2*i, 2*i+1, 2*i+3, 2*i+2) for i in range(N)]; me = bpy.data.meshes.new('q'); me.from_pydata(v, [], f); o = bpy.data.objects.new('q', me); C.objects.link(o); fin(o, M_, e); so = o.modifiers.new('s', 'SOLIDIFY'); so.thickness = .035; cone(.02, .11, .3, M_, e, (0, 0, -1.6))
    def an(u): e.rotation_euler = (0, 0, -2*math.pi*u*2)
    return an
@M('haustuer', (2.2, 3.2, 0, .02), 5, amp=14, px=620)
def _(J):     # Haustuer mit Klingel und Fussmatte
    R_ = _c('e8483c', .35, .8); W_ = _c('fff6ea', .45, .5); go = _c('ffc62e', .25, .9, metal=.5); D_ = _c('b8302a', .4, .7); box((1.62, .30, 2.70), W_, None, (0, .05, -.02), bev=.06); box((1.30, .30, 2.50), R_, None, (0, -.06, -.09), bev=.05); [outline(rrect(.46, .70, .07), .06, D_, None, (x, -.22, z), .025) for x in (-.30, .30) for z in (-.72,)]; outline(_kreis(.36, 40), .06, W_, None, (0, -.22, .58), .025); outline(_kreis(.28, 40), .07, mat('7fd0ff', .08, emit=.5, coat=1), None, (0, -.24, .58), .02); [box(q, W_, None, (0, -.285, .58), bev=.01) for q in ((.56, .02, .04), (.04, .02, .56))]
    sph(.085, go, None, (.48, -.30, -.12)); box((.18, .05, .28), go, None, (.94, -.12, .10), bev=.03); sph(.055, _c('ffffff', .2, 1, emit=.3), None, (.94, -.16, .12)); box((1.5, .7, .07), _c('8a5a34', .95, 0, bump=.8, bscale=40), None, (0, -.45, -1.38), bev=.02); text('7', .26, go, None, (0, -.24, 1.06), .03)
SCHICHT['ganymed'] = ('ganymede', [(1, 'cfe0ec', 0), (.985, 'b9d8ee', .04), (.94, '1f7fe0', .35), (.90, '9fc0dc', .05), (.70, '8a6a5a', 0), (.27, 'ffb04a', .4)])     # Eis, Ozean (Schema), Hochdruckeis, Gestein, Eisenkern
@M('schnitt_ganymed', (2.2, 2.2, 0, 0), 0, anim='sway', amp=9, px=760)
def _(J): _schnitt('ganymed', 'ganymede')
