"""Score, sound design and mix for long video 1 (cinematic ambient instead of the Shorts beat)."""
import json, math, re, sys
import numpy as np, soundfile as sf
from scipy.signal import oaconvolve, butter, sosfilt

SR = 44100
BASE = "/home/claude/fx/long/sl"
tl = json.load(open(f"{BASE}/timeline.json"))
TOT = tl["total"]; N = int(TOT * SR) + SR
rng = np.random.default_rng(1)

def T(d): return np.arange(int(d * SR), dtype=np.float32) / SR
def note(m): return 440.0 * 2 ** ((m - 69) / 12)
def add(buf, sig, t0, g=1.0):
    s = int(t0 * SR)
    if s < 0: sig = sig[-s:]; s = 0
    e = min(len(buf), s + len(sig))
    if e > s: buf[s:e] += g * sig[:e - s]
def lowpass(x, f, order=2): return sosfilt(butter(order, f, "low", fs=SR, output="sos"), x)
def highpass(x, f, order=2): return sosfilt(butter(order, f, "high", fs=SR, output="sos"), x)
def env_adsr(n, a, r):
    e = np.ones(n, np.float32); na, nr = int(a * SR), int(r * SR)
    if na: e[:na] = np.linspace(0, 1, na) ** 2
    if nr: e[-nr:] *= np.linspace(1, 0, nr) ** 2
    return e

# ------------------------------------------------------------------ time helpers from the timeline
segs = tl["segs"]
def seg(scene): return next(s for s in segs if s["scene"] == scene)
def lt0(scene, i): return seg(scene)["lines"][i]["t0"]
def lt1(scene, i): return seg(scene)["lines"][i]["t1"]
def wt(scene, i, word):
    L = seg(scene)["lines"][i]
    k = next(j for j, x in enumerate(L["words"]) if re.sub(r"[^\wäöüÄÖÜß']", "", x[0]).lower().startswith(word.lower()))
    return L["t0"] + L["words"][k][1]
cards = [s for s in segs if s["scene"] == "__card"]; title = seg("__title")

# ------------------------------------------------------------------ musical plan: (start, chord roots/notes, intensity)
# D minor world: Dm  Bb  F  C  /  Gm  Dm  A  ...
CH = {"Dm": [50, 53, 57, 62], "Bb": [46, 50, 53, 58], "F": [41, 48, 53, 57], "C": [48, 52, 55, 60], "Gm": [43, 50, 55, 58],
      "A": [45, 52, 57, 61], "Am": [45, 52, 57, 60], "Eb": [51, 55, 58, 63], "Fm": [41, 48, 53, 56]}
PROG = {0: ["Dm", "Bb", "Dm", "C"], 1: ["Dm", "Bb", "F", "C"], 2: ["Gm", "Dm", "Bb", "A"], 3: ["Dm", "F", "C", "Bb"],
        4: ["Am", "F", "C", "Gm"], 5: ["Dm", "Eb", "Bb", "A"], 6: ["Dm", "Bb", "Gm", "A"], 7: ["F", "C", "Dm", "Bb"]}
chap_t = [c["start"] for c in tl["chapters"]] + [TOT]

pad = np.zeros(N, np.float32); padR = np.zeros(N, np.float32)
bass = np.zeros(N, np.float32); pluck = np.zeros(N, np.float32); fx = np.zeros(N, np.float32); fxR = np.zeros(N, np.float32)

def pad_chord(t0, dur, notes, g):
    s = T(dur + 2.5); e = env_adsr(len(s), 2.2, 2.4)
    L = np.zeros(len(s), np.float32); R = np.zeros(len(s), np.float32)
    for k, m in enumerate(notes):
        f = note(m)
        for dt, ph, side in ((1.0, 0.0, 0), (1.0035, 1.3, 1), (0.9968, 2.1, 0), (1.0018, 0.4, 1)):
            w = np.sin(2 * np.pi * f * dt * s + ph) + 0.18 * np.sin(4 * np.pi * f * dt * s + ph * 2)
            (L if side == 0 else R)[:] += w * (0.9 if k else 1.0)
        # airy octave
        (R if k % 2 else L)[:] += 0.12 * np.sin(2 * np.pi * f * 2.002 * s + k)
    trem = 1 + 0.06 * np.sin(2 * np.pi * 0.11 * s)
    add(pad, L * e * trem, t0, g * 0.022); add(padR, R * e * trem, t0, g * 0.022)
    sb = T(dur + 1.5); eb = env_adsr(len(sb), 1.0, 1.8)
    add(bass, (np.sin(2 * np.pi * note(notes[0] - 12) * sb) + 0.25 * np.sin(2 * np.pi * note(notes[0] - 24) * sb)) * eb, t0, g * 0.07)

def piano(t0, m, g=0.05, d=2.4):
    s = T(d); f = note(m)
    w = (np.sin(2 * np.pi * f * s) + 0.45 * np.sin(4 * np.pi * f * s) * np.exp(-s * 3) + 0.2 * np.sin(6 * np.pi * f * s) * np.exp(-s * 5))
    w *= np.exp(-s * 1.6) * np.minimum(1, s / 0.004)
    add(pluck, w, t0, g)

# quiet zones: no plucks and softer pads
quiet = [(wt("crossing", 1, "nichts") - 0.3, lt0("crossing", 2) + 0.2), (lt0("singular", 3) - 0.5, lt1("singular", 4) + 1.6)]
def is_quiet(t): return any(a <= t < b for a, b in quiet)
energy = {0: 0.9, 1: 1.0, 2: 1.1, 3: 1.0, 4: 0.9, 5: 0.8, 6: 0.85, 7: 1.0}

for k in range(len(tl["chapters"])):
    a, b = chap_t[k], chap_t[k + 1]
    t = a; prog = PROG[k]; i = 0; bar = 7.2
    while t < b:
        nm = prog[i % len(prog)]; d = min(bar, b - t + 0.3)
        q = is_quiet(t + d / 2)
        pad_chord(t, d, CH[nm], energy[k] * (0.35 if q else 1.0))
        if k not in (0,) and not q:
            ar = CH[nm] + [CH[nm][1] + 12, CH[nm][2] + 12]
            pat = [0, 2, 1, 3, 4, 2, 5, 3] if k % 2 else [0, 3, 2, 4, 1, 5, 2, 3]
            for j in range(int(d / 0.9)):
                tt = t + j * 0.9
                if is_quiet(tt): continue
                if (j + i) % 4 == 3: continue
                piano(tt, ar[pat[j % len(pat)]] + 12, 0.032 * energy[k])
        t += bar; i += 1

# ------------------------------------------------------------------ sound design
def boom(t0, g=1.0, f0=48):
    s = T(3.0); w = np.sin(2 * np.pi * (f0 + 70 * np.exp(-s * 7)) * s) * np.exp(-s * 1.4)
    n = lowpass(rng.standard_normal(len(s)).astype(np.float32), 400) * np.exp(-s * 5) * 0.6
    add(fx, (w + n) * g * 0.55, t0); add(fxR, (w + n) * g * 0.55, t0)
def swell(t_end, d=2.2, g=0.5):
    s = T(d); n = rng.standard_normal(len(s)).astype(np.float32)
    n = lowpass(n, 1800) * (s / d) ** 3
    tone = np.sin(2 * np.pi * (180 + 500 * (s / d) ** 2) * s) * (s / d) ** 4 * 0.25
    add(fx, (n + tone) * g * 0.4, t_end - d); add(fxR, (n * 0.9 + tone) * g * 0.4, t_end - d)
def shimmer(t0, g=0.3, d=3.0):
    s = T(d)
    for k, f in enumerate((1568, 2093, 2637, 3136, 3951)):
        w = np.sin(2 * np.pi * f * s + k) * np.exp(-s * 1.2) * np.minimum(1, (s - k * 0.05).clip(0) / 0.02)
        add(fx if k % 2 else fxR, w, t0 + k * 0.05, g * 0.05)
def whoosh(t0, d=0.9, g=0.25):
    s = T(d); n = rng.standard_normal(len(s)).astype(np.float32)
    lo = lowpass(n, 900); hi = highpass(lowpass(n, 5000), 1500)
    e = np.sin(np.pi * s / d) ** 2
    pan = s / d
    add(fx, (lo * 0.7 + hi * 0.5) * e * (1 - pan * 0.6), t0, g); add(fxR, (lo * 0.7 + hi * 0.5) * e * (0.4 + pan * 0.6), t0, g)
def hit(t0, g=0.5):
    s = T(0.6); w = np.sin(2 * np.pi * (90 + 120 * np.exp(-s * 30)) * s) * np.exp(-s * 9) + lowpass(rng.standard_normal(len(s)).astype(np.float32), 3000) * np.exp(-s * 25) * 0.5
    add(fx, w, t0, g * 0.5); add(fxR, w, t0, g * 0.5)
def tick(t0, g=0.08, f=3200):
    s = T(0.04); w = np.sin(2 * np.pi * f * s) * np.exp(-s * 160)
    add(fx, w, t0, g); add(fxR, w, t0, g)
def heartbeat(t0, g=0.5):
    for dt, gg in ((0, 1), (0.24, 0.7)):
        s = T(0.3); w = np.sin(2 * np.pi * 52 * s) * np.exp(-s * 16); add(fx, w, t0 + dt, g * gg * 0.5); add(fxR, w, t0 + dt, g * gg * 0.5)
def rumble(t0, d=3.0, g=0.5):
    s = T(d); n = lowpass(rng.standard_normal(len(s)).astype(np.float32), 120) * np.sin(np.pi * s / d) * 4
    add(fx, n, t0, g * 0.5); add(fxR, n, t0, g * 0.5)
def shutter(t0, g=0.35):
    for dt in (0, 0.075):
        s = T(0.035); w = highpass(rng.standard_normal(len(s)).astype(np.float32), 1500) * np.exp(-s * 120); add(fx, w, t0 + dt, g); add(fxR, w, t0 + dt, g)
def sub_drone(t0, d, f=36.7, g=0.18):
    s = T(d); e = env_adsr(len(s), 1.5, 1.5)
    w = (np.sin(2 * np.pi * f * s) + 0.4 * np.sin(2 * np.pi * f * 1.5 * s + np.sin(2 * np.pi * 0.2 * s))) * e
    add(fx, w, t0, g); add(fxR, w, t0, g)
def pop(t0, g=0.12, f=900):
    s = T(0.12); w = np.sin(2 * np.pi * (f * 1.6 * np.exp(-s * 30) + f * 0.4) * s) * np.exp(-s * 30); add(fx, w, t0, g); add(fxR, w, t0, g)

# intro: deep drone, first hit when the hole is named
sub_drone(0, lt1("hook", 2) + 2, g=0.22); boom(wt("hook", 1, "Schwarzes") - 0.05, 0.6)
# title + chapter cards
swell(title["start"] + 0.15, 2.4, 0.8); boom(title["start"] + 0.15, 1.1); shimmer(title["start"] + 0.3, 0.6)
for c in cards:
    swell(c["start"] + 0.2, 1.8, 0.55); boom(c["start"] + 0.2, 0.8); shimmer(c["start"] + 0.35, 0.35)
# soft whoosh into every normal scene
for a, b in zip(segs, segs[1:]):
    if b["scene"] not in ("__card", "__title") and a["scene"] not in ("__card", "__title"): whoosh(b["start"] - 0.45, 0.9, 0.16)
# scene-specific
rumble(wt("stern", 2, "Kern") - 0.2, 3.5, 0.9); boom(wt("stern", 2, "Kleiner") + 0.4, 0.5)
hit(wt("horizont", 4, "Punkt"), 0.6)
shutter(wt("eht", 0, "fotografiert")); pop(wt("eht", 1, "2019"), 0.1); pop(wt("eht", 2, "2022"), 0.1)
whoosh(wt("arten", 5, "Jetzt"), 1.6, 0.45); boom(lt1("arten", 5) + 0.3, 0.6)
for k in range(int((lt1("spaghetti", 5) - lt0("fall1", 4)) / 0.9)):
    heartbeat(lt0("fall1", 4) + k * (0.95 - 0.25 * k / 20), 0.55)
hit(wt("spaghetti", 6, "nie"), 0.6)
hit(wt("crossing", 3, "keinen"), 0.8)
for w_ in ("Knall", "Ruck", "Warnung"): pop(wt("crossing", 2, w_), 0.08, 700)
# clocks: the ship's clock ticks steadily, yours slows down
u0 = seg("uhren")["start"]; u1 = seg("uhren")["end"]
t = u0 + 0.3
while t < u1: tick(t, 0.05, 3000); t += 1.0
t, step = u0 + 0.5, 1.0
while t < u1:
    tick(t + 0.5, 0.06, 2100); step *= 1.33; t += step
sub_drone(seg("einfrieren")["start"], seg("einfrieren")["end"] - seg("einfrieren")["start"], 41.2, 0.14)
boom(wt("singular", 0, "Singularität") - 0.2, 0.7)
hit(wt("singular", 1, "versagen"), 0.4)
shimmer(wt("hawking", 7, "Blitz") - 0.05, 0.9); boom(wt("hawking", 7, "Blitz"), 0.5)
swell(wt("paradox", 4, "Informationsparadoxon"), 1.5, 0.5); boom(wt("paradox", 4, "Informationsparadoxon"), 0.7)
shimmer(seg("ende")["start"] + 0.5, 0.3)

# ------------------------------------------------------------------ voice
vo = np.zeros(N, np.float32)
for L in tl["lines"]:
    v, sr = sf.read(L["file"], dtype="float32"); assert sr == SR
    add(vo, v / (np.abs(v).max() + 1e-9) * 0.85, L["t0"])

# ------------------------------------------------------------------ reverb (synthetic stereo hall)
def ir(seed, d=3.2):
    r = np.random.default_rng(seed); s = T(d)
    n = r.standard_normal(len(s)).astype(np.float32) * np.exp(-s * 2.1)
    n = lowpass(n, 6500); n[: int(0.012 * SR)] = 0
    return n / np.sqrt((n ** 2).sum())
IRL, IRR = ir(3), ir(4)
musL = pad + bass * 0.9 + pluck * 0.9; musR = padR + bass * 0.9 + pluck * 1.0
wetL = oaconvolve(musL, IRL)[:N] * 0.55; wetR = oaconvolve(musR, IRR)[:N] * 0.55
musL = musL * 0.8 + wetL; musR = musR * 0.8 + wetR
fxwL = oaconvolve(fx, IRL)[:N] * 0.35; fxwR = oaconvolve(fxR, IRR)[:N] * 0.35
vwet = oaconvolve(vo, IRL[: int(1.2 * SR)] * np.exp(-T(1.2) * 3))[:N] * 0.05

# ------------------------------------------------------------------ ducking, quiet zones, master
k = int(0.35 * SR)
env = np.sqrt(np.convolve(vo ** 2, np.ones(k, np.float32) / k, "same"))
env = env / (env.max() + 1e-9)
duck = 1 - 0.62 * np.clip(env * 6, 0, 1)
qz = np.ones(N, np.float32)
for a, b in quiet:
    ia, ib = int(a * SR), int(b * SR); qz[ia:ib] = 0.12
qz = np.convolve(qz, np.ones(int(0.8 * SR), np.float32) / int(0.8 * SR), "same")
_tt = np.arange(N, dtype=np.float32) / SR; fade_in = np.minimum(1, _tt / 1.5); fade_out = np.clip((TOT - _tt) / 3.0, 0, 1)
mL = (musL * duck * qz * 1.0 + (fx + fxwL) * (1 - 0.35 * np.clip(env * 4, 0, 1)) + vo + vwet) * fade_in * fade_out
mR = (musR * duck * qz * 1.0 + (fxR + fxwR) * (1 - 0.35 * np.clip(env * 4, 0, 1)) + vo + vwet) * fade_in * fade_out
mix = np.stack([mL, mR], 1)
mix = np.tanh(mix * 0.95) * 0.98
sf.write(f"{BASE}/mix.wav", mix[: int(TOT * SR)].astype(np.float32), SR, subtype="PCM_24")
print("mix written", round(TOT, 1), "s  peak", float(np.abs(mix).max()), " music/voice rms", float(np.sqrt((musL ** 2).mean())), float(np.sqrt((vo ** 2).mean())))
