"""Oxi-Posen-Bibliothek fuer die astroox-Fabrik (3D-Look, Dez. 2026).

    python3 oxi_lib.py OUTDIR CLIP [SPP]        -> OUTDIR/CLIP/0000.png ... + OUTDIR/CLIP/visor.json
    python3 oxi_lib.py OUTDIR list              -> zeigt alle Clips

Oxi wird OHNE Gesicht gerendert (Visier leer). Das Gesicht (Augen, Mund, Lippensync) zeichnet die
Fabrik spaeter in 2D auf das Visier: visor.json enthaelt pro Bild ein 9x7-Gitter der Visier-Flaeche
in Bildkoordinaten. So kostet Mimik und Lippensync pro Video keine Renderzeit.

Jeder Clip beginnt und endet in der gleichen Grundpose ("hub": Arme unten, schwebend), darum kann die
Fabrik an jedem Clip-Ende hart auf einen anderen Clip schneiden. Alle Bewegungen sind periodisch.
24 Bilder/s, 720x1280, durchsichtiger Hintergrund, Licht wie im Ringe-Video (Hauptlicht links oben).
Braucht /home/claude/scene.py, /home/claude/timing.json und /home/claude/sky.exr (siehe README.md).
"""
import sys, os, json, math
OUT = sys.argv[1]; CLIP = sys.argv[2]; SPP = int(sys.argv[3]) if len(sys.argv) > 3 else 5
FPS = 24

CLIPS = {   # name: (dauer_s, beschreibung, gesicht-vorschlag, passt_zu)
    'idle':       (3.0, 'schwebt ruhig, Arme unten', 'happy', 'neutral, zuhoeren, Erklaerung'),
    'talk':       (3.0, 'erzaehlt mit beiden Haenden', 'talk', 'Oxi spricht, erklaert, fragt'),
    'wave':       (2.5, 'winkt mit rechts', 'happy', 'Hallo, Tschuess, Schluss, Abonnieren'),
    'point_r':    (2.5, 'zeigt nach rechts oben', 'happy', 'schau mal, Objekt rechts'),
    'point_l':    (2.5, 'zeigt nach links oben', 'happy', 'schau mal, Objekt links'),
    'shock':      (2.5, 'erschrickt, Haende hoch, zuckt zurueck', 'wow', 'Hook, Ueberraschung, Was?!'),
    'cheer':      (2.5, 'jubelt mit beiden Armen, huepft', 'joy', 'super, Rekord, Freude'),
    'think':      (3.0, 'Hand am Kinn, nachdenklich', 'think', 'Frage, Raetsel, hmm'),
    'sad':        (2.5, 'laesst Kopf und Arme haengen', 'sad', 'schade, traurig, Pech'),
    'shiver':     (2.5, 'umarmt sich und zittert', 'wow', 'kalt, Angst, unheimlich'),
    'shrug':      (2.5, 'zuckt mit den Schultern', 'meh', 'keine Ahnung, unklar, vielleicht'),
    'thumbs':     (2.5, 'reckt eine Faust nach vorne (Daumen hoch)', 'joy', 'stimmt, gut, Fakt bestaetigt'),
    'laugh':      (2.5, 'lacht und wackelt', 'joy', 'lustig, Witz'),
    'spin':       (3.0, 'dreht sich einmal im Schweben', 'happy', 'Uebergang, Freude, Schwerelosigkeit'),
    'enter':      (1.5, 'fliegt von unten ins Bild (keine Schleife, endet in Grundpose)', 'happy', 'erster Auftritt'),
}
if CLIP == 'list':
    for k, v in CLIPS.items(): print(f'{k:10s} {v[0]:.1f}s  {v[1]}')
    sys.exit()
DUR = CLIPS[CLIP][0]; NF = int(round(DUR * FPS))

os.environ['LAYER'] = 'char'; os.chdir('/home/claude')
src = open('scene.py').read(); src = src[:src.index('# ---------------- SATURN')]
sys.argv = ['x', OUT, '720', '1280', str(SPP), f'0-{NF-1}']
exec(src)
for q_ in (-1, 1): sphere(.168, ORANGE, body, (q_*.36, 0, .3), seg=40)   # Schultern (wie im Ringe-Video)
for o in EYES + [x for p in TIPS for x in p] + [MOUTH]: o.hide_render = True   # Gesicht kommt in 2D

w = bpy.data.worlds.new('w'); S.world = w; w.use_nodes = True; n = w.node_tree.nodes; l = w.node_tree.links; bg = n['Background']
im_ = n.new('ShaderNodeTexEnvironment'); im_.image = bpy.data.images.load(os.path.abspath('sky.exr')); l.new(im_.outputs[0], bg.inputs[0]); bg.inputs[1].default_value = .5
def light(kind, e, col, loc, size=1, tgt=(0, 0, 0)):
    d = bpy.data.lights.new(kind, kind); d.energy = e; d.color = srgb(col)[:3]
    if kind == 'SUN': d.angle = math.radians(1.5)
    else: d.size = size
    o = bpy.data.objects.new(kind, d); C.objects.link(o); o.location = loc; o.rotation_euler = (Vector(tgt)-Vector(loc)).to_track_quat('-Z', 'Y').to_euler(); return o
light('SUN', 4.6, 'fff1dc', (-9, -6, 5)); light('AREA', 130, '5f8dff', (1, 4, 4), 4); light('AREA', 120, 'ff9a55', (4, 2, -1), 2.5); light('AREA', 25, 'ffffff', (-1.5, -6, 2), 1.4)
cd = bpy.data.cameras.new('c'); cam = bpy.data.objects.new('c', cd); C.objects.link(cam); S.camera = cam; cd.sensor_fit = 'VERTICAL'; cd.sensor_height = 24; cd.lens = 46
cam.location = (0, -10, .10); cam.rotation_euler = (math.pi/2, 0, 0)

sn = math.sin; TAU = 2*math.pi
def ss(a, b, x): x = min(1, max(0, (x-a)/(b-a))); return x*x*(3-2*x)
def mix(a, b, k): return tuple(p+(q-p)*k for p, q in zip(a, b))
def P(name, t):
    z = .05*sn(t*TAU/DUR*2); g = .06*sn(t*TAU/DUR*6); w1 = sn(t*TAU/DUR*8); q = .022*sn(t*TAU/DUR*40)
    D = {'down': ((-.68, -.05, -.02+z), (-.80, -.18, -.38+z), (.70, -.05, .02-z), (.84, -.18, -.33-z)),
         'wave': ((-.68, -.05, -.02+z), (-.80, -.18, -.38+z), (.80, -.08, .36), (1.04+.15*w1, -.14, .84)),
         'point': ((-.68, -.08, 0+z), (-.72, -.36, -.26+z), (.78, .02, .42), (1.08, .12, .86+g*.4)),
         'pointL': ((-.78, .02, .42), (-1.08, .12, .86+g*.4), (.68, -.08, 0+z), (.72, -.36, -.26+z)),
         'up': ((-.80, -.08, .40), (-1.02, -.18, .92+g), (.80, -.08, .40), (1.02, -.18, .92-g)),
         'talk': ((-.68, -.24, .02), (-.66, -.60, .22+g), (.68, -.24, .02), (.70, -.58, .18-g)),
         'hug': ((-.60, -.30, -.02+q), (-.12, -.66, .10+q), (.60, -.30, -.02-q), (.14, -.62, -.02-q)),
         'shock': ((-.78, -.16, .30), (-.80, -.44, .74+g*.4), (.78, -.16, .30), (.80, -.44, .74-g*.4)),
         'sad': ((-.62, -.10, -.06), (-.58, -.24, -.44), (.62, -.10, -.06), (.58, -.24, -.44)),
         'think': ((-.68, -.24, -.06), (-.30, -.62, -.10), (.62, -.40, .14), (.20, -.70, .70+.02*sn(t*TAU/DUR*3))),
         'shrug': ((-.72, -.14, .06), (-1.00, -.40, .16), (.72, -.14, .06), (1.00, -.40, .16)),
         'thumbs': ((-.68, -.05, -.02+z), (-.80, -.18, -.38+z), (.70, -.38, .12), (.62, -.80, .40+.03*sn(t*TAU/DUR*4)))}
    return D[name]
def arms(cur):
    arm(0, cur[0], cur[1]); arm(1, cur[2], cur[3])
def env(t, a=.38, b=.38):   # 0 at clip start/end (hub pose), 1 in the middle
    return ss(0, a, t)*(1-ss(DUR-b, DUR, t))

RX_, RZ_ = RX*.92, RZ*.9
GRID = [(x, z) for z in [RZ_*(1-2*j/6) for j in range(7)] for x in [-RX_+2*RX_*i/8 for i in range(9)]]
from bpy_extras.object_utils import world_to_camera_view as w2c

def pose(f):
    t = f/FPS; k = env(t); ph = t*TAU/DUR
    bob = sn(ph*2); pos = [0, 0, -.35+.07*bob]; rot = [2*sn(ph), 3*sn(ph), 4*sn(ph)]; hd = [3*sn(ph*2), 4*sn(ph), 3*sn(ph)]
    cur = P('down', t); tuck = 0; fl = .45; lk = .08*sn(ph*2); scl = 1.0
    def blend(name, kk=None):
        nonlocal cur; kk = k if kk is None else kk; cur = tuple(mix(a, b, kk) for a, b in zip(cur, P(name, t)))
    if CLIP == 'talk': blend('talk'); hd[1] += 6*sn(ph*3)*k; hd[0] += 3*sn(ph*4)*k
    elif CLIP == 'wave': blend('wave'); hd[1] += 8*k; rot[2] += 6*k
    elif CLIP == 'point_r': blend('point'); hd[2] += 14*k; hd[0] -= 10*k; rot[2] += 10*k
    elif CLIP == 'point_l': blend('pointL'); hd[2] -= 14*k; hd[0] -= 10*k; rot[2] -= 10*k
    elif CLIP == 'shock':
        kk = ss(0, .18, t)*(1-ss(DUR-.4, DUR, t)); blend('shock', kk); hd[0] -= 12*kk; rot[0] -= 10*kk; pos[1] += .25*kk; pos[2] += .10*kk
        hd[1] += 2.5*sn(t*55)*kk*(1-ss(.2, .8, t)); tuck = .25*kk
    elif CLIP == 'cheer':
        blend('up'); jump = max(0, sn(ph*3))*k; pos[2] += .38*jump; tuck = .45*jump; hd[0] -= 8*k
    elif CLIP == 'think': blend('think'); hd[0] -= 10*k; hd[2] += 10*k; hd[1] += 4*sn(ph)*k; rot[2] += 6*k
    elif CLIP == 'sad': blend('sad'); hd[0] += 16*k; rot[0] += 6*k; pos[2] -= .08*k
    elif CLIP == 'shiver': blend('hug'); hd[1] += 1.6*sn(t*50)*k; pos[0] += .012*sn(t*52)*k; tuck = .25*k; hd[0] += 6*k
    elif CLIP == 'shrug':
        blend('shrug'); sh_ = max(0, sn(ph*2))*k; hd[2] += 10*sn(ph)*k; hd[1] += 8*sh_; pos[2] += .05*sh_
    elif CLIP == 'thumbs': blend('thumbs'); hd[2] -= 6*k; hd[1] += 5*k; rot[2] -= 8*k
    elif CLIP == 'laugh': blend('talk'); pos[2] += .06*abs(sn(t*16))*k; hd[0] -= 10*k+4*sn(t*16)*k; rot[1] += 4*sn(t*8)*k
    elif CLIP == 'spin': rot[2] += 360*ss(.3, DUR-.3, t); blend('up', .35*k)
    elif CLIP == 'enter':
        e = 1-(1-min(1, t/(DUR*.85)))**3; pos[2] += -3.2*(1-e); rot[0] += -18*(1-e); hd[0] += 10*(1-e); fl += 1.4*(1-e)
        cur = tuple(mix(a, b, 1-e) for a, b in zip(P('down', t), P('up', t)))
    arms(cur)
    root.location = pos; root.scale = (scl,)*3; root.rotation_euler = [math.radians(a) for a in rot]; head.rotation_euler = [math.radians(a) for a in hd]
    sq = 1+.012*sn(ph*4); body.scale = (1/sq**.5, 1/sq**.5, sq)
    ant.rotation_euler = (math.radians(9*sn(ph*10)), math.radians(8*sn(ph*8)), 0)
    ft = -1.10+.22*tuck
    leg(0, (-.25, -.12-lk-.16*tuck, -.80), (-.27, .06+lk, ft), .15+lk*2+.3*tuck); leg(1, (.25, -.12+lk-.16*tuck, -.80), (.27, .06-lk, ft), .15-lk*2+.3*tuck)
    for i, o in enumerate(FL): o.scale = (1, 1, (1.4+2.2*fl)*(1+.18*sn(f*2.7+i*2))); o.location.z = -.55-.09*fl

r = S.render; r.engine = 'CYCLES'; cy = S.cycles; cy.device = 'CPU'; cy.samples = SPP; cy.use_adaptive_sampling = True; cy.adaptive_threshold = .05
cy.use_denoising = True; cy.denoiser = 'OPENIMAGEDENOISE'; cy.max_bounces = 3; cy.diffuse_bounces = 1; cy.glossy_bounces = 2; cy.caustics_reflective = cy.caustics_refractive = False; cy.sample_clamp_indirect = 3; cy.blur_glossy = 1
r.resolution_x, r.resolution_y, r.resolution_percentage = 720, 1280, 100; r.use_persistent_data = True; r.film_transparent = True
S.view_settings.view_transform = 'AgX'; S.view_settings.look = 'AgX - Medium High Contrast'; S.view_settings.exposure = .2
r.image_settings.file_format = 'PNG'; r.image_settings.compression = 15; r.image_settings.color_mode = 'RGBA'
r.use_border = True; r.use_crop_to_border = False
D_ = f'{OUT}/{CLIP}'; os.makedirs(D_, exist_ok=True); import time
VJ = f'{D_}/visor.json'; vis = json.load(open(VJ)) if os.path.exists(VJ) else {}
FR = [int(x) for x in os.environ['FR'].split(',')] if os.environ.get('FR') else range(NF)
for f in FR:
    p = f'{D_}/{f:04d}.png'
    S.frame_set(f); pose(f); bpy.context.view_layer.update()
    # Visier-Gitter (Bildkoordinaten in Pixeln) + Sichtbarkeit (Visier zeigt zur Kamera?)
    mw = head.matrix_world; pts = []
    for x, z in GRID:
        q = w2c(S, cam, mw @ Vector(onv(x, z))); pts.append([round(q.x*720, 2), round((1-q.y)*1280, 2)])
    nrm = (mw.to_3x3() @ Vector((0, -1, 0))).normalized(); facing = nrm.dot((cam.location - mw.translation).normalized())
    rp = w2c(S, cam, root.matrix_world @ Vector((0, 0, -1.25)))
    vis[str(f)] = dict(grid=pts, facing=round(facing, 3), foot=[round(rp.x*720, 1), round((1-rp.y)*1280, 1)])
    if os.path.exists(p): continue
    bb = [w2c(S, cam, root.matrix_world @ Vector((x, y, zz))) for x in (-1.45, 1.45) for y in (-.8, .8) for zz in (-1.75, 2.5)]
    r.border_min_x, r.border_max_x = max(0, min(q.x for q in bb)), min(1, max(q.x for q in bb))
    r.border_min_y, r.border_max_y = max(0, min(q.y for q in bb)), min(1, max(q.y for q in bb))
    t0 = time.time(); r.filepath = os.path.abspath(p); bpy.ops.render.render(write_still=True); print('T', CLIP, f, round(time.time()-t0, 1), flush=True)
json.dump(dict(clip=CLIP, fps=FPS, frames=NF, size=[720, 1280], grid_shape=[7, 9], frames_data=vis), open(VJ, 'w'))
print('DONE', CLIP, NF, flush=True)
