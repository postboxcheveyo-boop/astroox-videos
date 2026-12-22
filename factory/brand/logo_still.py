"""3D-Logo («a» mit Umlaufbahn) und Schriftzuege, durchsichtig: python3 logo_still.py OUT"""
import sys, os, math; OUT = sys.argv[1]
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'blender')); A = sys.argv; sys.argv = ['x', OUT, '[]']
import bpy; from mathutils import Vector
F = '/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf'
def srgb(h): v = [int(h[i:i+2], 16)/255 for i in (0, 2, 4)]; return tuple(c/12.92 if c <= .04045 else ((c+.055)/1.055)**2.4 for c in v)+(1,)
def go(name, txt, w, h, lens, col='fff3df', side='c4551a', tilt=(0, 0, 0), ring=False, size=1.0, split=None):
    bpy.ops.wm.read_factory_settings(use_empty=True); S = bpy.context.scene; C = S.collection
    def mat(c, ro=.25, co=.8):
        m = bpy.data.materials.new('m'); m.use_nodes = True; b = m.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value = srgb(c); b.inputs['Roughness'].default_value = ro; b.inputs['Coat Weight'].default_value = co; return m
    fc = bpy.data.curves.new('t', 'FONT'); fc.body = txt; fc.font = bpy.data.fonts.load(F); fc.size = size; fc.extrude = .14*size; fc.align_x = 'CENTER'; fc.align_y = 'CENTER'
    o = bpy.data.objects.new('t', fc); C.objects.link(o); fc.materials.append(mat(col)); fc.materials.append(mat(side, .4, .4))
    bpy.context.view_layer.objects.active = o; o.select_set(True); bpy.ops.object.convert(target='MESH'); bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.mesh.remove_doubles(threshold=.0005); bpy.ops.mesh.dissolve_limited(angle_limit=math.radians(1)); bpy.ops.object.mode_set(mode='OBJECT')
    me = o.data; xs = [v.co.x for v in me.vertices]; ys = [v.co.y for v in me.vertices]; cx, cy = (min(xs)+max(xs))/2, (min(ys)+max(ys))/2
    for v in me.vertices: v.co.x -= cx; v.co.y -= cy
    for p in me.polygons: p.material_index = 0 if p.normal.z > .9 else 1
    b = o.modifiers.new('b', 'BEVEL'); b.width = .026*size; b.segments = 5; b.limit_method = 'ANGLE'; b.angle_limit = math.radians(40); b.harden_normals = True
    o.rotation_euler = tuple(math.radians(x) for x in (90+tilt[0], tilt[1], tilt[2]))
    if ring:
        bpy.ops.mesh.primitive_torus_add(major_radius=1.0, minor_radius=.042, major_segments=160, minor_segments=24); t = bpy.context.object; t.data.materials.append(mat('ff7a26')); t.rotation_euler = (math.radians(20), math.radians(-24), 0); bpy.ops.object.shade_smooth()
        a = math.radians(-24); bpy.ops.mesh.primitive_uv_sphere_add(radius=.15, segments=64, ring_count=32); q = bpy.context.object; q.data.materials.append(mat('ffb03a')); q.parent = t; q.location = (math.cos(a), math.sin(a), 0); bpy.ops.object.shade_smooth()
    def light(k, e, c, loc, s=1):
        d = bpy.data.lights.new(k, k); d.energy = e; d.color = srgb(c)[:3]
        if k == 'SUN': d.angle = math.radians(2)
        else: d.size = s
        L = bpy.data.objects.new(k, d); C.objects.link(L); L.location = loc; L.rotation_euler = (-Vector(loc)).to_track_quat('-Z', 'Y').to_euler()
    light('SUN', 4.2, 'fff1dc', (-5, -7, 6)); light('AREA', 160, '5f8dff', (-4, -1, -3), 3); light('AREA', 160, 'ff9a55', (5, -1, -1), 3); light('AREA', 120, 'ffffff', (0, -6, 4), 3)
    w_ = bpy.data.worlds.new('w'); S.world = w_; w_.use_nodes = True; w_.node_tree.nodes['Background'].inputs[0].default_value = (.12, .12, .2, 1); w_.node_tree.nodes['Background'].inputs[1].default_value = 1
    cd = bpy.data.cameras.new('c'); cam = bpy.data.objects.new('c', cd); C.objects.link(cam); S.camera = cam; cd.lens = lens; cam.location = (0, -10, 0); cam.rotation_euler = (math.pi/2, 0, 0); cd.sensor_width = 36
    r = S.render; r.engine = 'CYCLES'; c = S.cycles; c.samples = 40; c.use_adaptive_sampling = True; c.adaptive_threshold = .03; c.use_denoising = True; c.denoiser = 'OPENIMAGEDENOISE'; c.max_bounces = 4
    r.resolution_x, r.resolution_y = w, h; r.film_transparent = True; S.view_settings.view_transform = 'Khronos PBR Neutral'; r.image_settings.color_mode = 'RGBA'; r.filepath = f'{OUT}/{name}.png'; bpy.ops.render.render(write_still=True)
go('logo_a', 'a', 1400, 1400, 165, tilt=(4, 0, -14), ring=True, size=2.05)
go('wort', 'astroox', 2000, 620, 138, tilt=(5, 0, 0))
go('extrem', 'DER EXTREMTEST', 2000, 300, 68, col='ffb52e', side='9c3a10', tilt=(5, 0, 0))
