"""Musik, Geräusche und Mischung für «Mond verschwindet»: stille Nacht, Meer, Gefahr beim Kippen, warmes Ende."""
import json, math, re, sys
import numpy as np, soundfile as sf
from scipy.signal import oaconvolve, butter, sosfilt

SR = 44100
BASE = "/home/claude/fx/long/mond-weg"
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
CH.update({"D": [50, 54, 57, 62], "G": [43, 50, 55, 59], "Em": [40, 52, 55, 59], "Bm": [47, 54, 57, 62], "Cmaj7": [48, 52, 55, 59], "Fmaj7": [41, 48, 52, 57]})
PROG = {0: ["Am", "Fmaj7", "C", "G"], 1: ["Am", "Em", "Fmaj7", "C"], 2: ["C", "G", "Am", "F"], 3: ["Dm", "Am", "Bb", "A"], 4: ["F", "C", "Dm", "Bb"],
        5: ["Em", "Cmaj7", "G", "D"], 6: ["Dm", "Bb", "Gm", "A"], 7: ["Am", "F", "C", "G"], 8: ["C", "G", "Am", "Fmaj7"]}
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
quiet = [(wt("hook", 0, "Und"), lt0("hook", 2) - 0.3), (wt("nacht", 0, "Richtig"), lt0("nacht", 1) - 0.2), (lt1("wendung", 1), lt0("wendung", 2) + 0.5)]
def is_quiet(t): return any(a <= t < b for a, b in quiet)
energy = {0: 0.9, 1: 0.85, 2: 1.0, 3: 0.8, 4: 1.05, 5: 1.0, 6: 1.1, 7: 1.0, 8: 1.05}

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

def sea(t0, d, g=0.3):      # Brandung
    s = T(d); n = lowpass(rng.standard_normal(len(s)).astype(np.float32), 1400) * (0.35 + 0.65 * np.sin(np.pi * s / 5.2) ** 4) * env_adsr(len(s), 1.0, 1.2)
    add(fx, n, t0, g * 0.35); add(fxR, np.roll(n, int(0.03 * SR)), t0, g * 0.35)
def crickets(t0, d, g=0.05):
    s = T(d); w = np.sin(2 * np.pi * 4300 * s) * (np.sin(2 * np.pi * 26 * s) > 0.2) * (np.sin(2 * np.pi * 0.9 * s) > 0.1) * env_adsr(len(s), 0.8, 0.8)
    w = lowpass(w.astype(np.float32), 6000); add(fx, w, t0, g); add(fxR, w, t0 + 0.02, g * 0.7)
# Einstieg
tb = wt("hook", 0, "blinzelst") + 0.1
crickets(0.2, tb, 0.035); hit(tb + 0.2, 0.5); sub_drone(tb + 0.3, 7, 36.7, 0.16); swell(lt0("teaser", 1), 2.4, 0.5); rumble(lt0("teaser", 0), 4.0, 0.4); whoosh(lt0("teaser", 3), 2.2, 0.2)
swell(title["start"] + 0.15, 2.4, 0.8); boom(title["start"] + 1.2, 0.9)
for c in cards: swell(c["start"] + 0.2, 1.8, 0.5); boom(c["start"] + 0.2, 0.75); shimmer(c["start"] + 0.35, 0.3)
for a_, b_ in zip(segs, segs[1:]):
    if b_["scene"] not in ("__card", "__title") and a_["scene"] not in ("__card", "__title"): whoosh(b_["start"] - 0.45, 0.9, 0.10)
# 1 Nacht
crickets(seg("nacht")["start"], lt0("nacht", 1) - seg("nacht")["start"], 0.03); hit(wt("nacht", 0, "Richtig"), 0.35); hit(wt("nacht", 3, "Jetzt") - 0.1, 0.35); hit(lt0("nacht", 4) - 0.1, 0.45)
shimmer(lt0("sterne", 0) + 0.8, 0.5, 4.0); shimmer(wt("sterne", 2, "Venus"), 0.35); sea(wt("sterne", 3, "Aber"), 5.0, 0.35)
# 2 Meer
sea(lt0("meer", 0) - 0.3, 7.5, 0.45); hit(wt("meer", 3, "sacken") - 0.2, 0.4); rumble(wt("meer", 3, "sacken"), 2.5, 0.4); sea(seg("michel")["start"], 14, 0.35); sea(seg("watt")["start"], 15, 0.35); pop(wt("michel", 0, "15"), 0.12)
# 3 Tiere
rumble(lt0("watt", 3) + 2.6, 2.6, 0.45); rumble(lt0("tiere", 0) + 1.2, 2.4, 0.45); crickets(lt0("tiere", 0) - 0.3, 3.2, 0.03); hit(wt("tiere", 2, "2"), 0.45); crickets(lt0("tiere", 4) - 0.2, 5, 0.03)
for k in range(5): pop(lt0("tiere", 3) + 0.1 + k * 0.45, 0.07, 700)
for k in range(9): pop(wt("korallen", 1, "alle") - 1.0 + k * 0.17, 0.06, 600 + 90 * k)
for k, d in enumerate((0, .55, 1.1, 1.65, 2.2, 2.75, 3.3)): pop(lt0("korallen", 2) + 0.9 + d, 0.08, 500)
# 4 Finsternis
sub_drone(lt0("finsternis", 0) - 0.4, 7, 41.2, 0.14); shimmer(lt0("finsternis", 0), 0.4); pop(wt("finsternis", 3, "Erbse"), 0.15); swell(wt("cadiz", 0, "dunkel"), 2.0, 0.5); boom(wt("cadiz", 0, "dunkel") + 0.1, 0.6); hit(lt0("cadiz", 1) + 0.6, 0.4); hit(wt("cadiz", 2, "Bremse") - 0.2, 0.45)
# 5 Bremse
whoosh(lt0("bremse", 0), 2.6, 0.3); swell(wt("bremse", 1, "kracht"), 2.0, 0.7); boom(wt("bremse", 1, "kracht"), 1.3); rumble(wt("bremse", 1, "kracht"), 4.0, 0.6); shimmer(wt("bremse", 1, "entsteht") + 0.8, 0.35)
for k in range(14): tick(lt0("bremse", 2) + k * 0.33, 0.05, 2400)
for k in range(5): pop(wt("muschel", 1, "Linie") + k * 0.15, 0.09, 800 + 80 * k)
swell(wt("muschel", 4, "Aber"), 1.6, 0.5); boom(wt("muschel", 4, "Aber"), 0.7)
# 6 Achse
shimmer(lt0("achse", 2) + 3.5, 0.25); whoosh(lt0("achse", 4) - 0.1, 1.0, 0.25); sub_drone(lt0("achse", 4), 6, 34.6, 0.16); boom(wt("kipp", 0, "Schock"), 1.0); sub_drone(lt0("kipp", 1), 10, 32.7, 0.16)
rumble(lt0("kipp", 1), 4.5, 0.4); rumble(lt0("kipp", 3), 3.0, 0.5); hit(wt("kipp", 3, "umgefallener"), 0.5); hit(wt("kipp", 4, "Tag"), 0.3); hit(wt("kipp", 4, "Nacht"), 0.4); heartbeat(wt("mars", 2, "War") + 0.2, 0.5); heartbeat(lt1("mars", 2) + 0.2, 0.55)
# 7 Wendung
for k in range(24): tick(lt0("wendung", 0) + k * 0.27, 0.035, 1700 + 500 * (k % 3))
whoosh(wt("wendung", 1, "weg") - 0.2, 0.9, 0.3)
for k in range(5): tick(lt1("wendung", 1) + 0.15 + k * 0.33, 0.09, 1200)
shimmer(wt("wendung", 2, "Aber"), 0.6); hit(wt("wendung", 2, "umgefallen"), 0.3); sea(wt("wendung", 4, "Öltanker") - 0.5, 6, 0.3)
# Fazit
shimmer(wt("fazit", 0, "Ja"), 0.6); hit(wt("fazit", 0, "Ja"), 0.4); whoosh(wt("echt", 0, "haut") - 0.2, 1.2, 0.25)
for k in range(4): tick(lt0("echt", 2) + 0.5 + k * 1.6, 0.08, 2600)
swell(lt0("echt", 4) + 4.0, 3.0, 0.4); rumble(wt("echt", 4, "Vorher"), 4.0, 0.45); crickets(seg("frage")["start"], 5.5, 0.03); shimmer(seg("ende")["start"] + 0.5, 0.3)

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
