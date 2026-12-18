"""Musik (ElevenLabs-Bibliothek), Effekte und Mischung für «Was wäre, wenn du in Jupiter fällst?»"""
import json, re, sys
import numpy as np, soundfile as sf
from scipy.signal import oaconvolve, butter, sosfilt
sys.path.insert(0, "/home/claude/fx/assets"); import soundlib as SL

SR = 44100
BASE = "/home/claude/fx/long/jupiter-fall"
tl = json.load(open(f"{BASE}/timeline.json"))
TOT = tl["total"]; N = int(TOT * SR) + SR
SL.seed(27)
segs = tl["segs"]
def seg(scene): return next(s for s in segs if s["scene"] == scene)
def lt0(scene, i): return seg(scene)["lines"][i]["t0"]
def lt1(scene, i): return seg(scene)["lines"][i]["t1"]
def wt(scene, i, word):
    L = seg(scene)["lines"][i]
    k = next((j for j, x in enumerate(L["words"]) if re.sub(r"[^\wäöüÄÖÜß']", "", x[0]).lower().startswith(word.lower())), 0)
    return L["t0"] + L["words"][k][1]
cards = [s for s in segs if s["scene"] == "__card"]; title = seg("__title")
ch = [c["start"] for c in tl["chapters"]] + [TOT]

# ------------------------------------------------------------------ Musik: eine Stimmung pro Kapitel, nie zweimal dieselbe hintereinander
moods = ["mysterious", "epic", "upbeat", "suspense", "mysterious", "warm", "epic", "suspense", "warm"]
parts = [(ch[k], ch[k + 1], moods[k]) for k in range(len(tl["chapters"]))]
bed = SL.music_plan(parts, TOT, xf=3.0)
music = np.zeros((N, 2), np.float32); music[:len(bed)] = bed

# ------------------------------------------------------------------ Effekte
fx = np.zeros((N, 2), np.float32)
def S(cat, t, g, i=None): SL.add(fx, SL.sfx(cat, i), t, g)
S("riser", lt0("hook", 1) - 1.5, .25); S("impact", lt0("teaser", 0) - .2, .35)
S("whoosh", wt("teaser", 4, "Spring"), .4)
S("riser", title["start"] - 1.2, .3); S("impact", title["start"] + 1.0, .45)
for c in cards: S("whoosh", c["start"] + .1, .3); S("sparkle", c["start"] + .5, .15)
for a_, b_ in zip(segs, segs[1:]):
    if b_["scene"] not in ("__card", "__title", "ende") and a_["scene"] not in ("__card", "__title"): S("whoosh", b_["start"] - .4, .12)
# 1 Aufprall
S("rocket", lt0("eintritt", 1) - .3, .25); S("riser", lt0("feuer", 0) - 1.0, .3); S("rumble", lt0("feuer", 0), .4); S("explosion", lt0("feuer", 3) + .2, .2); S("hit", wt("feuer", 4, "Fallschirm"), .35)
# 2 Wolken
S("space_ambience_loop", lt0("wolken", 3), .12); S("boing", wt("fleck", 2, "Rucksack"), .12)
# 3 Gewitter
S("glitch", lt0("stink", 1), .1); S("rumble", lt0("blitze", 0), .35); S("crack", lt0("blitze", 2) + .3, .35); S("crack", lt0("blitze", 2) + 2.1, .25)
# 4 58 Minuten
S("radio", lt0("galileo", 2), .15); S("radio", lt0("galileo", 3), .12); S("tick_loop", lt0("galileo", 4) - .5, .12); S("wrong", wt("galileo", 4, "Dann"), .25)
# 5 Meer
S("rumble", lt0("meer", 1), .3); S("sting", lt0("ufer", 1), .2)
# 6 Metall
S("impact", lt0("metall", 2) + 1.5, .35); S("sparkle", lt0("metall", 3), .2); S("glitch", lt0("magnet", 2), .12)
# 7 Kern
S("drumroll", lt0("kern", 2), .15); S("sting", lt0("kern", 3) + .5, .3); S("explosion", lt0("brei", 4) + 1.5, .2)
# Fazit
S("impact", lt0("fazit", 1), .35); S("crack", lt0("fazit", 2) + 1.0, .25); S("sparkle", lt0("fazit", 4) + 1.0, .2); S("rocket", lt0("echt", 1), .15); S("correct", lt0("frage", 0), .15)

# ------------------------------------------------------------------ Stimme
vo = np.zeros(N, np.float32)
def add1(buf, sig, t0, g=1.0):
    s = int(t0 * SR); e = min(len(buf), s + len(sig))
    if e > s: buf[s:e] += g * sig[:e - s]
for L in tl["lines"]:
    v, sr = sf.read(L["file"], dtype="float32"); assert sr == SR
    if v.ndim == 2: v = v.mean(1)
    add1(vo, v / (np.abs(v).max() + 1e-9) * 0.85, L["t0"])

# ------------------------------------------------------------------ Ducking (~15 dB unter der Stimme), ruhige Stellen, Master
k = int(0.35 * SR); env = np.sqrt(np.convolve(vo ** 2, np.ones(k, np.float32) / k, "same")); env = env / (env.max() + 1e-9)
vr, mr = SL.rms(vo), SL.rms(music, active=False)
gm = vr / mr * 10 ** (-11 / 20)                       # Musik ohne Stimme 11 dB unter der Stimme, beim Sprechen nochmals tiefer
duck = 1 - 0.45 * np.clip(env * 6, 0, 1)
quiet = [(lt1("galileo", 4) - 1.0, lt0("funk", 0)), (lt0("kern", 1) - .2, lt1("kern", 1) + .6), (lt0("fazit", 0) - .3, lt1("fazit", 0) + .5)]
qz = np.ones(N, np.float32)
for a, b in quiet: qz[int(a * SR):int(b * SR)] = .3
qz = np.convolve(qz, np.ones(int(.8 * SR), np.float32) / int(.8 * SR), "same")
tt = np.arange(N, dtype=np.float32) / SR; fade = np.minimum(1, tt / 1.0) * np.clip((TOT - tt) / 3.0, 0, 1)
fxd = 1 - .35 * np.clip(env * 4, 0, 1)
mix = (music * (gm * duck * qz)[:, None] + fx * fxd[:, None] * .8 + vo[:, None]) * fade[:, None]
mix = np.tanh(mix * .95) * .98
sf.write(f"{BASE}/mix.wav", mix[: int(TOT * SR)].astype(np.float32), SR, subtype="PCM_24")
print("mix written", round(TOT, 1), "s  peak", float(np.abs(mix).max()), " gm", round(gm, 3))
