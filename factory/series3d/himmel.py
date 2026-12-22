"""Berechnete Himmelsobjekte als Requisiten: python3 himmel.py /home/claude/props3d [name,...]
schwarzes_loch (echte Lichtkruemmung nach Schwarzschild, 60 Bilder Schleife), galaxie_* / nebel_* (Standbilder fuer P.galaxie / P.nebel), nova (Ablauf, 45 Bilder), wurmloch (Schleife)."""
import sys, os, json, math, numpy as np, cv2
OUT = sys.argv[1]; ONLY = sys.argv[2].split(",") if len(sys.argv) > 2 else None
def save(name, frames, **k):
    d = f"{OUT}/{name}"; os.makedirs(d, exist_ok=True)
    for i, f in enumerate(frames): cv2.imwrite(f"{d}/{i:04d}.png", f, [cv2.IMWRITE_PNG_COMPRESSION, 4]); h, w = f.shape[:2]
    json.dump(dict(kind=name, frames=i + 1, px=1, size=[w, h], **k), open(f"{d}/meta.json", "w")); print("PROP", name, i + 1, flush=True)
def glow(rgb, a=None):     # Licht (0..n, RGB linear) -> BGRA mit passender Deckkraft
    c = 1 - np.exp(-np.maximum(rgb, 0)); c = c ** (1 / 1.6); m = c.max(-1); al = m if a is None else np.maximum(m, a); q = c / np.maximum(al, 1e-3)[..., None]; return np.dstack([q[..., ::-1] * 255, al * 255]).clip(0, 255).astype(np.uint8)
def n2(seed, h, w, o=6, base=3, per=False):
    r = np.random.default_rng(seed); n = np.zeros((h, w), np.float32)
    for k in range(o):
        c = base * 2 ** k; g = r.random((c, c)).astype(np.float32); g = np.pad(g, 2, mode="wrap"); b = cv2.resize(g, (int(w * (c + 4) / c) + 1, int(h * (c + 4) / c) + 1), interpolation=cv2.INTER_CUBIC); y, x = int(2 * h / c), int(2 * w / c); n += b[y:y + h, x:x + w] / 1.8 ** k
    n -= n.min(); return n / n.max()
def schwarzes_loch(n=60, W=900, H=640, neig=81):
    r0, th = 30., math.radians(neig); cam = np.array([math.sin(th) * r0, 0, math.cos(th) * r0]); f = -cam / r0; rt = np.array([0, 1., 0]); up = np.cross(rt, f) * -1; up = up if up[2] > 0 else -up
    X, Y = np.meshgrid((np.arange(W) + .5) / W * 2 - 1, 1 - (np.arange(H) + .5) / H * 2); sc = .80; D = f + rt * (X * sc)[..., None] + up * (Y * sc * H / W)[..., None]; D /= np.linalg.norm(D, axis=-1, keepdims=True); e1 = cam / r0; dr = D @ e1; e2 = D - dr[..., None] * e1; ps = np.linalg.norm(e2, axis=-1); e2 /= np.maximum(ps, 1e-9)[..., None]
    u = np.full((H, W), 1 / r0); du = -dr / np.maximum(ps, 1e-9) / r0; h = .018; live = np.ones((H, W), bool); fall = np.zeros((H, W), bool); z0 = np.full((H, W), e1[2]); hits = [[np.zeros((H, W)), np.zeros((H, W)), np.zeros((H, W), bool)] for _ in range(3)]; cnt = np.zeros((H, W), int); ph = 0.
    for _ in range(int(4.2 * math.pi / h)):
        a = lambda q: -q + 3 * q * q
        k1, l1 = du, a(u); k2, l2 = du + h / 2 * l1, a(u + h / 2 * k1); k3, l3 = du + h / 2 * l2, a(u + h / 2 * k2); k4, l4 = du + h * l3, a(u + h * k3); u1 = np.where(live, u + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4), u); du = np.where(live, du + h / 6 * (l1 + 2 * l2 + 2 * l3 + l4), du); ph += h
        z = math.cos(ph) * e1[2] + math.sin(ph) * e2[..., 2]; cr = live & (z * z0 < 0) & (u1 > 0)
        if cr.any():
            r = 1 / np.maximum(u1, 1e-6); ok = cr & (r > 5.2) & (r < 17); x_ = math.cos(ph) * e1[0] + math.sin(ph) * e2[..., 0]; y_ = math.cos(ph) * e1[1] + math.sin(ph) * e2[..., 1]; az = np.arctan2(y_, x_)
            for i in range(3): m = ok & (cnt == i); hits[i][0][m] = r[m]; hits[i][1][m] = az[m]; hits[i][2] |= m
            cnt[ok] += 1
        z0 = np.where(np.abs(z) > 1e-9, z, z0); u = u1; f_ = live & (u > .5); fall |= f_; live &= ~f_ & (u > 1e-3)
        if not live.any(): break
    fall |= live; T = n2(5, 512, 1024, 7, 4); fr = []; sh = cv2.GaussianBlur(fall.astype(np.float32), (0, 0), 1.0)
    for k in range(n):
        C = np.zeros((H, W, 3)); tr = np.ones((H, W))
        for r, az, m in hits:
            q = (az * 3 / (2 * math.pi) + 6 / np.maximum(r, 1) * 1.6 - k / n) % 1; t = cv2.remap(T, (q * 1023).astype(np.float32), (np.clip((r - 5) / 12, 0, 1) * 511).astype(np.float32), cv2.INTER_LINEAR, borderMode=cv2.BORDER_WRAP); v = np.sqrt(1 / np.maximum(r - 2, 1)); g = np.sqrt(np.clip(1 - 3 / np.maximum(r, 3.1), 0, 1)) / (1 - v * np.sin(az) * -math.sin(th) * .85)
            I = np.where(m, np.clip((r - 5.2) / .9, 0, 1) * np.clip((17 - r) / 6, 0, 1) * (7.5 / np.maximum(r, 5)) ** 2.0 * (.35 + 1.5 * t ** 1.6) * g ** 3.0 * 3.0, 0); w_ = np.clip(1.15 * g * (9 / np.maximum(r, 5)) ** .4, .4, 2); C += (I * tr)[..., None] * np.stack([1.0 + 0 * w_, .46 * w_ ** 1.2, .15 * w_ ** 2.4], -1); tr *= np.where(m, .25, 1)
        C = C.astype(np.float32); C += cv2.GaussianBlur(C, (0, 0), 7) * .35 + cv2.GaussianBlur(C, (0, 0), 26) * .30; fr.append(glow(C * 1.15, sh))
    return fr
def spirale(seed, arme=2, wind=3.2, kern=(1, .82, .55), blau=(.55, .72, 1.25), rosa=.5, balken=0., N=1100, streu=.30, n=420000):
    r_ = np.random.default_rng(seed); R = N / 2 * .94; r = np.minimum(r_.exponential(.30, n), 1.02) ; ang = r_.integers(0, arme, n) * 2 * math.pi / arme + wind * np.log(r + .10) + r_.normal(0, streu / (r + .35) * .55, n)
    if balken: m = r < balken; ang = np.where(m, r_.integers(0, 2, n) * math.pi + wind * math.log(balken + .10) + r_.normal(0, .16, n), ang)
    fe = r_.random(n) < .22; ang = np.where(fe, r_.uniform(0, 6.283, n), ang); x = N / 2 + R * r * np.cos(ang); y = N / 2 + R * r * np.sin(ang); C = np.zeros((N, N, 3), np.float32); k = np.clip(r * 1.9 + r_.normal(0, .15, n), 0, 1)[:, None]; col = np.array(kern) * (1 - k) + np.array(blau) * k; b = r_.lognormal(-.6, .9, n)[:, None] * .16; ok = (x > 1) & (x < N - 2) & (y > 1) & (y < N - 2)
    np.add.at(C, (y[ok].astype(int), x[ok].astype(int)), (col * b)[ok]); G = cv2.GaussianBlur(C, (0, 0), 1.0) * 2.2 + cv2.GaussianBlur(C, (0, 0), 5) * 2.4 + cv2.GaussianBlur(C, (0, 0), 20) * 1.8
    m = int(n * .0012); i = r_.choice(np.nonzero((r > .22) & (r < .85) & ~fe)[0], m); P = np.zeros((N, N), np.float32); np.add.at(P, (y[i].astype(int), x[i].astype(int)), 1); G += cv2.GaussianBlur(P, (0, 0), 3.2)[..., None] * 26 * rosa * np.array([1.1, .25, .5])
    yy, xx = np.mgrid[0:N, 0:N].astype(np.float32); d = np.hypot(xx - N / 2, yy - N / 2) / R; an = np.arctan2(yy - N / 2, xx - N / 2); st = np.cos(arme * (an - wind * np.log(d + .10)) + 1.0); du = np.clip((st - .45) * 2, 0, 1) * np.clip(n2(seed + 1, N, N, 6, 6) * 1.8 - .4, 0, 1) * np.clip((d - .10) * 6, 0, 1); G *= (1 - .75 * du)[..., None] * np.array([1, .93, .86]) ** (du[..., None] * 3)
    G += (np.exp(-(d / .09) ** 1.4) * 2.4 + np.exp(-d / .11) * .6)[..., None] * np.array(kern); return glow(G * 1.5 * np.clip((1.0 - d) * 7, 0, 1)[..., None])
def nebel(seed, F, N=1000, form="wolke"):
    yy, xx = np.mgrid[0:N, 0:N].astype(np.float32) / N * 2 - 1; w1, w2 = n2(seed, N, N, 7, 3), n2(seed + 1, N, N, 7, 3); mx = ((xx + 1) / 2 * N + 260 * (w1 - .5)).astype(np.float32); my = ((yy + 1) / 2 * N + 260 * (w2 - .5)).astype(np.float32); a = cv2.remap(n2(seed + 2, N, N, 8, 3), mx, my, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT); b = cv2.remap(n2(seed + 3, N, N, 8, 4), my, mx, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT); d = np.hypot(xx, yy) + .5 * (w1 - .5); an = np.arctan2(yy, xx)
    m = dict(wolke=np.clip(1.05 - d * 1.15, 0, 1) ** .9, ring=np.exp(-((d - .5) / .13) ** 2) + .25 * np.exp(-(d / .5) ** 2), bumerang=np.exp(-((np.abs(np.sin(an)) - .95) / .38) ** 2) * np.exp(-(d / .55) ** 2) * 1.6 + np.exp(-(d / .12) ** 2) * 2, krabbe=np.clip(.95 - np.hypot(xx, yy * 1.35) - .4 * (w1 - .5), 0, 1) ** .7)[form]
    fil = np.exp(-((a - .5) / .045) ** 2); C = (m * np.clip(a * 1.9 - .55, 0, 2) ** 1.7)[..., None] * np.array(F[0]) * 1.6 + (m * np.clip(b * 1.9 - .6, 0, 2) ** 1.7)[..., None] * np.array(F[1]) * 1.5 + (m * fil)[..., None] * np.array(F[2]) * (.9 if form != "krabbe" else 1.5); C *= (1 - .6 * np.clip((w2 - .56) * 5, 0, 1) * (form == "wolke"))[..., None]
    r_ = np.random.default_rng(seed); S = np.zeros((N, N), np.float32); q = 130; S[r_.integers(60, N - 60, q), r_.integers(60, N - 60, q)] = r_.lognormal(0, 1, q); S = cv2.GaussianBlur(S, (0, 0), 1.3) * 9 + cv2.GaussianBlur(S, (0, 0), 6) * 14; C += (S * np.clip(1.1 - np.hypot(xx, yy), 0, 1))[..., None] * np.array([.95, .97, 1.1]); return glow((C + cv2.GaussianBlur(C.astype(np.float32), (0, 0), 18) * .5) * np.clip((1 - np.hypot(xx, yy)) * 6, 0, 1)[..., None])
def nova(n=45, N=900):
    yy, xx = np.mgrid[0:N, 0:N].astype(np.float32) / N * 2 - 1; d = np.hypot(xx, yy); an = np.arctan2(yy, xx); w = n2(9, 512, 1024, 7, 6); fr = []; q = ((an / 6.2832 + .5) * 1023).astype(np.float32)
    for k in range(n):
        u = k / (n - 1); R = .92 * (1 - math.exp(-3.2 * u)); t = cv2.remap(w, q, np.clip(d / max(R, .02) * 300, 0, 511).astype(np.float32), cv2.INTER_LINEAR); ed = R * (.80 + .36 * t); sh = np.exp(-((d - ed * .92) / (.02 + .10 * R)) ** 2) * (.4 + 1.5 * t); inn = np.clip(1 - d / np.maximum(ed, .01), 0, 1) ** .6 * (t ** 1.5) * 1.6 * (1 - .5 * u); core = np.exp(-(d / (.05 + .30 * math.exp(-9 * u))) ** 2) * (1.2 + 9 * math.exp(-7 * u)); st = np.exp(-(np.minimum(np.abs(xx), np.abs(yy)) / .006) ** 1.2) * np.exp(-d / .5) * 3 * math.exp(-6 * u); a = 1 - max(0, (u - .72) / .28) ** 1.5
        fr.append(glow(((sh * 1.8)[..., None] * np.array([1.2, .45 + .2 * (1 - u), .18 + .5 * u]) + inn[..., None] * np.array([.75, .5, 1.1]) + (core + st)[..., None] * np.array([1.1, 1.05, 1.0])) * a * np.clip((1 - d) * 9, 0, 1)[..., None]))
    return fr
def wurmloch(n=60, N=760):
    yy, xx = np.mgrid[0:N, 0:N].astype(np.float32) / N * 2 - 1; d = np.hypot(xx, yy); an = np.arctan2(yy, xx); w = np.tile(n2(12, 512, 512, 7, 4), (1, 1)); fr = []
    for k in range(n):
        u = k / n; v = (np.log(np.maximum(d, .02)) * .55 + u) % 1; q = (an / 6.2832 * 2 + np.log(np.maximum(d, .02)) * .45) % 1; t = cv2.remap(w, (q * 511).astype(np.float32), (v * 511).astype(np.float32), cv2.INTER_LINEAR, borderMode=cv2.BORDER_WRAP); m = np.clip((.94 - d) * 9, 0, 1); I = np.clip(t * 1.8 - .55, 0, 2) ** 1.6 * m * (.35 + 1.5 * d); ring = np.exp(-((d - .90) / .035) ** 2) * 1.6; kern = np.exp(-(d / .13) ** 2) * 2.4
        fr.append(glow(I[..., None] * np.array([.55, .5, 1.5]) * 1.5 + ring[..., None] * np.array([.6, .85, 1.5]) + kern[..., None] * np.array([1.2, 1.1, 1.3]), np.clip((.92 - d) * 14, 0, 1)))
    return fr
JOBS = dict(schwarzes_loch=schwarzes_loch, galaxie=lambda: [spirale(3, 2, 3.0, balken=.22)], galaxie_andromeda=lambda: [spirale(14, 2, 4.4, (1, .86, .66), (.75, .82, 1.15), .3, 0, streu=.42)], galaxie_blau=lambda: [spirale(25, 3, 2.6, (.95, .9, .8), (.4, .7, 1.4), .9)], galaxie_gold=lambda: [spirale(31, 4, 3.4, (1, .75, .4), (1.1, .75, .5), .4)], nova=nova, wurmloch=wurmloch,
            nebel_rosa=lambda: [nebel(41, ((1.3, .28, .6), (.35, .45, 1.3), (1.2, .7, .9)))], nebel_blau=lambda: [nebel(52, ((.2, .6, 1.4), (.5, .25, 1.2), (.7, 1.1, 1.3)))], nebel_gold=lambda: [nebel(63, ((1.3, .62, .2), (.25, .7, .8), (1.3, 1, .6)))], nebel_gruen=lambda: [nebel(74, ((.25, 1.0, .6), (.2, .45, 1.1), (.8, 1.2, .9)))], nebel_ring=lambda: [nebel(85, ((1.2, .5, .25), (.2, .8, 1.2), (1.2, .9, .7)), form="ring")], nebel_krabbe=lambda: [nebel(96, ((.35, .6, 1.2), (.8, .5, .7), (1.4, .55, .2)), form="krabbe")], nebel_bumerang=lambda: [nebel(107, ((.5, .8, 1.3), (.8, .6, 1.2), (.9, 1.1, 1.3)), form="bumerang")])
for k, f in JOBS.items():
    if (ONLY is None or k in ONLY) and not os.path.exists(f"{OUT}/{k}/meta.json"): save(k, f())
