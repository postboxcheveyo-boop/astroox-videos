"""Erzeugt die .blend-Dateien aus den Original-Skripten und backt die Animation als Keyframes ein.
Aufruf: python3 blend_export.py ringe|saturn|figur|alpen|asteroid ZIEL.blend
Erwartet die Ordner wie in README.md beschrieben (/home/claude, /home/claude/v2)."""
import sys, os, json
MODE, OUT = sys.argv[1], os.path.abspath(sys.argv[2]); os.environ['LAYER'] = 'char'
os.chdir('/home/claude')
import bpy
FONT = '/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf'

def save():
    for i in bpy.data.images:
        if i.source == 'FILE' and i.filepath: i.filepath = '//../textures/sky.exr'
    for v in bpy.data.fonts:
        if v.filepath not in ('', '<builtin>'): v.pack()
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    bpy.ops.wm.save_as_mainfile(filepath=OUT, compress=True, relative_remap=False)
    print('GESPEICHERT', OUT, os.path.getsize(OUT)//1024, 'KB')

def bake(G, n):
    """G = Namensraum des Szenen-Skripts, n = Anzahl Bilder"""
    import numpy as np
    g_face, onv, head, BLUE = G['face'], G['onv'], G['head'], G['BLUE']; last = {}
    src = G['MOUTH']; me = lambda: [tuple(v.co) for v in src.data.vertices]
    def faces(): return [tuple(p.vertices) for p in src.data.polygons]
    def snap(name, shapes):
        o = bpy.data.objects.new(name, bpy.data.meshes.new(name)); G['C'].objects.link(o); o.parent = head; o.data.materials.append(BLUE)
        o.data.from_pydata(shapes[0][1], [], shapes[0][2]); m = o.modifiers.new('s', 'SOLIDIFY'); m.thickness = .015; o.shape_key_add(name='Basis')
        for nm, vs, _ in shapes[1:]:
            k = o.shape_key_add(name=nm); k.data.foreach_set('co', np.array(vs, np.float32).ravel())
        return o
    LV = [0, .25, .5, .75, 1.]; sh = []
    for a in LV: g_face(1, 0, a); sh.append(('mund_%d' % (a*100), me(), faces()))
    M = {'talk': snap('Mund_sprechen', sh)}
    if 'face_o' in G:
        G['face_o'](.06); M['o'] = snap('Mund_staunen', [('Basis', me(), faces())]); G['face_sad'](); M['sad'] = snap('Mund_traurig', [('Basis', me(), faces())])
    def w_face(h, b, mo): last.update(k='talk', mo=mo); g_face(h, b, mo)
    G['face'] = w_face
    for fn, k in (('face_o', 'o'), ('face_sad', 'sad')):
        if fn in G:
            def w(*a, _f=G[fn], _k=k): last['k'] = _k; _f(*a)
            G[fn] = w
    skip = set(M.values()) | {src}
    objs = [o for o in bpy.data.objects if o not in skip]; tubes = [o for o in objs if o.type == 'CURVE' and o.data.splines[0].type == 'BEZIER']; lamps = [o for o in objs if o.type == 'LIGHT']; mats = []
    rec = {}
    def put(owner, path, idx, val): rec.setdefault((owner, path, idx), []).append(val)
    cd = G['cd']; bgn = G['bg']
    for f in range(n):
        G['pose'](f); bpy.context.view_layer.update()
        for o in objs:
            for i in range(3): put(o, 'location', i, o.location[i]); put(o, 'scale', i, o.scale[i])
            if o.rotation_mode == 'QUATERNION':
                for i in range(4): put(o, 'rotation_quaternion', i, o.rotation_quaternion[i])
            else:
                for i in range(3): put(o, 'rotation_euler', i, o.rotation_euler[i])
            put(o, 'hide_render', 0, float(o.hide_render)); put(o, 'hide_viewport', 0, float(o.hide_render))
        for o in tubes:
            put(o.data, 'bevel_depth', 0, o.data.bevel_depth)
            for j, b in enumerate(o.data.splines[0].bezier_points):
                for a in ('co', 'handle_left', 'handle_right'):
                    v = getattr(b, a)
                    for i in range(3): put(o.data, f'splines[0].bezier_points[{j}].{a}', i, v[i])
        for o in lamps:
            put(o.data, 'energy', 0, o.data.energy)
            for i in range(3): put(o.data, 'color', i, o.data.color[i])
        put(cd, 'dof.focus_distance', 0, cd.dof.focus_distance)
        for k, o in M.items():
            on = 1. if last['k'] == k else 0.
            for i in range(3): put(o, 'scale', i, on or .0001)
        x = min(1, max(0, last['mo']))*4; lo = min(3, int(x)); fr = x-lo
        for j in range(1, 5): put(M['talk'].data.shape_keys, f'key_blocks["mund_{int(LV[j]*100)}"].value', 0, (1-fr) if j == lo else fr if j == lo+1 else 0.)
    # Handles frei, damit die eingebackenen Werte gelten
    for o in tubes:
        for b in o.data.splines[0].bezier_points: b.handle_left_type = b.handle_right_type = 'FREE'
    cnt = 0; fx = np.arange(n, dtype=np.float32); bpy.context.scene.frame_set(0)
    for (ow, path, idx), v in rec.items():
        v = np.array(v, np.float32)
        if np.ptp(v) < 1e-7: # konstant -> nur setzen
            tgt, _, at = path.rpartition('.'); q = ow.path_resolve(tgt) if tgt else ow; c = getattr(q, at)
            if at in ('hide_render', 'hide_viewport'): setattr(q, at, bool(v[0]))
            elif hasattr(c, '__len__'): c[idx] = float(v[0])
            else: setattr(q, at, float(v[0]))
            continue
        tgt, _, at = path.rpartition('.'); q = ow.path_resolve(tgt) if tgt else ow; vec = hasattr(getattr(q, at), '__len__')
        (q.keyframe_insert(at, index=idx, frame=0) if vec else q.keyframe_insert(at, frame=0))
        ad = ow.animation_data; bag = ad.action.layers[0].strips[0].channelbag(ad.action_slot); fc = bag.fcurves.find(path, index=idx)
        fc.keyframe_points.add(n-len(fc.keyframe_points)); fc.keyframe_points.foreach_set('co', np.column_stack([fx, v]).ravel()); fc.keyframe_points.foreach_set('interpolation', [0 if at.startswith('hide') else 1]*n); fc.update(); cnt += 1
    bpy.data.objects.remove(src); S = bpy.context.scene; S.frame_start, S.frame_end = 0, n-1; S.render.fps = 24; print('Kurven', cnt)

if MODE in ('ringe', 'figur'):
    sys.argv = ['x', 'tmp', '8', '1,2']; s = open('/home/claude/v2/oxi.py').read(); s = s[:s.index('os.makedirs(')]
    G = {'__name__': 'ringe'}; exec(s, G)
    if MODE == 'ringe': bake(G, G['T0']['N'])
    else:
        G['pose'](600); G['SAD'][0] = 0; G['root'].location = (0, 0, 0); G['root'].rotation_euler = G['head'].rotation_euler = (0, 0, 0); p = G['P']('down', 0)
        G['arm'](0, p[0], p[1]); G['arm'](1, p[2], p[3]); G['face2'](0, 0, 0, 1); G['cam'].location = (0, -10, 0); bpy.data.objects.remove(G['HILL'])
        r = bpy.context.scene.render; r.use_border = False
elif MODE == 'saturn':
    sys.argv = ['x', 'tmp', '720', '1280', '24', '1,2']; s = open('scene.py').read(); s = s[:s.index('def tree(o)')]
    G = {'__name__': 'saturn'}; exec(s, G); r = bpy.context.scene.render; r.engine = 'CYCLES'; bpy.context.scene.cycles.samples = 24; bpy.context.scene.cycles.use_denoising = True
    r.resolution_x, r.resolution_y = 720, 1280; v = bpy.context.scene.view_settings; v.view_transform = 'AgX'; v.look = 'AgX - Medium High Contrast'; v.exposure = .2; bake(G, 254)
elif MODE in ('alpen', 'asteroid'):
    s = open('/home/claude/v2/' + dict(alpen='terr.py', asteroid='rock.py')[MODE]).read()
    s = s[:s.index("R.filepath=")] if MODE == 'alpen' else s[:s.index('for f in range(24)')]
    exec(s, {'__name__': 'x'})
bpy.context.scene.render.use_border = False; bpy.context.scene.render.filepath = '//render/'
save()
