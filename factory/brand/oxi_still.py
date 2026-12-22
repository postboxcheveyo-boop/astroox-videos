"""Hochaufgeloeste Oxi-Standbilder fuer Profilbild und Banner: python3 oxi_still.py OUT NAME [SPP]"""
import sys, os, math, json
OUT, NAME = sys.argv[1], sys.argv[2]; SPP = int(sys.argv[3]) if len(sys.argv) > 3 else 48
#        w     h    lens  ziel_z  licht    koerper-rot   kopf-rot        arme (ellbogen, hand) x2                                   mund
J = {'kopf':     (1400, 1400, 104, .66, 'std',  (0, 0, 8),  (-6, 5, 10), ((-.68,-.05,-.02), (-.80,-.18,-.38), (.70,-.05,.02), (.84,-.18,-.33)), 'happy'),
     'feuereis':  (1400, 1400, 104, .66, 'duo',  (0, 0, 0),  (-5, 0, 0),  ((-.68,-.05,-.02), (-.80,-.18,-.38), (.70,-.05,.02), (.84,-.18,-.33)), 'wow'),
     'orbit':    (1400, 1400, 92, .52, 'std',  (0, 0, 0),  (-5, 4, 6), ((-.68,-.05,-.02), (-.80,-.18,-.38), (.70,-.05,.02), (.84,-.18,-.33)), 'joy'),
     'jubel':     (1600, 1800, 62, .08, 'std',  (0, 0, 6),  (-8, 4, 6),  ((-.80,-.08,.40), (-1.02,-.18,.92), (.80,-.08,.40), (1.02,-.18,.92)), 'joy'),
     'duo_jubel': (1600, 1800, 62, .08, 'duo',  (0, 0, 0),  (-6, 0, 0),  ((-.80,-.08,.40), (-1.02,-.18,.92), (.80,-.08,.40), (1.02,-.18,.92)), 'joy'),
     'winkt':     (1600, 1800, 62, .08, 'std',  (0, 0, -10), (-6, 6, -12), ((-.68,-.05,-.02), (-.80,-.18,-.38), (.80,-.08,.36), (1.10,-.14,.84)), 'happy'),
     'zeigt':     (1600, 1800, 62, .08, 'std',  (0, 0, 16), (-8, 3, 18), ((-.68,-.08,0), (-.72,-.36,-.26), (.78,.02,.42), (1.08,.12,.86)), 'joy')}
W, H, LENS, TZ, LI, RB, RH, AR, EX = J[NAME]
os.environ['LAYER'] = 'char'; os.chdir('/home/claude'); src = open('scene.py').read(); src = src[:src.index('# ---------------- SATURN')]
sys.argv = ['x', OUT, str(W), str(H), str(SPP), '0-0']; exec(src)
for q_ in (-1, 1): sphere(.168, ORANGE, body, (q_*.36, 0, .3), seg=40)
for o in EYES + [x for p in TIPS for x in p] + [MOUTH]: o.hide_render = True
w = bpy.data.worlds.new('w'); S.world = w; w.use_nodes = True; n = w.node_tree.nodes; l = w.node_tree.links; bg = n['Background']
im_ = n.new('ShaderNodeTexEnvironment'); im_.image = bpy.data.images.load(os.path.abspath('sky.exr')); l.new(im_.outputs[0], bg.inputs[0]); bg.inputs[1].default_value = .5
def light(kind, e, col, loc, size=1, tgt=(0, 0, 0)):
    d = bpy.data.lights.new(kind, kind); d.energy = e; d.color = srgb(col)[:3]
    if kind == 'SUN': d.angle = math.radians(1.5)
    else: d.size = size
    o = bpy.data.objects.new(kind, d); C.objects.link(o); o.location = loc; o.rotation_euler = (Vector(tgt)-Vector(loc)).to_track_quat('-Z', 'Y').to_euler()
if LI == 'std':
    light('SUN', 4.6, 'fff1dc', (-9, -6, 5)); light('AREA', 130, '5f8dff', (1, 4, 4), 4); light('AREA', 120, 'ff9a55', (4, 2, -1), 2.5); light('AREA', 60, 'ffffff', (-1.5, -6, 2), 2)
else:   # links Eis, rechts Feuer
    light('AREA', 620, '3f9dff', (-5, -2.6, 1.6), 2.6); light('AREA', 520, 'ff7414', (5, -2.6, 1.0), 2.6); light('AREA', 150, 'fff4e6', (0, -5, 7), 2.5); light('AREA', 260, '7cc4ff', (-3, 4, 3), 2); light('AREA', 260, 'ffa040', (3, 4, 2), 2)
root.location = (0, 0, -.35); root.rotation_euler = [math.radians(a) for a in RB]; head.rotation_euler = [math.radians(a) for a in RH]
arm(0, AR[0], AR[1]); arm(1, AR[2], AR[3]); leg(0, (-.25, -.18, -.80), (-.27, .02, -1.06), .2); leg(1, (.25, -.12, -.80), (.27, .06, -1.10), .15)
for o in FL: o.scale = (1, 1, 1.6); o.location.z = -.59
if NAME in ('kopf', 'feuereis', 'orbit'):
    for o in FL: o.hide_render = True
if NAME == 'orbit':
    for o in FL: o.hide_render = True
    RG = empty('ring', None, (0, 0, .42)); RG.rotation_euler = (math.radians(14), math.radians(-24), 0)
    torus(1.12, .045, mat('ring', 'ff7a26', .25, coat=1), RG, (0, 0, 0)); a_ = math.radians(-28); sphere(.17, mat('pl', 'ffb03a', .3, coat=1), RG, (1.12*math.cos(a_), 1.12*math.sin(a_), 0))
bpy.context.view_layer.update()
cd = bpy.data.cameras.new('c'); cam = bpy.data.objects.new('c', cd); C.objects.link(cam); S.camera = cam; cd.sensor_fit = 'VERTICAL'; cd.sensor_height = 24; cd.lens = LENS; cam.location = (0, -10, TZ); cam.rotation_euler = (math.pi/2, 0, 0)
r = S.render; r.engine = 'CYCLES'; cy = S.cycles; cy.device = 'CPU'; cy.samples = SPP; cy.use_adaptive_sampling = True; cy.adaptive_threshold = .03; cy.use_denoising = True; cy.denoiser = 'OPENIMAGEDENOISE'; cy.max_bounces = 5; cy.sample_clamp_indirect = 3
r.resolution_x, r.resolution_y, r.resolution_percentage = W, H, 100; r.film_transparent = True; S.view_settings.view_transform = 'AgX'; S.view_settings.look = 'AgX - Medium High Contrast'; S.view_settings.exposure = .3
r.image_settings.file_format = 'PNG'; r.image_settings.color_mode = 'RGBA'
bpy.context.view_layer.update()
from bpy_extras.object_utils import world_to_camera_view as w2c
RX_, RZ_ = RX*.92, RZ*.9
g = [w2c(S, cam, head.matrix_world @ Vector(onv(x, z))) for z in [RZ_*(1-2*j/6) for j in range(7)] for x in [-RX_+2*RX_*i/8 for i in range(9)]]
os.makedirs(OUT, exist_ok=True); json.dump(dict(grid=[[q.x*W, (1-q.y)*H] for q in g], expr=EX), open(f'{OUT}/oxi_{NAME}.json', 'w'))
r.filepath = f'{OUT}/oxi_{NAME}.png'; bpy.ops.render.render(write_still=True)
