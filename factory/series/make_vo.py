"""Voice for one video: several Piper (Thorsten high) takes per line, scored by Whisper;
keep the clearest take, clean it up, then compute caption word timings."""
import sys, re, os, json, subprocess, shutil
import numpy as np, soundfile as sf, sherpa_onnx
from scipy.signal import resample_poly
from num2words import num2words
from piper import PiperVoice, SynthesisConfig
sys.path.insert(0, "/home/claude/fx/series")
from lines import VIDEOS

NAME = sys.argv[1]
OUT = f"/home/claude/fx/series/{NAME}/vo"; os.makedirs(OUT, exist_ok=True)
VOICE = PiperVoice.load("/tmp/sx/vits-piper-de_DE-thorsten-high/de_DE-thorsten-high.onnx")
def mk_asr(n):
    d = f"/tmp/sx/sherpa-onnx-whisper-{n}/{n}"
    return sherpa_onnx.OfflineRecognizer.from_whisper(encoder=d + "-encoder.int8.onnx", decoder=d + "-decoder.int8.onnx",
                                                      tokens=d + "-tokens.txt", language="de", task="transcribe", num_threads=1)
ASR_S, ASR_B = mk_asr("small"), mk_asr("base")

def norm(s):
    s = s.lower().replace("ß", "ss").replace("×", "mal").replace(".", "")
    s = re.sub(r"(\d+)", lambda m: num2words(int(m.group(1)), lang="de"), s)
    return re.sub(r"[^a-zäöü]", "", s)
def cer(ref, hyp):
    r, h = norm(ref), norm(hyp); d = np.arange(len(h) + 1)
    for i, rc in enumerate(r, 1):
        prev, d[0] = d[0], i
        for j, hc in enumerate(h, 1):
            cur = min(d[j] + 1, d[j - 1] + 1, prev + (rc != hc)); prev, d[j] = d[j], cur
    return d[len(h)] / max(1, len(r))
def transcribe(asr, wav, sr):
    st = asr.create_stream(); st.accept_waveform(16000, resample_poly(wav, 16000, sr).astype(np.float32)); asr.decode_stream(st)
    return st.result.text.strip()
def synth(text, noise, noise_w, length):
    ch = list(VOICE.synthesize(text, syn_config=SynthesisConfig(length_scale=length, noise_scale=noise, noise_w_scale=noise_w)))
    return np.concatenate([c.audio_float_array for c in ch]).astype(np.float32), ch[0].sample_rate
def trim(wav):
    env = np.convolve(np.abs(wav), np.ones(220) / 220, "same"); nz = np.where(env > env.max() * 0.02)[0]
    return wav[max(0, nz[0] - 150): min(len(wav), nz[-1] + 1500)]
AF = ("highpass=f=80,equalizer=f=220:t=q:w=1:g=-2.5,equalizer=f=2800:t=q:w=1.0:g=3.5,equalizer=f=6000:t=q:w=1:g=1.5,"
      "deesser=i=0.25,acompressor=threshold=-22dB:ratio=3:attack=4:release=90:makeup=3.5,"
      "aresample=44100:resampler=soxr,alimiter=limit=0.89")
def caption_text(shown): return re.sub(r"\{\d+\}", "", shown)

def best_take(spoken, ref, rounds):
    best = None
    for cfgs in rounds:
        for (n, nw, ls) in cfgs:
            wav, sr = synth(spoken, n, nw, ls); wav = trim(wav)
            h = transcribe(ASR_S, wav, sr); s = cer(ref, h)
            if best is None or s < best[0]: best = (s, wav, sr, h)
        if best[0] <= 0.03: break
    return best

ONLY = set(sys.argv[2:])   # optional: re-roll only these line indices
old = {}
if ONLY and os.path.exists(f"{OUT}/meta_raw.json"):
    old = {m["idx"]: m for m in json.load(open(f"{OUT}/meta_raw.json"))}
meta, keys_seen = [], {}
for idx, (key, spoken, shown) in enumerate(VIDEOS[NAME]):
    li = keys_seen.get(key, 0); keys_seen[key] = li + 1
    raw, out = f"{OUT}/raw_{idx}.wav", f"{OUT}/{idx}.wav"
    ref = caption_text(shown)
    if old and str(idx) not in ONLY:
        meta.append(old[idx]); continue
    if key == "outro" and os.path.exists("/home/claude/v3/vo/raw_8_0.wav"):
        shutil.copy("/home/claude/v3/vo/raw_8_0.wav", raw); shutil.copy("/home/claude/v3/vo/8_0.wav", out)
        wav, sr = sf.read(raw)
        meta.append(dict(idx=idx, key=key, line=li, file=out, raw=raw, dur=len(wav) / sr, shown=shown, score=0.0, hyp="(reused)"))
        print(idx, key, "reused outro", flush=True); continue
    rounds = [[(0.45, 0.6, 1.08), (0.55, 0.7, 1.08), (0.45, 0.6, 1.08), (0.4, 0.5, 1.1)],
              [(0.45, 0.6, 1.08), (0.55, 0.7, 1.08), (0.35, 0.5, 1.12), (0.45, 0.6, 1.1), (0.5, 0.6, 1.05), (0.4, 0.5, 1.1)]]
    s, wav, sr, h = best_take(spoken, ref, rounds)
    sf.write(raw, wav, sr)
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", raw, "-af", AF, "-ac", "1", out], check=True)
    hb = transcribe(ASR_B, wav, sr)
    meta.append(dict(idx=idx, key=key, line=li, file=out, raw=raw, dur=len(wav) / sr, shown=shown, score=float(s), hyp=h, hyp_base=hb))
    print(f"{idx} {key}/{li} CER {s*100:4.1f}%  small: {h} | base: {hb}", flush=True)
json.dump(meta, open(f"{OUT}/meta_raw.json", "w"), indent=1, ensure_ascii=False)
print("speech total", round(sum(m["dur"] for m in meta), 1))
