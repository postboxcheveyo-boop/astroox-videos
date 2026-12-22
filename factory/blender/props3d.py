"""3D-Requisiten, Figuren und Buchstaben (Spielzeug-Look) fuer die astroox-Fabrik.

    python3 props3d.py OUTDIR '[{"id":"heart","kind":"heart","anim":"sway","frames":60,"px":640}, ...]' [SPP]
 -> OUTDIR/<id>/0000.png ... + OUTDIR/<id>/meta.json (px pro Einheit, Mittelpunkt)

kind: heart, star, probe, envelope, observatory, telescope, urn, platform, vbar, arrowhead, shaft, strike, flag,
      astro (who neil|buzz, pose stand|hop|hold|turn|sleep), lander, ascent, csm (Mutterschiff), panel (Sicherungstafel), knob, felt, feltcap, etui, hazelnut, glove, screwdriver, bolt, dish, clock (h0,dh), moonfloor, cabin, podium, gavel,
      pill (text,color,ink), bubble (text), sign (text), person (who: venetia|grandpa|clyde), glyphs (chars,color,side), rocket, trophy
anim: still | sway (weiche Hin-und-her-Drehung, Schleife) | spin (volle Umdrehung) | eigene Bewegung bei person
Orthografische Kamera, Hauptlicht links oben wie bei Oxi. Keine KI, alles modelliert.
"""
import bpy, sys, math, os, json
from mathutils import Vector, noise, Matrix
# Lager-Aufruf: python3 props3d.py OUTDIR lager [SPP] [name,name*,...]   rendert alles aus blender/lager/*.py, was noch nicht in assets/3d/props liegt
OUT = sys.argv[1]; LAGER = sys.argv[2] == 'lager'; JOBS = [] if LAGER else json.loads(sys.argv[2]) if sys.argv[2].lstrip()[0] == '[' else json.load(open(sys.argv[2])); SPP = int(sys.argv[3]) if len(sys.argv) > 3 else 12
FONT = '/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf'
rad = math.radians; sn = math.sin; cs = math.cos

def srgb(h):
    v = [int(h[i:i+2], 16)/255 for i in (0, 2, 4)]
    return tuple(c/12.92 if c <= .04045 else ((c+.055)/1.055)**2.4 for c in v) + (1,)
def mat(col, rough=.4, metal=0, coat=.35, emit=0, bump=0, bscale=40, alpha=1, sss=0):
    m = bpy.data.materials.new('m'); m.use_nodes = True; b = m.node_tree.nodes['Principled BSDF']; I = b.inputs
    I['Base Color'].default_value = srgb(col); I['Roughness'].default_value = rough; I['Metallic'].default_value = metal
    I['Coat Weight'].default_value = coat; I['Coat Roughness'].default_value = .08; I['Alpha'].default_value = alpha
    if sss: I['Subsurface Weight'].default_value = sss; I['Subsurface Radius'].default_value = (.12, .05, .03)
    if emit: I['Emission Color'].default_value = srgb(col); I['Emission Strength'].default_value = emit
    if bump:
        n = m.node_tree.nodes; l = m.node_tree.links; t = n.new('ShaderNodeTexNoise'); t.inputs['Scale'].default_value = bscale; t.inputs['Detail'].default_value = 3
        c = n.new('ShaderNodeTexCoord'); l.new(c.outputs['Object'], t.inputs['Vector']); p = n.new('ShaderNodeBump'); p.inputs['Strength'].default_value = bump; p.inputs['Distance'].default_value = .03
        l.new(t.outputs[0], p.inputs['Height']); l.new(p.outputs[0], I['Normal'])
    return m

def reset():
    global S, C, ROOT
    bpy.ops.wm.read_factory_settings(use_empty=True); S = bpy.context.scene; C = S.collection
    ROOT = bpy.data.objects.new('root', None); C.objects.link(ROOT)
def empty(parent=None, loc=(0, 0, 0)):
    o = bpy.data.objects.new('e', None); C.objects.link(o); o.parent = parent or ROOT; o.location = loc; return o
def fin(o, m, parent=None, loc=(0, 0, 0), rot=(0, 0, 0), scale=(1, 1, 1), bev=0, smooth=True, seg=4):
    o.data.materials.clear(); o.data.materials.append(m); o.parent = parent or ROOT; o.location = loc; o.rotation_euler = rot; o.scale = scale
    if bev: b = o.modifiers.new('b', 'BEVEL'); b.width = bev; b.segments = seg; b.limit_method = 'ANGLE'; b.angle_limit = rad(35)
    if smooth and o.type == 'MESH': o.data.polygons.foreach_set('use_smooth', [True]*len(o.data.polygons))
    return o
def sph(r, m, parent=None, loc=(0, 0, 0), scale=(1, 1, 1), rot=(0, 0, 0), seg=48):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=r, segments=seg, ring_count=seg//2); return fin(bpy.context.object, m, parent, loc, rot, scale)
def cyl(r, d, m, parent=None, loc=(0, 0, 0), rot=(0, 0, 0), bev=.03, v=64):
    bpy.ops.mesh.primitive_cylinder_add(radius=r, depth=d, vertices=v); return fin(bpy.context.object, m, parent, loc, rot, bev=bev)
def cone(r1, r2, d, m, parent=None, loc=(0, 0, 0), rot=(0, 0, 0), bev=.02):
    bpy.ops.mesh.primitive_cone_add(radius1=r1, radius2=r2, depth=d, vertices=64); return fin(bpy.context.object, m, parent, loc, rot, bev=bev)
def box(dim, m, parent=None, loc=(0, 0, 0), rot=(0, 0, 0), bev=.05):
    bpy.ops.mesh.primitive_cube_add(size=1); o = bpy.context.object; o.data.transform(Matrix.Diagonal((*dim, 1))); return fin(o, m, parent, loc, rot, bev=bev, seg=5)
def torus(R, r, m, parent=None, loc=(0, 0, 0), rot=(0, 0, 0), scale=(1, 1, 1)):
    bpy.ops.mesh.primitive_torus_add(major_radius=R, minor_radius=r, major_segments=64, minor_segments=16); return fin(bpy.context.object, m, parent, loc, rot, scale)
def tube(pts, r, m, parent=None):
    cu = bpy.data.curves.new('t', 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = r; cu.bevel_resolution = 6; cu.use_fill_caps = True; cu.resolution_u = 12
    cu.splines.new('BEZIER').bezier_points.add(len(pts)-1); o = bpy.data.objects.new('t', cu); C.objects.link(o); cu.materials.append(m); o.parent = parent or ROOT; setp(o, pts); return o
def setp(o, pts):
    for b, p in zip(o.data.splines[0].bezier_points, pts): b.co = p; b.handle_left_type = b.handle_right_type = 'AUTO'
def lathe(prof, m, parent=None, loc=(0, 0, 0), sy=.85, n=64):
    v = []; f = []
    for r, z in prof:
        for k in range(n): a = 2*math.pi*k/n; v.append((max(r, .001)*cs(a), sy*max(r, .001)*sn(a), z))
    for i in range(len(prof)-1):
        for k in range(n): f.append((i*n+k, i*n+(k+1) % n, (i+1)*n+(k+1) % n, (i+1)*n+k))
    me = bpy.data.meshes.new('l'); me.from_pydata(v, [], f); o = bpy.data.objects.new('l', me); C.objects.link(o); fin(o, m, parent, loc)
    s = o.modifiers.new('s', 'SUBSURF'); s.levels = s.render_levels = 2; return o
def outline(pts, depth, m, parent=None, loc=(0, 0, 0), bev=.06, rot=(0, 0, 0)):
    """flache Kontur (x,z) -> dicker, runder Koerper, Vorderseite nach -Y"""
    cu = bpy.data.curves.new('o', 'CURVE'); cu.dimensions = '2D'; cu.fill_mode = 'BOTH'; cu.extrude = max(0, depth/2-bev); cu.bevel_depth = bev; cu.bevel_resolution = 6; cu.offset = -bev
    sp = cu.splines.new('POLY'); sp.points.add(len(pts)-1); sp.use_cyclic_u = True
    for p, (x, z) in zip(sp.points, pts): p.co = (x, z, 0, 1)
    o = bpy.data.objects.new('o', cu); C.objects.link(o); cu.materials.append(m); o.parent = parent or ROOT; o.location = loc; o.rotation_euler = (rad(90)+rot[0], rot[1], rot[2]); return o
def rrect(w, h, r, n=14):
    r = min(r, h/2, w/2); P = []
    for cx, cz, a0 in ((w/2-r, h/2-r, 0), (-w/2+r, h/2-r, 90), (-w/2+r, -h/2+r, 180), (w/2-r, -h/2+r, 270)):
        for k in range(n+1): a = rad(a0+90*k/n); P.append((cx+r*cs(a), cz+r*sn(a)))
    return P
def text(txt, size, m, parent=None, loc=(0, 0, 0), extrude=.03, side=None, align='CENTER', bevel=.022):
    if len(txt) == 1 and txt in 'WwKk4':     # Poppins hat hier ueberlappende Umrisse: Kontur aus gerastertem Zeichen
        import cv2, numpy as np; from PIL import Image, ImageDraw, ImageFont
        N = 1600; F_ = ImageFont.truetype(FONT, N); im = Image.new('L', (int(N*1.4), int(N*1.5))); ImageDraw.Draw(im).text((100, N), txt, font=F_, anchor='ls', fill=255); hb = F_.getbbox('H', anchor='ls'); bpy_em = size*N
        q = text.fsc if getattr(text, 'fsc', None) else 1.0; k = 1/N*size/q; A = cv2.GaussianBlur(np.array(im), (0, 0), 3); cs_, _ = cv2.findContours((A > 127).astype(np.uint8), cv2.RETR_CCOMP, cv2.CHAIN_APPROX_NONE)
        fc = bpy.data.curves.new('t', 'CURVE'); fc.dimensions = '2D'; fc.fill_mode = 'BOTH'; fc.extrude = extrude
        for c in cs_:
            c = cv2.approxPolyDP(c, 1.1, True)[:, 0]
            if len(c) < 3: continue
            sp = fc.splines.new('POLY'); sp.points.add(len(c)-1); sp.use_cyclic_u = True
            for pt, (x, y) in zip(sp.points, c): pt.co = ((x-100)*k, (N-y)*k, 0, 1)
    else: fc = None
    if fc is None:
      fc = bpy.data.curves.new('t', 'FONT'); fc.body = txt; fc.font = bpy.data.fonts.load(FONT); fc.size = size; fc.align_x = align; fc.align_y = 'CENTER' if align == 'CENTER' else 'TOP_BASELINE'
      fc.extrude = extrude
    o = bpy.data.objects.new('t', fc); C.objects.link(o); o.parent = parent or ROOT; o.location = loc; o.rotation_euler = (rad(90), 0, 0)
    fc.materials.append(m)
    bpy.context.view_layer.update(); w = o.dimensions.x
    bpy.ops.object.select_all(action='DESELECT'); bpy.context.view_layer.objects.active = o; o.select_set(True); bpy.ops.object.convert(target='MESH'); o = bpy.context.object; me = o.data
    bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.mesh.remove_doubles(threshold=.0004*size); bpy.ops.mesh.dissolve_limited(angle_limit=rad(1)); bpy.ops.object.mode_set(mode='OBJECT')
    if side:
        me.materials.append(side)
        for p in me.polygons: p.material_index = 0 if p.normal.z > .9 else 1
    if bevel:
        b = o.modifiers.new('b', 'BEVEL'); b.width = bevel*size; b.segments = 4; b.limit_method = 'ANGLE'; b.angle_limit = rad(40); b.material = 0
    return o, w

def heart_mesh(m, parent=None, loc=(0, 0, 0), sc=1.0):
    """aufgeblasenes Herz: Kontur vom Mittelpunkt aus kugelig gewoelbt"""
    n, r = 160, 40; v = []; f = []
    for j in range(r+1):
        ph = math.pi*j/r; q = sn(ph)**.8; y = -cs(ph)*.42
        for i in range(n):
            t = 2*math.pi*i/n; x = 16*sn(t)**3; z = 13*cs(t)-5*cs(2*t)-2*cs(3*t)-cs(4*t)+2.5; v.append((x*.062*q*sc, y*sc, (z*.062*q+.0)*sc))
    for j in range(r):
        for i in range(n): f.append((j*n+i, j*n+(i+1) % n, (j+1)*n+(i+1) % n, (j+1)*n+i))
    me = bpy.data.meshes.new('h'); me.from_pydata(v, [], f)
    import bmesh; bm = bmesh.new(); bm.from_mesh(me); bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=.0008); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(me); bm.free(); o = bpy.data.objects.new('h', me); C.objects.link(o); fin(o, m, parent, loc); w = o.modifiers.new('w', 'SMOOTH'); w.factor = .5; w.iterations = 14; return o

# ------------------------------------------------------------------ Figuren
def person(who):
    P = dict(venetia=dict(skin='f6c3a0', hair='7a4526', top='e8453f', leg='fff4e6', shoe='7a1f2b', h=1.0), grandpa=dict(skin='f0b894', hair='f1f1f4', top='6a5140', leg='3b3f55', shoe='2a2020', h=1.12),
             clyde=dict(skin='f3bd97', hair='4a2f20', top='2f6f8f', leg='3b3f55', shoe='2a2020', h=1.12))[who]
    skin = mat(P['skin'], .5, coat=.1, sss=.12); hair = mat(P['hair'], .55, coat=.25, bump=.25, bscale=14); top = mat(P['top'], .65, coat=.05, bump=.15); leg = mat(P['leg'], .6, coat=.05)
    shoe = mat(P['shoe'], .3, coat=.6); dark = mat('241a22', .2, coat=1); white = mat('ffffff', .25, coat=.5); pink = mat('ff8f86', .6, coat=0); mouthm = mat('4d1220', .5, coat=0)
    b = empty(ROOT); H = empty(b, (0, 0, .82))
    if who == 'venetia':
        lathe([(0, -.62), (.50, -.60), (.52, -.55), (.44, -.25), (.31, .05), (.30, .22), (.24, .36), (.12, .42), (0, .43)], top, b)
        torus(.305, .035, white, b, (0, 0, .07), scale=(1, .85, 1)); [sph(.045, white, b, (0, -.27, z), (1, .6, 1)) for z in (.22, .32)]
        torus(.2, .06, white, b, (0, 0, .37), scale=(1, .9, .8))
    else:
        lathe([(0, -.62), (.33, -.60), (.36, -.45), (.37, -.1), (.38, .15), (.30, .34), (.14, .42), (0, .43)], top, b)
        outline([(-.15, .38), (.15, .38), (0, -.08)], .06, white, b, (0, -.305, 0), .02, (rad(-6), 0, 0))
        tie = mat('d8a531' if who == 'clyde' else 'a5323c', .5); outline([(-.05, .3), (.05, .3), (.065, 0), (0, -.08), (-.065, 0)], .05, tie, b, (0, -.35, 0), .015, (rad(-5), 0, 0)); [sph(.032, dark, b, (0, -.34, z), (1, .6, 1)) for z in (-.22, -.4)]
        torus(.17, .055, white, b, (0, 0, .39), scale=(1, .9, .8))
    LG = [tube([(s*.17, 0, -.5), (s*.17, -.01, -.75), (s*.17, 0, -.98)], .095 if who == 'venetia' else .13, leg if who != 'venetia' else skin, b) for s in (-1, 1)]
    if who == 'venetia': [cyl(.108, .16, white, b, (s*.17, 0, -.92), bev=.02) for s in (-1, 1)]
    [sph(.15, shoe, b, (s*.18, -.07, -1.05), (.95, 1.5, .65)) for s in (-1, 1)]
    AR = [tube([(0, 0, 0)]*3, .095, top, b) for _ in range(2)]; HA = [sph(.115, skin, b, (0, 0, 0)) for _ in range(2)]
    cyl(.11, .2, skin, H, (0, 0, -.38), bev=.02)
    sph(.5, skin, H, (0, 0, .1), (1, .94, .98), seg=64); [sph(.1, skin, H, (s*.49, .02, .06), (.55, .9, 1.1)) for s in (-1, 1)]; sph(.062, mat(P['skin'], .45, coat=.2, sss=.2), H, (0, -.49, .04), (1, .9, .85))
    EY = []
    for s in (-1, 1): e = empty(H, (s*.17, -.44, .14)); sph(.062, dark, e, (0, 0, 0), (.85, .45, 1.25)); sph(.02, white, e, (-.018, -.028, .035)); EY.append(e)
    [tube([(s*.17-.07, -.455, .285), (s*.17, -.462, .312), (s*.17+.07, -.45, .285)], .016, hair, H) for s in (-1, 1)]; [sph(.075, pink, H, (s*.29, -.385, -.02), (1, .35, .7), (0, 0, s*rad(34))) for s in (-1, 1)]
    smile = tube([(-.09, -.462, -.09), (0, -.472, -.13), (.09, -.462, -.09)], .016, mouthm, H); MO = sph(.075, mouthm, H, (0, -.445, -.115), (1, .4, .8))
    if who == 'venetia':
        bpy.ops.mesh.primitive_uv_sphere_add(radius=.565, segments=96, ring_count=48); o = bpy.context.object; me = o.data
        import bmesh; bm = bmesh.new(); bm.from_mesh(me)
        bmesh.ops.delete(bm, geom=[v for v in bm.verts if (v.co.y < -.10 and v.co.z < .22-.5*v.co.x**2 and abs(v.co.x) < .46) or v.co.z < -.34], context='VERTS'); bm.to_mesh(me); bm.free()
        fin(o, hair, H, (0, .03, .12), scale=(1.03, 1, 1.02)); q = o.modifiers.new('s', 'SOLIDIFY'); q.thickness = .07; q.offset = -1; q = o.modifiers.new('ss', 'SUBSURF'); q.levels = q.render_levels = 1
        [sph(.17, hair, H, (s*.46, -.02, -.17), (.62, 1.15, 1.35)) for s in (-1, 1)]
        bow = mat('ffd23e', .45); [sph(.13, bow, H, (.33+s*.12, -.12, .60+s*-.04), (1.15, .55, .8), (0, rad(20)+s*rad(22), 0)) for s in (-1, 1)]; sph(.06, bow, H, (.33, -.16, .6))
    elif who == 'clyde':
        bpy.ops.mesh.primitive_uv_sphere_add(radius=.55, segments=96, ring_count=48); o = bpy.context.object; me = o.data
        import bmesh; bm = bmesh.new(); bm.from_mesh(me)
        bmesh.ops.delete(bm, geom=[v for v in bm.verts if (v.co.y < .02 and v.co.z < .27+.12*v.co.x) or v.co.z < -.12], context='VERTS'); bm.to_mesh(me); bm.free()
        fin(o, hair, H, (0, .02, .12)); q = o.modifiers.new('s', 'SOLIDIFY'); q.thickness = .07; q.offset = -1; q = o.modifiers.new('ss', 'SUBSURF'); q.levels = q.render_levels = 1
        sph(.2, hair, H, (-.12, -.33, .53), (1.7, .7, .55), (0, rad(-14), 0))
    else:
        [sph(.2, hair, H, (s*.44, .08, .1), (.55, 1.2, 1.1)) for s in (-1, 1)]; sph(.3, hair, H, (0, .34, .05), (1.4, .6, .9)); [sph(.12, hair, H, (s*.085, -.47, -.055), (1.15, .45, .48), (0, s*rad(18), 0)) for s in (-1, 1)]
    if who != 'venetia':
        gl = mat('2b2f45' if who == 'clyde' else 'd8a531', .25, metal=.7); [torus(.115, .016, gl, H, (s*.17, -.485, .13), (rad(90), 0, 0)) for s in (-1, 1)]; tube([(-.06, -.5, .14), (0, -.51, .155), (.06, -.5, .14)], .013, gl, H)
    b.scale = (P['h'],)*3
    def anim(u):   # u 0..1 Schleife
        w = 2*math.pi*u; hop = max(0, sn(w*2)) if who == 'venetia' else 0
        b.location = (0, 0, .10*hop); b.rotation_euler = (0, rad(2.5*sn(w)), rad(9*sn(w))); H.rotation_euler = (rad(-4+3*sn(w*2)), rad(7*sn(w)), rad(6*sn(w+1)))
        t = .5+.5*sn(w*4); MO.scale = (1.15, .4, (.30+.95*t) if who != 'clyde' else .05); bl = u > .47 and u < .53
        for e in EY: e.scale = (1, 1, .12 if bl else 1)
        if who == 'venetia': L = ((-.30, 0, .24), (-.52, -.08, .42), (-.60, -.12, .72+.06*sn(w*4))); R = ((.30, 0, .24), (.52, -.08, .42), (.60, -.12, .72-.06*sn(w*4)))
        elif who == 'grandpa': L = ((-.33, 0, .22), (-.50, -.10, 0), (-.40, -.36, -.08+.02*sn(w*2))); R = ((.33, 0, .22), (.58, -.16, .10), (.78, -.42, .28+.05*sn(w*2)))
        else: L = ((-.33, 0, .22), (-.54, -.06, -.02), (-.50, -.16, -.28)); R = ((.33, 0, .22), (.58, -.08, .30), (.74, -.16, .66+.05*sn(w*2)))
        for a, h, q in zip(AR, HA, (L, R)): setp(a, q); d = (Vector(q[2])-Vector(q[1])).normalized(); h.location = Vector(q[2])+d*.06
    return anim

# ------------------------------------------------------------------ Mondlandung und Alltag (22.12.2026, filzstift)
def astro(J):
    """Apollo-Astronaut mit Gesicht im Glashelm. who neil|buzz, pose stand|hop|hold|turn|sleep (turn: Bilder 0..n einzeln mit frame= ansteuern)"""
    who, pose = J.get('who', 'buzz'), J.get('pose', 'stand')
    suit = mat('f1f2f6', .6, coat=.12, bump=.22, bscale=7); grey = mat('8d93a8', .35, metal=.5); dk = mat('2b2f45', .4, metal=.3); blue = mat('3f7fd0', .3, coat=.7); red = mat('e8453f', .3, coat=.7)
    skin = mat('f6c3a0' if who == 'neil' else 'f0b894', .5, coat=.1, sss=.12); hair = mat('a8793f' if who == 'neil' else 'd9c08a', .55, coat=.25, bump=.25, bscale=14); eye = mat('241a22', .2, coat=1); white = mat('ffffff', .25, coat=.5); pink = mat('ff8f86', .6, coat=0); mouthm = mat('4d1220', .5, coat=0)
    glass = mat('dfeeff', .04, coat=1, alpha=.13); b = empty(ROOT); H = empty(b, (0, 0, .80))
    lathe([(0, -.64), (.36, -.62), (.43, -.45), (.45, -.1), (.46, .15), (.38, .34), (.2, .42), (0, .43)], suit, b, sy=.88)
    box((.86, .36, 1.05), suit, b, (0, .50, .02), bev=.12); box((.80, .30, .24), grey, b, (0, .52, .62), bev=.06)
    box((.44, .16, .26), grey, b, (0, -.40, .02), bev=.04); [cyl(.055, .06, m, b, (x, -.49, .05), (rad(90), 0, 0), bev=.01) for x, m in ((-.12, red), (0, blue), (.12, red))]; [cyl(.07, .08, m, b, (x, -.37, z), (rad(75), 0, 0), bev=.015) for x, z, m in ((-.2, .27, blue), (.2, .27, red))]
    for s in (-1, 1): tube([(s*.2, -.36, .27), (s*.46, -.34, .12), (s*.40, .3, -.02)], .035, dk, b)
    torus(.36, .06, grey, b, (0, 0, .42), scale=(1, .95, .9))
    [tube([(s*.2, 0, -.5), (s*.21, -.02, -.76), (s*.2, 0, -.98)], .165, suit, b) for s in (-1, 1)]; [torus(.165, .03, grey, b, (s*.2, 0, -.93)) for s in (-1, 1)]; [sph(.18, grey, b, (s*.21, -.07, -1.05), (.98, 1.5, .62)) for s in (-1, 1)]
    AR = [tube([(0, 0, 0)]*3, .13, suit, b) for _ in range(2)]; HA = [sph(.135, blue if False else grey, b, (0, 0, 0)) for _ in range(2)]
    sph(.44, skin, H, (0, 0, .12), (1, .94, .98), seg=64); [sph(.085, skin, H, (s*.43, .02, .08), (.55, .9, 1.1)) for s in (-1, 1)]; sph(.055, skin, H, (0, -.43, .06), (1, .9, .85))
    EY = []
    for s in (-1, 1): e = empty(H, (s*.15, -.385, .16)); sph(.056, eye, e, (0, 0, 0), (.85, .45, 1.25)); sph(.018, white, e, (-.016, -.025, .032)); EY.append(e)
    [tube([(s*.15-.06, -.40, .285+(.02 if s < 0 else 0)), (s*.15, -.405, .31), (s*.15+.06, -.395, .285+(.02 if s > 0 else 0))], .015, hair, H) for s in (-1, 1)]; [sph(.065, pink, H, (s*.25, -.34, .01), (1, .35, .7), (0, 0, s*rad(34))) for s in (-1, 1)]
    tube([(-.07, -.405, -.05), (0, -.415, -.08), (.07, -.405, -.05)], .014, mouthm, H); MO = sph(.062, mouthm, H, (0, -.39, -.075), (1, .4, .8))
    bpy.ops.mesh.primitive_uv_sphere_add(radius=.48, segments=96, ring_count=48); o = bpy.context.object; me = o.data
    import bmesh; bm = bmesh.new(); bm.from_mesh(me); hl = .27 if who == 'neil' else .33
    bmesh.ops.delete(bm, geom=[v for v in bm.verts if (v.co.y < .02 and v.co.z < hl+.10*v.co.x) or v.co.z < -.10], context='VERTS'); bm.to_mesh(me); bm.free()
    fin(o, hair, H, (0, .02, .14)); q = o.modifiers.new('s', 'SOLIDIFY'); q.thickness = .06; q.offset = -1; q = o.modifiers.new('ss', 'SUBSURF'); q.levels = q.render_levels = 1
    if who == 'neil': sph(.16, hair, H, (.10, -.28, .50), (1.7, .7, .5), (0, rad(14), 0))
    g = sph(.63, glass, H, (0, .0, .13), (1, 1, 1.02), seg=72); g.visible_shadow = False
    sph(.05, white, H, (-.36, -.44, .46), (1.7, .4, .8), (0, rad(-40), rad(-35)))
    PE = None
    if pose == 'hold':
        PE = empty(b); al = mat('c9ccd8', .28, metal=.85, coat=.3); bk = mat('1a1a22', .35, coat=.6); cyl(.075, .62, al, PE, (0, 0, .30)); cyl(.082, .30, bk, PE, (0, 0, .72)); box((.03, .03, .26), al, PE, (.0, -.10, .70), bev=.01); cyl(.06, .05, bk, PE, (0, 0, -.02))
    b.scale = (1.06,)*3
    def anim(u):
        w = 2*math.pi*u; bl = pose == 'sleep' or .47 < u < .53
        for e in EY: e.scale = (1, 1, .10 if bl else 1)
        MO.scale = (1.15, .4, {'sleep': .35+.25*sn(w), 'hold': .9+.3*sn(w*3), 'turn': .3}.get(pose, .25+.75*max(0, sn(w*3))))
        b.location = (0, 0, 0); b.rotation_euler = (0, rad(2*sn(w)), rad(7*sn(w))); H.rotation_euler = (rad(-3+3*sn(w*2)), rad(5*sn(w)), rad(8*sn(w+1)))
        L = ((-.42, 0, .22), (-.66, -.08, -.02), (-.62, -.24, -.30+.03*sn(w*2))); R = ((.42, 0, .22), (.66, -.08, -.02), (.62, -.24, -.30-.03*sn(w*2)))
        if pose == 'hop':
            h = abs(sn(w)); b.location = (0, 0, .30*h); b.rotation_euler = (rad(-6), rad(7*cs(w)), rad(26)); L = ((-.42, 0, .22), (-.72, -.12, .12+.1*h), (-.80, -.30, .30+.22*h)); R = ((.42, 0, .22), (.72, -.12, .12+.1*h), (.80, -.30, .30+.22*h))
        elif pose == 'hold': R = ((.42, 0, .22), (.70, -.20, .22), (.66, -.44, .56+.03*sn(w*2))); PE.location = (.66, -.50, .52+.03*sn(w*2)); PE.rotation_euler = (0, rad(10+4*sn(w)), 0)
        elif pose == 'turn':
            b.rotation_euler = (0, rad(-5*sn(math.pi*u)), rad(20-150*(u*u*(3-2*u)))); H.rotation_euler = (0, 0, rad(-14*sn(math.pi*u)))
        elif pose == 'sleep': b.rotation_euler = (0, 0, rad(10)); H.rotation_euler = (rad(4+3*sn(w)), rad(9), 0)
        for a, h, q in zip(AR, HA, (L, R)): setp(a, q); d = (Vector(q[2])-Vector(q[1])).normalized(); h.location = Vector(q[2])+d*.07
    return anim
def _ascent(p, bell=True):     # Oberteil der Mondfaehre
    G = mat('c3c7d6', .4, metal=.35, coat=.35); D = mat('6b7089', .45, metal=.3); K = mat('23263a', .15, coat=1); W = mat('eceef5', .4, coat=.4); O = mat('e0a02c', .3, metal=.8, bump=.7, bscale=9)
    cyl(.56, .9, G, p, (0, -.05, .02), (rad(90), 0, 0), bev=.06); box((.62, .7, .62), G, p, (-.62, .1, -.02), bev=.13); box((.62, .7, .62), G, p, (.62, .1, -.02), bev=.13); [sph(.33, O, p, (s*.80, .1, -.12), (1, 1, 1)) for s in (-1, 1)]
    for s in (-1, 1): outline([(s*.12, .30), (s*.40, .25), (s*.17, .02)] if s > 0 else [(s*.17, .02), (s*.40, .25), (s*.12, .30)], .06, K, p, (0, -.51, 0), .012)
    box((.36, .06, .34), W, p, (0, -.51, -.24), bev=.05); sph(.03, K, p, (.11, -.56, -.24)); cyl(.2, .2, D, p, (0, .05, .62)); torus(.2, .035, W, p, (0, .05, .72)); box((.5, .5, .14), D, p, (0, .05, .52), bev=.05)
    for s in (-1, 1): tube([(s*.8, -.1, .2), (s*1.05, -.12, .22)], .03, D, p); box((.12, .12, .12), W, p, (s*1.08, -.12, .22), bev=.02); [cone(.055, .025, .12, D, p, (s*1.08+dx, -.12, .22+dz), (0, r, 0)) for dx, dz, r in ((0, .12, rad(180)), (0, -.12, 0), (s*.12, 0, rad(-90*s)))]
    e = empty(p, (-.36, -.1, .78)); e.rotation_euler = (rad(60), 0, rad(-15)); lathe([(0, 0), (.1, .02), (.2, .1), (.21, .11), (.19, .11), (0, .03)], W, e, sy=1); tube([(.42, .1, .55), (.44, .1, .95)], .014, D, p); sph(.03, mat('ff3b30', .3, emit=1), p, (.44, .1, .97))
    if bell: cone(.24, .11, .24, D, p, (0, 0, -.50))
def b_lander(J):
    F = mat('e8a52c', .28, metal=.85, coat=.4, bump=1., bscale=7); D = mat('5c6078', .4, metal=.4); G = mat('c9ccd8', .35, metal=.5); o = cyl(1.02, .56, F, None, (0, 0, -.42), (0, 0, rad(22.5)), bev=.05, v=8)
    o.data.polygons.foreach_set('use_smooth', [False]*len(o.data.polygons)); cone(.34, .16, .3, D, None, (0, 0, -.82)); J.get('lower') or _ascent(empty(ROOT, (0, 0, .42)), False)
    for a in (-90, 0, 90, 180):
        c, s = cs(rad(a)), sn(rad(a)); q = lambda r, z: (c*r, s*r, z); tube([q(.95, -.2), q(1.3, -.62), q(1.48, -1.12)], .05, G); tube([q(.98, -.62), q(1.2, -.78), q(1.40, -.92)], .03, D); cyl(.23, .06, F, None, q(1.5, -1.17), bev=.02)
    [tube([(x, -1.04, -.18), (x, -1.22, -.6), (x, -1.42, -1.0)], .018, G) for x in (-.13, .13)]; [tube([(-.13, -1.04-.38*k, -.2-.8*k), (.13, -1.04-.38*k, -.2-.8*k)], .015, G) for k in (.1, .3, .5, .7, .9)]
    fl = box((.42, .02, .26), mat('ffffff', .5), None, (.58, -.90, -.40), (0, 0, rad(28)), bev=.005); [box((.42, .022, .035), mat('d8323c', .5), None, (.58, -.905, -.40+.115-.075*i), (0, 0, rad(28)), bev=0) for i in range(4)]; box((.18, .026, .14), mat('2b3f8f', .5), None, (.475, -.965, -.34), (0, 0, rad(28)), bev=0)
def b_ascent(J): _ascent(ROOT)
def b_csm(J):     # Mutterschiff, Spitze nach links
    S = mat('c7ccdc', .25, metal=.7, coat=.4); W = mat('eef0f6', .35, coat=.5); D = mat('4a4f68', .4, metal=.5); K = mat('23263a', .15, coat=1); r = (0, rad(90), 0)
    cyl(.62, 1.35, W, None, (.42, 0, 0), r, bev=.05); [box((1.2, .02, .30), S, None, (.42, -.615+.03*abs(z), z), bev=.006) for z in (0,)]; cone(.62, .17, .85, S, None, (-.70, 0, 0), (0, rad(-90), 0), bev=.06); cyl(.13, .2, D, None, (-1.17, 0, 0), r); cone(.05, .01, .22, W, None, (-1.35, 0, 0), (0, rad(-90), 0))
    outline([(-.62, .26), (-.48, .30), (-.50, .10), (-.62, .08)], .06, K, None, (0, -.42, 0), .012); cone(.40, .13, .55, D, None, (1.38, 0, 0), (0, rad(-90), 0)); [torus(.63, .02, D, None, (x, 0, 0), r) for x in (-.23, 1.05)]
    text('USA', .26, mat('d8323c', .4), None, (.45, -.66, 0), .01); e = empty(ROOT, (.95, -.1, -.80)); tube([(0, 0, .25), (0, 0, 0)], .025, D, e); [lathe([(0, 0), (.08, .02), (.15, .08), (.14, .085), (0, .025)], W, e, (x, -.05, -.12), sy=1) for x in (-.14, .14)]
def b_panel(J):
    """Sicherungstafel der Mondfaehre; in der Mitte (0,0) fehlt der Knopf: Loch mit Stumpf"""
    P_ = mat('59607a', .5, metal=.25, coat=.2, bump=.05); fr = mat('343a52', .45, metal=.3); K = mat('17171f', .25, coat=.9); R_ = mat('b9bed0', .25, metal=.8); lab = mat('eef0ff', .4, emit=.25); ye = mat('ffc531', .3, coat=.6, emit=.15)
    box((3.9, .3, 2.9), fr, None, (0, .1, 0), bev=.16); box((3.62, .3, 2.62), P_, None, (0, .02, 0), bev=.10); [cyl(.06, .06, R_, None, (x, -.15, z), (rad(90), 0, 0), bev=.015) for x in (-1.68, 1.68) for z in (-1.18, 1.18)]
    for i in range(5):
        for j in range(3):
            x, z = (i-2)*.72, (1-j)*.80+.05
            if i == 2 and j == 1: continue
            cyl(.17, .08, R_, None, (x, -.15, z), (rad(90), 0, 0), bev=.02); cyl(.095, .34, K, None, (x, -.28, z), (rad(90), 0, 0), bev=.02); cyl(.15, .15, K, None, (x, -.47, z), (rad(90), 0, 0), bev=.045); torus(.135, .022, lab, None, (x, -.385, z), (rad(90), 0, 0)); cyl(.085, .02, mat('5a5f78', .3, coat=.8), None, (x, -.548, z), (rad(90), 0, 0), bev=.006); box((.34, .02, .05), lab, None, (x, -.14, z-.30), bev=.005)
    z = .05; outline(rrect(.80, .92, .14), .06, ye, None, (0, -.14, z-.05), .02); outline(rrect(.68, .80, .10), .08, P_, None, (0, -.145, z-.05), .02); torus(.19, .045, R_, None, (0, -.19, z+.06), (rad(90), 0, 0)); cyl(.165, .03, mat('05050a', .9, coat=0), None, (0, -.185, z+.06), (rad(90), 0, 0), bev=0)
    [cone(.055, .012, .10, mat('7a7a8c', .7), None, (dx, -.215, z+.06+dz), (rad(90), 0, 0), bev=.004) for dx, dz in ((-.045, -.03), (.04, .02), (.0, .05), (.02, -.05))]; text('ENG ARM', .135, lab, None, (0, -.20, z-.32), .008)
def b_knob(J):
    K = mat('1b1b25', .22, coat=1); R = empty(ROOT); cyl(.42, .34, K, R, (0, 0, .42), bev=.07); torus(.42, .035, mat('eef0ff', .4), R, (0, 0, .50)); [box((.05, .10, .26), K, R, (cs(a)*.41, sn(a)*.41, .40), (0, 0, a+rad(90)), bev=.015) for a in [i*math.pi/7 for i in range(14)]]; cyl(.27, .62, K, R, (0, 0, .02), bev=.03)
    br = mat('6a6a7c', .8, coat=0); cyl(.262, .05, br, R, (0, 0, -.29), bev=.01); [cone(.09, .015, .10+.13*((i*7) % 5)/5, br, R, (cs(i*1.05)*.17, sn(i*1.05)*.17, -.35), (rad(180), 0, 0), bev=.008) for i in range(6)]; R.rotation_euler = (rad(J.get('rx', 28)), rad(J.get('ry', 24)), 0)
def _felt(p, L=2.3):
    al = mat('c9ccd8', .28, metal=.85, coat=.3); bk = mat('1a1a22', .3, coat=.8); r = (0, rad(-90), 0); cyl(.20, L, al, p, (.35, 0, 0), r, bev=.03); cyl(.205, .16, bk, p, (.35+L/2+.05, 0, 0), r, bev=.04); [torus(.202, .012, bk, p, (x, 0, 0), r) for x in (.95, 1.03)]
    cone(.195, .10, .34, bk, p, (.35-L/2-.16, 0, 0), r, bev=.02); cyl(.075, .10, mat('e9e4d8', .7, coat=0), p, (.35-L/2-.37, 0, 0), r, bev=.01); cone(.072, .03, .17, mat('0c0c12', .9, coat=0), p, (.35-L/2-.50, 0, 0), r, bev=.012); text('ROCKET', .15, bk, p, (.45, -.205, 0), .006)
def b_felt(J): _felt(ROOT)     # Spitze nach links
def b_feltcap(J): al = mat('c9ccd8', .28, metal=.85, coat=.3); r = (0, rad(-90), 0); cyl(.225, .85, mat('1a1a22', .3, coat=.8), None, (0, 0, 0), r, bev=.05); box((.70, .03, .09), al, None, (.10, -.25, 0), bev=.01)
def b_etui(J):
    B = mat(J.get('color', '2f8fe8'), .55, coat=.2, bump=.18, bscale=16); O = mat('ff8a2a', .4, coat=.5); M = mat('d9dce8', .3, metal=.7); C_ = ['ff3f5a', 'ffc531', '3ecf6b', 'b06cff', 'ff8a2a']
    for i, x in enumerate((-.92, -.55, .30, .68, 1.02)):
        a = rad(-10+5*i); e = empty(ROOT, (x, .08*(i % 2), .30)); e.rotation_euler = (0, a, 0); cyl(.12, 1.3, mat(C_[i], .3, coat=.8), e, (0, 0, .15), bev=.01, v=6); cone(.12, .035, .26, mat('f0cf9d', .6), e, (0, 0, .93), bev=.004); cone(.04, .004, .09, mat(C_[i], .4), e, (0, 0, 1.08), bev=.002)
    if J.get('pen', 1): e = empty(ROOT, (-.14, -.05, .62)); e.rotation_euler = (0, rad(90), 0); e.scale = (.62,)*3; _felt(e)
    outline(rrect(2.9, 1.25, .34), .85, B, None, (0, 0, -.42), .22); box((2.62, .10, .10), M, None, (0, -.36, .10), bev=.03); [box((.05, .12, .13), mat('8f94a8', .3, metal=.7), None, (-1.24+.124*i, -.37, .10), bev=.01) for i in range(21)]; outline(rrect(.13, .42, .06), .06, O, None, (1.16, -.47, -.10), .02)
    outline([((.30 if i % 2 == 0 else .14)*sn(i*math.pi/5), (.30 if i % 2 == 0 else .14)*cs(i*math.pi/5)) for i in range(10)], .10, mat('ffd23e', .25, coat=.9), None, (-.62, -.45, -.52), .03)
def b_hazelnut(J): e = empty(ROOT); e.rotation_euler = (rad(10), rad(16), 0); lathe([(0, .98), (.10, .86), (.42, .66), (.68, .28), (.74, -.10), (.62, -.45), (.50, -.58), (0, -.62)], mat('a8622c', .35, coat=.6, bump=.12, bscale=4), e, sy=1); lathe([(.655, -.38), (.52, -.60), (.30, -.72), (0, -.75)], mat('dcb27a', .7, bump=.2, bscale=18), e, sy=1)
def b_glove(J):     # Handschuh, Zeigefinger nach rechts
    W = mat('eceef5', .55, coat=.15, bump=.2, bscale=9); B = mat('5f86c9', .45, coat=.4); G = mat('8d93a8', .3, metal=.6); sph(.52, W, None, (-.35, 0, 0), (1.1, .8, .95)); tube([(-.1, -.12, .22), (.45, -.14, .27), (.95, -.12, .24)], .155, W); sph(.165, B, None, (1.0, -.12, .24), (1.25, 1, 1)); [sph(.19, W, None, (.12, -.30, .06-.21*i), (1.2, 1, .95)) for i in range(3)]; tube([(-.45, -.35, .32), (-.15, -.45, .46), (.12, -.42, .44)], .135, W); cyl(.40, .22, G, None, (-1.0, 0, -.02), (0, rad(90), 0)); cyl(.46, .5, W, None, (-1.35, 0, -.02), (0, rad(90), 0), bev=.08)
def b_screwdriver(J): r = (0, rad(90), 0); O = mat('ff5a2a', .25, coat=1); cyl(.26, .95, O, None, (-.85, 0, 0), r, bev=.09); [box((.75, .03, .07), mat('2b2f45', .4), None, (-.85, cs(a)*-.255, sn(a)*.255), (a, 0, 0), bev=.012) for a in (-.9, 0, .9)]; M = mat('d3d7e4', .15, metal=.95); cyl(.07, 1.45, M, None, (.30, 0, 0), r, bev=.01); box((.24, .05, .22), M, None, (1.12, 0, 0), bev=.015)
def b_bolt(J): outline([(.12, 1.0), (-.48, -.08), (-.08, -.08), (-.22, -1.0), (.50, .20), (.08, .20), (.42, 1.0)], .34, mat('ffd428', .2, coat=1, emit=.5), bev=.09)
def b_dish(J):
    W = mat('f4f1ea', .35, coat=.5); D = mat('6b7089', .4, metal=.4); O = mat('ff7a26', .4); box((1.1, .8, .28), mat('b9bed0', .5), None, (0, 0, -1.12), bev=.06); cone(.36, .16, .95, W, None, (0, 0, -.55)); sph(.2, O, None, (0, 0, -.05)); e = empty(ROOT, (0, 0, .02)); e.rotation_euler = (rad(38), rad(30), 0)
    lathe([(0, .08), (.35, .13), (.75, .32), (1.05, .60), (1.09, .60), (1.06, .52), (.76, .22), (.35, .04), (0, 0)], W, e, sy=1); [tube([(cs(a)*.62, sn(a)*.62, .28), (cs(a)*.2, sn(a)*.2, .75), (0, 0, .92)], .022, D, e) for a in (.4, 2.5, 4.6)]; sph(.10, O, e, (0, 0, .95))
def b_clock(J):
    W = mat('fff8ea', .4, coat=.6); K = mat('2a1630', .4); O = mat('ff7a26', .25, coat=.9); r = (rad(90), 0, 0); cyl(1.0, .22, W, None, (0, 0, 0), r, bev=.04, v=96); torus(1.02, .11, O, None, (0, -.02, 0), r); [box((.05 if i % 3 else .09, .03, .13 if i % 3 else .20), K, None, (sn(i*math.pi/6)*.80, -.125, cs(i*math.pi/6)*.80), (0, i*math.pi/6, 0), bev=.01) for i in range(12)]
    h, m = empty(ROOT, (0, -.16, 0)), empty(ROOT, (0, -.20, 0)); box((.10, .04, .55), K, h, (0, 0, .22), bev=.018); box((.065, .04, .82), O, m, (0, 0, .34), bev=.018); cyl(.09, .10, K, None, (0, -.2, 0), r, bev=.02)
    def anim(u): H_ = J.get('h0', 0)+J.get('dh', 8)*u; h.rotation_euler = (0, H_*math.pi/6, 0); m.rotation_euler = (0, H_*2*math.pi, 0)
    return anim
def b_moonfloor(J):
    """Mondboden bis zum Horizont (Kuppe), 1 = Horizont bei z=0"""
    from random import Random
    R = Random(J.get('seed', 5)); RR = 7.0; bpy.ops.mesh.primitive_uv_sphere_add(radius=RR, segments=720, ring_count=360); o = bpy.context.object; CR = []
    for _ in range(150):
        r = R.choice((.10, .14, .2, .3, .5)); a = R.uniform(0, 2*math.pi); t = math.acos(R.uniform(.55, 1)); CR.append((Vector((sn(t)*cs(a), sn(t)*sn(a), cs(t)))*RR, r))
    import numpy as np; me = o.data; n = len(me.vertices); co = np.empty(n*3); me.vertices.foreach_get('co', co); co = co.reshape(-1, 3); u_ = co/RR; h = np.zeros(n); keep = co[:, 2] > 2
    for c, r in CR: d = np.linalg.norm(co-np.array(c), axis=1)/r; k = d < 1.7; h[k] += r*np.where(d[k] < 1, -.24*(1-d[k]**2)+.09*d[k]**6, .09*np.exp(-((d[k]-1)/.22)**2))
    for i in np.nonzero(keep)[0]: v = Vector(u_[i]); h[i] += .05*noise.noise(v*9)+.018*noise.noise(v*34)
    co += u_*h[:, None]; me.vertices.foreach_set('co', co.ravel()); me.update(); fin(o, mat(J.get('color', 'a7a5b4'), .95, coat=0, bump=.35, bscale=26), None, (0, 0, -RR))
def b_cabin(J):     # runde Bodenplatte der Kabine mit Mondstaub
    cyl(1.5, .20, mat('7d86a6', .4, metal=.4, coat=.3), None, (0, 0, 0), bev=.07, v=128); torus(1.5, .04, mat('ffc531', .3, coat=.6), None, (0, 0, .02)); cone(1.1, 1.44, .30, mat('3d4463', .5, metal=.3), None, (0, 0, -.22), bev=.08); du = mat('a9a6b2', 1., coat=0, bump=.6, bscale=22)
    [sph(r, du, None, (x, y, .09), (1.5, 1.1, .10), (0, 0, x)) for x, y, r in ((0, -.1, .72), (.75, .3, .34), (-.8, .25, .40), (-.45, -.6, .32), (.6, -.65, .3), (.1, .75, .4))]
    from random import Random; R = Random(2); [sph(R.uniform(.02, .05), du, None, (R.uniform(-1.2, 1.2), R.uniform(-.9, .7), .12)) for _ in range(40)]
def b_podium(J): V = mat('b3264a', .7, coat=.05, bump=.2, bscale=20); G = mat('ffb728', .2, metal=.4, coat=1, emit=.08); box((1.7, 1.2, .16), G, None, (0, 0, .88), bev=.05); box((1.55, 1.05, .16), V, None, (0, 0, 1.02), bev=.07); box((1.25, .9, 1.7), V, None, (0, 0, -.05), bev=.06); box((1.7, 1.2, .2), G, None, (0, 0, -.98), bev=.05); outline([((.32 if i % 2 == 0 else .15)*sn(i*math.pi/5), (.32 if i % 2 == 0 else .15)*cs(i*math.pi/5)) for i in range(10)], .10, G, None, (0, -.47, .05), .03)
def b_gavel(J):
    W = mat('9a5427', .35, coat=.7); G = mat('ffb728', .2, metal=.5, coat=1); cyl(.55, .20, W, None, (-.62, 0, -.92), bev=.05); torus(.55, .03, G, None, (-.62, 0, -.88)); e = empty(ROOT, (.95, 0, -.75)); s = empty(e, (-1.55, 0, .20)); cyl(.075, 1.5, W, e, (-.75, 0, .20), (0, rad(90), 0)); cyl(.30, .78, W, s, (0, 0, 0), bev=.06); [torus(.30, .035, G, s, (0, 0, z)) for z in (-.24, .24)]
    def anim(u): a = .5-.5*cs(2*math.pi*u); e.rotation_euler = (0, rad(62*a**.8), 0)
    return anim
def b_paper(J): box((2.6, .06, 1.9), mat('fffaf0', .8, coat=0), None, (0, 0, 0), bev=.03); [box((2.3, .01, .012), mat('b9cbe8', .8, coat=0), None, (0, -.035, z), bev=0) for z in (-.6, -.3, 0, .3, .6)]; box((.012, .01, 1.8), mat('f0a0a0', .8, coat=0), None, (-1.0, -.036, 0), bev=0)
def b_wall(J):     # Rueckwand der Kabine mit den zwei Dreiecksfenstern
    W = mat('5d6788', .55, metal=.1, coat=.2, bump=.05); D = mat('434c6c', .5, metal=.2); L = mat('8b96ba', .35, metal=.4, coat=.4); G = mat('0b0a24', .2, coat=1); M_ = mat('b5b2c4', .9, coat=0, emit=.25)
    outline(rrect(5.0, 4.4, .9), .3, W, None, (0, .3, 0), .12); [box((.10, .12, 4.2), L, None, (x, .12, 0), bev=.03) for x in (-1.9, 0, 1.9)]; box((4.8, .12, .10), L, None, (0, .12, -.55), bev=.03)
    for s in (-1, 1): T = [(s*.35, 1.45), (s*1.65, 1.30), (s*.62, .10)]; T = T if s < 0 else T[::-1]; c = (sum(a for a, _ in T)/3, sum(b_ for _, b_ in T)/3); outline([(c[0]+(a-c[0])*1.18, c[1]+(b_-c[1])*1.18) for a, b_ in T], .16, L, None, (0, .08, 0), .05); outline(T, .16, G, None, (0, .03, 0), .03); outline([(s*.62, .10), (s*.94, .47), (s*.53, .50)][::(1 if s < 0 else -1)], .02, M_, None, (0, -.055, 0), .004)
    [box((.7, .2, .5), D, None, (x, .05, z), bev=.05) for x, z in ((-1.35, -1.2), (1.35, -1.2))]; [cyl(.05, .06, mat(c_, .3, emit=.8), None, (x, -.07, -1.1), (rad(90), 0, 0), bev=.01) for x, c_ in ((-1.5, 'ff5a4a'), (-1.35, 'ffd23e'), (-1.2, '4ade80'), (1.2, '35b4ff'), (1.35, 'ffd23e'), (1.5, 'ff5a4a'))]; tube([(-.9, .02, -2.1), (-.6, -.04, -1.3), (.5, -.04, -1.5), (.8, .02, -2.1)], .06, D)
NEW = dict(paper=(b_paper, (2.8, 2.1, 0, 0), 0), wall=(b_wall, (5.2, 4.6, 0, 0), 0), astro=(astro, (2.7, 3.5, 0, .28), 5), lander=(b_lander, (3.7, 3.0, 0, .0), 10), ascent=(b_ascent, (2.7, 2.0, 0, .15), 8), csm=(b_csm, (3.6, 1.9, .15, -.05), 8), panel=(b_panel, (4.1, 3.3, 0, 0), 12), knob=(b_knob, (1.5, 1.5, .1, .02), 0), felt=(b_felt, (3.4, .66, .10, 0), 6), feltcap=(b_feltcap, (1.1, .7, 0, 0), 6), etui=(b_etui, (3.3, 2.9, 0, .25), 8), hazelnut=(b_hazelnut, (1.8, 2.0, 0, .1), 8), glove=(b_glove, (3.0, 1.5, -.18, 0), 6), screwdriver=(b_screwdriver, (2.8, .8, -.04, 0), 6),
    bolt=(b_bolt, (1.3, 2.3, 0, 0), 0), dish=(b_dish, (2.9, 2.9, .15, -.05), 6), clock=(b_clock, (2.4, 2.4, 0, 0), 0), moonfloor=(b_moonfloor, (5.4, 4.2, 0, -1.6), 9), cabin=(b_cabin, (3.3, 1.7, 0, -.1), 26), podium=(b_podium, (2.0, 2.5, 0, .02), 10), gavel=(b_gavel, (2.7, 2.7, -.1, .15), 6))

# ------------------------------------------------------------------ Requisiten
def build(J):
    k = J['kind']; g = lambda n, d: J.get(n, d)
    if k in NEW: return NEW[k][0](J)
    if k == 'person': return person(J['who'])
    if k == 'heart':
        heart_mesh(mat(g('color', 'ff2f55'), .16, coat=1))
    elif k == 'star':
        outline([((1 if i % 2 == 0 else .48)*sn(i*math.pi/5), (1 if i % 2 == 0 else .48)*cs(i*math.pi/5)) for i in range(10)], .4, mat(g('color', 'ffc531'), .2, coat=1), bev=.13)
    elif k == 'probe':     # New Horizons
        gold = mat('e8a52c', .28, metal=.85, coat=.4, bump=.9, bscale=9); W = mat('f4f1ea', .35, coat=.5); D = mat('2b2f45', .35, metal=.5); G = mat('a9adc4', .3, metal=.5)
        o = outline([(-.78, -.42), (.62, -.55), (.55, .62), (-.35, .72)], .36, gold, None, (0, 0, 0), .05); o.rotation_euler = (0, 0, 0)
        lathe([(0, .30), (.25, .32), (.60, .42), (.90, .62), (.93, .63), (.90, .66), (.58, .47), (.24, .37), (0, .35)], W, sy=1); cyl(.12, .1, D, None, (0, 0, .40)); [tube([(cs(a)*.52, sn(a)*.52, .44), (cs(a)*.2, sn(a)*.2, .8), (0, 0, .98)], .018, G) for a in (0, 2.1, 4.2)]; cyl(.13, .09, G, None, (0, 0, 1.0)); cone(.06, .015, .2, D, None, (0, 0, 1.13))
        cyl(.13, 1.05, D, None, (1.12, 0, -.05), (0, rad(90), 0)); [cyl(.215, .055, G, None, (.78+.15*i, 0, -.05), (0, rad(90), 0), bev=.012) for i in range(6)]
        cyl(.13, .3, W, None, (-.55, -.5, -.08), (rad(90), 0, rad(20))); cyl(.09, .02, D, None, (-.60, -.655, -.08), (rad(90), 0, rad(20)), bev=0); box((.22, .18, .2), G, None, (.15, -.62, -.05)); [cone(.055, .03, .12, D, None, (x, y, -.22), (rad(180), 0, 0)) for x, y in ((-.6, .3), (.45, -.4))]
        urn = mat('ffd257', .2, metal=.6, emit=.0); box((.2, .06, .2), urn, None, (-.18, -.60, .02), (0, 0, rad(4)))
    elif k == 'envelope':
        W = mat('fff6e2', .6, coat=.1); box((1.7, .1, 1.1), W, bev=.05); ln = mat('d9c7a0', .6); tube([(-.8, -.075, .5), (0, -.10, -.06), (.8, -.075, .5)], .022, ln); [tube([(s*.8, -.07, -.5), (s*.2, -.085, .02)], .014, ln) for s in (-1, 1)]; cyl(.15, .07, mat('e8453f', .3, coat=.8), None, (0, -.12, -.04), (rad(90), 0, 0)); text('P', .2, mat('ffffff', .4), None, (0, -.165, -.04), .01)
    elif k == 'observatory':
        W = mat('f4f0e6', .45); B = mat('b9c2dd', .3, metal=.3, coat=.6); D = mat('1c2036', .5); cyl(.95, .9, W, None, (0, 0, -.55)); torus(.97, .07, mat('ff7a26', .4), None, (0, 0, -.08)); sph(.96, B, None, (0, 0, -.06), (1, 1, 1.0), seg=72)
        o = tube([(-.12, -.80, .42), (-.12, -.55, .74), (-.12, -.15, .94), (-.12, .1, .97)], .2, D); T = empty(None, (-.12, -.5, .52)); T.rotation_euler = (rad(48), 0, 0); cyl(.17, 1.0, W, T, (0, 0, .25)); torus(.17, .035, mat('ff7a26', .4), T, (0, 0, .74)); cyl(.13, .02, mat('35b4ff', .1, emit=1.2), T, (0, 0, .755), bev=0)
        box((.34, .1, .55), mat('7a4526', .5), None, (.1, -.93, -.72)); [box((.2, .08, .2), mat('ffd98a', .4, emit=1.6), None, (x, y, -.45), (0, 0, r)) for x, y, r in ((-.55, -.78, rad(-35)), (.66, -.69, rad(43)))]
    elif k == 'telescope':
        W = mat('f4f0e6', .35, coat=.6); O = mat('ff7a26', .4); D = mat('2b2f45', .4, metal=.5); T = empty(None, (0, 0, .35)); T.rotation_euler = (0, rad(g('tilt', 52)), 0); cyl(.2, 1.7, W, T, (0, 0, .25)); cyl(.235, .16, O, T, (0, 0, 1.08)); cyl(.17, .02, mat('35b4ff', .1, emit=.8), T, (0, 0, 1.165), bev=0); cyl(.13, .35, D, T, (0, 0, -.72)); cyl(.215, .07, O, T, (0, 0, -.2))
        sph(.16, D, None, (0, 0, .3)); [tube([(0, 0, .25), (cs(a)*.3, sn(a)*.3, -.4), (cs(a)*.55, sn(a)*.55, -1.05)], .045, mat('a86a3c', .5)) for a in (-.6, 1.5, 3.6)]
    elif k == 'urn':
        G = mat('ffb728', .2, metal=.35, coat=1, emit=.12); cyl(.52, .62, G, None, (0, 0, -.1), bev=.09); torus(.53, .045, G, None, (0, 0, .2)); lathe([(0, .52), (.12, .5), (.4, .38), (.55, .27), (.56, .22), (0, .22)], G, sy=1); sph(.08, G, None, (0, 0, .55)); outline([(.17*(1 if i % 2 == 0 else .45)*sn(i*math.pi/5), .17*(1 if i % 2 == 0 else .45)*cs(i*math.pi/5)) for i in range(10)], .08, mat('ffffff', .3, emit=.6), None, (0, -.54, -.12), .015)
    elif k == 'platform':
        a, b_ = g('color', 'ff9a4a'), g('side', 'a83f5c'); cyl(1.5, .26, mat(a, .55, bump=.1, bscale=8), None, (0, 0, 0), bev=.1, v=128); cone(1.05, 1.44, .32, mat(b_, .6, bump=.2, bscale=6), None, (0, 0, -.24), bev=.08); torus(1.5, .03, mat('fff1dc', .3, emit=.5), None, (0, 0, .06))
    elif k == 'vbar': box((.62, .5, g('h', 3.2)), mat(J['color'], .3, coat=.8), bev=.12)
    elif k == 'arrowhead': outline([(0, .5), (.75, 0), (0, -.5)], .34, mat(J['color'], .25, coat=.9), bev=.1)
    elif k == 'shaft': cyl(.13, 3.4, mat(J['color'], .25, coat=.9), None, (0, 0, 0), (0, rad(90), 0), bev=.05)
    elif k == 'strike': box((3.6, .3, .34), mat('ff2d3d', .2, coat=1, emit=.15), bev=.15)
    elif k == 'flag':
        cyl(.04, 2.0, mat('d9dce8', .3, metal=.6), None, (-.7, 0, 0)); sph(.07, mat('ffd23e', .3), None, (-.7, 0, 1.03)); box((1.35, .05, .8), mat(g('color', 'ff7a26'), .5), None, (0, 0, .58), bev=.02); text(J['text'], g('size', .42), mat('ffffff', .35), None, (0, -.045, .56), .02)
    elif k == 'pill':
        t, w = text(J['text'], .62, mat(g('ink', 'ffffff'), .3, coat=.5), None, (0, -.24, .01), .035); outline(rrect(w+.78, 1.06, .53), .44, mat(J['color'], .25, coat=.9), bev=.17); J['w'] = w+.9; J['hh'] = 1.4
    elif k == 'bubble':
        t, w = text(J['text'], .66, mat(g('ink', '2a0a26'), .75, coat=0), None, (0, -.225, .06), .012); W, Hh = w+.8, 1.35; s = g('tail', -1); P = [(x, z+.06) for x, z in rrect(W, Hh, .5)]
        x0 = s*W*.22; M = mat(g('color', 'ffffff'), .3, coat=.7); outline(P, .42, M, bev=.12); outline([(x0-.24, -Hh/2+.35), (x0+.24, -Hh/2+.35), (x0+s*.42, -Hh/2-.45)], .3, M, bev=.07); J['w'] = W+.2; J['hh'] = Hh+1.3
    elif k == 'sign':
        t, w = text(J['text'], .5, mat(g('ink', '2a0a26'), .75, coat=0), None, (0, -.08, .35), .012); box((w+.5, .14, .85), mat(g('color', 'ffe3b0'), .5, bump=.2, bscale=5), None, (0, 0, .35), bev=.06); cyl(.06, 1.2, mat('a86a3c', .5), None, (0, .06, -.5)); J['w'] = w+.8; J['hh'] = 2.4
    elif k == 'rocket':
        W = mat('f4f0e6', .3, coat=.7); O = mat('ff7a26', .35, coat=.6); lathe([(.24, -.85), (.33, -.7), (.42, -.2), (.42, .2), (.33, .65), (.15, 1.0), (0, 1.12)], W, sy=1); lathe([(.265, .82), (.17, 1.0), (.0, 1.16)], O, sy=1); torus(.19, .05, O, None, (0, -.41, .22), (rad(90), 0, 0)); cyl(.17, .05, mat('35b4ff', .1, emit=.8, coat=1), None, (0, -.41, .22), (rad(90), 0, 0))
        for i in range(3): a = i*2*math.pi/3+.5; o = outline([(0, .3), (.42, -.32), (.36, -.52), (0, -.22)], .1, O, None, (cs(a)*.33, sn(a)*.33, -.45), .04); o.rotation_euler = (rad(90), 0, a)
        cone(.2, .27, .2, mat('2b2f45', .4, metal=.6), None, (0, 0, -.93))
    return None

# ------------------------------------------------------------------ Licht, Kamera, Rendern
def stage(view='Khronos PBR Neutral', expo=0.0):
    w = bpy.data.worlds.new('w'); S.world = w; w.use_nodes = True; n = w.node_tree.nodes; l = w.node_tree.links; bg = n['Background']
    tc = n.new('ShaderNodeTexCoord'); sp = n.new('ShaderNodeSeparateXYZ'); cr = n.new('ShaderNodeValToRGB'); l.new(tc.outputs['Generated'], sp.inputs[0]); mr = n.new('ShaderNodeMapRange'); mr.inputs[1].default_value = -1; l.new(sp.outputs['Z'], mr.inputs[0]); l.new(mr.outputs[0], cr.inputs[0])
    e = cr.color_ramp.elements; e[0].color = srgb('3a2f5a'); e[1].color = srgb('cfdcff'); x = e.new(.5); x.color = srgb('6f78b0'); l.new(cr.outputs[0], bg.inputs[0]); bg.inputs[1].default_value = .55
    def light(kind, en, col, loc, size=1):
        d = bpy.data.lights.new(kind, kind); d.energy = en; d.color = srgb(col)[:3]
        if kind == 'SUN': d.angle = rad(5)
        else: d.size = size
        L = bpy.data.objects.new(kind, d); C.objects.link(L); L.location = loc; L.rotation_euler = (-Vector(loc)).to_track_quat('-Z', 'Y').to_euler()
    light('SUN', 3.0, 'fff1dc', (-6, -8, 7)); light('AREA', 260, '7fa2ff', (5, 3, 4), 4); light('AREA', 170, 'ff9a55', (5, -2, -3), 3); light('AREA', 130, 'ffffff', (-4, -7, 3), 3)
    r = S.render; r.engine = 'CYCLES'; cy = S.cycles; cy.device = 'CPU'; cy.samples = SPP; cy.use_adaptive_sampling = True; cy.adaptive_threshold = .04; cy.use_denoising = True; cy.denoiser = 'OPENIMAGEDENOISE'; cy.denoising_prefilter = 'FAST'; cy.denoising_quality = 'FAST'
    cy.max_bounces = 4; cy.diffuse_bounces = 2; cy.glossy_bounces = 2; cy.caustics_reflective = cy.caustics_refractive = False; cy.sample_clamp_indirect = 3; r.use_persistent_data = True; r.film_transparent = True
    r.image_settings.file_format = 'PNG'; r.image_settings.color_mode = 'RGBA'; r.image_settings.compression = 15
    S.view_settings.view_transform = view; S.view_settings.exposure = expo
def camera(w, h, px, cx=0, cz=0, pitch=0):
    cd = bpy.data.cameras.new('c'); cam = bpy.data.objects.new('c', cd); C.objects.link(cam); S.camera = cam; cd.type = 'ORTHO'; cd.sensor_fit = 'HORIZONTAL' if w >= h else 'VERTICAL'; cd.ortho_scale = max(w, h)
    p = rad(pitch); cam.location = (cx, -12*cs(p), cz+12*sn(p)); cam.rotation_euler = (math.pi/2-p, 0, 0); S.render.resolution_x = int(round(w*px)); S.render.resolution_y = int(round(h*px)); S.render.resolution_percentage = 100
def shoot(p): S.render.filepath = os.path.abspath(p); bpy.ops.render.render(write_still=True)

FR = {'heart': (2.6, 2.4, 0, .05), 'star': (2.4, 2.4, 0, 0), 'probe': (3.7, 2.7, .2, .22), 'envelope': (2.2, 1.6, 0, 0), 'observatory': (2.5, 2.5, 0, .02), 'telescope': (3.0, 2.8, .25, .1), 'urn': (1.5, 1.6, 0, .05), 'platform': (3.3, 1.5, 0, -.1),
      'person': (2.3, 3.2, 0, .27), 'vbar': (1.0, 3.6, 0, 0), 'arrowhead': (1.1, 1.3, .37, 0), 'shaft': (3.6, .4, 0, 0), 'strike': (3.8, .6, 0, 0), 'flag': (2.4, 2.5, 0, 0), 'rocket': (1.6, 2.6, 0, .1)}
PITCH = {'platform': 16, 'probe': 14, 'observatory': 10, 'telescope': 6, 'person': 5, 'urn': 14}
for k_, (_, f_, p_) in NEW.items(): FR[k_] = f_; PITCH[k_] = p_
def zwischen(d, n, step):
    """Zwischenbilder einer Schleife per optischem Fluss (beide Richtungen gemischt)"""
    import cv2, numpy as np; D = cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM); L = {}
    def lade(i):
        if i not in L: a = cv2.imread(f'{d}/{i:04d}.png', -1).astype(np.float32); a[..., :3] *= a[..., 3:]/255; L[i] = (a, cv2.cvtColor(np.clip(a[..., :3]*.8+a[..., 3:]*.2, 0, 255).astype(np.uint8), cv2.COLOR_BGR2GRAY))
        return L[i]
    for i in range(0, n, step):
        (a, ga), (b, gb) = lade(i), lade((i+step) % n); f, r = D.calc(ga, gb, None), D.calc(gb, ga, None); h, w = ga.shape; yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
        for j in range(1, step):
            q = j/step; wa = cv2.remap(a, xx-f[..., 0]*q, yy-f[..., 1]*q, cv2.INTER_CUBIC, borderMode=cv2.BORDER_CONSTANT); wb = cv2.remap(b, xx-r[..., 0]*(1-q), yy-r[..., 1]*(1-q), cv2.INTER_CUBIC, borderMode=cv2.BORDER_CONSTANT); c = np.clip(wa*(1-q)+wb*q, 0, 255); c[..., :3] = np.clip(c[..., :3]*255/np.maximum(c[..., 3:], 1), 0, 255); cv2.imwrite(f'{d}/{i+j:04d}.png', (c+.5).clip(0, 255).astype(np.uint8), [cv2.IMWRITE_PNG_COMPRESSION, 3])
TESTF = [int(x) for x in os.environ['TESTF'].split(',')] if os.environ.get('TESTF') else None     # nur einzelne Bilder (zum Ansehen)
REG = {}
def M(name, fr, pitch=0, anim='sway', **kw):
    """Modell anmelden: @M('stift', (breite, hoehe, mitte_x, mitte_z), kamera_neigung, anim, frames=60, px=520, ...)"""
    def deco(f): REG[name] = (f, fr, pitch, dict(id=name, kind=name, anim=anim, **kw)); return f
    return deco
import glob, fnmatch
for f_ in sorted(glob.glob(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'lager', '*.py'))): exec(compile(open(f_).read(), f_, 'exec'), globals())
if LAGER:
    pat = sys.argv[4].split(',') if len(sys.argv) > 4 else ['*']; have = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'assets', '3d', 'props')
    al = [dict(frames=60, px=520) | v[3] for k, v in REG.items() if k != 'figur'] + [dict(id=f'{r}_{b}', kind='figur', rolle=r, bew=b, anim='person', frames=60, px=520) for b in BEWEGUNG for r in ROLLEN]
    JOBS = [j for p_ in pat for j in al if fnmatch.fnmatch(j['id'], p_) and not os.path.exists(f"{have}/{j['id']}.json")]
for J in JOBS:
    d = f"{OUT}/{J['id']}"; os.makedirs(d, exist_ok=True)
    if os.path.exists(f'{d}/meta.json'): continue
    reset(); k = J['kind']
    if k == 'glyphs':     # Buchstaben-Satz: gleiche Grundlinie, 1 em = px
        from PIL import ImageFont
        px = J.get('px', 260); stage(); camera(1.7, 1.9, px, .55, .32); F = ImageFont.truetype(FONT, 1000); M = {}
        f, s = mat(J['color'], .22, coat=.9), mat(J['side'], .4, coat=.3)
        rig = empty(ROOT); rig.rotation_euler = (rad(-7), 0, rad(-9))     # leicht von links oben gesehen: Seiten rechts/unten sichtbar
        o, _ = text('H', 1.0, f, rig, (0, 0, 0), .15, None, 'LEFT', 0); bpy.context.view_layer.update(); bb = F.getbbox('H'); fs = (bb[3]-bb[1])/1000/o.dimensions.y; text.fsc = fs; bpy.data.objects.remove(o)     # Blender-Schriftgroesse -> 1 em
        for ch in J['chars']:
            o, _ = text(ch, fs, f, rig, (0, 0, 0), .15, s, 'LEFT', .02); o.location = (0, 0, 0); shoot(f'{d}/{ord(ch):05d}.png'); M[str(ord(ch))] = F.getlength(ch)/1000; bpy.data.objects.remove(o)
        json.dump(dict(kind=k, px=px, size=[int(round(1.7*px)), int(round(1.9*px))], origin=[(.85-.55)*px, (.95+.32)*px], adv=M), open(f'{d}/meta.json', 'w')); print('PROP', J['id'], len(M), flush=True); continue
    reg = k in REG and (LAGER or k not in NEW); an = REG[k][0](J) if reg else build(J); w, h, cx, cz = REG[k][1] if reg else FR.get(k, (J.get('w', 3), J.get('hh', 1.4), 0, 0));
    if k == 'bubble': cz = -.12
    if 'frame' in J: w, h, cx, cz = J['frame']     # eigener Ausschnitt
    px = J.get('px', 640)/max(w, h); stage(); camera(w, h, px, cx, cz, REG[k][2] if reg else PITCH.get(k, 0)); A = J.get('anim', 'still'); n = J.get('frames', 60) if A != 'still' else 1; amp = J.get('amp', 16); y0 = J.get('yaw', 0)
    STEP = 1 if n < 40 or n % 2 or not LAGER else J.get('step', 2)     # Lager: jedes 2. Bild rendern, Zwischenbilder aus der Bewegung berechnen
    for i in range(n):
        u = i/n
        if A == 'still_an': pass
        elif A == 'sway': ROOT.rotation_euler = (rad(amp*.25*sn(4*math.pi*u)), rad(amp*.15*cs(2*math.pi*u)), rad(y0+amp*sn(2*math.pi*u)))
        elif A == 'spin': ROOT.rotation_euler = (rad(J.get('tilt', 0)), 0, 2*math.pi*u)
        else: ROOT.rotation_euler = (0, 0, rad(y0))
        if TESTF is not None and i not in TESTF: continue
        if TESTF is None and i % STEP: continue
        if an: an(u)
        if not os.path.exists(f'{d}/{i:04d}.png'): shoot(f'{d}/{i:04d}.png')
    if STEP > 1 and TESTF is None: zwischen(d, n, STEP)
    json.dump(dict(kind=k, frames=n, px=px, size=[S.render.resolution_x, S.render.resolution_y]), open(f'{d}/meta.json', 'w')); print('PROP', J['id'], n, flush=True)
