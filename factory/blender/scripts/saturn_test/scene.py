"""Oxi 3D test. usage: python3 scene.py OUTDIR W H SAMPLES f1,f2,.. | a-b"""
import bpy, sys, math, json, os, random
from mathutils import Vector, Euler, noise
out, W, H, SPP, fr = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), sys.argv[5]
frames = [int(x) for x in fr.split(',')] if '-' not in fr else list(range(int(fr.split('-')[0]), int(fr.split('-')[1]) + 1))
FPS = 24
LAYER = os.environ.get('LAYER', 'char')
T = json.load(open('timing.json'))  # oxi_start, oxi_end, mouth[] per frame, total
bpy.ops.wm.read_factory_settings(use_empty=True)
S = bpy.context.scene; C = S.collection
rnd = random.Random(4)

def srgb(h):
    v = [int(h[i:i+2], 16)/255 for i in (0, 2, 4)]
    return tuple(c/12.92 if c <= .04045 else ((c+.055)/1.055)**2.4 for c in v) + (1,)

def mat(name, col, rough=.5, coat=0, emit=0, metal=0, sss=0, bump=0):
    m = bpy.data.materials.new(name); m.use_nodes = True
    b = m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = srgb(col)
    b.inputs['Roughness'].default_value = rough
    b.inputs['Metallic'].default_value = metal
    b.inputs['Coat Weight'].default_value = coat
    b.inputs['Coat Roughness'].default_value = .08
    if emit:
        b.inputs['Emission Color'].default_value = srgb(col); b.inputs['Emission Strength'].default_value = emit
    if bump:
        n = m.node_tree.nodes; l = m.node_tree.links
        t = n.new('ShaderNodeTexNoise'); t.inputs['Scale'].default_value = 60; t.inputs['Detail'].default_value = 3
        tc = n.new('ShaderNodeTexCoord'); l.new(tc.outputs['Object'], t.inputs['Vector'])
        bp = n.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = bump; bp.inputs['Distance'].default_value = .02
        l.new(t.outputs[0], bp.inputs['Height']); l.new(bp.outputs[0], b.inputs['Normal'])
    return m

ORANGE = mat('orange', 'ff7a26', .55, bump=.25)
WHITE = mat('white', 'f4f0e6', .28, coat=.6)
GLOVE = mat('glove', 'f1ece0', .6, bump=.15)
VISOR = mat('visor', '0a0f33', .08, coat=1)
DARK = mat('dark', '23263c', .4, metal=.6)
GREY = mat('grey', 'a9adc4', .35, metal=.3)
BLUE = mat('blue', '35b4ff', .4, emit=2.6)
STAR = mat('star', 'ff7a26', .3, coat=.6, emit=.35)
SEAM = mat('seam', 'b9510f', .6)
LETTER = mat('letter', 'c65a14', .5)

def empty(name, parent=None, loc=(0, 0, 0)):
    o = bpy.data.objects.new(name, None); C.objects.link(o); o.location = loc; o.parent = parent; return o

def finish(o, m, parent, loc, smooth=True):
    o.data.materials.clear(); o.data.materials.append(m); o.parent = parent; o.location = loc
    if smooth and o.type == 'MESH':
        o.data.polygons.foreach_set('use_smooth', [True]*len(o.data.polygons))
    return o

def sphere(r, m, parent, loc, scale=(1, 1, 1), seg=48):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=r, segments=seg, ring_count=seg//2)
    o = bpy.context.object; o.scale = scale; return finish(o, m, parent, loc)

def rbox(dim, bev, m, parent, loc, rot=(0, 0, 0), sub=6):
    bpy.ops.mesh.primitive_cube_add(size=1); o = bpy.context.object
    o.data.transform(__import__('mathutils').Matrix.Diagonal((*dim, 1)))
    b = o.modifiers.new('b', 'BEVEL'); b.width = bev; b.segments = sub; b.limit_method = 'NONE'
    o.rotation_euler = rot
    return finish(o, m, parent, loc)

def torus(R, r, m, parent, loc, rot=(0, 0, 0), scale=(1, 1, 1)):
    bpy.ops.mesh.primitive_torus_add(major_radius=R, minor_radius=r, major_segments=72, minor_segments=14)
    o = bpy.context.object; o.rotation_euler = rot; o.scale = scale; return finish(o, m, parent, loc)

def tube(pts, r, m, parent, name='tube', radii=None):
    cu = bpy.data.curves.new(name, 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = r; cu.bevel_resolution = 6
    cu.use_fill_caps = True; cu.resolution_u = 14
    sp = cu.splines.new('BEZIER'); sp.bezier_points.add(len(pts)-1)
    o = bpy.data.objects.new(name, cu); C.objects.link(o); o.data.materials.append(m); o.parent = parent
    setpts(o, pts, radii); return o

def setpts(o, pts, radii=None):
    for i, p in enumerate(pts):
        b = o.data.splines[0].bezier_points[i]; b.co = p; b.handle_left_type = b.handle_right_type = 'AUTO'
        b.radius = radii[i] if radii else 1

# ---------------- OXI (faces -Y, x = viewer's right) ----------------
root = empty('oxi'); body = empty('body', root); head = empty('head', body, (0, 0, .66))
sphere(.27, DARK, body, (0, 0, .58), (1, .95, .8))
# torso: lathe profile
prof = [(0, -.62), (.2, -.615), (.38, -.56), (.49, -.42), (.52, -.22), (.50, .05), (.44, .3), (.34, .47), (.2, .55), (0, .57)]
cu = bpy.data.meshes.new('torso'); vs = []; fs = []; N = 64
def spline(p, n=8):
    r = []
    for i in range(len(p)-1):
        a, b, c, d = p[max(i-1, 0)], p[i], p[i+1], p[min(i+2, len(p)-1)]
        for k in range(n):
            t = k/n; r.append(tuple(.5*((2*b[j])+(-a[j]+c[j])*t+(2*a[j]-5*b[j]+4*c[j]-d[j])*t*t+(-a[j]+3*b[j]-3*c[j]+d[j])*t**3) for j in (0, 1)))
    return r+[p[-1]]
pr = spline(prof)
for (r, z) in pr:
    for k in range(N): a = 2*math.pi*k/N; vs.append((max(r, .001)*math.cos(a), .82*max(r, .001)*math.sin(a), z))
for i in range(len(pr)-1):
    for k in range(N): fs.append((i*N+k, i*N+(k+1) % N, (i+1)*N+(k+1) % N, (i+1)*N+k))
cu.from_pydata(vs, [], fs); to = bpy.data.objects.new('torso', cu); C.objects.link(to); finish(to, ORANGE, body, (0, 0, 0))
torus(.515, .022, SEAM, body, (0, 0, -.27), scale=(1, .82, 1))
torus(.33, .07, WHITE, body, (0, 0, .47), scale=(1, .9, 1))
rbox((.52, .1, .36), .05, WHITE, body, (0, -.405, .08), (math.radians(-6), 0, 0))
fc = bpy.data.curves.new('a', 'FONT'); fc.body = 'a'; fc.size = .5; fc.extrude = .012; fc.bevel_depth = .006
fc.font = bpy.data.fonts.load('/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf'); fc.align_x = 'CENTER'
fo = bpy.data.objects.new('a', fc); C.objects.link(fo); fo.data.materials.append(LETTER); fo.parent = body
fo.location = (-.045, -.472, -.055); fo.rotation_euler = (math.radians(84), 0, 0)
LAMP = sphere(.035, BLUE, body, (.185, -.455, .185))
rbox((.82, .32, .8), .13, GREY, body, (0, .46, .03))
for sx in (-1, 1): tube([(sx*.25, .5, -.35), (sx*.25, .5, -.5)], .09, DARK, body)
FL = [sphere(.075, mat('flame%d' % i, '8fdcff', .5, emit=9), body, (sx*.25, .5, -.62), (1, 1, 2)) for i, sx in enumerate((-1, 1))]
# head
sphere(.62, WHITE, head, (0, 0, .42), (1.03, .97, 1), 80)
# visor: superellipsoid shell
def superell(rx, ry, rz, e, m, parent, loc, n=72):
    v = []; f = []; s = lambda x, p: math.copysign(abs(x)**p, x)
    for i in range(n//2+1):
        ph = -math.pi/2+math.pi*i/(n//2)
        for k in range(n):
            th = 2*math.pi*k/n
            # rounded rectangle in XZ, ellipsoid depth in Y
            rr = math.cos(ph)
            x = s(math.cos(th), e)*rr; z = s(math.sin(th), e)*rr; v.append((rx*x, ry*math.copysign(math.sqrt(max(0, 1-rr**4)), ph), rz*z))
    for i in range(n//2):
        for k in range(n): f.append((i*n+k, i*n+(k+1) % n, (i+1)*n+(k+1) % n, (i+1)*n+k))
    me = bpy.data.meshes.new('se'); me.from_pydata(v, [], f); o = bpy.data.objects.new('se', me); C.objects.link(o)
    return finish(o, m, parent, loc)
VY = -.27; RX, RY, RZ = .5, .365, .385
superell(RX, RY, RZ, .62, VISOR, head, (0, VY, .43))
# visor rim
def rim(e=.62, k=1.0, depth=.42):
    s = lambda x, p: math.copysign(abs(x)**p, x)
    P = []
    for i in range(40):
        t = 2*math.pi*i/40; x = RX*k*s(math.cos(t), e); z = RZ*k*s(math.sin(t), e)
        q = 1-(x/(.62*1.03))**2-(z/.62)**2
        P.append((x, -.62*.97*math.sqrt(max(q, .02)), z+.43))
    cu = bpy.data.curves.new('rim', 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = .034; cu.bevel_resolution = 5
    sp = cu.splines.new('NURBS'); sp.points.add(39); sp.use_cyclic_u = True
    for a, p in zip(sp.points, P): a.co = (*p, 1)
    o = bpy.data.objects.new('rim', cu); C.objects.link(o); o.data.materials.append(WHITE); o.parent = head
rim()
for sx in (-1, 1):
    bpy.ops.mesh.primitive_cylinder_add(radius=.15, depth=.14, vertices=48); o = bpy.context.object
    b = o.modifiers.new('b', 'BEVEL'); b.width = .05; b.segments = 5; o.rotation_euler = (0, math.pi/2, 0); finish(o, ORANGE, head, (sx*.65, 0, .42))
ant = empty('ant', head, (.24, 0, .97))
tube([(0, 0, 0), (.06, 0, .14), (.17, 0, .33)], .02, DARK, ant)
sm = bpy.data.meshes.new('star'); P = [(math.cos(math.pi/2+i*math.pi/5)*(.13 if i % 2 == 0 else .06), 0, math.sin(math.pi/2+i*math.pi/5)*(.13 if i % 2 == 0 else .06)) for i in range(10)]
sm.from_pydata([(x, -.03, z) for x, y, z in P]+[(x, .03, z) for x, y, z in P], [], [tuple(range(10)), tuple(range(19, 9, -1))]+[(i, i+10, (i+1) % 10+10, (i+1) % 10) for i in range(10)])
so = bpy.data.objects.new('star', sm); C.objects.link(so); bv = so.modifiers.new('b', 'BEVEL'); bv.width = .014; bv.segments = 3; finish(so, STAR, ant, (.19, 0, .4), False)
# face: on visor surface
def onv(x, z):
    e = 2/.62; q = (abs(x/RX)**e+abs(z/RZ)**e)**(1/e)
    return (x, VY-RY*math.sqrt(max(0, 1-q**4))+.010, z+.43)
EYES = [tube([onv(0, 0)]*5, .024, BLUE, head, 'eye%d' % i) for i in range(2)]
TIPS = [[sphere(.024, BLUE, head, (0, 0, 0), seg=16) for _ in range(2)] for _ in range(2)]
MOUTH = bpy.data.objects.new('mouth', bpy.data.meshes.new('mouth')); C.objects.link(MOUTH); MOUTH.data.materials.append(BLUE); MOUTH.parent = head
sol = MOUTH.modifiers.new('s', 'SOLIDIFY'); sol.thickness = .015

def face(happy, blink, mo):
    for i, sx in enumerate((-1, 1)):
        cx = sx*.19; cz = .05; w = .085; p = []
        for k in range(5):
            a = math.pi*(1-k/4); up = math.sin(a)
            h = (.075*happy+.10*(1-happy))*(1-blink)
            p.append(onv(cx+math.cos(a)*w*(1-.35*(1-happy)), cz+up*h-.02))
        setpts(EYES[i], p); rr = .024+.010*(1-happy); EYES[i].data.bevel_depth = rr
        for o, q in zip(TIPS[i], (p[0], p[-1])): o.location = q; o.scale = (rr/.024,)*3
    w = .095-.02*mo; d = .045+.11*mo; top = -.085; n = 20
    v = []; rows = 8
    for q in range(rows+1):
        for k in range(n+1):
            u = -1+2*k/n; z1 = top+.02*mo*(1-u*u); z0 = top-d*math.sqrt(max(0, 1-u*u))-.001; x_, y_, z_ = onv(w*u, z1+(z0-z1)*q/rows); v.append((x_, y_-.018, z_))
    me = MOUTH.data; me.clear_geometry(); me.from_pydata(v, [], [(q*(n+1)+k, q*(n+1)+k+1, (q+1)*(n+1)+k+1, (q+1)*(n+1)+k) for q in range(rows) for k in range(n)]); me.update()

# limbs
ARM = [tube([(0, 0, 0)]*4, .155, ORANGE, body, 'arm%d' % i) for i in range(2)]
HAND = [empty('hand%d' % i, body) for i in range(2)]
for i, h in enumerate(HAND):
    sphere(.185, GLOVE, h, (0, 0, .06), (1, .9, 1.05)); torus(.13, .045, WHITE, h, (0, 0, -.09))
    s = 1 if i == 0 else -1
    sphere(.075, GLOVE, h, (s*.17, -.05, .08), (1, .9, 1.3))
LEG = [tube([(0, 0, 0)]*3, .175, ORANGE, body, 'leg%d' % i) for i in range(2)]
BOOT = [empty('boot%d' % i, body) for i in range(2)]
for b in BOOT:
    rbox((.4, .52, .27), .12, WHITE, b, (0, -.08, -.08)); torus(.17, .045, GREY, b, (0, 0, .07))

def aim(o, d):
    o.rotation_mode = 'QUATERNION'; o.rotation_quaternion = Vector(d).to_track_quat('Z', 'Y')

def arm(i, elbow, hand):
    s = -1 if i == 0 else 1
    sh = Vector((s*.36, 0, .3)); e = Vector(elbow); h = Vector(hand); d = (h-e).normalized()
    setpts(ARM[i], [tuple(sh), tuple(sh.lerp(e, .55)), tuple(e), tuple(h-d*.08)], [1.05, 1, .95, .85])
    HAND[i].location = h; aim(HAND[i], d)

def leg(i, knee, foot, pitch):
    s = -1 if i == 0 else 1
    setpts(LEG[i], [(s*.2, 0, -.48), knee, foot], [1.05, 1, .92]); BOOT[i].location = foot; BOOT[i].rotation_euler = (pitch, 0, s*.12)

# ---------------- SATURN ----------------
R = 9.0
sat = empty('sat', None, (5.4, 34, 3.2)); sat.rotation_euler = (math.radians(21), math.radians(-19), 0)
bpy.ops.mesh.primitive_uv_sphere_add(radius=R, segments=160, ring_count=80); pl = bpy.context.object
pm = bpy.data.materials.new('planet'); pm.use_nodes = True; n = pm.node_tree.nodes; l = pm.node_tree.links; b = n['Principled BSDF']; b.inputs['Roughness'].default_value = .85
b.inputs['Specular IOR Level'].default_value = .1
tc = n.new('ShaderNodeTexCoord'); sep = n.new('ShaderNodeSeparateXYZ')
nz = n.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = 3; nz.inputs['Detail'].default_value = 8; nz.inputs['Distortion'].default_value = .6
mp = n.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (.12, .12, .55); l.new(tc.outputs['Object'], mp.inputs[0]); l.new(mp.outputs[0], nz.inputs['Vector'])
l.new(tc.outputs['Object'], sep.inputs[0])
ma = n.new('ShaderNodeMath'); ma.operation = 'MULTIPLY_ADD'; ma.inputs[1].default_value = .5/R; ma.inputs[2].default_value = .5; l.new(sep.outputs['Z'], ma.inputs[0])
ad = n.new('ShaderNodeMath'); ad.operation = 'MULTIPLY_ADD'; ad.inputs[1].default_value = .035; l.new(nz.outputs[0], ad.inputs[0]); l.new(ma.outputs[0], ad.inputs[2])
cr = n.new('ShaderNodeValToRGB'); e = cr.color_ramp.elements
pal = ['8f7a5a', 'b79a6c', 'd8bd8b', 'c9a873', 'ead4a4', 'd9b97f', 'f3e2ba', 'e2c48e', 'c79f66', 'eed9ab', 'dcbc84', 'c4a06c', 'e6cd9b', 'b8986a', '9a8260', '7f7258']
while len(e) < len(pal): e.new(.5)
for i, h in enumerate(pal): e[i].position = min(1, max(0, i/(len(pal)-1)+rnd.uniform(-.018, .018))) if 0 < i < 15 else i/15; e[i].color = srgb(h)
l.new(ad.outputs[0], cr.inputs[0]); l.new(cr.outputs[0], b.inputs['Base Color'])
pl.scale = (1, 1, .91); finish(pl, pm, sat, (0, 0, 0))
# rings: annulus, colour + alpha by radius
r0, r1 = R*1.24, R*2.27; v = []; f = []; M = 256
for k in range(M): a = 2*math.pi*k/M; v += [(r0*math.cos(a), r0*math.sin(a), 0), (r1*math.cos(a), r1*math.sin(a), 0)]
for k in range(M): j = (k+1) % M; f.append((2*k, 2*k+1, 2*j+1, 2*j))
me = bpy.data.meshes.new('ring'); me.from_pydata(v, [], f); ring = bpy.data.objects.new('ring', me); C.objects.link(ring)
rm = bpy.data.materials.new('ring'); rm.use_nodes = True; n = rm.node_tree.nodes; l = rm.node_tree.links; n.remove(n['Principled BSDF'])
tc = n.new('ShaderNodeTexCoord'); vl = n.new('ShaderNodeVectorMath'); vl.operation = 'LENGTH'; l.new(tc.outputs['Object'], vl.inputs[0])
mr = n.new('ShaderNodeMapRange'); mr.inputs[1].default_value = r0; mr.inputs[2].default_value = r1; l.new(vl.outputs['Value'], mr.inputs[0])
n1 = n.new('ShaderNodeTexNoise'); n1.noise_dimensions = '1D'; n1.inputs['Scale'].default_value = 34; n1.inputs['Detail'].default_value = 5; l.new(mr.outputs[0], n1.inputs['W'])
al = n.new('ShaderNodeValToRGB'); e = al.color_ramp.elements
A = [(0, 0), (.02, .22), (.26, .3), (.28, .85), (.64, .97), (.685, .95), (.692, .03), (.735, .03), (.742, .8), (.925, .72), (.93, .1), (.94, .7), (.985, .6), (1, 0)]
while len(e) < len(A): e.new(.5)
for i, (p, a) in enumerate(A): e[i].position = p; e[i].color = (a, a, a, 1)
l.new(mr.outputs[0], al.inputs[0])
nr = n.new('ShaderNodeMapRange'); nr.inputs[1].default_value = .3; nr.inputs[2].default_value = .62; nr.inputs[3].default_value = .45; nr.inputs[4].default_value = 1; l.new(n1.outputs[0], nr.inputs[0])
mu = n.new('ShaderNodeMath'); mu.operation = 'MULTIPLY'; l.new(al.outputs[0], mu.inputs[0]); l.new(nr.outputs[0], mu.inputs[1])
cc = n.new('ShaderNodeValToRGB'); cc.color_ramp.elements[0].color = srgb('8d7452'); cc.color_ramp.elements[1].color = srgb('fbeccb'); cc.color_ramp.elements[0].position = .3; cc.color_ramp.elements[1].position = .68; l.new(n1.outputs[0], cc.inputs[0])
df = n.new('ShaderNodeBsdfDiffuse'); tl = n.new('ShaderNodeBsdfTranslucent'); ms = n.new('ShaderNodeMixShader'); ms.inputs[0].default_value = .4
l.new(cc.outputs[0], df.inputs[0]); l.new(cc.outputs[0], tl.inputs[0]); l.new(df.outputs[0], ms.inputs[1]); l.new(tl.outputs[0], ms.inputs[2])
tr = n.new('ShaderNodeBsdfTransparent'); m2 = n.new('ShaderNodeMixShader'); l.new(mu.outputs[0], m2.inputs[0]); l.new(tr.outputs[0], m2.inputs[1]); l.new(ms.outputs[0], m2.inputs[2])
l.new(m2.outputs[0], n['Material Output'].inputs[0]); ring.data.materials.append(rm); ring.parent = sat

# ---------------- ASTEROIDS ----------------
rock = mat('rock', '6d6258', .95, bump=.8); AST = []
for i in range(9):
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=5, radius=1); o = bpy.context.object; off = Vector((i*7.3, 1, 2))
    for vv in o.data.vertices:
        p = vv.co.copy(); vv.co = p*(1+.38*noise.noise(p*1.1+off)+.14*noise.noise(p*3+off)+.05*noise.noise(p*8+off))
    finish(o, rock, None, (0, 0, 0)); sc = [.2, .13, .34, .1, .22, .5, .16, .12, .28][i]; o.scale = (sc, sc*.8, sc*.9)
    AST.append((o, Vector([(-2.0, .6, 2.3), (1.9, -.4, -1.9), (-2.3, 3, -1.6), (1.5, 1.5, 2.6), (2.6, 4, .3), (-3.6, 8, 4.6), (-1.5, -1.0, -2.5), (.6, 2.5, 3.6), (3.2, 7, -4.2)][i]), Vector((rnd.uniform(-1, 1), rnd.uniform(-1, 1), rnd.uniform(-1, 1)))))

# ---------------- WORLD: stars + nebula ----------------
w = bpy.data.worlds.new('w'); S.world = w; w.use_nodes = True; n = w.node_tree.nodes; l = w.node_tree.links; bg = n['Background']
tc = n.new('ShaderNodeTexCoord')
vo = n.new('ShaderNodeTexVoronoi'); vo.inputs['Scale'].default_value = 95; l.new(tc.outputs['Generated'], vo.inputs['Vector'])
sr = n.new('ShaderNodeMapRange'); sr.inputs[1].default_value = .09; sr.inputs[2].default_value = .0; sr.inputs[3].default_value = 0; sr.inputs[4].default_value = 1; l.new(vo.outputs['Distance'], sr.inputs[0])
sx = n.new('ShaderNodeSeparateColor'); l.new(vo.outputs['Color'], sx.inputs[0]); pw = n.new('ShaderNodeMath'); pw.operation = 'POWER'; pw.inputs[1].default_value = 5; l.new(sx.outputs[0], pw.inputs[0])
sm_ = n.new('ShaderNodeMath'); sm_.operation = 'MULTIPLY'; l.new(sr.outputs[0], sm_.inputs[0]); l.new(pw.outputs[0], sm_.inputs[1])
s5 = n.new('ShaderNodeMath'); s5.operation = 'MULTIPLY'; s5.inputs[1].default_value = 5; l.new(sm_.outputs[0], s5.inputs[0])
nn = n.new('ShaderNodeTexNoise'); nn.inputs['Scale'].default_value = 2.6; nn.inputs['Detail'].default_value = 5; nn.inputs['Distortion'].default_value = .3; l.new(tc.outputs['Generated'], nn.inputs['Vector'])
nr = n.new('ShaderNodeValToRGB'); e = nr.color_ramp.elements; e[0].position = .36; e[0].color = srgb('070a1c'); e[1].position = .8; e[1].color = srgb('5f3485'); x = e.new(.55); x.color = srgb('18225c'); l.new(nn.outputs[0], nr.inputs[0])
va = n.new('ShaderNodeMix'); va.data_type = 'RGBA'; va.blend_type = 'ADD'; va.inputs[0].default_value = 1; l.new(nr.outputs[0], va.inputs[6]); l.new(s5.outputs[0], va.inputs[7]); l.new(va.outputs[2], bg.inputs[0]); bg.inputs[1].default_value = .8

if LAYER == 'sky':
    pc = bpy.data.cameras.new('p'); po = bpy.data.objects.new('p', pc); C.objects.link(po); S.camera = po; pc.type = 'PANO'; pc.panorama_type = 'EQUIRECTANGULAR'; po.rotation_euler = (math.pi/2, 0, -math.pi/2)
    for o in list(bpy.data.objects): o.hide_render = o is not po
    r = S.render; r.engine = 'CYCLES'; S.cycles.samples = 3; S.cycles.use_denoising = False; r.resolution_x, r.resolution_y = 8192, 4096
    S.view_settings.view_transform = 'Raw'; r.image_settings.file_format = 'OPEN_EXR'; r.image_settings.color_depth = '16'; r.filepath = os.path.abspath('sky.exr'); bg.inputs[1].default_value = 1
    bpy.ops.render.render(write_still=True); sys.exit()
im = n.new('ShaderNodeTexEnvironment'); im.image = bpy.data.images.load(os.path.abspath('sky.exr')); l.new(im.outputs[0], bg.inputs[0]); bg.inputs[1].default_value = .5

# ---------------- LIGHTS ----------------
def light(kind, energy, col, loc, size=1, target=(0, 0, 0)):
    d = bpy.data.lights.new(kind, kind); d.energy = energy; d.color = srgb(col)[:3]
    if kind == 'SUN': d.angle = math.radians(1.2)
    else: d.size = size
    o = bpy.data.objects.new(kind, d); C.objects.link(o); o.location = loc; o.rotation_euler = (Vector(target)-Vector(loc)).to_track_quat('-Z', 'Y').to_euler(); return o
light('SUN', 4.6, 'fff1dc', (-9, -7, 6))
light('AREA', 60, '6f8dff', (4, -4, -2), 4)
light('AREA', 260, 'ff9a55', (3.2, 3.2, 2.5), 2.5)
light('AREA', 25, 'ffffff', (-1.5, -6, 2), 1.2)

# ---------------- CAMERA ----------------
cd = bpy.data.cameras.new('c'); cam = bpy.data.objects.new('c', cd); C.objects.link(cam); S.camera = cam; cd.sensor_fit = 'VERTICAL'; cd.sensor_height = 24; cd.lens = 34
cd.dof.use_dof = True; cd.dof.aperture_fstop = 1.6; cd.clip_end = 500

def ss(a, b, x): x = min(1, max(0, (x-a)/(b-a))); return x*x*(3-2*x)
def back(a, b, x):
    x = min(1, max(0, (x-a)/(b-a))); c = 1.4; return 1+(c+1)*(x-1)**3+c*(x-1)**2
def L(a, b, t): return tuple(p+(q-p)*t for p, q in zip(a, b))
OS, OE = T['oxi_start'], T['oxi_end']

def pose(f):
    t = f/FPS
    enter = back(.0, 1.5, t)           # flies in
    look = ss(1.5, 2.0, t)*(1-ss(2.75, 3.15, t))      # turns to Saturn
    swim = ss(T['swim']-.15, T['swim']+.15, t)*(1-ss(OS-.25, OS+.05, t))      # paddles on "schwimmen"
    talk = ss(OS-.2, OS+.1, t); wide = ss(T['riesig']-.1, T['riesig']+.2, t)*(1-ss(OE+.1, OE+.5, t))
    wave = ss(OE+.15, OE+.5, t)
    bob = math.sin(t*2.1)
    root.location = (-3.6+3.6*enter+.05*math.sin(t*1.3)-.28, -.9*(1-enter), -.55+1.6*(1-enter)+.07*bob)
    root.rotation_euler = (math.radians(-22*(1-enter)+2*math.sin(t*1.7)+14*swim), math.radians(34*(1-enter)+4*math.sin(t*1.1)), math.radians(8+7*look+6*math.sin(t*.9)-5*talk))
    sq = 1+.012*math.sin(t*3.2); body.scale = (1/sq**.5, 1/sq**.5, sq)
    mo = T['mouth'][min(f, len(T['mouth'])-1)]
    head.rotation_euler = (math.radians(3*math.sin(t*1.9)-5*wide-5*look-3*mo), math.radians(6*math.sin(t*1.25)-9*talk*(1-wide)+8*wave), math.radians(15*look+4*math.sin(t*1.05)))
    ant.rotation_euler = (math.radians(9*math.sin(t*5.3)), math.radians(8*math.sin(t*4.4)+20*(1-enter)), 0)
    bl = max(max(0, 1-abs(t-b)/.085) for b in (2.35, 4.3, 7.0, 10.1)); happy = 1-max(look, wide*.9)
    face(happy, bl, mo if mo > .04 else .25*look)
    # arms
    z = .05*math.sin(t*2.3); w1 = math.sin(t*9)
    l_e, l_h = (-.68, -.05, -.02+z), (-.80, -.18, -.38+z)
    r_e, r_h = (.70, -.05, .02-z), (.84, -.18, -.33-z)
    hi = 1-ss(1.35, 1.7, t); hi = max(hi*enter if t < 1.7 else 0, wave)
    r_e = L(r_e, (.80, -.08, .36), hi); r_h = L(r_h, (1.06+.13*w1, -.14, .82), hi)
    r_e = L(r_e, (.76, .10, .32), look); r_h = L(r_h, (1.16, .28, .56), look)      # points to Saturn
    c = t*8
    for s in (0, 1):
        q = c+s*math.pi; E = ((-1, 1)[s]*.72, -.22-.12*math.cos(q), .22+.14*math.sin(q)); Hh = ((-1, 1)[s]*.70, -.62-.28*math.cos(q), .22+.34*math.sin(q))
        if s == 0: l_e, l_h = L(l_e, E, swim), L(l_h, Hh, swim)
        else: r_e, r_h = L(r_e, E, swim), L(r_h, Hh, swim)
    g = .06*math.sin(t*6)
    l_e = L(l_e, (-.66, -.24, .02), talk*(1-wide)*(1-wave)); l_h = L(l_h, (-.60, -.62, .16+g), talk*(1-wide)*(1-wave))
    r_e = L(r_e, (.66, -.24, .02), talk*(1-wide)*(1-wave)); r_h = L(r_h, (.60, -.62, .16-g), talk*(1-wide)*(1-wave))
    l_e = L(l_e, (-.80, -.12, .34), wide); l_h = L(l_h, (-1.02, -.30, .66+g), wide)
    r_e = L(r_e, (.80, -.12, .34), wide); r_h = L(r_h, (1.02, -.30, .66+g), wide)
    arm(0, l_e, l_h); arm(1, r_e, r_h)
    k = math.sin(t*(2.2))*.08; ks = math.sin(t*9)*.22*swim
    leg(0, (-.25, -.12-k-ks, -.80), (-.27, .06+k+ks*1.4, -1.10), .15+k*2); leg(1, (.25, -.12+k+ks, -.80), (.27, .06-k-ks*1.4, -1.10), .15-k*2)
    fl = (1-enter)*1.4+.45
    for i, o in enumerate(FL): o.scale = (1, 1, (1.4+2.2*fl)*(1+.18*math.sin(f*2.7+i*2))); o.location.z = -.55-.09*fl
    sat.children[0].rotation_euler = (0, 0, t*.06)
    for i, (o, p, sp) in enumerate(AST):
        o.location = p+Vector((.10*sp.x*t, 0, .07*sp.y*t)); o.rotation_euler = Euler(sp*t*.5+Vector((i, i*2, 0)))
    # camera: slow orbit + push-in on Oxi's line
    push = ss(OS-.35, OS+.35, t); a = math.radians(-9+1.7*t); d = 8.9-.12*t-.75*push
    tgt = Vector((.12-.2*push, 0, .30-.02*push)); cam.location = tgt+Vector((math.sin(a)*d, -math.cos(a)*d, .25+.04*t-.35*push))
    cam.rotation_euler = (tgt-cam.location).to_track_quat('-Z', 'Y').to_euler(); cd.dof.focus_distance = d-.3

def tree(o): return [o]+[x for c in o.children for x in tree(c)]
SATS = tree(sat); BG = LAYER == 'bg'
for o in bpy.data.objects:
    if o.type in ('MESH', 'CURVE', 'FONT'): o.hide_render = (o in SATS) != BG
    if o.type == 'LIGHT' and BG and o.data.type == 'AREA': o.hide_render = True
# ---------------- RENDER ----------------
r = S.render; r.engine = 'CYCLES'; cy = S.cycles; cy.device = 'CPU'; cy.samples = SPP; cy.use_adaptive_sampling = True; cy.adaptive_threshold = .04
cy.use_denoising = True; cy.denoiser = 'OPENIMAGEDENOISE'; cy.max_bounces = 4; cy.diffuse_bounces = 2; cy.glossy_bounces = 2; cy.transparent_max_bounces = 6
cy.caustics_reflective = cy.caustics_refractive = False; cy.sample_clamp_indirect = 3; cy.blur_glossy = 1
r.resolution_x, r.resolution_y, r.resolution_percentage = W, H, 100; r.use_persistent_data = True; r.threads_mode = 'AUTO'
S.view_settings.view_transform = 'AgX'; S.view_settings.look = 'AgX - Medium High Contrast'; S.view_settings.exposure = .2
r.image_settings.file_format = 'PNG'; r.image_settings.compression = 10; r.image_settings.color_mode = 'RGB' if BG else 'RGBA'; r.film_transparent = not BG
if BG: cd.dof.use_dof = False; cy.use_denoising = False; cy.max_bounces = 1
os.makedirs(out, exist_ok=True); import time
for f in frames:
    p = f'{out}/{f:04d}.png'
    if os.path.exists(p) and '-' in fr: continue
    t0 = time.time(); S.frame_set(f); pose(f); r.filepath = os.path.abspath(p); bpy.ops.render.render(write_still=True); print('T', f, round(time.time()-t0, 1), flush=True)
