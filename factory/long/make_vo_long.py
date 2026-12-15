import os
"""Voice for a long video: Piper Thorsten (high), several distinct takes per line, each scored
by Whisper small against the spoken text; keep the clearest. Usage: make_vo_long.py <proj> <shard> <nshards> [idx ...]"""
import sys, re, os, json, subprocess, importlib.util
import numpy as np, soundfile as sf, sherpa_onnx
from scipy.signal import resample_poly
from num2words import num2words
from piper import PiperVoice, SynthesisConfig

PROJ = sys.argv[1]; SH, NSH = int(sys.argv[2]), int(sys.argv[3]); ONLY = {int(x) for x in sys.argv[4:]}
BASE = f"/home/claude/fx/long/{PROJ}"; OUT = f"{BASE}/vo"; os.makedirs(OUT, exist_ok=True)
spec = importlib.util.spec_from_file_location("script", f"{BASE}/script.py"); S = importlib.util.module_from_spec(spec); spec.loader.exec_module(S)
VOICE = PiperVoice.load("/tmp/sx/vits-piper-de_DE-thorsten-high/de_DE-thorsten-high.onnx")
d = "/tmp/sx/sherpa-onnx-whisper-small/small"
ASR = sherpa_onnx.OfflineRecognizer.from_whisper(encoder=d + "-encoder.int8.onnx", decoder=d + "-decoder.int8.onnx",
                                                 tokens=d + "-tokens.txt", language="de", task="transcribe", num_threads=1)

def norm(s):
    s = s.lower().replace("ß", "ss").replace("*", " stern")
    s = re.sub(r"(\d+)", lambda m: num2words(int(m.group(1)), lang="de"), s)
    return re.sub(r"[^a-zäöü]", "", s)
def cer(ref, hyp):
    r, h = norm(ref), norm(hyp); dd = np.arange(len(h) + 1)
    for i, rc in enumerate(r, 1):
        prev, dd[0] = dd[0], i
        for j, hc in enumerate(h, 1):
            cur = min(dd[j] + 1, dd[j - 1] + 1, prev + (rc != hc)); prev, dd[j] = dd[j], cur
    return dd[len(h)] / max(1, len(r))
def transcribe(wav, sr):
    st = ASR.create_stream(); st.accept_waveform(16000, resample_poly(wav, 16000, sr).astype(np.float32)); ASR.decode_stream(st)
    return st.result.text.strip()
def synth(text, noise, noise_w, length):
    ch = list(VOICE.synthesize(text, syn_config=SynthesisConfig(length_scale=length, noise_scale=noise, noise_w_scale=noise_w)))
    return np.concatenate([c.audio_float_array for c in ch]).astype(np.float32), ch[0].sample_rate
def trim(wav):
    env = np.convolve(np.abs(wav), np.ones(220) / 220, "same"); nz = np.where(env > env.max() * 0.02)[0]
    return wav[max(0, nz[0] - 150): min(len(wav), nz[-1] + 1500)]
# slightly warmer than the Shorts chain: long-form is listened to on headphones and TV speakers
AF = ("highpass=f=70,equalizer=f=180:t=q:w=1:g=1.0,equalizer=f=320:t=q:w=1:g=-2.0,equalizer=f=2900:t=q:w=1.0:g=2.5,"
      "equalizer=f=6500:t=q:w=1:g=1.0,deesser=i=0.3,acompressor=threshold=-22dB:ratio=2.6:attack=5:release=120:makeup=3,"
      "aresample=44100:resampler=soxr,alimiter=limit=0.89")
CFGS = [(0.45, 0.6, 1.13), (0.55, 0.7, 1.13), (0.40, 0.5, 1.16), (0.50, 0.65, 1.10), (0.35, 0.45, 1.13), (0.60, 0.8, 1.15), (0.45, 0.55, 1.19), (0.50, 0.6, 1.07)]

meta = []
for idx, (scene, spoken, sh) in enumerate(S.LINES):
    if idx % NSH != SH or (ONLY and idx not in ONLY): continue
    best = None
    for k, cfg in enumerate(CFGS):
        wav, sr = synth(spoken, *cfg); wav = trim(wav); h = transcribe(wav, sr); s = cer(spoken, h)
        if best is None or s < best[0]: best = (s, wav, sr, h, cfg)
        if k >= 1 and best[0] <= 0.02: break
        if k >= 3 and best[0] <= 0.05: break
    s, wav, sr, h, cfg = best
    raw, out = f"{OUT}/raw_{idx}.wav", f"{OUT}/{idx}.wav"
    sf.write(raw, wav, sr)
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", raw, "-af", AF, "-ac", "1", out], check=True)
    meta.append(dict(idx=idx, scene=scene, spoken=spoken, shown=S.shown(spoken, sh), file=out, raw=raw, dur=len(wav) / sr, cer=float(s), hyp=h, cfg=cfg))
    print(f"{idx:3d} {scene:10s} CER {s*100:4.1f}%  {h}", flush=True)
_mf = f"{OUT}/meta_{SH}{'_re' if ONLY else ''}.json"
if ONLY and os.path.exists(_mf):   # re-rolls accumulate instead of replacing earlier re-rolls
    _old = {m["idx"]: m for m in json.load(open(_mf))}; _old.update({m["idx"]: m for m in meta}); meta = sorted(_old.values(), key=lambda m: m["idx"])
json.dump(meta, open(_mf, "w"), indent=1, ensure_ascii=False)
print("DONE", flush=True)
