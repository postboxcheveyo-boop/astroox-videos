"""Renders frames of the ray-traced black hole from a precomputed lens map (bhmap.c):
lensed star sky + up to three images of a rotating, Doppler-shifted accretion disk, bloom and tone mapping."""
import os, subprocess, math
import numpy as np, cv2

HERE = os.path.dirname(os.path.abspath(__file__))
NP = 11
RIN, ROUT = 6.0, 22.0

def make_map(name, W, H, r_obs, elev, fov, yaw=0, pitch=0, roll=0, rin=RIN, rout=ROUT):
    fn = f"{HERE}/maps/{name}_{W}x{H}.bin"
    if not os.path.exists(fn):
        os.makedirs(f"{HERE}/maps", exist_ok=True)
        if not os.path.exists(f"{HERE}/bhmap"):      # binary is not in the repo: build it once
            subprocess.run(["gcc", "-O3", "-march=native", "-ffast-math", "-o", f"{HERE}/bhmap", f"{HERE}/bhmap.c", "-lm"], check=True)
        subprocess.run([f"{HERE}/bhmap", str(W), str(H), str(r_obs), str(elev), str(fov), str(yaw), str(pitch), str(roll), str(rin), str(rout), fn + ".tmp"], check=True)
        os.replace(fn + ".tmp", fn)
    return np.fromfile(fn, np.float32).reshape(H, W, NP)

# ------------------------------------------------------------------ textures
def _noise(h, w, ch, cw, seed):
    r = np.random.default_rng(seed).random((ch + 1, cw + 1)).astype(np.float32); r[:, -1] = r[:, 0]
    return cv2.resize(r, (w, h), interpolation=cv2.INTER_CUBIC)

def sky_texture(TW=8192, TH=4096, seed=3):
    fn = f"{HERE}/sky_{TW}.png"
    if os.path.exists(fn): return cv2.imread(fn)[:, :, ::-1].copy()
    rng = np.random.default_rng(seed)
    n = np.array([0.25, 0.55, 0.80], np.float32); n /= np.linalg.norm(n)
    # low-frequency noise fields at quarter size, upscaled per stripe (memory-lean)
    qh, qw = TH // 4, TW // 4
    fb = sum(_noise(qh, qw, 6 * 2 ** o, 12 * 2 ** o, seed + o) / 2 ** o for o in range(6)) / 1.97
    dust = sum(_noise(qh, qw, 10 * 2 ** o, 20 * 2 ** o, seed + 20 + o) / 2 ** o for o in range(5)) / 1.94
    neb = sum(_noise(qh, qw, 3 * 2 ** o, 6 * 2 ** o, seed + 40 + o) / 2 ** o for o in range(4)) / 1.9
    fb, dust, neb = (cv2.resize(x, (TW, TH), interpolation=cv2.INTER_LINEAR) for x in (fb, dust, neb))
    img = np.zeros((TH, TW, 3), np.uint8)
    ph = ((np.arange(TW, dtype=np.float32) + 0.5) / TW * 2 * np.pi - np.pi)[None, :]
    def latf(y0, y1):
        th = ((np.arange(y0, y1, dtype=np.float32) + 0.5) / TH * np.pi)[:, None]
        return np.arcsin(np.clip(np.sin(th) * np.cos(ph) * n[0] + np.sin(th) * np.sin(ph) * n[1] + np.cos(th) * n[2], -1, 1))
    for y0 in range(0, TH, 256):
        y1 = min(TH, y0 + 256); lat = latf(y0, y1); sl = slice(y0, y1)
        band = np.exp(-(lat / 0.20) ** 2) * (0.55 + 0.9 * fb[sl]) * (1 - 0.75 * np.clip((dust[sl] - 0.45) * 3, 0, 1) * np.exp(-(lat / 0.08) ** 2))
        core = np.exp(-((ph - 0.9) ** 2) / 0.35) * np.exp(-(lat / 0.12) ** 2)
        im = np.empty((y1 - y0, TW, 3), np.float32)
        for c, (b0, bb, cc, nn) in enumerate(zip((0.010, 0.012, 0.022), (0.11, 0.095, 0.10), (0.16, 0.12, 0.08), (0.35, 0.10, 0.30))):
            im[..., c] = b0 + band * bb + core * cc + np.clip(neb[sl] - 0.55, 0, 1) ** 2 * nn * 0.5
        img[sl] = (np.clip(im, 0, 1) * 255).astype(np.uint8)
    del fb, dust, neb
    N = 60000
    u = rng.random(N); v = rng.random(N)
    ys = (np.arccos(1 - 2 * v) / np.pi * TH).astype(int).clip(0, TH - 1); xs = (u * TW).astype(int)
    th_s = (ys + 0.5) / TH * np.pi; ph_s = (xs + 0.5) / TW * 2 * np.pi - np.pi
    lat_s = np.arcsin(np.clip(np.sin(th_s) * np.cos(ph_s) * n[0] + np.sin(th_s) * np.sin(ph_s) * n[1] + np.cos(th_s) * n[2], -1, 1))
    keep = rng.random(N) < 0.35 + 0.65 * np.exp(-(lat_s / 0.3) ** 2)
    ys, xs = ys[keep], xs[keep]
    mag = rng.pareto(1.8, len(xs)) + 0.25
    temps = rng.choice(np.array([(255, 190, 140), (255, 225, 200), (255, 250, 245), (210, 225, 255), (180, 205, 255)]), len(xs))
    over = np.zeros((TH, TW, 3), np.float32)
    for x, y, m, c in zip(xs, ys, mag, temps):
        b = min(1.0, 0.13 * m)
        stretch = 1 / max(0.15, math.sin((y + 0.5) / TH * math.pi))  # equirect stretch near poles
        r = 0.55 + min(1.4, 0.22 * m)
        cv2.ellipse(over, (int(x * 16), int(y * 16)), (int(r * 16 * min(stretch, 6)), int(r * 16)), 0, 0, 360,
                    tuple(float(ci) / 255 * b for ci in c), -1, cv2.LINE_AA, 4)
        if m > 6:
            cv2.circle(over, (int(x * 16), int(y * 16)), int(r * 2.5 * 16), tuple(float(ci) / 255 * 0.05 for ci in c), -1, cv2.LINE_AA, 4)
    over *= 255
    img = cv2.add(img.astype(np.float32), over, dst=over); del over
    img = np.clip(img, 0, 255).astype(np.uint8)
    cv2.imwrite(fn, img[:, :, ::-1])
    return img

def disk_texture(NR=512, NPH=4096, seed=9):
    rr = np.linspace(0, 1, NR)[:, None]
    t = np.zeros((NR, NPH), np.float32)
    for o in range(6):  # streaks: fine in radius, long along the orbit
        t += _noise(NR, NPH, 8 * 2 ** o, 3 * 2 ** o, seed + o) / 2 ** (o * 0.8)
    t /= t.max()
    clumps = sum(_noise(NR, NPH, 6 * 2 ** o, 24 * 2 ** o, seed + 30 + o) / 2 ** o for o in range(4)) / 1.9
    tex = 0.18 + 1.1 * t ** 1.8 * (0.45 + 0.8 * clumps)
    return tex.astype(np.float32)

def blackbody(Tk):
    """approximate RGB (0..1) of a black body at temperature Tk (vectorised, Tanner Helland fit)"""
    t = np.clip(Tk, 1000, 40000) / 100 + 1e-6
    r = np.where(t <= 66, 1.0, np.clip(329.698727446 * (t - 60) ** -0.1332047592 / 255, 0, 1))
    g = np.where(t <= 66, np.clip((99.4708025861 * np.log(t) - 161.1195681661) / 255, 0, 1),
                 np.clip(288.1221695283 * (t - 60) ** -0.0755148492 / 255, 0, 1))
    b = np.where(t >= 66, 1.0, np.where(t <= 19, 0.0, np.clip((138.5177312231 * np.log(t - 10) - 305.0447927307) / 255, 0, 1)))
    return np.stack([r, g, b], -1)

# ------------------------------------------------------------------ view
class BHView:
    def __init__(self, name, W, H, r_obs, elev, fov, yaw=0, pitch=0, roll=0, sky=None, disk_on=True, beaming=3.0, tcol=1.0):
        m = make_map(name, W, H, r_obs, elev, fov, yaw, pitch, roll)
        self.W, self.H = W, H
        sky = sky if sky is not None else sky_texture()
        TH, TW = sky.shape[:2]
        th, ph = m[..., 0], m[..., 1]
        cap = th < 0
        mx = ((ph + np.pi) / (2 * np.pi) * TW).astype(np.float32); my = (th / np.pi * TH).astype(np.float32)
        self.sky = cv2.remap(sky, mx, my, cv2.INTER_LINEAR, borderMode=cv2.BORDER_WRAP).astype(np.float32) / 255
        self.sky[cap] = 0
        self.cap = cap
        self.tex = disk_texture(); NR, NPH = self.tex.shape
        self.layers = []
        if disk_on:
            for k in range(3):
                r = m[..., 2 + 3 * k]; idx = np.nonzero(r > 0)
                if len(idx[0]) == 0: continue
                r1, psi, g = r[idx], m[..., 3 + 3 * k][idx], m[..., 4 + 3 * k][idx]
                x = (r1 - RIN) / (ROUT - RIN)
                prof = np.clip((r1 - RIN) / 1.6, 0, 1) ** 1.5 * (RIN / r1) ** 1.9 * np.clip((ROUT - r1) / 5, 0, 1)
                T0 = 5400 * (RIN / r1) ** 0.6 * tcol
                col = blackbody(T0 * np.clip(g, 0.3, 2.5) ** 0.8) * (prof * np.clip(g, 0.2, 3) ** beaming)[:, None]
                alpha = np.clip(0.95 * np.clip((r1 - RIN) / 0.8, 0, 1) * np.clip((ROUT - r1) / 4, 0, 1), 0, 1)
                ri = (x * (NR - 1)).clip(0, NR - 1).astype(np.int32)
                pi = ((psi + np.pi) / (2 * np.pi) * NPH).astype(np.float32)
                om = (r1 ** -1.5 / (2 * np.pi) * NPH).astype(np.float32)
                self.layers.append(dict(idx=idx, col=col.astype(np.float32), alpha=alpha.astype(np.float32), ri=ri, pi=pi, om=om))
        # disk drawn back to front: highest-order image first
        self.layers = self.layers[::-1]

    def render(self, t, exposure=1.25, disk_gain=1.0, spin=6.0, bloom=0.55, sky_gain=1.0):
        img = self.sky * sky_gain if sky_gain != 1.0 else self.sky.copy()
        NR, NPH = self.tex.shape
        for L in self.layers:
            pidx = ((L["pi"] - L["om"] * (t * spin)) % NPH).astype(np.int32) % NPH
            v = self.tex[L["ri"], pidx]
            a = (L["alpha"] * np.clip(v * 1.2, 0, 1))[:, None]
            img[L["idx"]] = img[L["idx"]] * (1 - a) + L["col"] * (v[:, None] * disk_gain * 2.2)
        return tonemap(img, exposure, bloom)

def tonemap(img, exposure=1.6, bloom=0.55):
    H, W = img.shape[:2]
    if bloom > 0:
        q = cv2.resize(img, (W // 4, H // 4), interpolation=cv2.INTER_AREA)
        hi = np.clip(q - 0.35, 0, None)
        b1 = cv2.GaussianBlur(hi, (0, 0), 4); b2 = cv2.GaussianBlur(cv2.resize(hi, (W // 16, H // 16), interpolation=cv2.INTER_AREA), (0, 0), 5)
        b = b1 * 0.6 + cv2.resize(b2, (W // 4, H // 4), interpolation=cv2.INTER_LINEAR) * 1.2
        img = img + cv2.resize(b, (W, H), interpolation=cv2.INTER_LINEAR) * bloom
    out = 1 - np.exp(-img * exposure)
    lum = out.mean(axis=2, keepdims=True); out = lum + (out - lum) * 1.25   # a little extra saturation
    return (np.clip(out, 0, 1) ** (1 / 1.12) * 255).astype(np.uint8)

if __name__ == "__main__":
    import time, sys
    W, H = int(sys.argv[1]), int(sys.argv[2])
    t0 = time.time(); v = BHView("test_far", W, H, 40, 6, 38); print("init", time.time() - t0)
    for tt in (0, 1.0):
        t0 = time.time(); im = v.render(tt); print("frame", time.time() - t0)
    cv2.imwrite(f"{HERE}/test_far.png", im[:, :, ::-1])
