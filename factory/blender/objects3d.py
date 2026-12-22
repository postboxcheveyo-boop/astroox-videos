"""3D-Objekte (Spielzeug-Look wie Oxi) als Drehbilder mit Alpha fuer die astroox-Fabrik.

    python3 objects3d.py OUTDIR NAME [FRAMES] [SIZE] [SPP]     -> OUTDIR/NAME/0000.png ...
    NAME: probe (Raumsonde, New-Horizons-artig), rocket, satellite, capsule, telescope, ufo_rock (Asteroid)
FRAMES Drehbilder ueber eine volle Umdrehung (Standard 48), SIZE Pixel (Standard 640).
"""
import bpy, sys, math, os
from mathutils import Vector, noise
OUT, NAME = sys.argv[1], sys.argv[2]
NF = int(sys.argv[3]) if len(sys.argv) > 3 else 48; SZ = int(sys.argv[4]) if len(sys.argv) > 4 else 640; SPP = int(sys.argv[5]) if len(sys.argv) > 5 else 12
SKY = '/home/claude/sky.exr'
bpy.ops.wm.read_factory_settings(use_empty=True); S = bpy.context.scene; C = S.collection
def srgb(h):
    v = [int(h[i:i+2], 16)/255 for i in (0, 2, 4)]
    return tuple(c/12.92 if c <= .04045 else ((c+.055)/1.055)**2.4 for c in v) + (1,)
def mat(n, col, rough=.4, metal=0, coat=.4, emit=0):
    m = bpy.data.materials.new(n); m.use_nodes = True; b = m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = srgb(col); b.inputs['Roughness'].default_value = rough; b.inputs['Metallic'].default_value = metal
    b.inputs['Coat Weight'].default_value = coat
    if emit: b.inputs['Emission Color'].default_value = srgb(col); b.inputs['Emission Strength'].default_value = emit
    return m
root = bpy.data.objects.new('root', None); C.objects.link(root)
def put(o, m, loc=(0, 0, 0), rot=(0, 0, 0), smooth=True, bev=0):
    o.data.materials.append(m); o.parent = root; o.location = loc; o.rotation_euler = rot
    if bev:
        b = o.modifiers.new('b', 'BEVEL'); b.width = bev; b.segments = 4; b.limit_method = 'NONE'
    if smooth and o.type == 'MESH': o.data.polygons.foreach_set('use_smooth', [True]*len(o.data.polygons))
    return o
def cyl(r, d, m, loc, rot=(0, 0, 0), v=48, bev=.02):
    bpy.ops.mesh.primitive_cylinder_add(radius=r, depth=d, vertices=v); return put(bpy.context.object, m, loc, rot, bev=bev)
def box(dim, m, loc, rot=(0, 0, 0), bev=.04):
    bpy.ops.mesh.primitive_cube_add(size=1); o = bpy.context.object; o.scale = dim; bpy.ops.object.transform_apply(scale=True); return put(o, m, loc, rot, bev=bev)
def sph(r, m, loc, scale=(1, 1, 1)):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=r, segments=48, ring_count=24); o = bpy.context.object; o.scale = scale; return put(o, m, loc)
def cone(r1, r2, d, m, loc, rot=(0, 0, 0)):
    bpy.ops.mesh.primitive_cone_add(radius1=r1, radius2=r2, depth=d, vertices=48); return put(bpy.context.object, m, loc, rot, bev=.015)

WHITE = mat('w', 'f4f0e6', .3, coat=.6); GOLD = mat('g', 'e0a93a', .25, metal=.8); DARK = mat('d', '2b2f45', .4, metal=.5)
ORANGE = mat('o', 'ff7a26', .45); GREY = mat('gr', 'a9adc4', .35, metal=.3); BLUE = mat('b', '35b4ff', .3, emit=2.0); PANEL = mat('p', '27407a', .25, metal=.6, coat=.8)
tilt = (math.radians(14), math.radians(-8), 0)
if NAME == 'probe':
    tilt = (math.radians(-28), math.radians(-10), 0)
    bpy.ops.mesh.primitive_cylinder_add(radius=.55, depth=.35, vertices=3); b = put(bpy.context.object, GOLD, (0, 0, 0), bev=.05)
    cone(.08, .66, .26, WHITE, (0, 0, .42)); cyl(.66, .04, WHITE, (0, 0, .55)); cyl(.03, .3, GREY, (0, 0, .72)); sph(.06, DARK, (0, 0, .88))
    cyl(.08, .9, DARK, (.75, 0, -.05), (0, math.radians(90), 0)); [cyl(.12, .06, GREY, (.5+.12*k, 0, -.05), (0, math.radians(90), 0)) for k in range(4)]
    box((.25, .18, .12), GREY, (-.35, .3, -.1))
elif NAME == 'rocket':
    cyl(.28, 1.5, WHITE, (0, 0, 0)); cone(.28, .0, .7, ORANGE, (0, 0, 1.1)); cyl(.29, .12, ORANGE, (0, 0, .5)); sph(.09, BLUE, (0, -.26, .25), (1, .4, 1))
    for k in range(3):
        a = k*2*math.pi/3; box((.05, .3, .45), ORANGE, (math.cos(a)*.33, math.sin(a)*.33, -.6), (0, 0, a+math.pi/2))
    cone(.2, .28, .25, DARK, (0, 0, -.87)); tilt = (math.radians(10), 0, 0)
elif NAME == 'satellite':
    box((.5, .5, .6), GOLD, (0, 0, 0)); [box((.9, .04, .45), PANEL, (s*.75, 0, 0), bev=.01) for s in (-1, 1)]
    [cyl(.02, .3, GREY, (s*.35, 0, 0), (0, math.radians(90), 0)) for s in (-1, 1)]; cone(.25, .05, .15, WHITE, (0, -.32, .1), (math.radians(90), 0, 0))
elif NAME == 'capsule':
    cone(.6, .25, .8, WHITE, (0, 0, 0)); cyl(.62, .12, DARK, (0, 0, -.45)); cyl(.25, .15, GREY, (0, 0, .47)); sph(.08, BLUE, (0, -.45, .05), (1, .5, 1))
elif NAME == 'telescope':
    cyl(.35, 1.4, WHITE, (0, 0, .2)); cyl(.37, .12, DARK, (0, 0, .9)); box((.6, .6, .3), GOLD, (0, 0, -.65)); [box((.7, .04, .35), PANEL, (s*.68, 0, -.6), bev=.01) for s in (-1, 1)]
elif NAME == 'ufo_rock':
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=5, radius=.7); o = bpy.context.object
    for vv in o.data.vertices:
        p = vv.co.copy(); vv.co = p*(1+.35*noise.noise(p*1.6+Vector((3, 1, 2)))+.12*noise.noise(p*4))
    put(o, mat('rock', '6d6258', .95, coat=0))
w = bpy.data.worlds.new('w'); S.world = w; w.use_nodes = True; n = w.node_tree.nodes; l = w.node_tree.links; bg = n['Background']
if os.path.exists(SKY): im = n.new('ShaderNodeTexEnvironment'); im.image = bpy.data.images.load(SKY); l.new(im.outputs[0], bg.inputs[0])
bg.inputs[1].default_value = .5
def light(kind, e, col, loc, size=1):
    d = bpy.data.lights.new(kind, kind); d.energy = e; d.color = srgb(col)[:3]
    if kind == 'SUN': d.angle = math.radians(1.5)
    else: d.size = size
    L = bpy.data.objects.new(kind, d); C.objects.link(L); L.location = loc; L.rotation_euler = (Vector((0, 0, 0))-Vector(loc)).to_track_quat('-Z', 'Y').to_euler()
light('SUN', 4.6, 'fff1dc', (-9, -6, 5)); light('AREA', 130, '5f8dff', (1, 4, 4), 4); light('AREA', 120, 'ff9a55', (4, 2, -1), 2.5); light('AREA', 25, 'ffffff', (-1.5, -6, 2), 1.4)
cd = bpy.data.cameras.new('c'); cam = bpy.data.objects.new('c', cd); C.objects.link(cam); S.camera = cam; cd.type = 'ORTHO'; cd.ortho_scale = 2.4
cam.location = (0, -10, .1); cam.rotation_euler = (math.pi/2, 0, 0)
r = S.render; r.engine = 'CYCLES'; cy = S.cycles; cy.device = 'CPU'; cy.samples = SPP; cy.use_denoising = True; r.use_persistent_data = True
r.resolution_x = r.resolution_y = SZ; r.film_transparent = True; r.image_settings.file_format = 'PNG'; r.image_settings.color_mode = 'RGBA'
S.view_settings.view_transform = 'AgX'; S.view_settings.look = 'AgX - Medium High Contrast'; S.view_settings.exposure = .2
os.makedirs(f'{OUT}/{NAME}', exist_ok=True)
for f in range(NF):
    root.rotation_euler = (tilt[0], tilt[1], 2*math.pi*f/NF)
    r.filepath = os.path.abspath(f'{OUT}/{NAME}/{f:04d}.png'); bpy.ops.render.render(write_still=True)
print('OBJ', NAME, NF, flush=True)
