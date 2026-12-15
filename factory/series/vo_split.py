"""Helmut voice for a new short: one ElevenLabs take of the whole script (lines separated by
blank lines) -> one file per line, cut at the longest pauses -> vo/meta_raw.json in the format
make_vo.py writes, so word_times.py / mkdur.py / audio.py / common.py work unchanged.
    python vo_split.py <name> <take.mp3> [i=line_i.mp3 ...]
i=file replaces line i with a separately generated take (for lines with high CER or when the
cut count does not match). Prints CER per line; aim for every line <= 8 %."""
import sys, os, json, subprocess
import numpy as np, soundfile as sf
sys.path.insert(0, "/home/claude/fx/series")
from lines import VIDEOS
from asr import transcribe, cer, caption_text

name, take = sys.argv[1], sys.argv[2]
fixes = {int(k): v for k, v in (a.split("=", 1) for a in sys.argv[3:])}
OUT = f"/home/claude/fx/series/{name}/vo"; os.makedirs(OUT, exist_ok=True)
SR = 44100
AF = "highpass=f=70,acompressor=threshold=-20dB:ratio=2.5:attack=5:release=120:makeup=2,alimiter=limit=0.89"

def load(p):
    tmp = f"{OUT}/_tmp.wav"
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", p, "-ac", "1", "-ar", str(SR), tmp], check=True)
    x, _ = sf.read(tmp); os.remove(tmp); return x

def speech_gaps(x):
    hop = int(0.01 * SR)
    e = np.array([np.sqrt(np.mean(x[i:i + hop] ** 2)) for i in range(0, len(x) - hop, hop)])
    sil = e < e.max() * 0.03
    gaps, i = [], 0
    while i < len(sil):
        if sil[i]:
            j = i
            while j < len(sil) and sil[j]: j += 1
            if i > 10 and j < len(sil) - 10: gaps.append((j - i, i, j))
            i = j
        else: i += 1
    sp = np.where(~sil)[0]
    return gaps, sp[0], sp[-1] + 1

def trim(seg):
    g, a, b = speech_gaps(np.concatenate([np.zeros(SR // 5), seg, np.zeros(SR // 5)]))
    a = max(0, a * 441 - SR // 5 - 700); b = min(len(seg), b * 441 - SR // 5 + 2000)
    return seg[a:b]

lines = VIDEOS[name]; n = len(lines)
x = load(take)
gaps, s0, s1 = speech_gaps(x)
cuts = sorted(sorted(gaps, reverse=True)[: n - 1], key=lambda g: g[1])
segs = []
if len(cuts) == n - 1:
    st = s0
    for g in cuts: segs.append(x[st * 441: g[1] * 441 + 1500]); st = g[2]
    segs.append(x[st * 441: s1 * 441 + 2000])
elif len(fixes) < n:
    sys.exit(f"found {len(cuts) + 1} segments for {n} lines: generate the lines separately and pass i=file for each")
meta, keys_seen, bad = [], {}, []
for idx, (key, spoken, shown) in enumerate(lines):
    li = keys_seen.get(key, 0); keys_seen[key] = li + 1
    seg = trim(load(fixes[idx])) if idx in fixes else segs[idx]
    raw, out = f"{OUT}/raw_{idx}.wav", f"{OUT}/{idx}.wav"
    sf.write(raw, seg, SR)
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", raw, "-af", AF, "-ac", "1", out], check=True)
    h = transcribe(seg, SR); s = cer(caption_text(shown), h)
    if s > 0.08: bad.append(idx)
    meta.append(dict(idx=idx, key=key, line=li, file=out, raw=raw, dur=len(seg) / SR, shown=shown, score=float(s), hyp=h))
    print(f"{idx} {key}/{li} {len(seg)/SR:5.2f}s CER {s*100:4.1f}%  {h}", flush=True)
json.dump(meta, open(f"{OUT}/meta_raw.json", "w"), indent=1, ensure_ascii=False)
print("speech total", round(sum(m["dur"] for m in meta), 1), "| lines over 8 % CER:", bad or "none")
