"""Music, sound-effect library and mix for one video of the series."""
import sys, importlib, os
import numpy as np, soundfile as sf
sys.path.insert(0, "/home/claude/fx/series")
from common import Video, DUR
sys.path.insert(0, os.path.join(os.path.dirname(os.path.realpath(__file__)), "..", "assets"))
import soundlib as SL   # ElevenLabs sound library (17.12.2026), used only by NEW shorts (pro.txt), see ProFX

SR = 44100; N = int(SR * DUR)
def T(d): return np.arange(int(d * SR)) / SR
def lp(x, k): return np.convolve(x, np.ones(k) / k, "same")
def note(m): return 440 * 2 ** ((m - 69) / 12)

SCENE_WHOOSH = 0.16   # was 0.45; the user found the whoosh at every scene change too loud (16.12.2026)

class FX:
    def __init__(self, seed):
        self.buf = np.zeros(N); self.rng = np.random.default_rng(seed)
    def at(self, sig, t0, g=1.0, buf=None):
        b = self.buf if buf is None else buf
        s = int(t0 * SR)
        if s < 0: sig = sig[-s:]; s = 0
        e = min(len(b), s + len(sig))
        if s < len(b) and e > s: b[s:e] += g * sig[: e - s]
    def noise(self, n): return self.rng.standard_normal(n)
    # ---- library
    def whoosh(self, t0, d=0.6, g=0.5, rev=False):
        s = T(d); L = len(s); n = self.noise(L)
        k = (4 + 40 * (1 - np.sin(np.pi * s / d))).astype(int)
        cs = np.cumsum(np.insert(n, 0, 0)); idx = np.arange(L)
        lo = np.clip(idx - k // 2, 0, L - 1); hi = np.clip(idx + k // 2, 0, L - 1)
        sig = (cs[hi + 1] - cs[lo]) / (hi - lo + 1)
        env = (s / d) ** 3 if rev else np.sin(np.pi * s / d) ** 2
        self.at(sig * env * g * 3, t0)
    def pop(self, t0, f=700, g=0.35):
        s = T(0.12); self.at(np.sin(2 * np.pi * (f * 1.6 * np.exp(-s * 30) + f * 0.4) * s) * np.exp(-s * 32) * g, t0)
    def impact(self, t0, g=0.8):
        s = T(1.4)
        sig = np.sin(2 * np.pi * (32 + 90 * np.exp(-s * 9)) * s) * np.exp(-s * 2.6) + lp(self.noise(len(s)), 5) * np.exp(-s * 16) * 0.7
        self.at(sig * g, t0)
    def ding(self, t0, f=1320, g=0.25, d=1.0):
        s = T(d); self.at((np.sin(2 * np.pi * f * s) + 0.4 * np.sin(2 * np.pi * f * 2.76 * s)) * np.exp(-s * 5) * g, t0)
    def chime(self, t0, freqs=(1568, 2093, 2637, 3136), step=0.07, g=0.1):
        for k, f in enumerate(freqs): self.ding(t0 + k * step, f, g, 0.9)
    def tick(self, t0, g=0.06):
        L = int(0.03 * SR); self.at(np.diff(self.noise(L + 1)) * np.exp(-np.arange(L) / SR * 260) * g, t0)
    def beep(self, t0, f=1000, d=0.09, g=0.06):
        s = T(d); self.at(np.sign(np.sin(2 * np.pi * f * s)) * np.minimum(1, (d - s) / 0.01) * g, t0)
    def buzzer(self, t0, g=0.1):
        s = T(0.55)
        for f, gg in ((110, g), (116, g * 0.7)): self.at(np.sign(np.sin(2 * np.pi * f * s)) * gg * np.minimum(1, (0.55 - s) / 0.05), t0)
    def rise(self, t0, d=1.2, f0=300, f1=800, g=0.06):
        s = T(d); self.at(np.sin(2 * np.pi * (f0 + (f1 - f0) * s / d / 2) * s) * g * np.minimum(1, s / 0.1), t0)
    def rumble(self, t0, d=2.0, g=0.4):
        s = T(d); self.at(lp(self.noise(len(s)), 60) * np.sin(np.pi * s / d) * g * 4, t0)
    def sizzle(self, t0, d=2.0, g=0.07):
        s = T(d); self.at(np.diff(self.noise(len(s) + 1)) * (s / d) ** 2 * g, t0)
    def crackles(self, t0, t1, n=25, g=0.06):
        for _ in range(n):
            L = int(0.008 * SR); self.at(self.noise(L) * np.exp(-np.arange(L) / SR * 600) * g, t0 + self.rng.random() * (t1 - t0))
    def boing(self, t0, g=0.15, up=True):
        s = T(0.35); f = (200 + 500 * s / 0.35) if up else (700 - 500 * s / 0.35)
        self.at(np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-s * 6) * g, t0)
    def whistle_down(self, t0, d=0.8, g=0.08):
        s = T(d); f = 2000 - 1500 * s / d
        self.at(np.sin(2 * np.pi * np.cumsum(f) / SR) * np.sin(np.pi * s / d) * g, t0)
    def shutter(self, t0, g=0.3):
        for dt in (0, 0.07):
            L = int(0.03 * SR); self.at(np.diff(self.noise(L + 1)) * np.exp(-np.arange(L) / SR * 120) * g, t0 + dt)
    def heartbeat(self, t0, g=0.5):
        for dt, gg in ((0, 1), (0.22, 0.7)):
            s = T(0.25); self.at(np.sin(2 * np.pi * 55 * s) * np.exp(-s * 18) * g * gg, t0 + dt)
    def drone(self, t0, d, f=55, g=0.08):
        s = T(d); env = np.minimum(1, s / 0.5) * np.minimum(1, (d - s) / 0.5)
        self.at((np.sin(2 * np.pi * f * s) + 0.5 * np.sin(2 * np.pi * f * 1.5 * s + np.sin(2 * np.pi * 0.3 * s))) * env * g, t0)
    def crack(self, t0, g=0.5):
        s = T(0.5); self.at((self.noise(len(s)) * np.exp(-s * 12) * 0.6 + np.sin(2 * np.pi * 80 * s) * np.exp(-s * 8)) * g, t0)

# ------------------------------------------------------------------ ElevenLabs library (new shorts since 17.12.2026)
# Same method names and gains as FX, so every vid_<name>.py works unchanged; the synth is only replaced
# where a real recording exists. K = level match against the old synth (geometric mean of RMS and peak ratio).
K = {"whoosh": 8.0, "pop": 2.0, "impact": 2.5, "ding": 2.9, "rumble": 2.6, "heartbeat": 1.4, "shutter": 6.0,
     "boing": 2.0, "crack": 5.7, "riser": 3.1, "wrong": 3.7, "sparkle": 2.9}
class ProFX(FX):
    def _s(self, cat, t0, g, i=None):
        self.at(SL.sfx(cat, i=i, mono=True), t0, g * K.get(cat, 2.5))
    def whoosh(self, t0, d=0.6, g=0.5, rev=False): self._s("whoosh", t0 + max(0.0, d - 0.9) / 2, g)
    def pop(self, t0, f=700, g=0.35): self._s("pop", t0, g)
    def impact(self, t0, g=0.8): self._s("impact", t0, g)
    def ding(self, t0, f=1320, g=0.25, d=1.0): self._s("ding", t0, g)
    def chime(self, t0, freqs=(1568, 2093, 2637, 3136), step=0.07, g=0.1): self._s("sparkle", t0, g * 2.2)
    def buzzer(self, t0, g=0.1): self._s("wrong", t0, g)
    def rise(self, t0, d=1.2, f0=300, f1=800, g=0.06): self._s("riser", t0 + d - 2.0, g)
    def rumble(self, t0, d=2.0, g=0.4): self._s("rumble", t0, g)
    def heartbeat(self, t0, g=0.5): self._s("heartbeat", t0, g)
    def shutter(self, t0, g=0.3): self._s("shutter", t0, g)
    def boing(self, t0, g=0.15, up=True): self._s("boing", t0, g)
    def crack(self, t0, g=0.5): self._s("crack", t0, g)
    # extra sounds for new videos (only available here): sparkle, sting, glitch, rocket, explosion, radio, oxi ...
    def lib(self, cat, t0, g=0.3, i=None): self.at(SL.sfx(cat, i=i, mono=True), t0, g)

def pro_music(V, mood):
    """ElevenLabs music bed: natural intro, steady part looped, ducked under the voice like the synth score"""
    bed = SL.music_bed(mood, DUR, fade_out=1.5).mean(1)
    return bed[:N] if len(bed) >= N else np.pad(bed, (0, N - len(bed)))

def music(V, root=57, bpm=96, seed=5, minor=True, riser_gain=1.0):
    rng = np.random.default_rng(seed)
    beat = 60 / bpm; bar = 4 * beat
    pad, drm, bass, arp = (np.zeros(N) for _ in range(4))
    fx = FX(seed)
    prog = [(0, [0, 3, 7]), (-4, [-4, 0, 3]), (-9, [-2, 3, 7]), (-2, [-2, 2, 5])] if minor else [(0, [0, 4, 7]), (-5, [-5, -1, 2]), (-3, [-3, 0, 4]), (-7, [-7, -3, 0])]
    d_in, d_out = V.scenes[1]["start"], V.speech_end + 0.2
    b, t = 0, 0.0
    while t < DUR:
        r0, ch = prog[b % 4]; rt = root + r0
        seg = T(bar + 0.3); env = np.minimum(1, seg / 0.6) * np.clip((bar + 0.3 - seg) / 0.5, 0, 1)
        p = sum(np.sin(2 * np.pi * note(root + m + 12) * seg * dt + ph) for m in ch for dt, ph in ((1, 0), (1.004, 1), (0.996, 2)))
        p += 0.25 * sum(np.sin(2 * np.pi * note(root + m + 24) * seg) for m in ch)
        fx.at(p * env * 0.035, t, buf=pad)
        for k in range(8):
            tb = t + k * beat / 2; sb = T(beat / 2); e = np.exp(-sb * 6) * np.minimum(1, sb / 0.005)
            if d_in - 0.01 <= tb < d_out:
                fx.at((np.sin(2 * np.pi * note(rt - 12) * sb) + 0.3 * np.sin(2 * np.pi * note(rt) * sb)) * e * (0.22 if k % 2 == 0 else 0.13), tb, buf=bass)
        scale = [0, 3, 5, 7, 10, 12, 15] if minor else [0, 2, 4, 7, 9, 12, 14]
        for k in range(16):
            ta = t + k * beat / 4
            if not (d_in <= ta < d_out): continue
            m = rt + 12 + scale[(k * 3 + b) % len(scale)]; sa = T(0.18); e = np.exp(-sa * 22)
            fx.at((np.sin(2 * np.pi * note(m) * sa) + 0.4 * np.sin(2 * np.pi * note(m) * 2 * sa)) * e * 0.05, ta, buf=arp)
        for k in range(4):
            tk = t + k * beat
            if not (d_in <= tk < d_out): continue
            sk = T(0.35); kick = np.sin(2 * np.pi * (45 + 110 * np.exp(-sk * 28)) * sk) * np.exp(-sk * 9)
            if k in (0, 2): fx.at(kick * 0.55, tk, buf=drm)
            if k == 2 and b % 2: fx.at(kick * 0.35, tk + beat / 2, buf=drm)
            if k in (1, 3):
                sn = T(0.25)
                fx.at(lp(rng.standard_normal(len(sn)), 3) * np.exp(-sn * 18) * 0.25 + np.sin(2 * np.pi * 190 * sn) * np.exp(-sn * 30) * 0.2, tk, buf=drm)
            for hh in (0, 0.5):
                Lh = int(0.04 * SR); fx.at(np.diff(rng.standard_normal(Lh + 1)) * np.exp(-np.arange(Lh) / SR * 90) * 0.045, tk + hh * beat, buf=drm)
        t += bar; b += 1
    mus = pad + drm + bass + arp
    seg = T(d_in)
    riser = lp(rng.standard_normal(len(seg)), 4) * (seg / d_in) ** 3 * 0.18 + np.sin(2 * np.pi * (200 + 600 * (seg / d_in) ** 2) * seg) * (seg / d_in) ** 3 * 0.05
    mus[: len(riser)] += riser * riser_gain
    mus[-int(1.5 * SR):] *= np.linspace(1, 0, int(1.5 * SR)) ** 2
    return mus

def build(name):
    mod = importlib.import_module(f"vid_{name.replace('-', '_')}")
    V = Video(name)
    pro = getattr(mod, "PRO", os.path.exists(f"/home/claude/fx/series/{name}/pro.txt"))
    vo = np.zeros(N); fx = ProFX(7) if pro else FX(7)
    if pro: SL.seed(sum(map(ord, name)))
    for sc in V.scenes:
        for L in sc["lines"]:
            v, sr = sf.read(L["file"]); assert sr == SR
            fx.at(v / (np.abs(v).max() + 1e-9) * 0.85, L["t0"], buf=vo)
    if pro:
        # mood: MUSIC = {"mood": "..."} in vid_<name>.py; default upbeat (7 Fakten) or mysterious (story shorts)
        from common import STORY
        mood = getattr(mod, "MUSIC", {}).get("mood") or ("mysterious" if STORY else "upbeat")
        mus = pro_music(V, mood)
        mus *= 0.75 * SL.rms(vo) / SL.rms(mus, active=False)     # calibrated 17.12.2026: ~15 dB under the voice while speaking, ~3 dB in pauses (like the old synth score)
    else:
        mus = music(V, **{k: v for k, v in getattr(mod, "MUSIC", {}).items() if k != "mood"})
    # shared effects: whoosh + pop into every scene (whoosh at scene changes quieter: user's wish 16.12.2026), impact on the first fact, outro sparkle
    for sc in V.scenes[1:]:
        fx.whoosh(sc["start"] - 0.35, 0.55, SCENE_WHOOSH); fx.pop(sc["start"] + 0.05, 800, 0.3)
    fx.pop(0.12, 600, 0.35); fx.ding(0.6, 1568, 0.18, 1.2); fx.ding(0.68, 2093, 0.12, 1.2)
    fx.impact(V.scenes[1]["start"], 0.9)
    if any(s["key"] == "outro" for s in V.scenes):
        fx.ding(V.wt("outro", 0, "Schreib"), 1319, 0.2, 0.8); fx.ding(V.wt("outro", 0, "Schreib") + 0.12, 1760, 0.2, 0.8)
        tend = V.lt("outro", 0, end=True); fx.impact(tend + 0.2, 0.5); fx.chime(tend + 0.35, (1568, 2093, 2637, 3136, 4186), 0.07, 0.09)
    mod.sfx(V, fx)
    env = lp(np.abs(vo), 12000); env /= env.max()
    duck = 1 - 0.78 * np.clip(env * 5, 0, 1); fxduck = 1 - 0.55 * np.clip(env * 4, 0, 1)
    mix = np.tanh(mus * duck * 0.9 + fx.buf * fxduck * 0.75 + vo)
    sf.write(f"/home/claude/fx/series/{name}/mix.wav", np.stack([mix, mix], 1).astype(np.float32), SR, subtype="PCM_24")
    return dict(vo=vo, mus=mus * duck * 0.9, fx=fx.buf * fxduck * 0.75, mix=mix, V=V)

if __name__ == "__main__":
    r = build(sys.argv[1]); print("peak", np.abs(r["mix"]).max())
