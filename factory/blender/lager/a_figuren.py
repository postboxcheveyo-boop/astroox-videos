"""Figuren-Maschine: jede Person = Rolle (Aussehen) + Bewegung. id im Lager: <rolle>_<bewegung>, z. B. astronaut_wave.
Neue Rolle: eine Zeile in ROLLEN. Rendern: python3 lager.py figur <rolle> [bewegungen]"""
SK = dict(hell='f6c3a0', mittel='d99a6c', dunkel='8d5a3b', alt='f0b894', gruen='8fdc6a', blau='7cc4f5')
ROLLEN = {
 'astronaut': dict(skin='hell', hair='5a3a26', style='kurz', anzug='f4f1ea', akz='3f6fd8', out='raum', leg='f4f1ea', shoe='8d93a8', h=1.06), 'astronautin': dict(skin='dunkel', hair='24160f', style='dutt', anzug='f4f1ea', akz='e8453f', out='raum', leg='f4f1ea', shoe='8d93a8', h=1.04),
 'astronaut_visier': dict(skin='hell', hair='5a3a26', style='kurz', anzug='f4f1ea', akz='3f6fd8', out='raum', visier=1, leg='f4f1ea', shoe='8d93a8', h=1.06), 'kosmonaut': dict(skin='hell', hair='6b4a2c', style='kurz', anzug='ff7a26', akz='f4f1ea', out='raum', leg='ff7a26', shoe='3a3440', h=1.06),
 'ingenieur': dict(skin='hell', hair='3a2a20', style='kurz', top='f4f4f6', leg='3b3f55', shoe='241c1c', out='hemd', tie='23304f', brille='2b2f45', kopfhoerer=1, h=1.1), 'ingenieurin': dict(skin='mittel', hair='2b1a12', style='lang', top='ffb52e', leg='3b3f55', shoe='241c1c', out='hemd', kopfhoerer=1, h=1.04),
 'forscherin': dict(skin='hell', hair='b5482a', style='dutt', top='ffffff', innen='35a7b8', leg='3b3f55', shoe='5a2f3a', out='kittel', brille='e8453f', h=1.05), 'forscher': dict(skin='dunkel', hair='1d1412', style='kurz', top='ffffff', innen='ff9a3a', leg='4a4f66', shoe='241c1c', out='kittel', brille='2b2f45', h=1.12),
 'professor': dict(skin='alt', hair='eeeef2', style='wild', top='7a5a42', innen='f4f1ea', leg='4a3b34', shoe='241c1c', out='kittel', bart='schnauz', h=1.08), 'junge': dict(skin='hell', hair='d9a441', style='kurz', top='2fa7ff', leg='34507a', shoe='e8453f', out='pulli', h=.92), 'maedchen': dict(skin='dunkel', hair='1d1412', style='zoepfe', top='ffc531', leg='8d5a3b', shoe='7a4ad8', out='kleid', h=.92),
 'frau': dict(skin='hell', hair='7a4526', style='lang', top='7a4ad8', leg='3b3f55', shoe='241c1c', out='pulli', h=1.04), 'mann': dict(skin='mittel', hair='2b1a12', style='kurz', top='3fae6a', leg='34507a', shoe='f4f1ea', out='pulli', bart='voll', h=1.12), 'oma': dict(skin='alt', hair='e6e6ee', style='dutt', top='c85a8f', leg='f0b894', shoe='5a2f3a', out='kleid', brille='d8a531', h=.98),
 'chef': dict(skin='alt', hair='8d8d96', style='glatze', top='2b3350', leg='2b3350', shoe='1a1a22', out='anzug', tie='e8453f', h=1.14), 'praesident': dict(skin='hell', hair='6b4a2c', style='scheitel', top='26304f', leg='26304f', shoe='1a1a22', out='anzug', tie='3f6fd8', h=1.12), 'reporterin': dict(skin='mittel', hair='241510', style='lang', top='e8453f', leg='2b2f45', shoe='241c1c', out='anzug', tie=None, mikro=1, h=1.05),
 'polizist': dict(skin='hell', hair='3a2a20', style='kurz', top='2f5fb8', leg='23304f', shoe='1a1a22', out='hemd', tie='16203a', hut='polizei', h=1.12), 'bauer': dict(skin='hell', hair='b5702a', style='kurz', top='d8453a', leg='3f6fae', shoe='5a3a26', out='latz', hut='stroh', h=1.1), 'richter': dict(skin='alt', hair='f1f1f4', style='locken', top='24202e', leg='24202e', shoe='1a1a22', out='robe', h=1.1),
 'pilot': dict(skin='hell', hair='6b4a2c', style='kurz', top='7a5236', leg='5b6244', shoe='3a2a20', out='hemd', hut='flieger', schal='ffffff', h=1.1), 'galilei': dict(skin='alt', hair='a86a3c', style='kurz', top='4a3a5e', leg='3a2a40', shoe='241c1c', out='robe', bart='voll', kragen=1, h=1.1), 'koenig': dict(skin='hell', hair='7a4526', style='lang', top='a8283c', leg='6a1a2c', shoe='3a1a20', out='robe', bart='voll', hut='krone', h=1.1),
 'aerztin': dict(skin='mittel', hair='241510', style='dutt', top='ffffff', innen='5fc8b8', leg='5fc8b8', shoe='ffffff', out='kittel', stetho=1, h=1.05), 'sportler': dict(skin='dunkel', hair='1d1412', style='kurz', top='ffd23e', leg='2f8f4f', shoe='f4f1ea', out='pulli', h=1.12), 'alien': dict(skin='gruen', hair='8fdc6a', style='antennen', top='7a4ad8', leg='8fdc6a', shoe='5aa83c', out='pulli', augen=1.7, h=.92), 'alien_blau': dict(skin='blau', hair='7cc4f5', style='antennen', top='ff7ab0', leg='7cc4f5', shoe='3f8fd8', out='kleid', augen=1.6, h=.86),
}
BEWEGUNG = ('talk', 'wave', 'cheer', 'shock', 'think', 'point', 'sad', 'walk', 'hold', 'laugh', 'float', 'idle')
def capmesh(r, cut, m, parent, loc, scale=(1, 1, 1), thick=.07, sub=1):
    """Kugelschale (Haare, Helm, Muetze): cut(v)->True wird weggeschnitten"""
    import bmesh; bpy.ops.mesh.primitive_uv_sphere_add(radius=r, segments=96, ring_count=48); o = bpy.context.object; bm = bmesh.new(); bm.from_mesh(o.data); bmesh.ops.delete(bm, geom=[v for v in bm.verts if cut(v.co)], context='VERTS'); bm.to_mesh(o.data); bm.free()
    fin(o, m, parent, loc, scale=scale); q = o.modifiers.new('g', 'SMOOTH'); q.factor = .5; q.iterations = 9; q = o.modifiers.new('s', 'SOLIDIFY'); q.thickness = thick; q.offset = -1; q = o.modifiers.new('ss', 'SUBSURF'); q.levels = q.render_levels = sub; return o
def human(R, A):
    raum = R['out'] == 'raum'; sc = SK.get(R['skin'], R['skin']); skin = mat(sc, .5, coat=.1, sss=.12 if R['skin'] not in ('gruen', 'blau') else 0); hair = mat(R['hair'], .55, coat=.25, bump=.25, bscale=14)
    tc = R.get('anzug') or R['top']; top = mat(tc, .62, coat=.08 if not raum else .25, bump=.18, bscale=26); leg = mat(R['leg'], .6, coat=.05, bump=.1); shoe = mat(R['shoe'], .35, coat=.5); dark = mat('241a22', .2, coat=1); white = mat('ffffff', .3, coat=.4); pink = mat('ff8f86', .6, coat=0) if R['skin'] != 'dunkel' else mat('b8604a', .6, coat=0); mouthm = mat('4d1220', .5, coat=0); g = R.get
    b = empty(ROOT); H = empty(b, (0, 0, .82)); out = R['out']; kid = out == 'kleid'; akz = mat(g('akz', 'ff7a26'), .4, coat=.5)
    if kid: lathe([(0, -.62), (.50, -.60), (.52, -.55), (.44, -.25), (.31, .05), (.30, .22), (.24, .36), (.12, .42), (0, .43)], top, b); torus(.305, .035, white, b, (0, 0, .07), scale=(1, .85, 1)); torus(.2, .055, white, b, (0, 0, .37), scale=(1, .9, .8))
    elif out == 'robe': lathe([(0, -.98), (.50, -.96), (.52, -.9), (.44, -.4), (.40, .1), (.33, .32), (.15, .42), (0, .43)], top, b); outline([(-.07, .36), (.07, .36), (.11, -.9), (-.11, -.9)], .05, mat(g('innen', 'd8a531'), .5), b, (0, -.36, 0), .02, (rad(-6), 0, 0))
    elif raum:
        lathe([(0, -.64), (.38, -.62), (.43, -.45), (.45, -.1), (.45, .15), (.36, .36), (.2, .44), (0, .45)], top, b); torus(.43, .035, akz, b, (0, 0, -.34), scale=(1, .85, 1)); box((.72, .34, .86), mat('dfe2ea', .4, coat=.4), b, (0, .44, .02), bev=.1); box((.36, .12, .24), mat('c9cedb', .35, coat=.5), b, (0, -.40, .06), bev=.04)
        [sph(.03, mat(c, .3, emit=.5), b, (x, -.475, .10), (1, .6, 1)) for x, c in ((-.10, 'e8453f'), (0, 'ffc531'), (.10, '3fae6a'))]; box((.2, .03, .06), dark, b, (0, -.468, .02), bev=.01); torus(.27, .06, mat('aab0c4', .3, metal=.5), b, (0, 0, .40)); box((.16, .03, .10), akz, b, (-.24, -.375, .24), (rad(8), 0, rad(-22)), bev=.01)
        [tube([(s*.18, -.44, .0), (s*.42, -.46, -.12), (s*.44, -.1, -.2), (s*.34, .3, -.1)], .03, mat('8d93a8', .4), b) for s in (-1, 1)]
    else:
        lathe([(0, -.62), (.33, -.60), (.36, -.45), (.37, -.1), (.38, .15), (.30, .34), (.14, .42), (0, .43)], top, b)
        if out in ('anzug', 'kittel'):
            outline([(-.15, .38), (.15, .38), (0, -.08 if out == 'anzug' else -.45)], .06, mat(g('innen', 'ffffff'), .5), b, (0, -.305, 0), .02, (rad(-6), 0, 0))
            if out == 'kittel': lathe([(0, -.86), (.44, -.84), (.42, -.6), (.375, -.3), (.36, -.25), (0, -.25)], top, b); box((.03, .04, .5), mat('d5d8e2', .5), b, (0, -.375, -.55), bev=.005); box((.16, .03, .03), mat('d5d8e2', .5), b, (.2, -.335, -.1), (0, 0, rad(25)), bev=.005)
        if out == 'latz': box((.42, .1, .40), leg, b, (0, -.30, -.12), (rad(-3), 0, 0), bev=.04); lathe([(0, -.64), (.35, -.62), (.385, -.45), (.385, -.25), (0, -.25)], leg, b); [tube([(s*.17, -.35, .05), (s*.24, -.28, .30), (s*.2, 0, .42)], .035, leg, b) for s in (-1, 1)]; [sph(.03, mat('ffd23e', .3, metal=.5), b, (s*.16, -.375, .04)) for s in (-1, 1)]
        if out == 'pulli': torus(.17, .065, top, b, (0, 0, .38), scale=(1, .9, .9)); torus(.362, .03, white, b, (0, 0, -.02), scale=(1.03, .87, 1))
        if g('tie'): tie = mat(R['tie'], .5); outline([(-.05, .3), (.05, .3), (.065, 0), (0, -.08), (-.065, 0)], .05, tie, b, (0, -.35, 0), .015, (rad(-5), 0, 0))
        if out in ('hemd', 'anzug', 'kittel'): torus(.17, .05, white if out != 'kittel' else mat(g('innen', 'ffffff'), .5), b, (0, 0, .39), scale=(1, .9, .8))
        if out == 'anzug': [sph(.03, dark, b, (0, -.34, z), (1, .6, 1)) for z in (-.22, -.4)]
    if g('kragen'): lathe([(.18, .36), (.40, .40), (.41, .43), (.18, .46)], white, b)
    if g('schal'): torus(.22, .09, mat(R['schal'], .7), b, (0, -.02, .38), scale=(1, .95, .8)); box((.13, .07, .4), mat(R['schal'], .7), b, (.18, -.34, .15), (rad(-8), rad(-12), 0), bev=.03)
    if g('stetho'): st = mat('2b2f45', .4); tube([(-.15, -.22, .36), (-.17, -.36, .1), (0, -.40, -.1), (.17, -.36, .1), (.15, -.22, .36)], .02, st, b); cyl(.06, .03, mat('c9cedb', .2, metal=.8), b, (0, -.42, -.12), (rad(90), 0, 0))
    lr = .095 if kid else .165 if raum else .13; LG = [tube([(s*.17, 0, -.5), (s*.17, -.01, -.75), (s*.17, 0, -.98)], lr, leg if not kid else skin, b) for s in (-1, 1)] if out != 'robe' else []
    FT = [sph(.15 if not raum else .19, shoe, b, (s*.18, -.07, -1.05), (.95, 1.5, .65)) for s in (-1, 1)]
    ar = .13 if raum else .095; AR = [tube([(0, 0, 0)]*3, ar, top, b) for _ in range(2)]; HA = [sph(.14 if raum else .115, mat('c9cedb', .5) if raum else skin, b, (0, 0, 0)) for _ in range(2)]
    if not raum: cyl(.11, .2, skin, H, (0, 0, -.38), bev=.02)
    if g('visier'): sph(.50, mat('ffa826', .08, metal=.55, coat=1), H, (0, -.05, .1), (1.02, .98, .92)); EY = []; BR = []; MO = smile = None
    else:
        sph(.5, skin, H, (0, 0, .1), (1, .94, .98), seg=64); sph(.062, mat(sc, .45, coat=.2, sss=.2), H, (0, -.49, .04), (1, .9, .85))
        if not raum: [sph(.1, skin, H, (s*.49, .02, .06), (.55, .9, 1.1)) for s in (-1, 1)]
        EY = []; q = g('augen', 1)
        for s in (-1, 1): e = empty(H, (s*.17*(1+.12*(q-1)), -.44, .14)); sph(.062*q, dark, e, (0, 0, 0), (.85, .45, 1.25)); sph(.02*q, white, e, (-.018*q, -.028*q, .035*q)); EY.append(e)
        BR = [];
        for s in (-1, 1): e = empty(H, (s*.17, -.455, .295+.05*(q-1))); tube([(-.07, .005, -.01), (0, -.005, .015), (.07, .01, -.01)], .018, hair, e); BR.append(e)
        [sph(.075, pink, H, (s*.29, -.385, -.02), (1, .35, .7), (0, 0, s*rad(34))) for s in (-1, 1)]
        smile = tube([(-.09, -.462, -.09), (0, -.472, -.13), (.09, -.462, -.09)], .016, mouthm, H); MO = sph(.075, mouthm, H, (0, -.445, -.115), (1, .4, .8))
    st = g('style')
    if raum:     # Helm: Schale mit offenem Gesicht
        W = mat('f4f1ea', .25, coat=.8); capmesh(.66, lambda v: v.y < -.10 and (v.x/.485)**2+((v.z-.01)/.435)**2 < 1 or v.z < -.52, W, H, (0, .04, .08), thick=.08); torus(.475, .078, mat(g('akz'), .35, coat=.6), H, (0, -.375, .09), (rad(90), 0, 0), (1.03, .93, 1)); sph(.60, mat('3a3f55', .7), H, (0, .14, .08), (1, .8, .95)); [cyl(.12, .1, mat('aab0c4', .35, metal=.4), H, (s*.66, .04, .08), (0, rad(90), 0)) for s in (-1, 1)]
        if not g('visier'): capmesh(.545, lambda v: (v.y < .10 and v.z < .27+.10*v.x) or v.z < -.12, hair, H, (0, .02, .11))
    elif st in ('kurz', 'scheitel'): capmesh(.55, lambda v: (v.y < .02 and v.z < .27+.12*v.x) or v.z < -.12, hair, H, (0, .02, .12)); sph(.2, hair, H, (-.12, -.33, .53), (1.7, .7, .55), (0, rad(-14), 0)) if st == 'kurz' else sph(.24, hair, H, (.16, -.24, .56), (1.6, .9, .5), (0, rad(18), 0))
    elif st in ('lang', 'zoepfe', 'dutt'):
        capmesh(.565, lambda v: (v.y < -.10 and v.z < .22-.5*v.x**2 and abs(v.x) < .46) or v.z < (-.34 if st != 'dutt' else -.2), hair, H, (0, .03, .12), (1.03, 1, 1.02))
        if st == 'lang': [sph(.2, hair, H, (s*.44, .06, -.25), (.62, 1.2, 1.7)) for s in (-1, 1)]; sph(.36, hair, H, (0, .28, -.2), (1.15, .7, 1.25))
        elif st == 'dutt': sph(.21, hair, H, (0, .12, .74), (1, 1, .85))
        else: zb = mat('e8453f', .4); [(sph(.17, hair, H, (s*.62, .04, .22)), sph(.14, hair, H, (s*.70, .04, .02)), torus(.09, .035, zb, H, (s*.55, .04, .27), (0, rad(70*s), 0))) for s in (-1, 1)]
    elif st in ('wild', 'locken'):
        import random; rr = random.Random(4)
        for i in range(46):
            a = rr.uniform(0, 6.283); z = rr.uniform(-.25 if st == 'locken' else -.05, .98); r_ = math.sqrt(max(0, 1-z*z)); x, y = r_*cs(a), r_*sn(a)
            if y < -.25 and z < .62: continue
            sph(.17 if st == 'locken' else .15, hair, H, (x*.50, y*.48+.03, .1+z*.50), (1, 1, 1) if st == 'locken' else (1.5, .8, .8), (rr.uniform(-1, 1), rr.uniform(-1, 1), a), seg=20)
    elif st == 'allonge':     # lange Lockenperuecke um 1690
        capmesh(.575, lambda v: (v.y < -.10 and v.z < .24-.5*v.x**2 and abs(v.x) < .44) or v.z < -.34, hair, H, (0, .03, .13), (1.05, 1, 1.05)); [sph(.17-.012*j, hair, H, (s*(.50+.05*sn(j*2.1)), -.12+.05*cs(j*2.1), .20-.17*j), (1.05, 1.1, .85), seg=24) for s in (-1, 1) for j in range(7)]; [sph(.17, hair, H, (s*.46, .16, .22-.18*j), (1.1, 1.2, .9), seg=24) for s in (-1, 1) for j in range(6)]; sph(.40, hair, H, (0, .30, -.30), (1.2, .7, 1.45)); [sph(.15, hair, H, (s*.17, -.30, .60), (1.35, 1, .75), (0, s*rad(22), 0), seg=24) for s in (-1, 1)]
    elif st == 'glatze': [sph(.2, hair, H, (s*.44, .08, .1), (.55, 1.2, 1.1)) for s in (-1, 1)]; sph(.3, hair, H, (0, .34, .05), (1.4, .6, .9))
    elif st == 'antennen': AN = [(tube([(s*.18, 0, .52), (s*.24, -.02, .72), (s*.34, -.04, .88)], .028, skin, H), sph(.08, mat('ffd23e', .2, emit=.8), H, (s*.35, -.04, .92))) for s in (-1, 1)]
    if g('bart') == 'schnauz': [sph(.12, hair, H, (s*.085, -.47, -.055), (1.15, .45, .48), (0, s*rad(18), 0)) for s in (-1, 1)]
    if g('bart') == 'voll': capmesh(.535, lambda v: v.z > -.10+.9*max(0, abs(v.x)-.30) or v.y > .12 or (abs(v.x) < .16 and v.z > -.27 and v.y < 0), hair, H, (0, -.01, .1), thick=.06)
    if g('brille'): gl = mat(R['brille'], .25, metal=.4); [torus(.125, .018, gl, H, (s*.17, -.49, .13), (rad(90), 0, 0)) for s in (-1, 1)]; tube([(-.05, -.505, .14), (0, -.515, .155), (.05, -.505, .14)], .014, gl, H)
    if g('kopfhoerer'): kh = mat('2b2f45', .35, coat=.5); tube([(-.56, .04, .1), (-.42, .04, .56), (0, .04, .74), (.42, .04, .56), (.56, .04, .1)], .035, kh, H); [cyl(.15, .1, kh, H, (s*.56, .02, .08), (0, rad(90), 0)) for s in (-1, 1)]; tube([(.56, -.05, .0), (.48, -.40, -.16), (.18, -.52, -.17)], .016, kh, H); sph(.04, kh, H, (.17, -.525, -.17))
    hu = g('hut')
    if hu == 'polizei': hb = mat('23304f', .4); cyl(.50, .14, hb, H, (0, .02, .50)); lathe([(0, .74), (.45, .72), (.60, .66), (.58, .60), (.48, .56), (0, .56)], hb, H, sy=1); outline([(-.38, 0), (.38, 0), (.30, -.22), (-.30, -.22)], .05, dark, H, (0, -.50, .44), .02, (rad(-62), 0, 0)); sph(.07, mat('ffd23e', .2, metal=.6), H, (0, -.52, .60), (1, .5, 1.1))
    if hu == 'stroh': sb = mat('f0cf7a', .7, bump=.6, bscale=30); SH = empty(H, (0, .06, .02)); SH.rotation_euler = (rad(-14), 0, 0); lathe([(0, .90), (.32, .88), (.42, .72), (.46, .46), (.84, .42), (.90, .44), (.92, .40), (.84, .36), (.44, .38), (0, .38)], sb, SH, sy=1); torus(.455, .05, mat('e8453f', .5), SH, (0, 0, .54))
    if hu == 'krone': go = mat('ffc02e', .18, metal=.7, coat=.5); lathe([(.46, .44), (.48, .46), (.50, .62), (.47, .62), (.44, .46)], go, H, sy=1); [(cone(.10, .02, .22, go, H, (.48*cs(a), .48*sn(a), .70)), sph(.045, mat('e8453f', .1, coat=1), H, (.505*cs(a), .505*sn(a), .54))) for a in [i*math.pi/4 for i in range(8)]]
    if hu == 'gelehrter': hb = mat('1d2030', .5, coat=.3); capmesh(.575, lambda v: v.z < .20, hb, H, (0, .02, .12)); box((.62, .5, .12), hb, H, (0, .04, .68), bev=.05); [tube([(s*.42, .30, .36), (s*.78, .40, .30), (s*1.02, .42, .16)], .05, hb, H) for s in (-1, 1)]
    if hu == 'turban': tb = mat(g('turban', 'fff1d8'), .7, bump=.2, bscale=18); [torus(.42-.05*i, .13, tb, H, (0, .03, .40+.11*i), (rad(-8+9*(i % 2)), rad(6-11*(i % 2)), 0), (1.05, 1, .9)) for i in range(4)]; sph(.30, tb, H, (0, .03, .66), (1, 1, .7)); sph(.085, mat('2fb8e8', .08, coat=1, emit=.3), H, (0, -.47, .52), (1, .6, 1.25))
    if hu == 'flieger': fl = mat('6a4226', .5, coat=.3); capmesh(.585, lambda v: (v.y < -.12 and v.z < .30 and abs(v.x) < .46) or v.z < -.34, fl, H, (0, .02, .12)); [(torus(.13, .04, mat('d8a531', .3, metal=.6), H, (s*.17, -.47, .46), (rad(72), 0, 0)), cyl(.12, .03, mat('9fd8ff', .05, coat=1), H, (s*.17, -.475, .46), (rad(72), 0, 0))) for s in (-1, 1)]
    if hu == 'zipfel': zb, zw = mat('2f9fd8', .8, coat=.05), mat('ffd23e', .85, coat=.05); torus(.485, .10, zw, H, (0, .03, .33), (rad(-10), 0, 0)); sph(.5, zb, H, (0, .04, .38), (.96, .96, .72)); zt = tube([(0, .04, .66), (-.16, .04, .84), (-.42, .02, .88), (-.68, -.02, .68), (-.80, -.06, .36)], .20, zb, H); [setattr(q_, 'radius', r_) for q_, r_ in zip(zt.data.splines[0].bezier_points, (1.45, 1.1, .8, .55, .3))]; sph(.13, zw, H, (-.81, -.06, .26))
    if g('mikro'): MI = empty(b); cyl(.045, .3, dark, MI, (0, 0, .1)); sph(.085, mat('8d93a8', .5, metal=.4, bump=.8, bscale=60), MI, (0, 0, .29)); torus(.05, .02, mat('e8453f', .4), MI, (0, 0, .2))
    else: MI = None
    b.scale = (R['h'],)*3; dep = dict(b=b, H=H)
    def arms(L, Q):
        for a, h, q in zip(AR, HA, (L, Q)): setp(a, q); d = (Vector(q[2])-Vector(q[1])).normalized(); h.location = Vector(q[2])+d*.06
        if MI: MI.location = HA[1].location; MI.rotation_euler = (rad(-14), rad(-16), 0)
    m = lambda q: tuple((-x, y, z) for x, y, z in q)     # Spiegel
    HU = ((.33, 0, .22), (.52, -.06, -.02), (.50, -.14, -.30)); UP = ((.32, 0, .24), (.56, -.08, .42), (.64, -.12, .74)); FR_ = ((.33, 0, .22), (.52, -.22, .04), (.42, -.50, .10))
    def anim(u):
        w = 2*math.pi*u; s1, s2, s4 = sn(w), sn(2*w), sn(4*w); bl = .12 if .47 < u < .52 else 1; ey = 1; mo = .05; sm = 1; br = 0; bz = 0; z = 0; lean = 0; ya = 7*s1; hx, hy, hz = -3+2.5*s2, 5*s1, 6*sn(w+1); L, Q = m(HU), HU; lg = 0
        if A == 'talk': mo = .30+.9*(.5+.5*s4)*(.6+.4*sn(3*w+1)); L = m(((.33, 0, .22), (.54, -.16, .02), (.48, -.42, .08+.07*s2))); Q = ((.33, 0, .22), (.56, -.16, .06), (.62, -.44, .24+.10*sn(2*w+1))); hx = -4+4*s4*.5
        elif A == 'wave': Q = ((.33, 0, .24), (.58, -.06, .34), (.66+.13*s4, -.12, .72)); mo = .35; hy = 7+4*s1
        elif A == 'cheer': z = .13*max(0, s2); L = m(((.32, 0, .24), (.54, -.08, .46), (.60+.04*s4, -.12, .80))); Q = ((.32, 0, .24), (.54, -.08, .46), (.60-.04*s4, -.12, .80)); mo = 1.05+.15*s4; br = 4; bz = .03
        elif A == 'laugh': mo = .9+.35*s4; ey = .18; bl = 1; z = .02*s4; hx = -10+4*s4; L = m(((.33, 0, .22), (.50, -.18, 0), (.22, -.42, -.10))); Q = ((.33, 0, .22), (.50, -.18, 0), (.22, -.42, -.10)); br = 6; bz = .03
        elif A == 'shock': ey = 1.35; bl = 1; mo = 1.25+.1*s4; sm = 0; bz = .07; q = .012*sn(9*w); L = m(((.33, 0, .22), (.56, -.12, .24), (.50+q, -.34, .52))); Q = ((.33, 0, .22), (.56, -.12, .24), (.50+q, -.34, .52)); lean = -5; hx = -6; ya = 3*s1
        elif A == 'think': L = m(((.33, 0, .22), (.48, -.22, -.08), (.12, -.44, -.06))); Q = ((.33, 0, .22), (.44, -.30, .02), (.22, -.50, .40+.02*s2)); hx = -9+2*s2; hy = -12+3*s1; br = -7; sm = .25
        elif A == 'point': Q = ((.33, 0, .24), (.62, -.10, .30), (.92+.04*s2, -.16, .46+.03*s2)); mo = .5+.4*s4; hz = 14+4*s1
        elif A == 'sad': L, Q = m(((.31, 0, .20), (.40, -.10, -.06), (.36, -.20, -.36))), ((.31, 0, .20), (.40, -.10, -.06), (.36, -.20, -.36)); sm = -1; br = 13; hx = 11+2*s1; ey = .8; lean = 4; ya = 3*s1
        elif A == 'walk': lg = s1; L = m(((.33, 0, .22), (.48, .14*s1, -.02), (.46, -.12+.26*s1, -.26))); Q = ((.33, 0, .22), (.48, -.14*s1, -.02), (.46, -.12-.26*s1, -.26)); z = .035*abs(sn(w)); mo = .2; ya = 24+4*s1
        elif A == 'hold': L, Q = m(((.33, 0, .22), (.50, -.24, -.02), (.24, -.56, .04+.02*s2))), ((.33, 0, .22), (.50, -.24, -.02), (.24, -.56, .04+.02*s2)); mo = .25
        elif A == 'float': lean = 12*s1; z = .05*s2; L = m(((.33, 0, .22), (.58, -.10, .22), (.76, -.16, .30+.08*s2))); Q = ((.33, 0, .22), (.58, -.10, .10), (.74, -.20, .02-.08*s2)); lg = .35*s1+.25; mo = .3
        b.location = (0, 0, z); b.rotation_euler = (rad(lean if A != 'float' else 6*sn(w+1)), rad(2.2*s1 if A != 'float' else lean), rad(ya)); H.rotation_euler = (rad(hx), rad(hy), rad(hz)); arms(L, Q)
        for i, (sd) in enumerate((-1, 1)):
            k = lg*sd
            if LG: setp(LG[i], [(sd*.17, 0, -.5), (sd*.17, -.03-.13*k, -.75), (sd*.17, .06*abs(k)+-.24*k, -.98+.05*abs(k))])
            FT[i].location = (sd*.18, -.07-.24*k, -1.05+(.10*max(0, -k) if lg else 0))
        for e in EY: e.scale = (1.0+.12*(ey > 1), 1, ey*bl)
        for e, sd in zip(BR, (-1, 1)): e.rotation_euler = (0, rad(br*sd), 0); e.location.z = .295+bz+.05*(g('augen', 1)-1)
        if MO: MO.scale = (1.15 if mo < 1 else 1.0, .4, max(.02, .95*mo)); c = .042*sm; setp(smile, [(-.09, -.462, -.09-(.03 if sm < 0 else 0)), (0, -.472, -.09-(.03 if sm < 0 else 0)-c), (.09, -.462, -.09-(.03 if sm < 0 else 0))]); smile.hide_render = mo > .15 and sm >= 0
    return anim
@M('figur', (2.6, 3.55, 0, .37), 5, anim='person')
def _figur(J): return human(ROLLEN[J['rolle']], J.get('bew', 'idle'))
