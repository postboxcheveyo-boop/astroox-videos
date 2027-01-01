"""Macht aus Blender-Teilen .glb-Dateien fuer die Three.js-Hoehepunkte (wird von series3d/three3d.py aufgerufen).
  python3 teile.py ZIEL '{"teile": ["hantel"], "worte": {"klebt": ["KLEBT!", "rot"], "kg": ["100 kg", "braun", "gelb"]}}'
teile = Namen aus dem Lager (blender/lager/*.py, nur ruhige Modelle; Muster mit Rauschen werden glatt). worte -> w_<name>.glb: [Text, Schriftfarbe, Schildfarbe oder nichts]"""
import bpy, sys, os, json, math
HERE = os.path.dirname(os.path.abspath(__file__)); B = os.path.join(HERE, "..", "blender"); AUS = os.path.abspath(sys.argv[1]); J = json.loads(sys.argv[2]); os.makedirs(AUS, exist_ok=True)
FARBE = dict(rot=("ff4650", "8e1020"), gold=("ffc233", "a8401c"), cream=("fff6e6", "c9a98f"), gruen=("4fe07a", "12703a"), blau=("4fb4ff", "174a9a"), weiss=("ffffff", "9aa3c0"), braun=("4a1410", "4a1410")); SCHILD = dict(rot="e8303f", gelb="ffd836", blau="2f8fff", gruen="2fbf63", orange="ff8a2e")
sys.argv = ["props3d.py", "/tmp/px", "[]"]; ns = dict(__file__=B + "/props3d.py", __name__="p"); exec(compile(open(B + "/props3d.py").read(), "props3d.py", "exec"), ns); D = bpy.data
def netz(o): bpy.context.view_layer.update(); return D.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get()))
def alles_netz():
    for o in list(D.objects):
        if o.type in ("CURVE", "FONT"):
            n = D.objects.new("x", netz(o)); bpy.context.scene.collection.objects.link(n); n.parent = o.parent; n.matrix_parent_inverse = o.matrix_parent_inverse.copy(); n.matrix_basis = o.matrix_basis.copy(); nm = o.name; D.objects.remove(o); n.name = nm
def aus(n): alles_netz(); bpy.ops.export_scene.gltf(filepath=f"{AUS}/{n}.glb", export_format="GLB", export_yup=False, export_apply=True, export_animations=False, export_lights=False, export_cameras=False)
for n in J.get("teile", []):
    ns["reset"](); ns["REG"][n][0]({}); aus(n)
for n, w in J.get("worte", {}).items():
    txt, fa, pill = (list(w) + [None])[:3]; ns["reset"](); S = bpy.context.scene; fn = D.fonts.load(ns["FONT"]); f = ns["mat"](FARBE[fa][0], .22, coat=.9); s = ns["mat"](FARBE[fa][1], .4, coat=.3); x = 0; L = []
    def T(body): cu = D.curves.new("t", "FONT"); cu.body = body; cu.font = fn; cu.size = 1; cu.extrude = .10; cu.bevel_depth = .018; cu.bevel_resolution = 3; cu.align_x = "LEFT"; o = D.objects.new("t", cu); S.collection.objects.link(o); bpy.context.view_layer.update(); return o
    for i, c in enumerate(txt):
        a, b = T("H" + c + "H"), T("HH"); adv = a.dimensions.x - b.dimensions.x; D.objects.remove(a); D.objects.remove(b)
        if c != " ":
            o = T(c); me = netz(o); D.objects.remove(o); m = D.objects.new("L%02d" % i, me); S.collection.objects.link(m); me.materials.clear(); me.materials.append(f); me.materials.append(s)
            for p in me.polygons: p.material_index = 0 if p.normal.z > .3 else 1
            for v in me.vertices: q = v.co.copy(); v.co = (q.x - adv / 2, -q.z, q.y - .35)      # aufrecht, Vorderseite nach -y
            me.update(); m.location = (x + adv / 2, 0, 0); L.append(m)
        x += adv
    for m in L: m.location.x -= x / 2
    if pill: ns["outline"](ns["rrect"](x + .9, 1.25, .62), .34, ns["mat"](SCHILD[pill], .22, coat=.9), None, (0, .26, 0), bev=.14)
    aus("w_" + n)
print("TEILE FERTIG")
