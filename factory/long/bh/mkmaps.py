import sys; sys.path.insert(0, "/home/claude/fx/long/bh")
from bhrender import make_map, sky_texture
sky_texture()
V = [("far", 40, 6, 38, 0, 0, 0), ("wide", 60, 9, 34, -9, 1, 0), ("near", 16, 4, 64, 0, 0, 0),
     ("edge", 6.5, 3, 92, 0, 6, 0), ("top", 34, 62, 40, 0, 0, 0), ("tilt", 26, 14, 50, 12, -2, -14)]
for n, r, e, f, y, p, ro in V:
    make_map(n, 1920, 1080, r, e, f, y, p, ro); print("map", n, flush=True)
