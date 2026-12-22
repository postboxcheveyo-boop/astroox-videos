"""Echte 3D-Schrift (Zahlen, Titel) fuer die astroox-Fabrik, im gleichen Licht wie Oxi.

    python3 text3d.py OUTDIR '[{"id":"km","text":"1600 km","color":"ffffff","side":"ff7a26","size":1.0}, ...]' [SPP]
-> OUTDIR/<id>.png  (RGBA, Hoehe ca. 300 px pro size=1, Breite nach Text)

Poppins Bold, abgerundete Kanten, glaenzende Vorderseite, farbige Seiten, Hauptlicht links oben.
Ein Bild dauert ohne Grafikkarte ca. 3-8 s.
"""
import bpy, sys, json, math, os
from mathutils import Vector
OUT = sys.argv[1]; ITEMS = json.loads(sys.argv[2]); SPP = int(sys.argv[3]) if len(sys.argv) > 3 else 24
FONT = '/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf'
SKY = '/home/claude/sky.exr'

def srgb(h):
    v = [int(h[i:i+2], 16)/255 for i in (0, 2, 4)]
    return tuple(c/12.92 if c <= .04045 else ((c+.055)/1.055)**2.4 for c in v) + (1,)

os.makedirs(OUT, exist_ok=True)
for it in ITEMS:
    bpy.ops.wm.read_factory_settings(use_empty=True); S = bpy.context.scene; C = S.collection
    fc = bpy.data.curves.new('t', 'FONT'); fc.body = it['text']; fc.font = bpy.data.fonts.load(FONT); fc.size = 1.0
    fc.extrude = .16 * it.get('depth', 1.0); fc.bevel_depth = 0; fc.align_x = 'CENTER'; fc.align_y = 'CENTER'
    o = bpy.data.objects.new('t', fc); C.objects.link(o); o.rotation_euler = (math.radians(90), 0, 0)
    def mat(n, col, rough, coat):
        m = bpy.data.materials.new(n); m.use_nodes = True; b = m.node_tree.nodes['Principled BSDF']
        b.inputs['Base Color'].default_value = srgb(col); b.inputs['Roughness'].default_value = rough
        b.inputs['Coat Weight'].default_value = coat; b.inputs['Coat Roughness'].default_value = .06; return m
    front = mat('f', it.get('color', 'ffffff'), .25, .8); side = mat('s', it.get('side', 'ff7a26'), .45, .3)
    fc.materials.append(front); fc.materials.append(side)
    # Vorderseite = Material 0, Seiten/Kanten = Material 1
    bpy.context.view_layer.objects.active = o; o.select_set(True)
    bpy.ops.object.convert(target='MESH'); me = o.data
    bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.mesh.remove_doubles(threshold=.0005)
    bpy.ops.mesh.dissolve_limited(angle_limit=math.radians(1)); bpy.ops.object.mode_set(mode='OBJECT')
    bv = o.modifiers.new('bv', 'BEVEL'); bv.width = .028; bv.segments = 4; bv.limit_method = 'ANGLE'; bv.angle_limit = math.radians(40); bv.use_clamp_overlap = True; bv.harden_normals = False
    bpy.ops.object.modifier_apply(modifier='bv'); me = o.data
    for p in me.polygons:
        nw = (o.matrix_world.to_3x3() @ p.normal)
        p.material_index = 0 if nw.y < -.85 else 1
        p.use_smooth = False
    try: bpy.ops.object.shade_smooth_by_angle(angle=math.radians(35))
    except Exception: pass
    o.rotation_euler = (math.radians(90 + it.get('tilt', 6)), 0, math.radians(it.get('turn', -8)))
    w = bpy.data.worlds.new('w'); S.world = w; w.use_nodes = True; n = w.node_tree.nodes; l = w.node_tree.links; bg = n['Background']
    if os.path.exists(SKY):
        im = n.new('ShaderNodeTexEnvironment'); im.image = bpy.data.images.load(SKY); l.new(im.outputs[0], bg.inputs[0])
    bg.inputs[1].default_value = .6
    def light(kind, e, col, loc, size=1):
        d = bpy.data.lights.new(kind, kind); d.energy = e; d.color = srgb(col)[:3]
        if kind == 'SUN': d.angle = math.radians(2)
        else: d.size = size
        L = bpy.data.objects.new(kind, d); C.objects.link(L); L.location = loc; L.rotation_euler = (Vector((0, 0, 0))-Vector(loc)).to_track_quat('-Z', 'Y').to_euler()
    light('SUN', 4.2, 'fff1dc', (-9, -6, 5)); light('AREA', 130, '5f8dff', (1, 4, 4), 4); light('AREA', 160, 'ff9a55', (4, -2, -1), 2.5); light('AREA', 40, 'ffffff', (-1.5, -6, 2), 1.4)
    bpy.context.view_layer.update()
    bb = [o.matrix_world @ Vector(c) for c in o.bound_box]
    xs = [p.x for p in bb]; zs = [p.z for p in bb]; wdt = max(xs)-min(xs); hgt = max(zs)-min(zs)
    cd = bpy.data.cameras.new('c'); cam = bpy.data.objects.new('c', cd); C.objects.link(cam); S.camera = cam
    cd.type = 'ORTHO'; pad = 1.25; cd.ortho_scale = max(wdt, hgt) * pad
    cam.location = ((max(xs)+min(xs))/2, -10, (max(zs)+min(zs))/2); cam.rotation_euler = (math.pi/2, 0, 0)
    px_per = 300 * it.get('size', 1.0) / max(hgt, .5)
    r = S.render; r.engine = 'CYCLES'; cy = S.cycles; cy.device = 'CPU'; cy.samples = SPP; cy.use_denoising = True
    r.resolution_x = int(wdt * pad * px_per) if wdt >= hgt else int(hgt * pad * px_per * wdt / hgt + 40)
    r.resolution_y = int(hgt * pad * px_per) if wdt >= hgt else int(hgt * pad * px_per)
    if wdt >= hgt: cd.sensor_fit = 'HORIZONTAL'
    r.film_transparent = True; r.image_settings.file_format = 'PNG'; r.image_settings.color_mode = 'RGBA'
    S.view_settings.view_transform = 'AgX'; S.view_settings.look = 'AgX - Medium High Contrast'; S.view_settings.exposure = .1
    r.filepath = os.path.abspath(f"{OUT}/{it['id']}.png"); bpy.ops.render.render(write_still=True)
    print('TXT', it['id'], r.resolution_x, r.resolution_y, flush=True)
