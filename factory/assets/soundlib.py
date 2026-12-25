"""astroox sound library (ElevenLabs, created 17.12.2026): sound effects + music beds for NEW videos.

    import sys; sys.path.insert(0, "<repo>/factory/assets"); import soundlib as SL
    SL.sfx("whoosh")                 -> stereo float32 array (44.1 kHz), random variant of the category
    SL.sfx("impact", i=0)            -> a specific variant
    SL.music_bed("upbeat", 62.0)     -> stereo bed of exactly 62 s (loops with crossfade, fades out at the end)
    SL.music_plan([(0, 95, "mysterious"), (95, 210, "suspense"), ...], total)  -> moods crossfaded (long videos)
    SL.add(buf, sig, t0, g)          -> mix a mono/stereo signal into a stereo buffer at time t0

Categories: see library.json (whoosh, impact, hit, pop, sparkle, riser, ding, correct, wrong, rumble, heartbeat,
glitch, shutter, boing, oxi_blip, oxi_jump, radio, rocket, explosion, drumroll, sting, crack, tick_loop,
space_ambience_loop). Music moods: mysterious, upbeat, playful, suspense, epic, warm,
plus variants mysterious_2, playful_2, suspense_2, suspense_3 (alternate them between videos, see FACTORY.md).
All effects are peak-normalised to -1 dBFS, music to about -16 LUFS: always set the level with g.
"""
import json, os
import numpy as np, soundfile as sf

SR = 44100
HERE = os.path.dirname(os.path.abspath(__file__))
LIB = json.load(open(os.path.join(HERE, "library.json")))
_cache = {}
_rng = np.random.default_rng(11)

def seed(s):
    """make the random variant choice reproducible per video"""
    global _rng; _rng = np.random.default_rng(s)

def load(rel):
    if rel not in _cache:
        x, sr = sf.read(os.path.join(HERE, rel), dtype="float32", always_2d=True)
        assert sr == SR, (rel, sr)
        if x.shape[1] == 1: x = np.repeat(x, 2, 1)
        _cache[rel] = x[:, :2]
    return _cache[rel]

def categories(): return sorted(LIB["sfx"])
def moods(): return sorted(LIB["music"])

def sfx(cat, i=None, mono=False):
    v = LIB["sfx"][cat]
    e = v[int(_rng.integers(len(v)))] if i is None else v[i % len(v)]
    x = load(e["file"])
    return x.mean(1) if mono else x

def add(buf, sig, t0, g=1.0):
    """buf: (N,2) or (N,), sig: (n,2) or (n,)"""
    s = int(round(t0 * SR))
    if s < 0: sig = sig[-s:]; s = 0
    e = min(len(buf), s + len(sig))
    if e <= s: return
    seg = sig[: e - s]
    if buf.ndim == 2 and seg.ndim == 1: seg = seg[:, None]
    if buf.ndim == 1 and seg.ndim == 2: seg = seg.mean(1)
    buf[s:e] += g * seg

def _xfade(a, b, n):
    w = np.linspace(0, 1, n, dtype=np.float32)[:, None]
    return np.concatenate([a[:-n], a[-n:] * np.sqrt(1 - w) + b[:n] * np.sqrt(w), b[n:]])

def music_bed(mood, dur, start=0.0, fade_in=0.0, fade_out=1.5, xf=3.0):
    """stereo bed of exactly dur seconds. Starts at `start` s of the track (0 = natural intro),
    afterwards loops the steady part (library.json 'loop') with an equal-power crossfade."""
    m = LIB["music"][mood]; x = load(m["file"])
    a, b = int(m["loop"][0] * SR), int(m["loop"][1] * SR); n = int(xf * SR); N = int(round(dur * SR))
    out = x[int(start * SR): b]
    body = x[a:b]
    while len(out) < N + n: out = _xfade(out, body, n)
    out = out[:N].copy()
    if fade_in: k = int(fade_in * SR); out[:k] *= np.linspace(0, 1, k, dtype=np.float32)[:, None] ** 2
    if fade_out: k = min(N, int(fade_out * SR)); out[-k:] *= np.linspace(1, 0, k, dtype=np.float32)[:, None] ** 2
    return out

def music_plan(parts, total, xf=2.5, gains=None):
    """parts: [(t0, t1, mood), ...] covering the video; consecutive moods are crossfaded over xf seconds.
    gains: optional {mood: factor}. Returns a stereo bed of `total` seconds."""
    N = int(round(total * SR)); out = np.zeros((N, 2), np.float32)
    for k, (t0, t1, mood) in enumerate(parts):
        a = max(0.0, t0 - (xf / 2 if k else 0)); b = min(total, t1 + (xf / 2 if k < len(parts) - 1 else 0))
        bed = music_bed(mood, b - a, start=LIB["music"][mood]["loop"][0] if k else 0.0,
                        fade_in=xf if k else 0.0, fade_out=xf if k < len(parts) - 1 else 3.0)
        add(out, bed, a, (gains or {}).get(mood, 1.0))
    return out

def rms(x, active=True):
    """RMS of a signal; active=True ignores near-silent parts (for voice tracks)"""
    m = x.mean(1) if x.ndim == 2 else x
    if active:
        k = int(0.05 * SR); e = np.sqrt(np.convolve(m ** 2, np.ones(k) / k, "same"))
        m = m[e > e.max() * 0.05] if e.max() > 0 else m
    return float(np.sqrt((m ** 2).mean()) + 1e-12)
