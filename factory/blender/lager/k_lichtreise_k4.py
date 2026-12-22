"""Lichtreise Teil k4 (22.12.2026): Eisbrocken der Oortschen Wolke, Ortsschild Sonnensystem, Sandkorn, Landschaft bei Tag, Schneehaube fuer die Lichtkapsel."""
def _k4(h, r=.4, c=.5, **k): return mat(h, r, coat=c, **k)
def _brocken(seed, form, tief=.30):      # schmutziges Eis: zerkluefteter Brocken mit hellen Kanten und dunklen Mulden
    import bmesh; bpy.ops.mesh.primitive_ico_sphere_add(radius=1, subdivisions=6); o = bpy.context.object; me = o.data; s = Vector((seed*3.1, seed*1.7, seed*.9)); cl_ = me.color_attributes.new('F', 'FLOAT_COLOR', 'POINT')
    from random import Random; R_ = Random(seed); EB = []      # Bruchflaechen: Ebenen schneiden den Brocken an
    for _ in range(13): v = Vector((R_.gauss(0, 1), R_.gauss(0, 1), R_.gauss(0, 1))).normalized(); EB.append((v, R_.uniform(.66, .92)))
    for i, v in enumerate(me.vertices):
        d = v.co.normalized(); r = 1+tief*noise.noise(d*1.5+s)+.12*noise.noise(d*3.4+s)
        for n_, h_ in EB:
            q = d.dot(n_)
            if q > .05: r = min(r, h_/q+.02*noise.noise(d*9+s))
        ri = abs(noise.noise(d*2.6+s*2)); r -= .10*max(0, 1-ri/.045)      # Risse
        r += .020*noise.noise(d*14+s)+.010*noise.noise(d*30+s); v.co = d*r; k = max(0, min(1, .5+1.5*noise.noise(d*2.2+s*1.3)+.5*noise.noise(d*7+s))); b = max(0, 1-ri/.07)
        a_, c_ = srgb('4a5a78'), srgb('d8efff'); e_ = srgb('58c8ff'); q = [a_[j]*(1-k)+c_[j]*k for j in range(3)]; q = [q[j]*(1-.8*b)+e_[j]*.8*b for j in range(3)]; cl_.data[i].color = (*q, 1)
    m = mat('ffffff', .34, coat=.7, bump=.35, bscale=12); nt = m.node_tree; at = nt.nodes.new('ShaderNodeAttribute'); at.attribute_name = 'F'; nt.links.new(at.outputs['Color'], nt.nodes['Principled BSDF'].inputs['Base Color']); fin(o, m, None, scale=form)
@M('oortbrocken_a', (3.0, 2.7, 0, 0), 8, anim='spin', frames=60, px=600)
def _(J): _brocken(3, (1.28, 1.0, .95))
@M('oortbrocken_b', (2.6, 3.0, 0, 0), -4, anim='spin', frames=60, px=600)
def _(J): _brocken(7, (1.0, .92, 1.22), .36)
@M('oortbrocken_c', (3.1, 2.4, 0, 0), 14, anim='spin', frames=60, px=600)
def _(J): _brocken(12, (1.36, 1.05, .78), .34)
@M('ortsschild_sonnensystem', (4.7, 3.5, 0, -.15), 5, anim='still', px=1100)
def _(J):     # Ortsschild, steht auf einem Eisbrocken
    B_, W_, Me, E_, S_ = _k4('1f6fe0', .3, .9), _k4('ffffff', .4, .5), _k4('c9cedb', .25, .8, metal=.6), _k4('bfe2f8', .25, .8, bump=.5, bscale=5), _k4('f8fcff', .8, .1, bump=.4, bscale=12)
    outline(rrect(4.3, 1.42, .16), .14, W_, None, (0, 0, .75), .04); outline(rrect(4.14, 1.26, .12), .16, B_, None, (0, -.02, .75), .03); text('SONNENSYSTEM', .80, W_, None, (0, -.12, .98), .012, bevel=.004); text('Gemeinde Milchstrasse', .40, _k4('cfe6ff', .4, .5), None, (0, -.12, .40), .008, bevel=.002)
    [cyl(.075, 2.3, Me, None, (x, .12, -.15)) for x in (-1.35, 1.35)]; sph(1.0, E_, None, (0, .1, -1.52), (2.0, .8, .46)); sph(.8, S_, None, (-.2, .05, -1.28), (2.0, .85, .28)); [sph(.2, S_, None, (x, 0, 1.47), (1.6, .9, .55)) for x in (-1.7, -1.35, -.9, .4, .85, 1.5)]; [cone(.05, .004, l, mat('c4e8ff', .06, coat=1, emit=.08), None, (x, -.03, .03-l/2), (rad(180), 0, 0), bev=0) for x, l in ((-1.9, .3), (-1.6, .45), (-1.05, .22), (.2, .3), (.9, .5), (1.2, .28), (1.85, .38))]
@M('sandkorn', (2.5, 2.5, 0, 0), 10, anim='still', px=700)
def _(J):     # ein einzelnes Sandkorn, stark vergroessert: rundlich, durchscheinend, goldgelb
    bpy.ops.mesh.primitive_ico_sphere_add(radius=1, subdivisions=6); o = bpy.context.object
    for v in o.data.vertices: d = v.co.normalized(); v.co = d*(1+.20*noise.noise(d*1.3+Vector((4, 2, 7)))+.05*noise.noise(d*4)+.018*noise.noise(d*11)-.05*max(0, noise.noise(d*2.3+Vector((9, 1, 1)))-.25)*3)
    fin(o, mat('ffb84a', .22, coat=.9, bump=.12, bscale=18, sss=.4, emit=.12), None, scale=(1.08, 1, .92)); [sph(r, _k4('b8702a', .5), None, p, (1, 1, .6)) for r, p in ((.07, (.42, -.86, .32)), (.05, (-.50, -.80, -.30)), (.04, (-.12, -.98, .10)))]
@M('tagland', (12.4, 5.2, 0, .95), 9, anim='still', px=2400)
def _(J):     # Huegelland bei Tag mit Strasse, Hoefen und Alpen; nahtlos gespiegelt aneinanderlegen
    from random import Random; R_ = Random(5); G = [_k4(c, .95, .02, bump=.3, bscale=3) for c in ('7cc34a', '64b04a', '4f9c4e')]; Ge, Ta, St, As, W_ = _k4('f2c94a', .95, .02, bump=.4, bscale=14), _k4('2f7a48', .8, .1, bump=.3, bscale=8), _k4('7a4a2c', .7), _k4('6a6a7c', .8, .05), _k4('ffffff', .5, .2)
    A_, S_ = _k4('6f86b8', .8, .05, bump=.4, bscale=2), _k4('f6fbff', .7, .1, bump=.3, bscale=3)
    for i in range(15): x = -7+i*1.0+R_.uniform(-.2, .2); h = R_.uniform(1.5, 2.7); cone(1.15, .02, h, A_, None, (x, 13, -.35+h/2), (0, 0, R_.random()*6), bev=.02).scale = (1, .4, 1); cone(.46, .015, h*.40, S_, None, (x, 12.85, -.35+h*.81), (0, 0, R_.random()*6), bev=.02).scale = (1, .45, 1)
    sph(16, G[2], None, (0, 9, -15.75), (1.5, .32, 1), seg=160); sph(13, G[1], None, (-4, 4.5, -12.25), (1.4, .28, 1), seg=160); sph(13, G[1], None, (5, 5.5, -12.0), (1.3, .28, 1), seg=160); box((16, 6, 1.6), G[0], None, (0, 0, -1.1), bev=0); [box((2.2, .9, .05), Ge, None, (x, y, -.29), (0, 0, rad(a)), bev=.02) for x, y, a in ((-3.6, 1.3, 4), (2.2, 1.5, -5))]
    box((16, .62, .04), As, None, (0, -.55, -.29), bev=0); [box((.36, .05, .02), W_, None, (-6.2+.775*i, -.55, -.262), bev=0) for i in range(17)]
    hof = [(-4.9, 2.4, .62, 'f8ead0', 'b8433a', 12), (-1.1, 2.1, .56, 'e9dcc2', '8a4a34', -14), (4.6, 2.2, .66, 'fbf3e2', 'c65a34', -10), (1.3, 2.9, .46, 'f0dfc0', 'a83a55', 16)]
    for x, y, s, w_, d, r in hof:
        e = empty(None, (x, y, -.3)); e.rotation_euler.z = rad(r); e.scale = (s, s, s); box((1.5, 1.0, .8), _k4(w_, .7, .1), e, (0, 0, .4), bev=.04); outline([(-.95, .72), (.95, .72), (0, 1.55)], 1.2, _k4(d, .6, .2), e, (0, 0, 0), .05); [box((.24, .05, .26), _k4('5a7ab8', .2, .8), e, (q, -.51, .45), bev=.02) for q in (-.45, .45)]; box((.26, .06, .5), St, e, (0, -.51, .27), bev=.02)
    for _ in range(26):
        x, y = R_.uniform(-6.1, 6.1), R_.uniform(1.2, 3.4)
        if any(abs(x-q[0]) < .9 for q in hof): continue
        s = R_.uniform(.45, .8); e = empty(None, (x, y, -.3)); e.scale = (s, s, s); cyl(.08, .4, St, e, (0, 0, .2)); [cone(.44-.10*i, .04, .7, Ta, e, (0, 0, .62+.38*i), bev=.03) for i in range(3)] if R_.random() < .6 else sph(.5, _k4('4aa04a', .85, .05, bump=.5, bscale=7), e, (0, 0, .75), (1, 1, .95))
    for x in (-5.4, -2.7, 0, 2.7, 5.4): cyl(.035, .42, W_, None, (x, -.98, -.10)); box((.05, .05, .10), _k4('ff7a26'), None, (x, -.99, .04), bev=.01)
@M('kapsel_schneehaube', (2.7, 2.6, 0, 0), 0, anim='still', px=1100)
def _(J):     # passt genau um die Glaskugel der Lichtkapsel (Kugelradius = 1): Schnee oben, Eiszapfen am Rand unten
    from random import Random; R_ = Random(4); S_ = _k4('f8fcff', .8, .1, bump=.4, bscale=12); E_ = mat('c4e8ff', .06, coat=1, alpha=.9, emit=.08)
    for i in range(25): a = rad(-58+116*i/24); q = cs(a*1.45)*.5+.5; r = .05+.115*q; sph(r*R_.uniform(.92, 1.12), S_, None, (sn(a)*(1.0+r*.30), 0, cs(a)*(1.0+r*.30)), (1.25, .9, .9), (0, a, 0))
    for i in range(9): a = rad(-50+100*i/8+R_.uniform(-3, 3)); l = R_.uniform(.10, .30); cone(.045, .003, l, E_, None, (sn(a)*.97, -.12, cs(a)*.97-l/2), (rad(180), 0, 0), bev=0)
    for i in range(12): x = -1.0+i*.18+R_.uniform(-.03, .03); l = R_.uniform(.12, .42); cone(.05, .003, l, E_, None, (x, -.2, -.50-.12*cs(x*1.4)-l/2), (rad(180), 0, 0), bev=0)
