"""Aufgeschnittene Himmelskoerper: sichtbare Schichten im richtigen Groessenverhaeltnis. Farben sind Schema."""
SCHICHT = {     # (Aussenradius 0..1, Farbe, leuchten) von aussen nach innen; Aussenhaut = Textur
 'erde': ('earth', [(1, '8a5a3c', 0), (.988, 'd8582a', .10), (.90, 'ee7a26', .16), (.546, 'ffb32e', .45), (.192, 'fff0b0', .9)]),
 'mars': ('mars', [(1, '8a4a34', 0), (.985, 'b8643c', .05), (.54, 'ffb03a', .4)]), 'mond': ('moon', [(1, 'a9a9b2', 0), (.975, '8f7f78', .03), (.27, 'e88a3a', .25), (.19, 'ffb84a', .4), (.14, 'fff0b0', .7)]),
 'jupiter': ('jupiter', [(1, 'e0b080', 0), (.97, 'd08a5a', .06), (.80, '5a7ac0', .10), (.40, '8f8aa8', .12), (.18, 'ffc06a', .5)]), 'sonne': ('sun', [(1, 'ffb020', .5), (.98, 'ff7a10', .5), (.70, 'ffb82a', .7), (.25, 'fffbe0', 1.4)]),
 'saturn': ('saturn', [(1, 'e8cf98', 0), (.97, 'd0a870', .05), (.50, '6f86b8', .1), (.24, 'ffc06a', .4)]), 'eismond': ('europa', [(1, 'dfeaf4', 0), (.985, 'bfe0f6', .04), (.935, '1f7fe0', .3), (.90, '8a6a5a', 0), (.38, 'ffb04a', .3)])}
def _schnitt(nm, tex):
    import bmesh; pfad = os.path.join(os.path.dirname(os.path.abspath(__file__ if '__file__' in globals() else sys.argv[0])), '..'); base = next(b_ for b_ in ('assets/3d/planets', '../assets/3d/planets', os.path.join(pfad, 'assets/3d/planets'), '/home/claude/astroox-videos/factory/assets/3d/planets') if os.path.exists(b_)); f_ = f'{base}/{tex}.jpg' if tex != 'earth' else f'{base}/../../../blender/textures/earth-blue-marble.jpg'
    E = empty(None); E.rotation_euler = (rad(20), 0, rad(-42)); L_ = SCHICHT[nm][1]
    bpy.ops.mesh.primitive_uv_sphere_add(radius=1, segments=128, ring_count=64); o = bpy.context.object; bm = bmesh.new(); bm.from_mesh(o.data); bmesh.ops.delete(bm, geom=[q for q in bm.faces if q.calc_center_median().x > 0 and q.calc_center_median().y < 0 and q.calc_center_median().z > 0], context='FACES'); bm.to_mesh(o.data); bm.free()
    m = mat('ffffff', .75, coat=.05, emit=.0); nt = m.node_tree; t_ = nt.nodes.new('ShaderNodeTexImage'); t_.image = bpy.data.images.load(os.path.abspath(f_)); b_ = nt.nodes['Principled BSDF']; nt.links.new(t_.outputs[0], b_.inputs['Base Color'])
    if nm == 'sonne': nt.links.new(t_.outputs[0], b_.inputs['Emission Color']); b_.inputs['Emission Strength'].default_value = .9
    fin(o, m, E); R_ = [q[0] for q in L_]+[0]; k = 48
    for i, (r1, c, e_) in enumerate(L_):     # drei Schnittflaechen als Viertelringe
        r0 = R_[i+1]; M_ = mat(c, .6, coat=.15, emit=e_, bump=.12, bscale=6)
        for ax in range(3):
            v = []
            for j in range(k+1):
                a = j/k*math.pi/2
                for r_ in (r0, r1): p_, q_ = r_*cs(a), r_*sn(a); v.append(((0, -p_, q_), (p_, 0, q_), (p_, -q_, 0))[ax])
            me = bpy.data.meshes.new('q'); me.from_pydata(v, [], [(2*j, 2*j+1, 2*j+3, 2*j+2) for j in range(k)]); o = bpy.data.objects.new('q', me); C.objects.link(o); fin(o, M_, E, smooth=False); so = o.modifiers.new('s', 'SOLIDIFY'); so.thickness = .004*(1+i)
    sph(L_[-1][0]*.985, mat(L_[-1][1], .5, emit=L_[-1][2]), E); return E
for _n in SCHICHT:
    @M('schnitt_'+_n, (2.2, 2.2, 0, 0), 0, anim='sway', amp=9, px=760, planet=_n)
    def _(J): _schnitt(J['planet'], SCHICHT[J['planet']][0])
