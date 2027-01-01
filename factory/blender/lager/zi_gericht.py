"""Gericht: Gerichtssaal, Richterpult, Rednerpult, Balkenwaage (Fuss, Balken, Schale), Erdelefant, Ehrenstuhl, Brief mit Kaktus-Marke, Lochwand, Stimmhand, Arizona-Wueste, Kaktus, Cowboyhut (1.1.2027, Short pluto-planet-3d)"""
def _gh(c='8a4f2a', s=6): return _c(c, .48, .4, bump=.25, bscale=s)
def _loch(w, h, r, t, m, loc, parent=None, bev=.04, cz=0):      # Brett mit rundem Loch (Vorderseite -Y)
    cu = bpy.data.curves.new('lo', 'CURVE'); cu.dimensions = '2D'; cu.fill_mode = 'BOTH'; cu.extrude = t/2-bev; cu.bevel_depth = bev; cu.bevel_resolution = 4
    for P in (rrect(w, h, .12), [(r*cs(2*math.pi*i/96), cz+r*sn(2*math.pi*i/96)) for i in range(96)]):
        sp = cu.splines.new('POLY'); sp.points.add(len(P)-1); sp.use_cyclic_u = True
        for p, (x, z) in zip(sp.points, P): p.co = (x, z, 0, 1)
    o = bpy.data.objects.new('lo', cu); C.objects.link(o); cu.materials.append(m); o.parent = parent or ROOT; o.location = loc; o.rotation_euler = (rad(90), 0, 0); return o
def _stern(r, d, m, e=None, loc=(0, 0, 0), q=.45, rot=(0, 0, 0)): return outline([(r*(1 if i % 2 == 0 else q)*sn(i*math.pi/5), r*(1 if i % 2 == 0 else q)*cs(i*math.pi/5)) for i in range(10)], d, m, e, loc, .02, rot)
@M('gerichtssaal', (5.4, 7.2, 0, .2), 9, anim='still', px=1900)
def _(J):     # fuellt das Bild; zwei hohe Fenster sind offen (dahinter Himmel zeichnen), Boden ab z = -1.75
    A_, B_, D_ = _gh('8f5430'), _gh('a5663a'), _gh('5e3219'); G_ = _c('e0ac38', .25, .7, metal=.7); W_ = _c('f4e4cc', .7, .15, bump=.1, bscale=5); S_ = _c('efe6f6', .35, .5, bump=.05, bscale=3)
    for x, w in ((-2.62, .50), (0, 2.1), (2.62, .50)): box((w, .2, 3.5), W_, None, (x, 1.1, 1.5), bev=.01)
    box((6.2, .2, 1.1), W_, None, (0, 1.1, 3.80), bev=.01); box((6.2, .25, 1.75), A_, None, (0, 1.05, -.95), bev=.02); box((6.2, .4, .14), D_, None, (0, .98, -.04), bev=.04); box((6.2, .4, .22), D_, None, (0, .98, -1.72), bev=.04)
    for i in range(9): x = -2.72+.68*i; box((.54, .08, 1.25), D_, None, (x, .92, -.86), bev=.03); box((.42, .08, 1.12), B_, None, (x, .89, -.86), bev=.05)
    for s in (-1, 1):      # Fensterrahmen
        x = s*1.71; [box((.09, .3, 3.2), D_, None, (x+q*.66, .98, 1.55), bev=.03) for q in (-1, 1)]; box((1.42, .34, .12), D_, None, (x, .96, 3.18), bev=.03); box((.05, .16, 3.1), D_, None, (x, 1.0, 1.6), bev=.01); [box((1.3, .16, .05), D_, None, (x, 1.0, z), bev=.01) for z in (1.0, 2.1)]; box((1.55, .5, .12), G_, None, (x, .9, .06), bev=.04)
        for xx in (s*.86, s*2.62):      # Saeulen
            cyl(.20, 4.5, S_, None, (xx, .72, 1.55), bev=.02); [cyl(.028, 4.3, _c('d8cbe6', .5, .3), None, (xx+.19*sn(a), .72-.19*cs(a), 1.55), bev=0, v=12) for a in (-.9, -.45, 0, .45, .9)]; box((.58, .5, .24), S_, None, (xx, .72, -.62), bev=.04); box((.56, .5, .18), S_, None, (xx, .72, 3.66), bev=.04); torus(.22, .05, G_, None, (xx, .72, 3.5)); torus(.22, .05, G_, None, (xx, .72, -.46))
    box((6.2, .7, .26), D_, None, (0, .75, 3.9), bev=.05); box((6.2, .6, .10), G_, None, (0, .74, 3.72), bev=.03)
    cyl(.52, .1, G_, None, (0, .93, 2.35), (rad(90), 0, 0), bev=.03); cyl(.44, .1, _c('3b2a7a', .4, .6), None, (0, .89, 2.35), (rad(90), 0, 0), bev=.02); _stern(.34, .08, G_, None, (0, .82, 2.35))
    box((6.2, 14, .1), _c('4a2f78', .42, .4, bump=.1, bscale=2), None, (0, -6.2, -1.83), bev=0); box((2.3, 14, .1), _c('b5293f', .85, .05, bump=.2, bscale=14), None, (0, -6.2, -1.81), bev=0); [box((.07, 14, .1), G_, None, (s*1.06, -6.2, -1.805), bev=0) for s in (-1, 1)]
@M('richterpult', (4.1, 2.9, 0, 0), 7, anim='still', px=1300)
def _(J):     # hohes Pult, Oberkante z = 1.25
    A_, B_, D_ = _gh('9a5a30'), _gh('b87544'), _gh('6a3a1d'); G_ = _c('e0ac38', .25, .7, metal=.7)
    box((3.3, 1.0, 2.35), A_, None, (0, 0, -.05), bev=.05); box((3.75, 1.25, .18), D_, None, (0, -.03, 1.18), bev=.06); box((3.6, 1.2, .26), D_, None, (0, -.03, -1.2), bev=.05)
    for x in (-1.16, 1.16): box((.78, .1, 1.7), D_, None, (x, -.5, -.02), bev=.04); box((.62, .1, 1.54), B_, None, (x, -.54, -.02), bev=.06)
    box((1.2, .1, 1.7), D_, None, (0, -.5, -.02), bev=.04); box((1.06, .1, 1.56), _c('3b2a7a', .5, .4), None, (0, -.54, -.02), bev=.05)
    cyl(.035, .95, G_, None, (0, -.66, -.02), bev=.01); box((.40, .06, .07), G_, None, (0, -.66, -.50), bev=.02); tube([(-.36, -.66, .34), (0, -.66, .40), (.36, -.66, .34)], .03, G_); sph(.06, G_, None, (0, -.66, .48))      # Waagezeichen
    for s in (-1, 1): [tube([(s*.36, -.66, .34), (s*.36+q*.07, -.66, .2), (s*.36+q*.15, -.66, .02)], .010, G_) for q in (-1, 1)]; o = sph(.17, G_, None, (s*.36, -.66, .02), (1, .5, .42))
    [sph(.10, G_, None, (s*1.72, -.3, 1.32)) for s in (-1, 1)]; [cyl(.07, .06, G_, None, (s*1.72, -.3, 1.26), bev=.01) for s in (-1, 1)]
@M('rednerpult', (2.6, 3.3, 0, .05), 7, anim='still', px=900)
def _(J):
    B_ = _c('2b4ab8', .35, .7); D_ = _c('1b2c78', .4, .6); G_ = _c('e0ac38', .25, .7, metal=.7); K_ = _c('1a1c2a', .5, .4)
    outline([(-.72, -1.35), (.72, -1.35), (1.0, .55), (-1.0, .55)], .7, B_, None, (0, 0, 0), .06); box((1.85, .95, .16), D_, None, (0, -.02, -1.38), bev=.05); box((2.2, 1.0, .14), D_, None, (0, -.05, .64), (rad(14), 0, 0), bev=.05)
    cyl(.46, .08, G_, None, (0, -.38, -.28), (rad(90), 0, 0), bev=.02); cyl(.39, .08, D_, None, (0, -.42, -.28), (rad(90), 0, 0), bev=.02); sph(.19, _c('ff7a26', .3, .8), None, (0, -.46, -.28), (1, .35, 1)); torus(.29, .03, _c('fff6e6', .3, .7), None, (0, -.47, -.28), (rad(72), rad(18), 0))
    for x, a in ((-.42, -.16), (0, 0), (.42, .16)): tube([(x, -.1, .68), (x*.9, -.25, .95), (x*.55+a*.2, -.42, 1.18)], .028, K_); sph(.13, _c('5b6178', .45, .5, bump=.6, bscale=30), None, (x*.55+a*.2, -.48, 1.26), (.85, .85, 1.1)); torus(.12, .028, _c('ff4f3a' if x < 0 else 'ffd23f' if x == 0 else '35c96a', .4, .6), None, (x*.55+a*.2, -.46, 1.19), (rad(-15), 0, 0))
# ------------------------------------------------ Balkenwaage: Drehpunkt des Balkens = Bildmitte
@M('balkenwaage_fuss', (2.6, 4.4, 0, 0), 5, anim='still', px=1200)
def _(J):     # Drehpunkt z = 1.75
    G_ = _c('e0ac38', .22, .8, metal=.75); D_ = _gh('6a3a1d'); lathe([(0, -1.62), (.75, -1.62), (.80, -1.5), (.5, -1.35), (.20, -1.1), (.13, -.6), (.17, .0), (.12, .6), (.10, 1.6), (.16, 1.75), (.10, 1.9), (0, 2.0)], G_, None, sy=1); cyl(1.05, .28, D_, None, (0, 0, -1.78), bev=.08); torus(.17, .05, G_, None, (0, 0, -.02)); sph(.15, G_, None, (0, 0, 2.0))
@M('balkenwaage_balken', (5.2, 1.0, 0, 0), 0, anim='still', px=1400)
def _(J):     # Haken bei x = +-2.2, z = -.16
    G_ = _c('e0ac38', .22, .8, metal=.75); tube([(-2.2, 0, .0), (-1.2, 0, .10), (0, 0, .16), (1.2, 0, .10), (2.2, 0, .0)], .085, G_); cyl(.20, .26, G_, None, (0, -.02, .06), (rad(90), 0, 0), bev=.04); sph(.09, _c('c8402f', .2, 1), None, (0, -.16, .06)); [(sph(.13, G_, None, (s*2.2, 0, 0)), torus(.07, .022, G_, None, (s*2.2, 0, -.16), (rad(90), 0, 0))) for s in (-1, 1)]
@M('balkenwaage_schale', (2.9, 2.5, 0, .0), 10, anim='still', px=900)
def _(J):     # Aufhaengung z = 1.1, Schalenboden z = -.78
    G_ = _c('e0ac38', .22, .8, metal=.75); K_ = _c('c9922a', .3, .6, metal=.6); [tube([(0, 0, 1.1), (.60*cs(a), .60*sn(a), .25), (1.16*cs(a), 1.16*sn(a), -.62)], .022, K_) for a in (rad(20), rad(160), rad(270))]; torus(.08, .025, G_, None, (0, 0, 1.12), (rad(90), 0, 0))
    lathe([(0, -.86), (.55, -.85), (.95, -.78), (1.20, -.62), (1.24, -.60), (1.18, -.58), (.92, -.70), (.5, -.77), (0, -.78)], G_, None, sy=1)
# ------------------------------------------------ Elefant mit Erdhaut
def _erdhaut():
    m = _c('2f7fd6', .5, .35); n, l = m.node_tree.nodes, m.node_tree.links; b = n['Principled BSDF']; tc = n.new('ShaderNodeTexCoord'); t = n.new('ShaderNodeTexNoise'); t.inputs['Scale'].default_value = .95; t.inputs['Detail'].default_value = 3.5; t.inputs['Roughness'].default_value = .5; r = n.new('ShaderNodeValToRGB'); e = r.color_ramp.elements; e[0].position = .515; e[0].color = srgb('3d8ee6'); e[1].position = .54; e[1].color = srgb('63b64a'); x = e.new(.66); x.color = srgb('c9a65c')
    mp = n.new('ShaderNodeMapping'); mp.inputs['Location'].default_value = (3.1, 1.7, .4); l.new(tc.outputs['Generated'], mp.inputs['Vector']); mp.inputs['Scale'].default_value = (2.4, 2.4, 2.4); l.new(mp.outputs[0], t.inputs['Vector']); l.new(t.outputs[0], r.inputs[0]); l.new(r.outputs[0], b.inputs['Base Color']); return m
@M('erdelefant', (4.0, 3.7, 0, .15), 7, anim='still_an', px=1000, frames=60)
def _(J):     # blau-gruen wie die Erde; schaut nach links vorn, Ohren und Ruessel schwingen
    E_ = _erdhaut(); B_ = _c('3d8ee6', .5, .35); I_ = _c('ff9fb0', .6, .2); W_ = _c('fffaf0', .3, .7); K_ = _c('1a1420', .15, 1); e = empty(None); e.rotation_euler = (0, 0, rad(-34)); sph(1, E_, e, (0, .55, .05), (1.02, 1.28, 1.0), seg=72)
    for x in (-.52, .52):
        for y in (-.15, 1.15): lathe([(0, -.95), (.33, -.95), (.36, -.85), (.30, -.4), (.34, .2), (0, .3)], B_, e, (x, y, -.5), 1); [sph(.085, W_, e, (x+.31*sn(a), y-.31*cs(a), -1.38), (1, .6, .8), seg=20) for a in (-.6, 0, .6)]
    h = empty(e, (0, -.72, .52)); sph(1, E_, h, (0, 0, 0), (.74, .70, .76), seg=64); ear = []
    for s in (-1, 1): q = empty(h, (s*.55, .12, .18)); ear.append((q, s)); sph(1, E_, q, (s*.48, .0, -.08), (.62, .09, .74), seg=48); sph(1, I_, q, (s*.50, -.055, -.08), (.44, .07, .54), seg=48)
    for s in (-1, 1): sph(.135, W_, h, (s*.29, -.58, .20), (1, .5, 1.15), seg=32); sph(.088, K_, h, (s*.28, -.655, .19), (1, .5, 1.15), seg=32); sph(.028, W_, h, (s*.28-.03, -.70, .235), seg=16); sph(.10, I_, h, (s*.46, -.50, -.06), (1, .4, .7), seg=24); tube([(s*.25, -.50, -.34), (s*.30, -.78, -.50), (s*.27, -1.0, -.42)], .065, W_, h); tube([(s*.20, -.63, .42), (s*.30, -.63, .46), (s*.38, -.58, .42)], .022, _c('1c4f9a', .5), h)
    ru = tube([(0, -.5, -.05), (0, -.85, -.25), (0, -1.0, -.62), (0, -1.18, -.95), (0, -1.48, -.92)], .17, B_, h); ta = tube([(0, 1.75, .25), (0, 2.0, 0), (0, 2.02, -.4)], .045, B_, e)
    def an(u):
        w = 2*math.pi*u; [setattr(q, 'rotation_euler', (0, 0, s*rad(-24+13*sn(2*w)))) for q, s in ear]; h.rotation_euler = (rad(3*sn(w)), 0, rad(4*sn(w))); a = .16*sn(w); setp(ru, [(0, -.5, -.05), (a*.3, -.85, -.25), (a*.8, -1.0, -.62), (a*1.4, -1.18+.05*cs(w), -.93), (a*1.7, -1.46, -.84+.10*sn(2*w))]); setp(ta, [(0, 1.75, .25), (.10*sn(w), 2.0, 0), (.3*sn(w), 2.02, -.4)])
    return an
@M('ehrenstuhl', (2.3, 3.7, 0, .0), 8, anim='still', px=1000)
def _(J):     # Nummernscheibe: Mitte (0, 1.28), Radius .36; Sitzflaeche z = -.55
    G_ = _c('e0ac38', .22, .8, metal=.7); R_ = _c('c22f46', .75, .12, bump=.15, bscale=8); D_ = _gh('7a4422')
    outline([(-.78, -.5), (.78, -.5), (.86, .9), (.55, 1.35), (0, 1.5), (-.55, 1.35), (-.86, .9)], .22, G_, None, (0, .45, 0), .07); outline([(-.62, -.45), (.62, -.45), (.68, .55), (.4, .78), (-.4, .78), (-.68, .55)], .16, R_, None, (0, .30, 0), .07)
    cyl(.44, .12, G_, None, (0, .28, 1.28), (rad(90), 0, 0), bev=.03); cyl(.36, .12, _c('fff6e6', .5, .4), None, (0, .24, 1.28), (rad(90), 0, 0), bev=.02); box((1.62, 1.15, .22), G_, None, (0, -.1, -.68), bev=.06); o = box((1.42, 1.0, .26), R_, None, (0, -.13, -.50), bev=.11); [sph(.05, G_, None, (x, .20, z), seg=20) for x, z in ((-.36, .45), (0, .55), (.36, .45), (-.30, .05), (.30, .05))]
    for s in (-1, 1): tube([(s*.86, .4, .15), (s*.90, -.2, .17), (s*.90, -.62, .10)], .085, G_); sph(.13, G_, None, (s*.90, -.66, .08)); cyl(.06, .65, G_, None, (s*.84, -.5, -.25), bev=.01); [cyl(.085, .85, D_, None, (s*.68, y, -1.2), bev=.03) for y in (-.5, .35)]; [sph(.10, G_, None, (s*.68, y, -1.62), (1, 1, .6)) for y in (-.5, .35)]; sph(.12, G_, None, (s*.84, .45, 1.02))
# ------------------------------------------------ Brief: Bild 0 zu, 38 offen (Klappe oben, Blatt schaut heraus)
def _kaktus(e, m, s=1., p=(0, 0, 0)):
    o = [tube([(p[0], p[1], p[2]), (p[0], p[1], p[2]+.5*s), (p[0], p[1], p[2]+s)], .13*s, m, e)]
    for q, z, h in ((-1, .38, .30), (1, .55, .28)): o.append(tube([(p[0], p[1], p[2]+z*s), (p[0]+q*.30*s, p[1], p[2]+z*s), (p[0]+q*.34*s, p[1], p[2]+(z+h)*s)], .085*s, m, e))
    return o
@M('brief_kaktus', (3.5, 3.7, 0, .55), 4, anim='still_an', px=1000, frames=40, step=2)
def _(J):     # Umschlag 3.1 x 2.0, Mitte z = 0
    P_ = _c('fff1d6', .8, .05); Q_ = _c('efd9b2', .8, .05); O_ = _c('ff8a3c', .6, .2); W_ = _c('fffdf6', .8, .05); G_ = _c('2f9a4a', .5, .3); K_ = _c('3a3550', .6)
    box((3.1, .05, 2.0), Q_, None, (0, .12, 0), bev=.02); box((3.1, .05, 2.0), P_, None, (0, -.06, 0), bev=.02); [box((.05, .18, 2.0), P_, None, (s*1.53, .03, 0), bev=.01) for s in (-1, 1)]; box((3.1, .18, .05), P_, None, (0, .03, -.98), bev=.01)
    for i in range(16): box((.10, .012, .12), _c('e0382f' if i % 2 else '2f62d8', .6), None, (-1.5+.2*i, -.09, -.93), (0, rad(25), 0), bev=0)      # Luftpost-Rand
    box((.86, .03, .98), W_, None, (.98, -.10, .38), bev=.01); [sph(.045, W_, None, (.98+x, -.10, .38+z), (1, .35, 1), seg=12) for x, z in [(-.43+.123*i, s*.49) for i in range(8) for s in (-1, 1)]+[(s*.43, -.42+.12*i) for i in range(8) for s in (-1, 1)]]; box((.72, .03, .84), O_, None, (.98, -.118, .38), bev=.01); sph(.15, _c('ffd23f', .5, .3), None, (1.16, -.135, .62), (1, .12, 1), seg=32); box((.72, .02, .18), _c('c9562a', .7), None, (.98, -.135, .05), bev=.01)
    e = empty(None, (.90, -.15, .08)); e.scale = (1, .25, 1); _kaktus(e, G_, .52)
    for i, z in enumerate((.18, -.14, -.46)): box(((1.35, 1.1, .8)[i], .012, .07), K_, None, (-.72-(0, .12, .27)[i], -.09, z), bev=.01)
    for i in range(3): tube([(.05+.13*q, -.12, .62-.15*i+.04*sn(q*1.6)) for q in range(6)], .016, K_)      # Poststempel-Wellen
    k = empty(None, (0, .13, 1.0)); outline([(-1.53, 0), (1.53, 0), (.10, 1.0), (-.10, 1.0)], .05, P_, k, (0, 0, 0), .015); b = empty(None, (0, .04, -.1)); box((2.7, .03, 1.75), W_, b, (0, 0, 0), bev=.01); [box((2.2-.5*(i == 4), .01, .05), _c('9aa3c4', .7), b, (-.25*(i == 4), -.02, .62-.26*i), bev=0) for i in range(5)]
    def an(u):
        v = ss_(u/.55); k.rotation_euler = (rad(179*(1-v)), 0, 0); k.location = (0, .17, 1.0); b.location = (0, .04, -.1+1.15*ss_((u-.42)/.5))
    return an
def ss_(x): x = max(0, min(1, x)); return x*x*(3-2*x)
@M('lochwand', (3.3, 3.7, 0, 0), 6, anim='still', px=1100)
def _(J):     # Loch: Mitte z = .25, Radius .98
    _loch(2.9, 2.75, .98, .26, _gh('c98a4a', 5), (0, 0, .25)); torus(.99, .055, _c('ffd23f', .35, .6), None, (0, -.13, .25), (rad(90), 0, 0)); [box((.22, .9, .18), _gh('8a4f2a'), None, (s*1.05, 0, -1.62), bev=.05) for s in (-1, 1)]; [box((.18, .22, .55), _gh('8a4f2a'), None, (s*1.05, .05, -1.35), bev=.04) for s in (-1, 1)]; [sph(.07, _c('d5dae8', .2, .8, metal=.7), None, (sx*1.27, -.14, .25+sz*1.2), (1, .5, 1), seg=20) for sx in (-1, 1) for sz in (-1, 1)]
@M('stimmhand', (1.5, 3.7, .08, -.1), 3, anim='sway', px=700, amp=7)
def _(J):     # Arm mit gelber Stimmkarte
    H_ = _c('f0b48c', .55, .2, sss=.15); A_ = _c('3658c8', .7, .15, bump=.1, bscale=10); W_ = _c('fffaf0', .6, .2); cone(.34, .27, 1.7, A_, None, (0, 0, -1.25), bev=.04); cyl(.285, .2, W_, None, (0, 0, -.36), bev=.05); cyl(.19, .3, H_, None, (0, 0, -.2), bev=.05); sph(.30, H_, None, (0, 0, .06), (1, .75, 1.0)); [tube([(x, -.18, .18), (x*1.05, -.25, .30), (x*1.02, -.16, .42)], .075, H_) for x in (-.20, -.04, .12)]; tube([(.24, -.05, .02), (.36, .12, .22), (.20, .20, .38)], .085, H_)
    box((1.05, .045, 1.35), _c('ffcf1f', .45, .5, emit=.12), None, (.06, .03, .98), (0, rad(5), 0), bev=.03)
# ------------------------------------------------ Arizona
@M('arizona', (5.4, 6.6, 0, -.85), 10, anim='still', px=1900)
def _(J):     # Wueste mit Tafelbergen, fuellt das Bild; Horizont rund z = 0
    import random; r = random.Random(4); RR = 9.0; o = sph(RR, _c('dc8a4a', .85, .05, bump=.5, bscale=6), None, (0, 0, -RR), seg=180); _noisy(o, .05, .8, 2); L_ = [_c(c, .85, .05, bump=.5, bscale=7) for c in ('b8502e', 'cf6a3c', 'a8452a', 'd97b48')]
    m = _c('c4602f', .85, .05, bump=.5, bscale=7); n_, l_ = m.node_tree.nodes, m.node_tree.links; tc = n_.new('ShaderNodeTexCoord'); wv = n_.new('ShaderNodeTexWave'); wv.bands_direction = 'Z'; wv.inputs['Scale'].default_value = 1.15; wv.inputs['Distortion'].default_value = 2.2; wv.inputs['Detail Scale'].default_value = .7; rp = n_.new('ShaderNodeValToRGB'); ce = rp.color_ramp.elements; ce[0].color = srgb('a8452a'); ce[1].color = srgb('dd8450'); q_ = ce.new(.45); q_.color = srgb('c65f35'); l_.new(tc.outputs['Object'], wv.inputs['Vector']); l_.new(wv.outputs[0], rp.inputs[0]); l_.new(rp.outputs[0], n_['Principled BSDF'].inputs['Base Color'])
    def berg(x, y, br, h, z0=-.6, seed=1):      # Tafelberg: Schutthang, senkrechte Wand, flache Kuppe
        pr = [(1.75, 0), (1.55, .10), (1.28, .25), (1.06, .38), (1.0, .42), (.97, .60), (.99, .78), (.93, .80), (.91, .97), (.86, 1.0), (.5, 1.01), (.001, 1.0)]; N = 120; v = []; f = []; R_ = random.Random(seed); ph = [R_.uniform(0, 6.28) for _ in range(6)]; am = [R_.uniform(.03, .08) for _ in range(6)]
        for q, zz in pr:
            for i in range(N): a = 2*math.pi*i/N; w = br*q*(1+sum(am[k]*sn((k+2)*a+ph[k]) for k in range(6))); v.append((w*cs(a), w*sn(a)*.75, zz*h))
        for k in range(len(pr)-1):
            for i in range(N): f.append((k*N+i, k*N+(i+1) % N, (k+1)*N+(i+1) % N, (k+1)*N+i))
        me = bpy.data.meshes.new('b'); me.from_pydata(v, [], f); o = bpy.data.objects.new('b', me); C.objects.link(o); fin(o, m, None, (x, y, z0), smooth=False)
    berg(-1.72, 2.2, .50, 2.05, seed=3); berg(1.85, 2.6, .58, 1.75, seed=5); berg(.62, 3.4, .17, 1.75, seed=7); berg(-.45, 4.2, .62, 1.05, seed=9)
    for i in range(70): x, t = r.uniform(-2.9, 2.9), r.uniform(.03, .55); d = (RR*RR-x*x)**.5; s = r.uniform(.03, .10)*(1+2*t); sph(s, L_[r.randrange(4)], None, (x, -d*sn(t), d*cs(t)-RR+s*.3), (1.2, 1, .7), seg=14)
    for i in range(16):
        x, t = r.uniform(-2.8, 2.8), r.uniform(.04, .5); d = (RR*RR-x*x)**.5
        [tube([(x, -d*sn(t), d*cs(t)-RR), (x+.10*cs(a), -d*sn(t)+.03*sn(a), d*cs(t)-RR+.12*(1+t)), (x+.20*cs(a), -d*sn(t), d*cs(t)-RR+.20*(1+t))], .012, _c('8fae54', .8), None) for a in (.3, .9, 1.57, 2.2, 2.8)]
@M('kaktus', (2.7, 4.0, 0, .0), 4, anim='sway', px=1000, amp=9)
def _(J):     # grosser Saguaro mit Bluete; Fuss z = -1.9
    G_ = _c('3fa653', .55, .25); D_ = _c('2c7f40', .6, .2); S_ = _c('fff3c9', .6, .2)
    def arm(P, R):
        tube(P, R, G_)
        for i in range(9):
            a = 2*math.pi*i/9; tube([(x+R*.98*cs(a)*(1 if abs(P[0][0]-P[-1][0]) < .01 or j > 0 else .2), y+R*.98*sn(a), z) for j, (x, y, z) in enumerate(P)], .022, D_)
    arm([(0, 0, -1.9), (0, 0, -.2), (0, 0, 1.45)], .36); sph(.36, G_, None, (0, 0, 1.45)); tube([(-.25, 0, -.35), (-.78, 0, -.30), (-.85, 0, .30), (-.85, 0, .62)], .22, G_); sph(.22, G_, None, (-.85, 0, .62)); tube([(.25, 0, .10), (.80, 0, .14), (.88, 0, .60), (.88, 0, 1.0)], .20, G_); sph(.20, G_, None, (.88, 0, 1.0))
    for x, z0, z1, R in ((0, -1.7, 1.5, .37), (-.85, .05, .7, .225), (.88, .4, 1.05, .205)):
        n = int((z1-z0)/.22)
        for i in range(n):
            for a in (-.9, -.3, .3, .9): sph(.020, S_, None, (x+R*sn(a), -R*cs(a), z0+(z1-z0)*i/n), (1, 1.8, 1), seg=10)
    [sph(.10, _c('ff5fa2', .5, .3), None, (x+.11*cs(a), -.05+.11*sn(a), z), (1, 1, .7), seg=20) for x, z in ((0, 1.84), (.88, 1.22)) for a in (0, 1.26, 2.51, 3.77, 5.03)]; [sph(.07, _c('ffd23f', .5, .3), None, (x, -.06, z+.05), seg=20) for x, z in ((0, 1.84), (.88, 1.22))]
@M('cowboyhut', (3.4, 2.1, 0, .25), 12, anim='sway', px=900, amp=8)
def _(J): _cowboy(_c('a8683a', .75, .12, bump=.15, bscale=18), _c('5a2f18', .6, .2), _c('e0ac38', .25, .7, metal=.7), None)
def _cowboy(H_, B_, G_, par):
    n = 96; N = 16; v = []; f = []
    for j in range(N+1):      # Krempe, seitlich hochgebogen
        q = j/N; R = .62+.93*q
        for i in range(n): a = 2*math.pi*i/n; c_ = cs(a)**2; v.append((R*cs(a)*(1-.10*q*c_), R*sn(a)*.86, .46*c_*q**2.2-.10*(1-c_)*q**2))
    for j in range(N):
        for i in range(n): k = j*n+i; l = j*n+(i+1) % n; f.append((k, l, l+n, k+n))
    me = bpy.data.meshes.new('kr'); me.from_pydata(v, [], f); o = bpy.data.objects.new('kr', me); C.objects.link(o); fin(o, H_, par); s = o.modifiers.new('s', 'SOLIDIFY'); s.thickness = .05
    v = []; f = []; Pz = [(.64, 0), (.63, .2), (.60, .45), (.56, .68), (.50, .82), (.40, .88), (.25, .86), (.1, .82), (.001, .81)]
    for R, z in Pz:
        for i in range(n): a = 2*math.pi*i/n; x, y = R*cs(a), R*sn(a)*.92; d = .22*math.exp(-(x/.16)**2)*(z > .6)*(.6+.4*(y < .2)); v.append((x, y, z-d))
    for j in range(len(Pz)-1):
        for i in range(n): k = j*n+i; l = j*n+(i+1) % n; f.append((k, l, l+n, k+n))
    me = bpy.data.meshes.new('kp'); me.from_pydata(v, [], f); o = bpy.data.objects.new('kp', me); C.objects.link(o); fin(o, H_, par); s = o.modifiers.new('s', 'SUBSURF'); s.levels = s.render_levels = 1
    torus(.645, .055, B_, par, (0, 0, .09), (0, 0, 0), (1, .92, 1.6)); _stern(.17, .05, G_, par, (0, -.64, .14), .48)
