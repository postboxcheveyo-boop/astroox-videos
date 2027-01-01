"""Vulkan: Lavasee mit Kruste (fuellt das Bild), Kraterwand, Lavabrocken, Eimer mit Lava und mit Wasser, Baumstamm, Paket mit Essensresten, Feldstiefel, Surfbrett, Geologe und Kollege im Hitzeanzug (31.12.2026, Short vulkan-spawn)"""
ROLLEN['geologe'] = dict(skin='hell', hair='6b4a2c', style='kurz', top='e9dfc6', leg='c9b98f', shoe='6b4326', out='hemd', bart='schnauz', h=1.10)
ROLLEN['kollege'] = dict(skin='mittel', hair='1d1412', style='kurz', top='2f8f9f', leg='3b4a63', shoe='6b4326', out='hemd', h=1.08)
def _glut(c='ff5a00', e=.75): return mat(c, .5, emit=e, coat=0)
@M('lavasee', (5.4, 4.2, 0, -1.6), 13, anim='still', px=1500)
def _(J):     # dunkle Krustenplatten, dazwischen gluehende Risse, bis zum Horizont
    import numpy as np; RR = 7.0; nx, nt = 900, 900; X = np.linspace(-.44, .44, nx); T_ = np.linspace(-.12, 1.05, nt); V_ = []
    def ho(v):
        q = v*4.6+Vector((2.3, 6.1, 0)); q += .42*noise.noise_vector(v*6); d, p = noise.voronoi(q); k = d[1]-d[0]; zel = noise.cell(p[0]*3.3+Vector((7, 1, 2))); br = .055+.16*max(0, noise.noise(v*2.0))
        e = min(1, max(0, (k-br)/.05)); return -.055+e*(.085+.035*zel)+e*(.030*noise.noise(v*11)+.012*noise.noise(v*38))
    for t in T_:
        for x in X: q = (1-x*x)**.5; d = Vector((x, -sn(t)*q, cs(t)*q)); r = RR+ho(d); V_.append((d.x*r, d.y*r, d.z*r))
    I = np.arange(nx*nt).reshape(nt, nx); f = np.stack([I[:-1, :-1], I[1:, :-1], I[1:, 1:], I[:-1, 1:]], -1).reshape(-1, 4); me = bpy.data.meshes.new('b'); me.from_pydata(V_, [], f.tolist()); o = bpy.data.objects.new('b', me); C.objects.link(o); fin(o, _c('43292b', .8, .15, bump=.5, bscale=24), None, (0, 0, -RR))
    m = mat('ff5a08', .5, emit=.75, coat=0); n = m.node_tree.nodes; l = m.node_tree.links; tx = n.new('ShaderNodeTexNoise'); tx.inputs['Scale'].default_value = 3.2; tx.inputs['Detail'].default_value = 4; ra = n.new('ShaderNodeValToRGB'); ra.color_ramp.elements[0].position = .36; ra.color_ramp.elements[0].color = srgb('c81c00'); ra.color_ramp.elements[1].position = .66; ra.color_ramp.elements[1].color = srgb('ff9a10'); co = n.new('ShaderNodeTexCoord'); l.new(co.outputs['Object'], tx.inputs['Vector']); l.new(tx.outputs[0], ra.inputs['Fac']); b = n['Principled BSDF'].inputs; l.new(ra.outputs[0], b['Base Color']); l.new(ra.outputs[0], b['Emission Color'])
    bpy.ops.mesh.primitive_uv_sphere_add(radius=RR-.012, segments=256, ring_count=128); fin(bpy.context.object, m, None, (0, 0, -RR))
@M('kraterwand', (6.2, 3.2, 0, .55), 4, anim='still', px=1500)
def _(J):     # Felswand rundum mit zackigem Rand, unten vom Schein der Lava rot
    import numpy as np; nx, nz = 520, 260; X = np.linspace(-3.3, 3.3, nx); V_ = []
    for j in range(nz):
        for x in X:
            top = 1.35+.42*noise.noise(Vector((x*.9, 3, 1)))+.20*noise.noise(Vector((x*2.8, 7, 1)))+.42*(abs(x)/3.3)**2; u = j/(nz-1); z = -1.1+(top+1.1)*u; st = math.floor(z*4+1.2*noise.noise(Vector((x*.8, z, 4))))/4
            y = .9*u+.55*noise.noise(Vector((x*1.1, z*.5, 2)))+.30*noise.noise(Vector((x*3.2, z*1.1, 5)))+.10*noise.noise(Vector((x*9, z*6, 6)))+.16*st-.9*(abs(x)/3.3)**2; V_.append((x, y, z))
    I = np.arange(nx*nz).reshape(nz, nx); f = np.stack([I[:-1, :-1], I[:-1, 1:], I[1:, 1:], I[1:, :-1]], -1).reshape(-1, 4); me = bpy.data.meshes.new('b'); me.from_pydata(V_, [], f.tolist()); o = bpy.data.objects.new('b', me); C.objects.link(o)
    m = _c('6a4440', .9, .03, bump=.6, bscale=12); n = m.node_tree.nodes; l = m.node_tree.links; co = n.new('ShaderNodeTexCoord'); se = n.new('ShaderNodeSeparateXYZ'); ra = n.new('ShaderNodeValToRGB'); mr = n.new('ShaderNodeMapRange'); mr.inputs['From Min'].default_value = -1.1; mr.inputs['From Max'].default_value = 1.4
    for e, (p, c) in zip(ra.color_ramp.elements, ((0, 'ff5a18'), (.55, '000000'))): e.position = p; e.color = srgb(c)
    l.new(co.outputs['Object'], se.inputs[0]); l.new(se.outputs[2], mr.inputs[0]); l.new(mr.outputs[0], ra.inputs['Fac']); b = n['Principled BSDF'].inputs; l.new(ra.outputs[0], b['Emission Color']); b['Emission Strength'].default_value = .55; fin(o, m, None)
@M('lavabrocken', (1.5, 1.5, 0, 0), 8, anim='spin', frames=36, px=320)
def _(J):     # fliegender Klecks: gluehend mit dunklen Krustenstuecken
    o = sph(.5, _glut(), None, (0, 0, 0), (1.05, .95, 1.1), seg=64); _noisy(o, .30, 1.6, 3); o = sph(.485, _c('4a2a28', .8, .1, bump=.4, bscale=16), None, (0, 0, 0), (1.05, .95, 1.1), seg=64); _noisy(o, .62, 2.4, 9); o.scale = (.93, .86, .98)
@M('eimer_lava', (2.5, 2.9, 0, .22), 26, amp=8, px=900)
def _(J):
    _neimer(False); o = cyl(.775, .10, _glut(), None, (0, 0, .42), bev=.04); from random import Random; R_ = Random(3)
    for i in range(7): a = i*.9; r = R_.uniform(.15, .55); q = sph(R_.uniform(.10, .19), _c('43292b', .8, .15, bump=.4, bscale=18), None, (r*cs(a), r*sn(a), .475), (1.3, 1, .25), seg=32); _noisy(q, .25, 3, i)
    [tube([(.80*cs(a), .80*sn(a), .50), (.86*cs(a), .86*sn(a), .42), (.76*cs(a), .76*sn(a), .42-L_)], .07, _glut()) for a, L_ in ((-1.95, .55), (-1.2, .34), (-.75, .7))]
@M('eimer_wasser', (2.5, 2.9, 0, .22), 26, amp=8, px=900)
def _(J):
    _neimer(False); cyl(.775, .10, mat('39b6ff', .06, coat=1, emit=.15), None, (0, 0, .42), bev=.04); [torus(r_, .014, mat('d8f4ff', .1, coat=1), None, (.1, -.05, .475), scale=(1, 1, .5)) for r_ in (.20, .42)]
@M('baumstamm', (4.4, 2.2, 0, 0), 14, amp=9, px=1100, yaw=-30)
def _(J):     # schwimmender Stamm, Schnittflaeche rechts
    R_ = _c('8a5530', .85, .05, bump=.8, bscale=10); o = cyl(.52, 3.3, R_, None, (0, 0, 0), (0, rad(90), 0), bev=.05, v=128); [cyl(.47, .04, _c('e9b878', .7, .1), None, (s*1.66, 0, 0), (0, rad(90), 0), bev=.01) for s in (-1, 1)]; [torus(r_, .014, _c('a86a38', .7), None, (1.685, 0, 0), (0, rad(90), 0)) for r_ in (.12, .22, .32, .41)]
    [tube([(x, -.30, .30), (x+.1*k, -.45, .62), (x+.22*k, -.5, .80)], .10, R_) for x, k in ((-.7, -1), (.55, 1))]; g = _c('5fc05a', .6, .3); [sph(.17, g, None, (.80+.13*i, -.55, .92+.05*(i % 2)), (1.3, .35, .7), (0, rad(-25+40*i), 0)) for i in range(2)]
    from random import Random; Q_ = Random(2); [sph(Q_.uniform(.07, .13), _c('6fae4a', .9, 0), None, (Q_.uniform(-1.4, 1.3), Q_.uniform(-.35, .1), .47), (1.5, 1, .4), seg=20) for _ in range(16)]
@M('essenspaket', (2.8, 3.0, 0, .12), 14, amp=16, px=820)
def _(J):     # offene Kartonkiste mit Essensresten
    K_ = _c('c98f55', .85, .03, bump=.15, bscale=8); D_ = _c('a8703c', .9, .02); box((1.7, 1.25, 1.25), K_, None, (0, 0, -.45), bev=.03); box((1.62, 1.16, .05), _c('6b4326', .9, 0), None, (0, 0, .175), bev=.01)
    for s in (-1, 1): box((.62, 1.25, .05), K_, None, (s*1.08, 0, .30), (0, rad(-s*28), 0), bev=.02)
    box((1.7, .5, .05), K_, None, (0, -.82, .05), (rad(38), 0, 0), bev=.02); box((.24, .02, 1.25), _c('f0d8a8', .5, .4), None, (0, -.632, -.45), bev=.005)
    B_ = _c('ffd23e', .45, .4); [tube([(-.55, -.25-.12*i, .22), (-.72+.05*i, -.28-.12*i, .62), (-.45+.05*i, -.28-.12*i, .98)], .12, B_) for i in range(2)]; sph(.27, _c('e8453f', .25, .9), None, (.02, -.36, .42)); tube([(.02, -.36, .66), (.06, -.36, .80)], .025, D_); sph(.36, _c('c98a48', .7, .1, bump=.2), None, (.48, -.05, .42), (1.2, .9, .9)); [tube([(.25+.2*i, -.36, .60), (.34+.2*i, -.30, .73), (.43+.2*i, -.15, .74)], .025, _c('f3d3a0', .8)) for i in range(3)]
    tube([(.12, .15, .2), (.10, .15, 1.0)], .10, _c('ff8a2e', .5, .3)); [tube([(.10, .15, .98), (.10+.18*k, .15, 1.28)], .05, _c('58b04a', .6)) for k in (-1, 0, 1)]
@M('feldstiefel', (2.6, 3.0, 0, 0), 12, amp=16, px=820)
def _(J):     # brauner Lederstiefel eines Geologen, unten angesengt
    L_ = _c('9a5f34', .55, .3, bump=.35, bscale=12); S_ = _c('2b2226', .7, .2); Y_ = _c('ffd23e', .5, .4); o = lathe([(.0, -.55), (.50, -.55), (.47, -.2), (.45, .3), (.49, .95), (.52, 1.12), (.45, 1.14), (.42, 1.0), (.40, .6), (0, .55)], L_, None, (-.35, 0, 0), sy=.85); torus(.50, .075, _c('e8d2a0', .9, 0, bump=.4, bscale=20), None, (-.35, 0, 1.10), scale=(1, .85, .8))
    o = sph(.52, L_, None, (.32, 0, -.62), (1.35, .82, .78)); box((1.75, .86, .20), S_, None, (.12, 0, -1.06), bev=.09); [box((.17, .88, .13), S_, None, (-.62+.29*i, 0, -1.20), bev=.03) for i in range(6)]
    [tube([(-.05+.10*i, -.36, .62-.27*i), (.10+.10*i, -.10, .72-.27*i), (-.05+.10*i, .30, .62-.27*i)], .035, Y_) for i in range(5)]; [tube([(.02, -.33, .80), (.02+k*.28, -.48, 1.0), (.02+k*.34, -.46, .66), (.02, -.34, .74)], .03, Y_) for k in (-1, 1)]
    A_ = _c('3a2826', .9, 0, bump=.5, bscale=16); q = sph(.525, A_, None, (.42, 0, -.70), (1.22, .84, .70)); _noisy(q, .10, 2.6, 5); [sph(r_, _glut(), None, p, (1.4, .6, .6), seg=20) for r_, p in ((.07, (.75, -.36, -.72)), (.05, (.30, -.43, -.80)), (.06, (1.0, -.18, -.62)), (.045, (-.35, -.42, -.95)))]
@M('surfbrett', (1.9, 4.2, 0, 0), 0, amp=16, px=900)
def _(J):
    P_ = [(.55*sn(a)*(1-.25*cs(a)), 1.85*cs(a)) for a in [2*math.pi*i/80 for i in range(80)]]; outline(P_, .20, _c('fff3dc', .2, 1), None, (0, 0, 0), .08); outline([(x*.80, z*.86) for x, z in P_], .05, _c('27b6d6', .2, 1), None, (0, -.09, 0), .015); outline([(x*.52, z*.70) for x, z in P_], .05, _c('ffd23e', .2, 1), None, (0, -.115, 0), .015); box((.07, .04, 3.3), _c('e8453f', .3), None, (0, -.15, 0), bev=.01)
