"""Lange Videos: Oxis Lichtkapsel (22.12.2026, «Mit Lichtgeschwindigkeit durchs Universum»). Der Rumpf liegt VOR Oxi, die Glaskuppel zeichnet ablaeufe.kapsel_glas()."""
@M('lichtkapsel', (4.3, 2.3, 0, -.42), 12, anim='still_an', px=760, step=2)
def _(J):
    Wm, Or, Dk, Gl = mat('f4f6ff', .22, coat=1), mat('ff7a1e', .25, coat=1), mat('2a2350', .35, coat=.6), mat('5fd8ff', .3, emit=1.6)
    e = empty(ROOT)
    lathe([(1.42, .02), (1.50, -.02), (1.50, -.10), (1.44, -.34), (1.22, -.68), (.86, -.94), (.42, -1.08), (0, -1.12)], Wm, e, sy=.80, n=96)
    torus(1.46, .085, Or, e, (0, 0, .0), scale=(1, .80, 1)); torus(1.355, .035, Gl, e, (0, 0, -.44), scale=(1, .82, 1)); torus(1.06, .05, Or, e, (0, 0, -.82), scale=(1, .82, 1))
    for s in (-1, 1):      # Fluegel und Triebwerke
        outline([(s*1.30, .02), (s*1.98, -.26), (s*2.06, -.62), (s*1.86, -.60), (s*1.16, -.52)][::s], .12, Or, e, (0, .05, 0), .05)
        cyl(.20, .62, Dk, e, (s*1.72, .12, -.46), (0, 0, 0), bev=.06); cyl(.15, .10, Gl, e, (s*1.72, .12, -.80), (0, 0, 0), bev=.02)
        sph(.115, Gl, e, (s*.78, -.98, -.52), scale=(1, .5, 1))
    cyl(.34, .10, Dk, e, (0, -1.13, -.42), (rad(82), 0, 0), bev=.04); o = outline([(0, .22), (.06, .07), (.21, .06), (.09, -.04), (.13, -.19), (0, -.10), (-.13, -.19), (-.09, -.04), (-.21, .06), (-.06, .07)], .06, Or, e, (0, -1.20, -.42), .02)
    def an(t): e.rotation_euler = (rad(1.2*sn(t*6.283)), rad(1.6*sn(t*6.283)), 0)
    return an
