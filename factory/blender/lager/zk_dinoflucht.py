"""Dino-Flucht: grosser T-Rex mit offenem Maul (schaut nach links), Ur-Saeugetier, Erdhoehle im Schnitt, Glasperle (1.1.2027, Short dino-spawn)"""
def _kette(P_, m, b, n=46):     # dicht ueberlappende Kugeln entlang (x, z, r) = glatter Koerper
    for i in range(n):
        u = i/(n-1)*(len(P_)-1); k = min(int(u), len(P_)-2); f = u-k; f = f*f*(3-2*f); x, z, r = [P_[k][j]*(1-f)+P_[k+1][j]*f for j in range(3)]; sph(r, m, b, (x, 0, z), (1, .82, 1), seg=40)
@M('trex_gross', (5.9, 4.6, .45, .15), 4, anim='still_an', px=1150)
def _(J):
    G_ = _c('4e8f4a', .55, .25, bump=.45, bscale=14); D_ = _c('2f5f34', .55, .25, bump=.4, bscale=12); Y_ = _c('dfd79a', .65, .1, bump=.3, bscale=12); Z_ = _c('fffbe8', .25, .8); M_ = _c('b8444c', .4, .5); K_ = _c('3a2f28', .4, .5); b = empty(None, (0, 0, 0))
    _kette([(-1.02, 1.12, .40), (-.62, .68, .60), (.05, .30, .74), (.62, .18, .64), (1.25, .22, .40), (1.95, .42, .22), (2.75, .72, .05)], G_, b)
    _kette([(-.98, .88, .30), (-.66, .42, .50), (-.10, .02, .60), (.30, -.04, .50)], Y_, b, 18); [sph(.11-.004*abs(i-5), D_, b, (x, 0, z), (1.5, .7, 1), seg=20) for i, (x, z) in enumerate([(-.95, 1.52), (-.62, 1.28), (-.30, 1.14), (.02, 1.05), (.34, .95), (.66, .82), (.98, .68), (1.30, .59), (1.62, .56), (1.94, .62)])]
    for s in (-1, 1):
        y = s*.40; sph(.46, G_, b, (.24-.26*s, y, -.28), (.95, .62, 1.35)); tube([(.20-.26*s, y*1.1, -.62), (.46-.26*s, y*1.1, -1.02), (.22-.26*s, y*1.1, -1.48)], .165, G_, b); sph(.25, G_, b, (.02-.26*s, y*1.1, -1.60), (1.45, .95, .48)); [cone(.06, .008, .20, K_, b, (-.36-.26*s, y*1.1+q*.13, -1.64), (0, rad(-100), 0), bev=0) for q in (-1, 0, 1)]
        tube([(-.78, s*.42, .50), (-.98, s*.55, .28), (-1.16, s*.50, .40)], .085, G_, b); [cone(.03, .004, .12, K_, b, (-1.22, s*.50+q*.04, .42), (0, rad(-70), 0), bev=0) for q in (-1, 1)]
    H_ = empty(b, (-1.12, 0, 1.42)); o = sph(.44, G_, H_, (-.06, 0, .06), (1.1, .86, .92)); box((1.10, .62, .44), G_, H_, (-.62, 0, .10), bev=.19); box((.96, .48, .08), M_, H_, (-.62, 0, -.12), bev=.03); J_ = empty(H_, (-.05, 0, -.16)); box((1.02, .50, .20), G_, J_, (-.52, 0, -.06), bev=.09); box((.86, .36, .06), M_, J_, (-.50, 0, .05), bev=.02); sph(.16, _c('e8707a', .35, .6), J_, (-.46, 0, .09), (1.9, .8, .4))
    for s in (-1, 1):
        [cone(.048, .004, .17-.03*(i % 2), Z_, H_, (-1.08+.145*i, s*.25, -.18), (math.pi, 0, 0), bev=0) for i in range(7)]; [cone(.042, .004, .13, Z_, J_, (-.94+.145*i, s*.20, .11), (0, 0, 0), bev=0) for i in range(6)]
        sph(.11, D_, H_, (-.22, s*.28, .36), (1.5, .8, .7)); _auge(H_, -.24, s*.36, .22, .105, -1); sph(.035, K_, H_, (-1.14, s*.12, .22), seg=14)
    [cone(.045, .004, .14, Z_, H_, (-1.12, y, -.17), (math.pi, 0, 0), bev=0) for y in (-.12, .0, .12)]
    def an(u): w = 2*math.pi*u; b.rotation_euler = (0, rad(1.5*sn(w)), rad(16+2*sn(w))); H_.rotation_euler = (0, rad(4+5*sn(2*w)), rad(5*sn(w))); J_.rotation_euler = (0, rad(-26-9*sn(2*w)), 0); b.location.z = .02*sn(2*w)
    return an
@M('urmaus', (3.5, 2.5, .05, .05), 8, anim='still_an', px=760)
def _(J):     # kleines Saeugetier der Kreidezeit, schaut nach links
    F_ = _c('9a6a42', .85, .05, bump=.7, bscale=34); B_ = _c('e9cfa6', .85, .05, bump=.5, bscale=30); R_ = _c('f0a6a0', .5, .3); K_ = _c('16161e', .08, 1); b = empty(None, (0, 0, 0)); sph(.56, F_, b, (.28, 0, -.16), (1.28, .88, .95)); sph(.44, B_, b, (.16, -.10, -.32), (1.2, .85, .8)); _kette([(-.22, .02, .42), (-.50, .18, .36)], F_, b, 6)
    H_ = empty(b, (-.58, 0, .24)); sph(.38, F_, H_, (0, 0, 0), (1.05, .95, .95)); _kette2 = [sph(.27-.030*i, F_ if i < 5 else B_, H_, (-.22-.075*i, 0, -.07-.012*i), (1, .9, .9), seg=32) for i in range(7)]; sph(.075, R_, H_, (-.76, 0, -.12))
    for s in (-1, 1):
        e = sph(.21, F_, H_, (.10, s*.27, .33), (.85, .35, 1.05)); sph(.15, R_, H_, (.07, s*.27-.05, .33), (.8, .30, 1)); sph(.085, K_, H_, (-.20, s*.27, .10)); sph(.026, _c('ffffff', .1, 1), H_, (-.25, s*.27-.07, .15), seg=14); [tube([(-.60, s*.10, -.12), (-.72, s*.30, -.06+.07*q), (-.80, s*.46, -.02+.12*q)], .008, _c('f4ead8', .6), H_) for q in (-1, 0, 1)]
        sph(.15, F_, b, (-.28, s*.24, -.60), (.8, .8, 1.3)); sph(.10, R_, b, (-.34, s*.24, -.78), (1.5, .8, .5)); sph(.24, F_, b, (.62, s*.34, -.52), (1.15, .7, 1.1)); sph(.12, R_, b, (.50, s*.38, -.74), (1.9, .8, .5))
    T_ = empty(b, (.92, 0, -.20)); tube([(0, 0, 0), (.30, .0, -.06), (.55, 0, .18), (.68, 0, .48)], .06, R_, T_)
    def an(u): w = 2*math.pi*u; b.rotation_euler = (0, 0, rad(26+3*sn(w))); H_.rotation_euler = (0, rad(5*sn(2*w)), rad(9*sn(w))); T_.rotation_euler = (0, rad(7*sn(2*w)), 0); b.location.z = .015*sn(4*w)
    return an
@M('erdbau', (5.4, 7.6, 0, 0), 3, anim='still', px=1900)
def _(J):     # Erdreich im Schnitt: Hoehle Mitte (0, -.75), Gang steigt nach rechts zur Oberflaeche bei (1.55, 2.0); Gras oben
    import numpy as np; nx, nz = 620, 800; X = np.linspace(-3.1, 3.1, nx); top = lambda x: 2.02+.06*sn(x*1.7)+.05*noise.noise(Vector((x*2.1, 1, 3))); V_ = []
    gang = [(.9, -.45), (1.55, .15), (1.80, .95), (1.62, 2.3)]
    def tief(x, z):
        n = .10*noise.noise(Vector((x*1.6, z*1.6, 5))); d = ((x/1.72)**2+((z+.80)/1.02)**2)**.5-1+n; g = 9
        for (x0, z0), (x1, z1) in zip(gang, gang[1:]): dx, dz = x1-x0, z1-z0; t = min(1, max(0, ((x-x0)*dx+(z-z0)*dz)/(dx*dx+dz*dz))); g = min(g, ((x-x0-t*dx)**2+(z-z0-t*dz)**2)**.5)
        d = min(d, (g-.36)/.9+n); return min(1, max(0, -d/.16))
    for j in range(nz):
        for x in X: z = -4.0+(top(x)+4.0)*j/(nz-1); k = tief(x, z); k = k*k*(3-2*k); V_.append((x, 1.05*k+(.10*noise.noise(Vector((x*1.3, z*1.3, 1)))+.05*noise.noise(Vector((x*5, z*5, 2)))+.02*noise.noise(Vector((x*16, z*16, 3))))*(1-.4*k), z))
    I = np.arange(nx*nz).reshape(nz, nx); f = np.stack([I[:-1, :-1], I[:-1, 1:], I[1:, 1:], I[1:, :-1]], -1).reshape(-1, 4); me = bpy.data.meshes.new('b'); me.from_pydata(V_, [], f.tolist()); o = bpy.data.objects.new('b', me); C.objects.link(o)
    m = _c('7a4e30', .95, .02, bump=.7, bscale=16); n_ = m.node_tree.nodes; l = m.node_tree.links; co = n_.new('ShaderNodeTexCoord'); se = n_.new('ShaderNodeSeparateXYZ'); mr = n_.new('ShaderNodeMapRange'); ra = n_.new('ShaderNodeValToRGB'); mr.inputs['From Min'].default_value = -4; mr.inputs['From Max'].default_value = 2.1; E_ = ra.color_ramp.elements; E_[0].color = srgb('4a2c1e'); E_[1].position = .93; E_[1].color = srgb('8a5a36'); q = E_.new(.985); q.color = srgb('3d2a1c'); l.new(co.outputs['Object'], se.inputs[0]); l.new(se.outputs[2], mr.inputs[0]); l.new(mr.outputs[0], ra.inputs['Fac']); l.new(ra.outputs[0], n_['Principled BSDF'].inputs['Base Color']); fin(o, m, None)
    from random import Random; Q_ = Random(4)
    for i in range(46):
        x, z = Q_.uniform(-2.7, 2.7), Q_.uniform(-3.7, 1.6)
        if tief(x, z) > 0 or tief(x+.2, z) > 0 or tief(x-.2, z) > 0: continue
        s = sph(Q_.uniform(.06, .19), _c(Q_.choice(['9a8878', '7c6e66', 'b5a48e']), .8, .1, bump=.4, bscale=14), None, (x, -.02, z), (1.3, .6, .9), seg=24); _noisy(s, .18, 2.2, i)
    [tube([(x, -.06, top(x)-.05), (x+.12*q_, -.09, top(x)-.45), (x-.10*q_, -.08, top(x)-.85), (x+.05*q_, -.06, top(x)-1.15)], .028, _c('c8a070', .9), None) for x, q_ in ((-2.3, 1), (-1.7, -1), (-.9, 1), (-.2, -1), (.6, 1), (2.5, -1))]
    G_ = [_c(c, .7, .1) for c in ('5fae3c', '4c9434', '74c24a')]
    for i in range(420): x = Q_.uniform(-3, 3); (1.28 < x < 1.98) or cone(.035, .003, Q_.uniform(.16, .40), G_[i % 3], None, (x, Q_.uniform(-.14, .25), top(x)+.10), (rad(Q_.uniform(-16, 16)), rad(Q_.uniform(-22, 22)), 0), bev=0)
@M('glasperle', (1.3, 1.3, 0, 0), 0, anim='still', px=220)
def _(J): sph(.5, _c('7a5a2c', .05, 1), None); sph(.16, _c('ffe9b8', .2, 1), None, (-.17, -.42, .20), (1, .4, 1))
