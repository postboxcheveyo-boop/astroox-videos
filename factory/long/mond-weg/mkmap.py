"""Erdkarte (Natural Earth, gemeinfrei, über npm world-atlas 2.0.2) -> erde_2048.png (Textur) und tansania.json.
Einmalig gelaufen; die Ergebnisse liegen im Ordner. Aufruf: mkmap.py <ordner mit land-50m.json, countries-110m.json>"""
import sys, json, numpy as np, cv2
sys.path.insert(0, "/home/claude/fx/long"); import art
src = sys.argv[1]; out = "/home/claude/fx/long/mond-weg"
def load(f, obj):
    d = json.load(open(f"{src}/{f}")); sx, sy = d["transform"]["scale"]; tx, ty = d["transform"]["translate"]
    arcs = []
    for a in d["arcs"]:
        p = np.cumsum(np.array(a), 0); arcs.append(p * [sx, sy] + [tx, ty])
    def ring(r): return np.concatenate([arcs[i] if i >= 0 else arcs[~i][::-1] for i in r])
    res = []
    for g in d["objects"][obj]["geometries"]:
        polys = g["arcs"] if g["type"] == "MultiPolygon" else [g["arcs"]]
        res.append((g.get("properties", {}).get("name"), [[ring(r) for r in p] for p in polys]))
    return res
W, H = 4096, 2048; m = np.zeros((H, W), np.uint8)
def px(r): return np.stack([(r[:, 0] + 180) / 360 * W, (90 - r[:, 1]) / 180 * H], 1).round().astype(np.int32)
for _, polys in load("land-50m.json", "land"):
    for p in polys: cv2.fillPoly(m, [px(r) for r in p], 255)
m = cv2.resize(m, (2048, 1024), interpolation=cv2.INTER_AREA).astype(np.float32)[..., None] / 255
h, w = 1024, 2048; lat = np.linspace(90, -90, h)[:, None] * np.ones((1, w)); lon = np.linspace(-180, 180, w)[None] * np.ones((h, 1))
n = art.fbm(h, w, 8, 16, 6, 3); n2 = art.fbm(h, w, 5, 10, 5, 8)
def mix(a, b, k): return a * (1 - k[..., None]) + np.array(b) * k[..., None]
L = np.ones((h, w, 3)) * [0.20, 0.42, 0.16]
des = np.exp(-((np.abs(lat) - 23) / 9) ** 2) * np.where((lon > -20) & (lon < 75) | (lon > 112) & (lat < 0) | (lon < -60) & (lon > -75) & (lat < 0) | (lon < -100) & (lat > 0), 1, 0.25)
L = mix(L, [0.76, 0.62, 0.38], np.clip(des * (0.7 + 0.8 * n), 0, 1)); L = mix(L, [0.35, 0.42, 0.28], np.clip((np.abs(lat) - 48) / 14, 0, 1) * 0.7)
L = mix(L, [0.93, 0.95, 0.98], np.clip((np.abs(lat) - 66 + 10 * (n - 0.5)) / 6, 0, 1)); g = (lon > -58) & (lon < -18) & (lat > 60); L = mix(L, [0.93, 0.95, 0.98], g.astype(float) * 0.9)
L = L * (0.75 + 0.5 * n[..., None]); O = np.ones((h, w, 3)) * [0.04, 0.17, 0.42] * (0.8 + 0.5 * n2[..., None])
O = mix(O, [0.85, 0.92, 0.97], np.clip((np.abs(lat) - 76 + 8 * (n - 0.5)) / 4, 0, 1)); c = L * m + O * (1 - m)
cl = np.clip((art.fbm(h, w, 6, 10, 6, 77) - 0.57) * 3.2, 0, 0.6); c = mix(c, [0.97, 0.98, 1.0], cl)
cv2.imwrite(f"{out}/erde_2048.jpg", (np.clip(c, 0, 1) * 255).astype(np.uint8)[..., ::-1], [cv2.IMWRITE_JPEG_QUALITY, 88])
keep = {}
for nm, polys in load("countries-110m.json", "countries"):
    for p in polys:
        r = p[0]
        if nm == "Tanzania": keep["tansania"] = r.round(2).tolist()
for _, polys in load("land-110m.json", "land"):
    for p in polys:
        r = p[0]
        if len(r) > 60 and (abs(r - [20, 5]).sum(1).min() < 30): keep["afrika"] = r.round(2).tolist()
json.dump(keep, open(f"{out}/karte.json", "w")); print({k: len(v) for k, v in keep.items()})
