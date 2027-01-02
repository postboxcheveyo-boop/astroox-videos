"""Oxi durchgehend animiert fuer EIN Video: Posen, Blick, Drehung, Huepfer genau auf Wortzeiten.

    python3 oxi_track.py TRACK.json OUTDIR [SPP] [f1,f2,...]
TRACK.json: {"fps":30,"dur":67.2,"keys":[[t,"pose",{"yaw":10,"pitch":0,"roll":0,"look":[yaw,pitch],"tilt":0,"fl":0.4,"legs":"hang|fly|tuck"}],...],
             "hops":[t,...],"spins":[[t,dauer],...],"talk":[[t0,t1],...],"props":[["heart",t0,t1],...]}
Jede Pose geht weich in die naechste ueber (kein Schnitt). Bilder werden nach Inhalt zwischengespeichert:
aendert sich der Ablauf an einer Stelle, werden nur diese Bilder neu gerendert.
Ausgabe: OUTDIR/<hash>.png (480x676, Alpha, ohne Gesicht) + OUTDIR/index.json (Bild -> Datei, Visier-Gitter, Fuss, Kopf).
Posen: down wave point pointL up talk hug shock sad think shrug thumbs fly salute hold hips stemm (rechter Arm gestreckt nach oben)
"""
import sys, os, json, math, hashlib
TR = json.load(open(sys.argv[1])); OUT = os.path.abspath(sys.argv[2]); SPP = int(sys.argv[3]) if len(sys.argv) > 3 else 6; ONLY = [int(x) for x in sys.argv[4].split(',')] if len(sys.argv) > 4 else None
HERE = os.path.dirname(os.path.abspath(__file__)); FPSX = TR.get('fps', 30); NF = int(TR['dur']*FPSX); RW, RH = 480, 676
os.environ['LAYER'] = 'char'; os.makedirs(OUT, exist_ok=True); os.chdir('/home/claude')
src = open('scene.py').read(); src = src[:src.index('# ---------------- SATURN')]; sys.argv = ['x', OUT, str(RW), str(RH), str(SPP), '0-1']; exec(src)
for q_ in (-1, 1): sphere(.168, ORANGE, body, (q_*.36, 0, .3), seg=40)
for o in EYES+[x for p in TIPS for x in p]+[MOUTH]: o.hide_render = True
P3 = open(HERE+'/props3d.py').read(); ns = {'bpy': bpy, 'math': math, 'Vector': Vector, 'sn': math.sin, 'cs': math.cos, 'C': C, 'ROOT': body}
def _fin(o, m, parent=None, loc=(0, 0, 0), **k): return finish(o, m, parent, loc)
ns['fin'] = _fin; exec(P3[P3.index('def heart_mesh'):P3.index('# ------------------------------------------------------------------ Figuren')], ns)
PROPS = {'heart': ns['heart_mesh'](mat('hrt', 'ff2f55', .18, coat=1), body, (0, -.80, .02), .42)}
# «fluegel»: Oxis Stofffluegel zum Umschnallen (mehrere Teile, darum eine kleine Gruppe)   ["fluegel", t0, t1]
ns['rad'] = math.radians; exec(P3[P3.index('def tube('):P3.index('def lathe(')], ns); exec(P3[P3.index('def outline('):P3.index('def rrect(')], ns)
class Gruppe:
    def __init__(s, e, teile): s.__dict__.update(e=e, teile=teile)
    def __setattr__(s, k, v): [setattr(o, k, v) for o in s.teile] if k == 'hide_render' else setattr(s.e, k, v)
def _oxifluegel():
    e = bpy.data.objects.new('fl', None); C.objects.link(e); e.parent = body; e.location = (0, .46, .10); B_, R_ = mat('flb', '2f8fff', .5, coat=.3), mat('flr', 'fff3dc', .45, coat=.4); T = []; q = math.radians(24); c_, s_ = math.cos(q), math.sin(q); dr = lambda x, z: (x*c_-z*s_, x*s_+z*c_)
    for s in (-1, 1):
        L = [dr(x*.92, z*.92) for x, z in ((.10, .12), (.62, .18), (1.08, .20), (1.36, .12), (1.50, -.06), (1.32, -.26), (1.16, -.46), (.96, -.38), (.82, -.66), (.60, -.56), (.42, -.84), (.10, -.72))]; L = [(s*x, z) for x, z in L]; T.append(ns['outline'](L if s > 0 else L[::-1], .08, B_, e, (0, 0, 0), .035)); T.append(ns['tube']([(x, -.02, z) for x, z in L[:5]], .055, R_, e)); T += [ns['tube']([(L[0][0], -.05, L[0][1]-.05), (L[i][0], -.05, L[i][1])], .026, R_, e) for i in (6, 8, 10)]
    return Gruppe(e, T)
PROPS['fluegel'] = _oxifluegel()
# «schal»: roter Winterschal; «schwimmring»: Ring um den Bauch   ["schal", t0, t1]
def _oxischal():
    e = bpy.data.objects.new('sc', None); C.objects.link(e); e.parent = body; e.location = (0, 0, .46); A_, B_ = mat('sca', 'e8303f', .8, coat=.05), mat('scb', 'fff3dc', .8, coat=.05); T = [torus(.36, .115, A_, e, (0, 0, .0), scale=(1.05, .95, .85))]
    for i, (z, y) in enumerate(((-.16, -.43), (-.29, -.475), (-.42, -.50), (-.55, -.51))): T.append(rbox((.24, .09, .135), .035, A_ if i % 2 == 0 else B_, e, (.21+.012*i, y, z), (math.radians(-8), math.radians(-7), 0)))
    return Gruppe(e, T)
def _oxiring():
    e = bpy.data.objects.new('sr', None); C.objects.link(e); e.parent = body; e.location = (0, 0, -.34); T = [torus(.66, .155, mat('sra', 'fff6e6', .25, coat=1), e, (0, 0, 0), scale=(1, .92, 1))]
    for i in range(6): a = i*math.pi/3+.26; T.append(rbox((.30, .345, .345), .15, mat('srb%d' % i, 'ff3f58', .25, coat=1), e, (.66*math.cos(a), .61*math.sin(a), 0), (0, 0, a+math.pi/2)))
    return Gruppe(e, T)
PROPS['schal'] = _oxischal(); PROPS['schwimmring'] = _oxiring()
# «taucherbrille»: Taucherbrille mit Schnorchel an Oxis Kopf   ["taucherbrille", t0, t1]
def _oxibrille():
    e = bpy.data.objects.new('tb', None); C.objects.link(e); e.parent = head; G_, D_, S_ = mat('tbg', 'ffd21f', .25, coat=.8), mat('tbd', '1d2438', .5, coat=.2), mat('tbs', '2fd0a8', .25, coat=.8); T = []; sg = lambda x, p: math.copysign(abs(x)**p, x)
    P_ = []
    for i in range(40): a = 2*math.pi*i/40; x, z = RX*1.13*sg(math.cos(a), .62), RZ*1.15*sg(math.sin(a), .62); q = 1-(x/(.62*1.03))**2-(z/.62)**2; P_.append((x, -.62*.97*math.sqrt(max(q, .10))-.045, z+.43))
    cu = bpy.data.curves.new('tb', 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = .058; cu.bevel_resolution = 5; sp = cu.splines.new('NURBS'); sp.points.add(39); sp.use_cyclic_u = True
    for a, p in zip(sp.points, P_): a.co = (*p, 1)
    o = bpy.data.objects.new('tb', cu); C.objects.link(o); o.data.materials.append(G_); o.parent = e; T.append(o)
    T += [ns['tube']([(s*.56, -.30, .43), (s*.70, -.12, .43), (s*.72, .10, .43)], .05, D_, e) for s in (-1, 1)]
    T.append(ns['tube']([(.30, -.62, -.02), (.62, -.52, .06), (.80, -.26, .36), (.83, -.10, .82), (.80, -.06, 1.22)], .062, S_, e)); T.append(ns['tube']([(.806, -.065, 1.12), (.80, -.06, 1.24), (.798, -.058, 1.30)], .080, mat('tbo', 'ff5a2a', .3, coat=.8), e)); return Gruppe(e, T)
PROPS['taucherbrille'] = _oxibrille()
# «regenhut»: gelber Regenhut; «headset»: Kopfhoerer mit Mikrofon wie in Houston   ["regenhut", t0, t1]
def _oxihut():
    e = bpy.data.objects.new('rh', None); C.objects.link(e); e.parent = head; e.location = (0, .05, .80); e.rotation_euler = (math.radians(-13), 0, 0); Y_, D_ = mat('rhg', 'ffc81f', .25, coat=.9), mat('rhd', 'e09a10', .35, coat=.7); T = [sphere(1, Y_, e, (0, .06, 0), (.86, .90, .085), seg=64), sphere(1, Y_, e, (0, .02, .06), (.60, .60, .42), seg=64), torus(.60, .045, D_, e, (0, .02, .08), scale=(1, 1, 1)), torus(.865, .035, D_, e, (0, .06, 0), scale=(1, 1.045, 1))]
    return Gruppe(e, T)
def _oxiheadset():
    e = bpy.data.objects.new('hs', None); C.objects.link(e); e.parent = head; e.location = (0, 0, .43); D_, O_ = mat('hsd', '2b2f45', .35, coat=.6), mat('hso', 'c9cedb', .3, coat=.8); T = [ns['tube']([(-.66, .04, .02), (-.52, .04, .50), (0, .04, .70), (.52, .04, .50), (.66, .04, .02)], .05, D_, e)]; T += [sphere(1, D_, e, (s*.66, .02, 0), (.12, .20, .22), seg=40) for s in (-1, 1)]; T += [sphere(1, O_, e, (s*.74, .02, 0), (.07, .12, .13), seg=32) for s in (-1, 1)]
    T += [ns['tube']([(.68, -.10, -.08), (.56, -.52, -.28), (.26, -.70, -.34)], .026, D_, e), sphere(.06, D_, e, (.24, -.71, -.34), seg=24)]; return Gruppe(e, T)
PROPS['regenhut'] = _oxihut(); PROPS['headset'] = _oxiheadset()
# «schlafmuetze»: blaue Zipfelmuetze; «feuerwehrhelm»: roter Helm mit Kamm; «saunahut»: Filzhut   ["schlafmuetze", t0, t1]
def _oxischlaf():
    e = bpy.data.objects.new('sm', None); C.objects.link(e); e.parent = head; e.location = (0, .03, .80); e.rotation_euler = (math.radians(-10), 0, 0); B_, W_, G_ = mat('sma', '4a63e0', .8, coat=.05), mat('smb', 'fff6e6', .85, coat=.05), mat('smc', 'ffd23f', .5, coat=.3); T = [torus(.585, .115, W_, e, (0, .02, .02), scale=(1, 1, .9)), sphere(1, B_, e, (0, .02, .06), (.57, .57, .40), seg=64)]
    P_ = [(0, .02, .36), (.16, .02, .54), (.42, 0, .62), (.68, -.04, .50), (.84, -.08, .22), (.90, -.10, -.04)]; o = ns['tube'](P_, .22, B_, e); [setattr(b, 'radius', r) for b, r in zip(o.data.splines[0].bezier_points, (1.5, 1.15, .86, .62, .42, .28))]; T.append(o); T.append(sphere(.145, W_, e, (.905, -.10, -.14), seg=32))
    T += [sphere(.045, G_, e, (x, y, z), (1, 1, 1), seg=20) for x, y, z in ((-.30, -.43, .20), (.04, -.52, .22), (.34, -.40, .20), (-.12, -.36, .38), (.20, -.33, .38))]; return Gruppe(e, T)
def _oxifeuer():
    e = bpy.data.objects.new('fh', None); C.objects.link(e); e.parent = head; e.location = (0, .05, .74); e.rotation_euler = (math.radians(-9), 0, 0); R_, G_, D_ = mat('fha', 'e3202c', .18, coat=1), mat('fhb', 'ffc62e', .22, coat=.9), mat('fhc', '2b2f45', .4, coat=.5); T = [sphere(1, R_, e, (0, .04, .02), (.80, .88, .075), seg=64), sphere(1, R_, e, (0, .02, .06), (.62, .66, .50), seg=64), torus(.625, .04, D_, e, (0, .02, .09), scale=(1, 1.06, 1))]
    T.append(ns['tube']([(0, -.60, .22), (0, -.40, .50), (0, .02, .62), (0, .44, .48), (0, .66, .18)], .062, G_, e)); T.append(ns['outline']([(-.17, .20), (0, .26), (.17, .20), (.17, -.02), (0, -.17), (-.17, -.02)], .07, G_, e, (0, -.665, .24), .02)); return Gruppe(e, T)
def _oxisauna():
    e = bpy.data.objects.new('sh', None); C.objects.link(e); e.parent = head; e.location = (0, .04, .78); e.rotation_euler = (math.radians(-10), 0, 0); F_, B_ = mat('sha', 'e9dcc0', .95, coat=.02), mat('shb', 'd0503a', .9, coat=.02); T = [sphere(1, F_, e, (0, .02, .0), (.78, .80, .07), seg=64), sphere(1, F_, e, (0, .02, .10), (.56, .56, .60), seg=64), torus(.565, .055, B_, e, (0, .02, .12), scale=(1, 1, 1)), torus(.10, .03, F_, e, (0, .02, .72), scale=(1, 1, 1))]; return Gruppe(e, T)
PROPS['schlafmuetze'] = _oxischlaf(); PROPS['feuerwehrhelm'] = _oxifeuer(); PROPS['saunahut'] = _oxisauna()
# «detektivhut»: karierte Detektivmuetze mit zwei Schirmen   ["detektivhut", t0, t1]
def _oxidetektiv():
    e = bpy.data.objects.new('dh', None); C.objects.link(e); e.parent = head; e.location = (0, .04, .80); e.rotation_euler = (math.radians(-10), 0, 0); K_, B_, D_ = mat('dha', 'b98a52', .85, coat=.03), mat('dhb', '7a5230', .85, coat=.03), mat('dhc', '5a3a22', .8, coat=.03); T = [sphere(1, K_, e, (0, .02, .04), (.62, .64, .50), seg=64), torus(.605, .055, B_, e, (0, .02, .06), scale=(1, 1.03, 1))]
    T += [sphere(1, B_, e, (0, s*.60, .02), (.46, .36, .055), seg=48) for s in (-1, 1)]; T += [ns['tube']([(.60*math.sin(a), .02, .06), (.44*math.sin(a), .02+.0*a, .06+.36*1), (0, .02, .555)], .022, D_, e) for a in (-math.pi/2, math.pi/2)]; T.append(ns['tube']([(0, -.62, .08), (0, -.46, .40), (0, .02, .555), (0, .50, .40), (0, .66, .08)], .022, D_, e))
    T += [sphere(1, B_, e, (s*.52, .02, .30), (.12, .22, .26), seg=40) for s in (-1, 1)]; T += [sphere(.075, D_, e, (0, .02, .565), seg=24)]; return Gruppe(e, T)
PROPS['detektivhut'] = _oxidetektiv()
# «mwbrille»: Spezialbrille (Messing, orange Glaeser) vor dem Visier; «mwbrille_hoch»: dieselbe auf die Stirn geschoben   ["mwbrille", t0, t1]
def _oximw(hoch):
    e = bpy.data.objects.new('mw', None); C.objects.link(e); e.parent = head; f = bpy.data.objects.new('mwf', None); C.objects.link(f); f.parent = e; f.location = (0, -.47, .93) if hoch else (0, -.70, .47); f.rotation_euler = (math.radians(-46 if hoch else -2), 0, 0); s = .50; T = []
    G_, D_, C_, L_, K_ = mat('mwg', 'e0a030', .2, coat=.9), mat('mwd', '5a3320', .55, coat=.3), mat('mwc', 'c96a3a', .25, coat=.8), mat('mwl', 'ff6a1e', .05, coat=1), mat('mwk', 'ffe0a0', .1, coat=1)
    for q in (-1, 1):
        x = q*.62*s; r9 = (math.radians(90), 0, 0); T += [torus(.46*s, .125*s, G_, f, (x, 0, 0), r9), sphere(1, L_, f, (x, -.01, 0), (.42*s, .10*s, .42*s), seg=48), torus(.44*s, .10*s, D_, f, (x, .09*s, 0), r9), torus(.24*s, .016*s, K_, f, (x, -.105*s, 0), r9), sphere(.07*s, K_, f, (x-.16*s, -.10*s, .18*s), (1.3, .4, .8), seg=16)]
        T.append(ns['tube']([(q*.55, .05, 0), (q*.66, .28, .0 if hoch else -.01), (q*.60, .62, -.02)], .045, D_, f))
    T += [ns['tube']([(-.18*s, 0, .05*s), (0, -.07*s, .12*s), (.18*s, 0, .05*s)], .07*s, C_, f), ns['tube']([(.40, .02, .24), (.43, .02, .36), (.47, .02, .46)], .018, G_, f), sphere(1, G_, f, (.485, .02, .50), (.11, .11, .035), seg=32), sphere(.03, L_, f, (.50, .01, .58), seg=16)]; return Gruppe(e, T)
PROPS['mwbrille'] = _oximw(False); PROPS['mwbrille_hoch'] = _oximw(True)
# «jacke_rot»: rote Daunenjacke mit Aermeln; «jacke_blau»: blaue Weste darueber (zweite Jacke); «pudelmuetze»   ["jacke_rot", t0, t1]
AERMEL = []
def _oxijacke(zwei):
    e = bpy.data.objects.new('jk', None); C.objects.link(e); e.parent = body; e.location = (0, 0, 0); A_ = mat('jka%d' % zwei, '2f7fe8' if zwei else 'e8383a', .5, coat=.35); F_ = mat('jkf%d' % zwei, 'fff3dc', .95, coat=.02); G_ = mat('jkg%d' % zwei, 'ffd23f', .3, coat=.7); T = []
    R_, r_ = (.60, .150) if zwei else (.535, .135)
    for z in ((-.20, .03, .24) if zwei else (-.42, -.22, -.02, .18, .36)): T.append(torus(R_*(.90 if z > .3 else 1), r_, A_, e, (0, .02, z), scale=(1, .90, .95)))
    T.append(torus(.44 if zwei else .37, .105 if zwei else .10, F_, e, (0, 0, .46 if zwei else .52), scale=(1, .92, .85)))
    T.append(rbox((.07, .06, .72 if zwei else .95), .02, G_, e, (0, -(R_*.90+r_)+.01, .03 if zwei else -.04), (0, 0, 0)))
    if not zwei:
        for i in range(2): o = ns['tube']([(0, 0, .01*k) for k in range(4)], .215, A_, body); T.append(o); AERMEL.append((o, i)); [T.append(torus(.17, .075, F_, HAND[i], (0, 0, -.16)))]
    return Gruppe(e, T)
PROPS['jacke_rot'] = _oxijacke(0); PROPS['jacke_blau'] = _oxijacke(1)
def _oxipudel():
    e = bpy.data.objects.new('pm', None); C.objects.link(e); e.parent = head; e.location = (0, .03, .78); e.rotation_euler = (math.radians(-10), 0, 0); B_, W_, R_ = mat('pma', '2f7fe8', .85, coat=.05), mat('pmb', 'fff6e6', .9, coat=.03), mat('pmc', 'e8383a', .85, coat=.05); T = [torus(.585, .125, W_, e, (0, .02, .02)), sphere(1, B_, e, (0, .02, .06), (.585, .585, .50), seg=64), torus(.515, .055, R_, e, (0, .02, .26)), sphere(.17, W_, e, (0, .02, .66), seg=40)]
    return Gruppe(e, T)
PROPS['pudelmuetze'] = _oxipudel()
# «stirnband»: Schweissband mit Knoten und zwei Armbaendern, wie ein Gewichtheber   ["stirnband", t0, t1]
def _oxiband():
    e = bpy.data.objects.new('sb', None); C.objects.link(e); e.parent = head; e.location = (0, .03, .80); e.rotation_euler = (math.radians(-10), 0, 0); R_, W_ = mat('sba', 'e8303f', .85, coat=.05), mat('sbb', 'fff6e6', .85, coat=.05); T = [torus(.590, .085, R_, e, (0, .02, .0), scale=(1, 1, 1.35)), torus(.612, .070, W_, e, (0, .02, .0), scale=(1, 1, .55))]
    T.append(sphere(.11, R_, e, (.50, -.36, .02), (1, .8, .9), seg=24)); T += [ns['tube']([(.52, -.38, .02), (.70, -.42, -.05+.10*k), (.90+.06*k, -.38, -.20+.24*k)], .055, R_, e) for k in (0, 1)]
    for i in range(2): T += [torus(.155, .060, R_, HAND[i], (0, 0, -.16), scale=(1, 1, 1.3)), torus(.170, .040, W_, HAND[i], (0, 0, -.16))]
    return Gruppe(e, T)
PROPS['stirnband'] = _oxiband()
# «eimer»: gelber leerer Eimer an der linken Hand; «bart»: langer weisser Bart; «partyhut»: Geburtstagshut   ["eimer", t0, t1]
def _oxieimer():
    e = bpy.data.objects.new('ei', None); C.objects.link(e); e.parent = body; Y_, D_, O_, G_ = mat('eia', 'ffc928', .3, coat=.9), mat('eib', '8a5a10', .75, coat=.05), mat('eic', 'ff7a26', .3, coat=.9), mat('eig', 'd5dae8', .2, coat=.8); T = []; k = .40; v, f = [], []; n = 40
    PR = [(0, -.86), (.60, -.86), (.82, .44), (.90, .48), (.90, .57), (.80, .57), (.76, .42), (.58, -.72), (0, -.74)]
    for r_, z in PR: v += [(max(r_, .002)*k*math.cos(2*math.pi*i/n), max(r_, .002)*k*math.sin(2*math.pi*i/n), z*k-.54) for i in range(n)]
    for j in range(len(PR)-1): f += [(j*n+i, j*n+(i+1) % n, (j+1)*n+(i+1) % n, (j+1)*n+i) for i in range(n)]
    for a, b, m in ((0, 5, Y_), (5, 8, D_)): me = bpy.data.meshes.new('ei'); me.from_pydata(v, [], f[a*n:b*n]); o = bpy.data.objects.new('ei', me); C.objects.link(o); o.data.materials.append(m); o.data.polygons.foreach_set('use_smooth', [True]*len(o.data.polygons)); o.parent = e; T.append(o)
    T += [torus(.725*k, .035*k, O_, e, (0, 0, -.18*k-.54), scale=(1, 1, 1.6)), torus(.655*k, .03*k, O_, e, (0, 0, -.66*k-.54)), ns['tube']([(-.89*k, 0, .46*k-.54), (-.80*k, 0, 1.0*k-.54), (0, 0, .02), (.80*k, 0, 1.0*k-.54), (.89*k, 0, .46*k-.54)], .020, G_, e)]
    return Gruppe(e, T)
def _oxibart():
    e = bpy.data.objects.new('bt', None); C.objects.link(e); e.parent = head; W_ = mat('bta', 'fbfaff', .75, coat=.05); W2 = mat('btb', 'e6e6f2', .8, coat=.05); T = []
    for i, (x, l) in enumerate(((-.44, .30), (-.33, .62), (-.20, .92), (-.07, 1.14), (.07, 1.18), (.20, .96), (.33, .64), (.44, .32))):
        o = ns['tube']([(x*1.05, -.44+.25*abs(x), .10+.30*abs(x)), (x*.98, -.66+.22*abs(x), -.06), (x*.86, -.72+.18*abs(x), -.06-l*.5), (x*.55+.03*(-1)**i, -.70, -.06-l)], .125, W_ if i % 2 else W2, e); [setattr(b, 'radius', r_) for b, r_ in zip(o.data.splines[0].bezier_points, (.9, 1.15, 1.0, .25))]; T.append(o)
    for s in (-1, 1): o = ns['tube']([(s*.02, -.72, .07), (s*.22, -.74, .10), (s*.44, -.62, .02), (s*.58, -.52, .12)], .085, W_, e); [setattr(b, 'radius', r_) for b, r_ in zip(o.data.splines[0].bezier_points, (1.0, 1.1, .75, .25))]; T.append(o)
    return Gruppe(e, T)
def _oxiparty():
    e = bpy.data.objects.new('ph', None); C.objects.link(e); e.parent = head; e.location = (0, .03, .86); e.rotation_euler = (math.radians(-12), math.radians(9), 0); A_, B_, W_ = mat('pha', 'ff4f8a', .4, coat=.6), mat('phb', 'ffd23f', .4, coat=.6), mat('phc', 'fff6e6', .8, coat=.05); T = []; n = 48
    for j in range(5): r0, r1 = .40*(1-j/5), .40*(1-(j+1)/5)+.004; z0, z1 = .80*j/5, .80*(j+1)/5; me = bpy.data.meshes.new('ph'); me.from_pydata([(r_*math.cos(2*math.pi*i/n), r_*math.sin(2*math.pi*i/n), z) for r_, z in ((r0, z0), (r1, z1)) for i in range(n)], [], [(i, (i+1) % n, n+(i+1) % n, n+i) for i in range(n)]); o = bpy.data.objects.new('ph', me); C.objects.link(o); o.data.materials.append(A_ if j % 2 == 0 else B_); o.data.polygons.foreach_set('use_smooth', [True]*n); o.parent = e; T.append(o)
    T += [sphere(.12, W_, e, (0, 0, .82), seg=24), torus(.40, .05, W_, e, (0, 0, .0))]; return Gruppe(e, T)
PROPS['eimer'] = _oxieimer(); PROPS['bart'] = _oxibart(); PROPS['partyhut'] = _oxiparty()
# «zylinder»: Zauberer-Zylinder mit lila Band und Stern; «zauberstab»: schwarzer Stab mit weissen Enden in der rechten Hand   ["zylinder", t0, t1]
def _oxizylinder():
    e = bpy.data.objects.new('zy', None); C.objects.link(e); e.parent = head; e.location = (.06, .03, .84); e.rotation_euler = (math.radians(-9), math.radians(9), 0); K_, B_, G_ = mat('zya', '241a3e', .28, coat=.9), mat('zyb', '8a4af0', .35, coat=.6), mat('zyc', 'ffd23f', .25, coat=.8); n = 64; T = []
    PR = [(0, .0), (.40, .0), (.76, .02), (.80, .06), (.76, .10), (.45, .11), (.43, .16), (.44, .40), (.48, .74), (.47, .79), (.42, .81), (0, .81)]; v = [(max(r_, .002)*math.cos(2*math.pi*i/n), max(r_, .002)*math.sin(2*math.pi*i/n), z) for r_, z in PR for i in range(n)]; f = [(j*n+i, j*n+(i+1) % n, (j+1)*n+(i+1) % n, (j+1)*n+i) for j in range(len(PR)-1) for i in range(n)]
    me = bpy.data.meshes.new('zy'); me.from_pydata(v, [], f); o = bpy.data.objects.new('zy', me); C.objects.link(o); o.data.materials.append(K_); o.data.polygons.foreach_set('use_smooth', [True]*len(f)); o.parent = e; T.append(o); T.append(torus(.435, .045, B_, e, (0, 0, .20), scale=(1, 1, 2.2)))
    T.append(ns['outline']([(.15*(1 if i % 2 == 0 else .45)*math.sin(i*math.pi/5), .15*(1 if i % 2 == 0 else .45)*math.cos(i*math.pi/5)) for i in range(10)], .06, G_, e, (0, -.49, .46), .02)); return Gruppe(e, T)
def _oxistab():
    e = bpy.data.objects.new('zs', None); C.objects.link(e); e.parent = HAND[1]; e.rotation_euler = (math.radians(62), 0, math.radians(-14)); K_, W_ = mat('zsa', '1c1630', .25, coat=.9), mat('zsb', 'fffaf0', .3, coat=.7, )
    return Gruppe(e, [ns['tube']([(0, 0, -.22), (0, 0, .30), (0, 0, .62)], .050, K_, e), ns['tube']([(0, 0, .62), (0, 0, .72), (0, 0, .84)], .054, W_, e), ns['tube']([(0, 0, -.34), (0, 0, -.28), (0, 0, -.22)], .054, W_, e)])
PROPS['zylinder'] = _oxizylinder(); PROPS['zauberstab'] = _oxistab()
# «schaffnermuetze»: dunkelblaue Muetze mit rotem Band und goldenem Rad; «griffhand»: abgebrochener roter Notbremsen-Griff in der rechten Hand   ["schaffnermuetze", t0, t1]
def _oxischaffner():
    e = bpy.data.objects.new('sf', None); C.objects.link(e); e.parent = head; e.location = (0, .03, .78); e.rotation_euler = (math.radians(-9), 0, 0); B_, R_, G_, K_ = mat('sfa', '2346a8', .55, coat=.25), mat('sfb', 'e8303f', .4, coat=.5), mat('sfc', 'ffd23f', .2, coat=.9), mat('sfd', '16182a', .15, coat=1); n = 64; T = []
    PR = [(0, .0), (.58, .0), (.60, .04), (.60, .24), (.62, .27), (.76, .40), (.77, .46), (.70, .51), (.40, .55), (0, .56)]; v = [(max(r_, .002)*math.cos(2*math.pi*i/n), max(r_, .002)*math.sin(2*math.pi*i/n), z) for r_, z in PR for i in range(n)]; f = [(j*n+i, j*n+(i+1) % n, (j+1)*n+(i+1) % n, (j+1)*n+i) for j in range(len(PR)-1) for i in range(n)]
    me = bpy.data.meshes.new('sf'); me.from_pydata(v, [], f); o = bpy.data.objects.new('sf', me); C.objects.link(o); o.data.materials.append(B_); o.data.polygons.foreach_set('use_smooth', [True]*len(f)); o.parent = e; T.append(o)
    T += [torus(.605, .05, R_, e, (0, 0, .13), scale=(1, 1, 2.0)), sphere(1, K_, e, (0, -.56, .02), (.48, .36, .05), seg=48), torus(.765, .018, G_, e, (0, 0, .44)), torus(.095, .028, G_, e, (0, -.70, .31), (math.radians(62), 0, 0)), sphere(.035, G_, e, (0, -.71, .31), seg=16)]; T[2].rotation_euler = (math.radians(14), 0, 0)
    T += [ns['tube']([(0, -.705, .31), (.045*math.cos(a), -.707, .31+.045*math.sin(a)), (.09*math.cos(a), -.71+.0*a, .31+.09*math.sin(a))], .012, G_, e) for a in [i*math.pi/3 for i in range(6)]]; return Gruppe(e, T)
def _oxigriff():
    e = bpy.data.objects.new('gh', None); C.objects.link(e); e.parent = HAND[1]; e.rotation_euler = (math.radians(20), 0, math.radians(-10)); R_, W_, M_ = mat('gha', 'ff2d3d', .2, coat=1), mat('ghb', 'fff6e6', .35, coat=.7), mat('ghc', 'd5dae8', .2, coat=.8)
    q = lambda a, b, r, m: ns['tube']([(a, 0, .46), ((a+b)/2, 0, .46), (b, 0, .46)], r, m, e)
    return Gruppe(e, [ns['tube']([(0, 0, -.30), (0, 0, .1), (0, 0, .42)], .062, M_, e), q(-.40, .40, .115, R_), q(-.28, -.18, .124, W_), q(.18, .28, .124, W_), sphere(.115, R_, e, (-.40, 0, .46), seg=24), sphere(.115, R_, e, (.40, 0, .46), seg=24)])
PROPS['schaffnermuetze'] = _oxischaffner(); PROPS['griffhand'] = _oxigriff()
# «golfkappe»: gruene Schirmmuetze mit weissem Knopf und Ballzeichen   ["golfkappe", t0, t1]
def _oxikappe():
    e = bpy.data.objects.new('gk', None); C.objects.link(e); e.parent = head; e.location = (0, .03, .74); e.rotation_euler = (math.radians(-10), 0, 0); K_, W_, D_ = mat('gka', '17a562', .7, coat=.15), mat('gkb', 'fff6e6', .7, coat=.2), mat('gkc', '0d6b40', .7, coat=.1); T = [sphere(1, K_, e, (0, .02, .02), (.600, .600, .44), seg=64), torus(.590, .050, D_, e, (0, .02, .02)), sphere(.075, W_, e, (0, .02, .47), seg=24), sphere(1, D_, e, (0, -.60, .015), (.46, .40, .050), seg=48), sphere(1, W_, e, (0, -.500, .27), (.115, .055, .115), seg=24)]
    return Gruppe(e, T)
PROPS['golfkappe'] = _oxikappe()
# «laterne»: leuchtende Sturmlaterne, haengt an der linken Hand   ["laterne", t0, t1]
def _oxilaterne():
    e = bpy.data.objects.new('la', None); C.objects.link(e); e.parent = body; R_, G_, F_, D_ = mat('laa', 'ffb21f', .3, coat=.9), mat('lab', 'd5dae8', .2, coat=.8), mat('lac', 'ffe28a', .3), mat('lad', '7a3a12', .5, coat=.4); b_ = F_.node_tree.nodes['Principled BSDF'].inputs; b_['Emission Color'].default_value = (1, .62, .16, 1); b_['Emission Strength'].default_value = 5; T = []
    T += [sphere(1, D_, e, (0, 0, -.78), (.23, .23, .075), seg=40), sphere(1, F_, e, (0, 0, -.55), (.175, .175, .20), seg=40), sphere(1, R_, e, (0, 0, -.33), (.22, .22, .085), seg=40), sphere(.07, R_, e, (0, 0, -.24), seg=24), torus(.19, .025, D_, e, (0, 0, -.70)), torus(.19, .025, R_, e, (0, 0, -.38))]
    T += [ns['tube']([(s*.17, 0, -.38), (s*.235, 0, -.55), (s*.18, 0, -.74)], .020, G_, e) for s in (-1, 1)]; T.append(ns['tube']([(-.18, 0, -.34), (-.20, 0, -.16), (0, 0, -.02), (.20, 0, -.16), (.18, 0, -.34)], .020, G_, e)); return Gruppe(e, T)
PROPS['laterne'] = _oxilaterne()
# «robe»: schwarze Anwaltsrobe mit weissem Beffchen und weiten Aermeln; «cowboyhut»: brauner Cowboyhut mit Stern   ["robe", t0, t1]
def _netz_(nm, v, f, m, e, dicke=0.):
    me = bpy.data.meshes.new(nm); me.from_pydata(v, [], f); o = bpy.data.objects.new(nm, me); C.objects.link(o); o.data.materials.append(m); o.data.polygons.foreach_set('use_smooth', [True]*len(f)); o.parent = e
    if dicke: s_ = o.modifiers.new('s', 'SOLIDIFY'); s_.thickness = dicke
    return o
def _oxirobe():
    e = bpy.data.objects.new('rb', None); C.objects.link(e); e.parent = body; K_ = mat('rba', '2a2340', .62, coat=.25); W_ = mat('rbb', 'fffaf0', .75, coat=.1); L_ = mat('rbc', '7a3fd0', .5, coat=.4); n = 72; T = []
    PR = [(.34, .60), (.46, .54), (.575, .40), (.655, .18), (.695, -.05), (.715, -.28), (.735, -.50), (.755, -.66)]; v = [((r_*(1+(.030*math.cos(11*2*math.pi*i/n) if z < .1 else 0))*math.cos(2*math.pi*i/n)), .93*r_*(1+(.030*math.cos(11*2*math.pi*i/n) if z < .1 else 0))*math.sin(2*math.pi*i/n), z) for r_, z in PR for i in range(n)]
    T.append(_netz_('rb', v, [(j*n+i, j*n+(i+1) % n, (j+1)*n+(i+1) % n, (j+1)*n+i) for j in range(len(PR)-1) for i in range(n)], K_, e, .03)); T.append(torus(.755, .030, L_, e, (0, 0, -.66), scale=(1, .93, 1))); T.append(torus(.37, .075, W_, e, (0, 0, .55), scale=(1.02, .93, .7)))
    for s_ in (-1, 1): T.append(rbox((.155, .045, .40), .018, W_, e, (s_*.10, -.645, .24), (math.radians(-13), math.radians(-s_*9), 0))); T.append(rbox((.10, .05, .98), .02, L_, e, (s_*.265, -.625, -.10), (math.radians(-9), math.radians(-s_*3), math.radians(s_*22))))
    for i in range(2): o = ns['tube']([(0, 0, .01*k) for k in range(4)], .195, K_, body); T.append(o); AERMEL.append((o, i)); T.append(torus(.20, .062, L_, HAND[i], (0, 0, -.13))); T.append(torus(.175, .05, W_, HAND[i], (0, 0, -.07)))
    return Gruppe(e, T)
def _oxicowboy():
    e = bpy.data.objects.new('ch', None); C.objects.link(e); e.parent = head; e.location = (0, .03, .74); e.rotation_euler = (math.radians(-9), math.radians(5), 0); H_, B_, G_ = mat('cha', 'a8683a', .75, coat=.12), mat('chb', '5a2f18', .6, coat=.2), mat('chc', 'ffd23f', .25, coat=.8); n = 96; N = 14; v = []; T = []; q4 = lambda R_: [(j*n+i, j*n+(i+1) % n, (j+1)*n+(i+1) % n, (j+1)*n+i) for j in range(R_) for i in range(n)]
    for j in range(N+1):
        q = j/N; R = .56+.62*q
        for i in range(n): a = 2*math.pi*i/n; c_ = math.cos(a)**2; v.append((R*math.cos(a)*(1-.06*q*c_), R*math.sin(a)*.90, .34*c_*q**2.2-.07*(1-c_)*q**2))
    T.append(_netz_('kr', v, q4(N), H_, e, .045)); v = []; Pz = [(.60, 0), (.59, .16), (.565, .36), (.52, .54), (.45, .65), (.34, .69), (.2, .68), (.001, .66)]
    for R, z in Pz:
        for i in range(n): a = 2*math.pi*i/n; x, y = R*math.cos(a), R*math.sin(a)*.95; v.append((x, y, z-.17*math.exp(-(x/.14)**2)*(z > .5)))
    T.append(_netz_('kp', v, q4(len(Pz)-1), H_, e)); T.append(torus(.60, .048, B_, e, (0, 0, .07), scale=(1, .95, 1.6))); T.append(ns['outline']([(.14*(1 if i % 2 == 0 else .45)*math.sin(i*math.pi/5), .14*(1 if i % 2 == 0 else .45)*math.cos(i*math.pi/5)) for i in range(10)], .05, G_, e, (0, -.62, .12), .02)); return Gruppe(e, T)
PROPS['robe'] = _oxirobe(); PROPS['cowboyhut'] = _oxicowboy()
# «hemd»: tuerkises Ferien-Hemd mit weissen Blumen und kurzen Aermeln   ["hemd", t0, t1]
def _oxihemd():
    e = bpy.data.objects.new('hm', None); C.objects.link(e); e.parent = body; A_ = mat('hma', '12b8b0', .70, coat=.12); W_ = mat('hmb', 'fffaf0', .75, coat=.08); G_ = mat('hmc', 'ffd23f', .5, coat=.3); n = 72; T = []
    PR = [(.36, .59), (.47, .53), (.58, .40), (.650, .18), (.672, -.05), (.672, -.26), (.680, -.44), (.70, -.56)]; v = [(r_*math.cos(2*math.pi*i/n), .93*r_*math.sin(2*math.pi*i/n), z) for r_, z in PR for i in range(n)]
    T.append(_netz_('hm', v, [(j*n+i, j*n+(i+1) % n, (j+1)*n+(i+1) % n, (j+1)*n+i) for j in range(len(PR)-1) for i in range(n)], A_, e, .035)); T.append(torus(.70, .030, W_, e, (0, 0, -.56), scale=(1, .93, 1))); T.append(torus(.38, .060, W_, e, (0, 0, .56), scale=(1.02, .93, .6)))
    rad_ = lambda z: [a+(b-a)*(z-z0)/(z1-z0) for (a, z0), (b, z1) in zip(PR, PR[1:]) if z1 <= z <= z0][0]
    for w_, z in ((-128, .30), (-52, .34), (-92, .08), (-140, -.06), (-44, -.02), (-112, -.30), (-66, -.28), (-20, .20), (-162, .22), (-10, -.30), (-172, -.32)):
        a = math.radians(w_); r_ = rad_(z)+.022
        for k in range(5): b = 2*math.pi*k/5+w_; u, d = .062*math.cos(b), .062*math.sin(b); a2 = a+u/r_; T.append(sphere(1, W_, e, (r_*math.cos(a2), .93*r_*math.sin(a2), z+d), (.042, .042, .042), seg=16))
        T.append(sphere(.034, G_, e, ((r_+.022)*math.cos(a), .93*(r_+.022)*math.sin(a), z), seg=16))
    for i in range(2): o = ns['tube']([(0, 0, .01*k) for k in range(4)], .225, A_, body); T.append(o); AERMEL.append((o, i+10))
    return Gruppe(e, T)
PROPS['hemd'] = _oxihemd()
w = bpy.data.worlds.new('w'); S.world = w; w.use_nodes = True; n = w.node_tree.nodes; l = w.node_tree.links; bg = n['Background']
im_ = n.new('ShaderNodeTexEnvironment'); im_.image = bpy.data.images.load(os.path.abspath('sky.exr')); l.new(im_.outputs[0], bg.inputs[0]); bg.inputs[1].default_value = .8
def light(kind, e, col, loc, size=1):
    d = bpy.data.lights.new(kind, kind); d.energy = e; d.color = srgb(col)[:3]
    if kind == 'SUN': d.angle = math.radians(2)
    else: d.size = size
    o = bpy.data.objects.new(kind, d); C.objects.link(o); o.location = loc; o.rotation_euler = (-Vector(loc)).to_track_quat('-Z', 'Y').to_euler()
light('SUN', 4.6, 'fff1dc', (-7, -7.5, 5)); light('AREA', 150, '5f8dff', (2, 4, 4), 4); light('AREA', 130, 'ff9a55', (4, 2, -1), 2.5); light('AREA', 45, 'ffffff', (-1.5, -6, 2), 1.4)
cd = bpy.data.cameras.new('c'); cam = bpy.data.objects.new('c', cd); C.objects.link(cam); S.camera = cam; cd.sensor_fit = 'VERTICAL'; cd.sensor_height = 24; cd.lens = 58
cam.location = (0, -10, .42); cam.rotation_euler = (math.pi/2, 0, 0)
sn = math.sin
def ss(a, b, x): x = min(1, max(0, (x-a)/(b-a))); return x*x*(3-2*x)
def bk(x, c=1.5): x = min(1, max(0, x)); return 1+(c+1)*(x-1)**3+c*(x-1)**2
def mix(a, b, k): return tuple(p+(q-p)*k for p, q in zip(a, b))
def P(nm, t):
    z = .05*sn(t*2.3); g = .06*sn(t*6.5); w1 = sn(t*9.5); q = .022*sn(t*46)
    return {'down': ((-.68, -.05, -.02+z), (-.80, -.18, -.38+z), (.70, -.05, .02-z), (.84, -.18, -.33-z)), 'wave': ((-.68, -.05, -.02+z), (-.80, -.18, -.38+z), (.80, -.08, .36), (1.04+.15*w1, -.14, .84)),
            'point': ((-.68, -.08, 0+z), (-.72, -.36, -.26+z), (.78, .02, .42), (1.08, .02, .86+g*.4)), 'pointL': ((-.78, .02, .42), (-1.08, .02, .86+g*.4), (.68, -.08, 0+z), (.72, -.36, -.26+z)),
            'side': ((-.68, -.08, 0+z), (-.72, -.36, -.26+z), (.80, -.12, .22), (1.22, -.22, .34+g*.4)), 'sideL': ((-.80, -.12, .22), (-1.22, -.22, .34+g*.4), (.68, -.08, 0+z), (.72, -.36, -.26+z)),
            'up': ((-.80, -.08, .40), (-1.02, -.18, .92+g), (.80, -.08, .40), (1.02, -.18, .92-g)), 'talk': ((-.70, -.24, .02), (-.70-.06*sn(t*4), -.60, .24+g*1.6), (.70, -.24, .02), (.74+.06*sn(t*4.6), -.58, .20-g*1.6)),
            'hug': ((-.62, -.34, -.04+q), (-.34, -.80, -.10+q), (.62, -.34, -.04-q), (.34, -.80, -.10-q)), 'shock': ((-.78, -.16, .30), (-.80, -.44, .74+g*.4), (.78, -.16, .30), (.80, -.44, .74-g*.4)),
            'sad': ((-.62, -.10, -.06), (-.58, -.24, -.44), (.62, -.10, -.06), (.58, -.24, -.44)), 'think': ((-.68, -.24, -.06), (-.30, -.62, -.10), (.62, -.40, .14), (.26, -.74, .66+.02*sn(t*3))),
            'shrug': ((-.72, -.14, .06), (-1.02, -.40, .20+g*.5), (.72, -.14, .06), (1.02, -.40, .20+g*.5)), 'thumbs': ((-.68, -.05, -.02+z), (-.80, -.18, -.38+z), (.70, -.38, .12), (.62, -.80, .40+g*.5)),
            'fly': ((-.62, .10, .0), (-.74, .30, -.28+g), (.76, -.12, .44), (.92, -.40, .98)), 'salute': ((-.66, -.05, -.06), (-.72, -.14, -.42), (.84, -.12, .42), (.56, -.52, .92)),
            'hold': ((-.66, -.34, .0), (-.42, -.78, .16+g*.4), (.66, -.34, .0), (.42, -.78, .16+g*.4)), 'hips': ((-.82, .0, .04), (-.50, -.22, -.24), (.82, .0, .04), (.50, -.22, -.24)),
            'stemm': ((-.82, .0, .04), (-.50, -.22, -.24), (1.20, -.04, 1.02+z*.5), (1.02, -.10, 2.02+z))}[nm]
K = sorted(TR['keys'], key=lambda k: k[0]); DEF = dict(yaw=0, pitch=0, roll=0, look=[0, 0], tilt=0, fl=.45, legs='hang')
FULL = []; cur_ = dict(DEF)
for t_, nm, kw in K: cur_ = dict(DEF, **kw); FULL.append((t_, nm, cur_))
LEGS = {'hang': 0, 'tuck': 1, 'fly': 2}
def state(t):
    """alle Koerperwerte zum Zeitpunkt t"""
    a = P(FULL[0][1], t); V = lambda c: (c['yaw'], c['pitch'], c['roll'], c['look'][0], c['look'][1], c['tilt'], c['fl'], 1. if c['legs'] == 'tuck' else 0., 1. if c['legs'] == 'fly' else 0.); v = V(FULL[0][2])
    for t_, nm, c in FULL[1:]:
        if t <= t_: break
        k = bk((t-t_)/.42); a = tuple(mix(p, q, k) for p, q in zip(a, P(nm, t))); v = mix(v, V(c), ss(t_-.02, t_+.48, t))
    yaw, pit, rol, ly, lp, tl, fl, tk, fy = v; talk = max([ss(p-.1, p+.1, t)*(1-ss(q-.05, q+.2, t)) for p, q in TR.get('talk', [])] or [0])
    sp = sum(360*ss(p, p+d, t) for p, d in TR.get('spins', [])); hq = 0
    for h in TR.get('hops', []): 
        u = t-h; hq += (-.10*math.exp(-((u+.07)/.05)**2) + .09*math.exp(-((u-.10)/.09)**2) - .11*math.exp(-((u-.42)/.055)**2) + .04*math.exp(-((u-.54)/.05)**2)) if -.3 < u < .8 else 0; tk = max(tk, .7*math.exp(-((u-.2)/.13)**2))
    return dict(arms=a, rot=(pit+2*sn(t*1.7), rol+2.5*sn(t*1.1), yaw+3*sn(t*.9)+sp), hd=(-lp+2.5*sn(t*1.9)+talk*4*sn(t*7.3), tl+3.5*sn(t*1.25)+talk*5*sn(t*3.9), ly+3*sn(t*1.05)), sq=1+.012*sn(t*3.2)+hq,
                ant=(9*sn(t*5.3)+60*hq, 8*sn(t*4.4)), tuck=tk, fy=fy, lk=.08*sn(t*2.2)*(1-.6*fy)+fy*.05*sn(t*9), fl=fl*(1+.18*sn(t*65)), props=[(nm, max(0, bk((t-p)/.4, 2)*(1-ss(q-.25, q, t)))*(1+.05*max(0, sn(t*8))*(nm != 'hemd'))) for nm, p, q in TR.get('props', []) if p < t < q])
def aermel_(o, i):     # Jackenaermel folgt Oxis Arm, etwas kuerzer
    if i > 9:     # kurze Aermel (hemd): nur der Oberarm
        q = [Vector(p.co[:3]) for p in (ARM[i-10].data.splines[0].bezier_points or ARM[i-10].data.splines[0].points)]; L = [(b-a).length for a, b in zip(q, q[1:])]; ziel = [f_*sum(L) for f_ in (0, .17, .34, .50)]; R = []
        for z in ziel:
            j = 0
            while j < len(L)-1 and z > L[j]: z -= L[j]; j += 1
            R.append(tuple(q[j].lerp(q[j+1], z/max(L[j], 1e-6))))
        ns['setp'](o, R); return
    P_ = [p.co for p in (ARM[i].data.splines[0].bezier_points or ARM[i].data.splines[0].points)]; Q_ = [Vector(p[:3]) for p in P_]; Q_[-1] = Q_[-2].lerp(Q_[-1], .80); ns['setp'](o, [tuple(q) for q in Q_])
def apply(s):
    a = s['arms']; arm(0, a[0], a[1]); arm(1, a[2], a[3]); [aermel_(o, i) for o, i in AERMEL]; root.location = (0, 0, 0); root.rotation_euler = [math.radians(x) for x in s['rot']]; head.rotation_euler = [math.radians(x) for x in s['hd']]
    q = s['sq']; body.scale = (1/q**.5, 1/q**.5, q); ant.rotation_euler = (math.radians(s['ant'][0]), math.radians(s['ant'][1]), 0); lk, tk, fy = s['lk'], s['tuck'], s['fy']; ft = -1.10+.24*tk
    leg(0, (-.25, -.12-lk-.16*tk+.22*fy, -.80), (-.27, .06+lk+.42*fy, ft+.08*fy), .15+lk*2+.3*tk+.7*fy); leg(1, (.25, -.12+lk-.16*tk+.16*fy, -.80), (.27, .06-lk+.34*fy, ft+.03*fy), .15-lk*2+.3*tk+.7*fy)
    for i, o in enumerate(FL): o.scale = (1, 1, 1.4+2.2*s['fl']); o.location.z = -.55-.09*s['fl']
    on = dict(s['props'])
    if 'eimer' in on: PROPS['eimer'].location = tuple(HAND[0].location); PROPS['eimer'].rotation_euler = (-root.rotation_euler[0]*.7, -root.rotation_euler[1]*.7, 0)     # haengt immer senkrecht an der Hand
    if 'laterne' in on: PROPS['laterne'].location = tuple(HAND[0].location); PROPS['laterne'].rotation_euler = (-root.rotation_euler[0]*.7, -root.rotation_euler[1]*.7, 0)
    for nm, o in PROPS.items(): k = on.get(nm, 0); o.hide_render = k < .02; o.scale = (max(k, .001),)*3
r = S.render; r.engine = 'CYCLES'; cy = S.cycles; cy.device = 'CPU'; cy.samples = SPP; cy.use_adaptive_sampling = True; cy.adaptive_threshold = .05; cy.use_denoising = True; cy.denoiser = 'OPENIMAGEDENOISE'; cy.denoising_prefilter = 'FAST'; cy.denoising_quality = 'FAST'
cy.max_bounces = 3; cy.diffuse_bounces = 1; cy.glossy_bounces = 2; cy.caustics_reflective = cy.caustics_refractive = False; cy.sample_clamp_indirect = 3; cy.blur_glossy = 1
r.resolution_x, r.resolution_y, r.resolution_percentage = RW, RH, 100; r.use_persistent_data = True; r.film_transparent = True; S.view_settings.view_transform = 'AgX'; S.view_settings.look = 'AgX - Medium High Contrast'; S.view_settings.exposure = .35
r.image_settings.file_format = 'PNG'; r.image_settings.compression = 15; r.image_settings.color_mode = 'RGBA'
RXg, RZg = RX*.92, RZ*.9; GRID = [(x, z) for z in [RZg*(1-2*j/6) for j in range(7)] for x in [-RXg+2*RXg*i/8 for i in range(9)]]
from bpy_extras.object_utils import world_to_camera_view as w2c
import time
def rnd_(x): return [rnd_(y) for y in x] if isinstance(x, (list, tuple)) else round(x, 3) if isinstance(x, float) else x
idx = {}; t00 = time.time(); todo = 0; ZW = []; HS = {}
def mitte(p, m, q):     # liegt m wirklich in der Mitte? (Huepfer, Landungen und Richtungswechsel nicht)
    v = lambda s: [x for a in s['arms'] for x in a]; d = lambda A, M_, B: max(abs((x+y)/2-z) for x, z, y in zip(A, M_, B)); return d(v(p), v(m), v(q)) < .012 and d(p['rot']+p['hd'], m['rot']+m['hd'], q['rot']+q['hd']) < .7 and abs((p['sq']+q['sq'])/2-m['sq']) < .004 and abs(p['sq']-q['sq']) < .03
def nah(p, q):     # ruhige Bewegung zwischen zwei Zustaenden? Dann darf das Bild dazwischen berechnet werden
    v = lambda s: [x for a in s['arms'] for x in a]; return max(abs(x-y) for x, y in zip(v(p), v(q))) < .11 and max(abs(x-y) for x, y in zip(p['rot']+p['hd'], q['rot']+q['hd'])) < 7 and abs(p['tuck']-q['tuck']) < .12 and [n_ for n_, _ in p['props']] == [n_ for n_, _ in q['props']] and all(n_ == 'hemd' and abs(k_-1) < .01 for n_, k_ in p['props'])     # das Hemd sitzt fest, andere Requisiten bewegen sich
for f in (ONLY or range(NF)):
    s = state(f/FPSX); h = hashlib.md5(('v4'+str(RH)+str(SPP)+json.dumps({k: rnd_(v) for k, v in s.items()}, sort_keys=True)).encode()).hexdigest()[:14]; p = f'{OUT}/{h}.png'; HS[f] = h; apply(s); bpy.context.view_layer.update()
    pr = lambda q: [round(q.x*RW, 1), round((1-q.y)*RH, 1)]; mw = head.matrix_world; nr = (mw.to_3x3() @ Vector((0, -1, 0))).normalized()
    idx[f] = dict(img=h+'.png', grid=[pr(w2c(S, cam, mw @ Vector(onv(x, z)))) for x, z in GRID], facing=round(nr.dot((cam.location-mw.translation).normalized()), 3), foot=pr(w2c(S, cam, root.matrix_world @ Vector((0, 0, -1.25)))), hand=pr(w2c(S, cam, HAND[1].matrix_world.translation)))
    if not os.path.exists(p):
        if not ONLY and f % 2 and f+1 < NF and nah(state((f-1)/FPSX), state((f+1)/FPSX)) and mitte(state((f-1)/FPSX), s, state((f+1)/FPSX)): ZW.append(f)
        else: r.filepath = p; bpy.ops.render.render(write_still=True); todo += 1
    if f % 100 == 0 or ONLY: print('OXI', f, '/', NF, round(time.time()-t00), 's', flush=True)
if ZW:
    import cv2, numpy as np; D = cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM); print('OXI Zwischenbilder', len(ZW), flush=True)
    def lade(f): a = cv2.imread(f'{OUT}/{HS[f]}.png', -1).astype(np.float32); a[..., :3] *= a[..., 3:]/255; return a, cv2.cvtColor(np.clip(a[..., :3]*.8+a[..., 3:]*.2, 0, 255).astype(np.uint8), cv2.COLOR_BGR2GRAY)
    yy, xx = np.mgrid[0:RH, 0:RW].astype(np.float32)
    for f in ZW:
        (a, ga), (b, gb) = lade(f-1), lade(f+1); u, v = D.calc(ga, gb, None)*.5, D.calc(gb, ga, None)*.5; c = np.clip((cv2.remap(a, xx-u[..., 0], yy-u[..., 1], cv2.INTER_CUBIC)+cv2.remap(b, xx-v[..., 0], yy-v[..., 1], cv2.INTER_CUBIC))/2, 0, 255); c[..., :3] = c[..., :3]*255/np.maximum(c[..., 3:], 1); cv2.imwrite(f'{OUT}/{HS[f]}.png', np.clip(c+.5, 0, 255).astype(np.uint8), [cv2.IMWRITE_PNG_COMPRESSION, 3])
idx['h'] = RH
json.dump(idx, open(f"{OUT}/{'index' if not ONLY else 'test'}.json", 'w')); print('OXIDONE', todo, round(time.time()-t00), 's', flush=True)
