"""Voices for a new short: Helmut narrates, Oxi (own voice «Oxi (astroox)», pZAYVvMsEfWO2GZq8aRA) throws in short lines.
VIDEOS entries are (key, spoken, shown) for Helmut or (key, spoken, shown, "oxi") for Oxi.
One ElevenLabs take for all Helmut lines (separated by blank lines) and, if the script has Oxi
lines, one take for all Oxi lines -> one file per line, cut at the longest pauses ->
vo/meta_raw.json (with "speaker"), so word_times.py / mkdur.py / audio.py / common.py work unchanged.
    python vo_split.py <name> <helmut_take.mp3> [--oxi oxi_take.mp3] [i=line_i.mp3 ...]
i=file replaces line i (global index) with a separately generated take (high CER or wrong cut
count). Prints CER per line; aim for every line <= 8 % (Oxi lines: <= 15 %, they are short).
BEST: save ElevenLabs' word timestamps next to each take as <take>.words.json (the list
media[].words from creative_get_flow_run_status: [{"text","start","end"}, ...]). Then lines are
cut exactly at word boundaries, even where Helmut makes no pause (e.g. after a colon).
Without that file the take is cut at its longest pauses."""
import sys, os, json, subprocess
import numpy as np, soundfile as sf
sys.path.insert(0, "/home/claude/fx/series")
from lines import VIDEOS
from asr import transcribe, cer, caption_text

name, take = sys.argv[1], sys.argv[2]
rest = sys.argv[3:]; oxi_take = None; tempo = 1.0
if "--tempo" in rest:                      # speed Helmut up a little (Helmut speaks slower than Thorsten)
    j = rest.index("--tempo"); tempo = float(rest[j + 1]); rest = rest[:j] + rest[j + 2:]
if "--oxi" in rest:
    j = rest.index("--oxi"); oxi_take = rest[j + 1]; rest = rest[:j] + rest[j + 2:]
fixes = {int(k): v for k, v in (a.split("=", 1) for a in rest)}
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

lines = VIDEOS[name]
spk = [(L[3] if len(L) > 3 else "helmut") for L in lines]

def _letters(t):
    import re as _re
    return _re.sub(r"[^0-9a-zäöü]", "", t.lower().replace("ß", "ss"))

def split_by_words(x, words, idxs):
    """cut at word timestamps: walk through the take's words until the letters of each line are used up
    (robust when ElevenLabs splits or joins words, e.g. at hyphens)"""
    words = [w for w in words if w.get("type", "word") == "word"]
    out, p, spans = {}, 0, []
    for k in idxs:
        need = len(_letters(lines[k][1])); got = 0; first = p
        while p < len(words) and got < need:
            got += len(_letters(words[p]["text"])); p += 1
        if got < need: sys.exit(f"words file too short for line {k}")
        spans.append((k, words[first]["start"], words[p - 1]["end"]))
    if p != len(words): print(f"note: {len(words) - p} extra words in take (ignored)")
    for j, (k, a, b) in enumerate(spans):
        lo = 0.0 if j == 0 else (spans[j - 1][2] + a) / 2
        hi = len(x) / SR if j == len(spans) - 1 else (b + spans[j + 1][1]) / 2
        a0, b0 = max(lo, a - 0.08), min(hi, b + 0.15)
        if k not in fixes: out[k] = x[int(a0 * SR): int(b0 * SR)]
    return out

def split_take(path, idxs):
    """cut one take into len(idxs) segments; returns {global_idx: samples}"""
    if path is None or all(i in fixes for i in idxs): return {}
    x = load(path); n = len(idxs)
    wf = os.path.splitext(path)[0] + ".words.json"
    if os.path.exists(wf):
        return split_by_words(x, json.load(open(wf)), idxs)
    gaps, s0, s1 = speech_gaps(x)
    cuts = sorted(sorted(gaps, reverse=True)[: n - 1], key=lambda g: g[1])
    if len(cuts) != n - 1:
        sys.exit(f"{path}: found {len(cuts) + 1} segments for {n} lines - generate the lines separately and pass i=file")
    out, st = {}, s0
    for k, g in zip(idxs, cuts): out[k] = x[st * 441: g[1] * 441 + 1500]; st = g[2]
    out[idxs[-1]] = x[st * 441: s1 * 441 + 2000]
    return out

segs = split_take(take, [i for i, s in enumerate(spk) if s != "oxi"])
if "oxi" in spk:
    if oxi_take is None and not all(i in fixes for i, s in enumerate(spk) if s == "oxi"): sys.exit("script has Oxi lines: pass --oxi oxi_take.mp3")
    segs.update(split_take(oxi_take, [i for i, s in enumerate(spk) if s == "oxi"]))
meta, keys_seen, bad = [], {}, []
for idx, L in enumerate(lines):
    key, spoken, shown = L[:3]
    li = keys_seen.get(key, 0); keys_seen[key] = li + 1
    seg = trim(load(fixes[idx])) if idx in fixes else segs[idx]
    raw, out = f"{OUT}/raw_{idx}.wav", f"{OUT}/{idx}.wav"
    sf.write(raw, seg, SR)
    if tempo != 1.0 and spk[idx] != "oxi":
        subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", raw, "-af", f"atempo={tempo}", f"{OUT}/_t.wav"], check=True)
        os.replace(f"{OUT}/_t.wav", raw); seg, _ = sf.read(raw)
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", raw, "-af", AF, "-ac", "1", out], check=True)
    h = transcribe(seg, SR); s = cer(caption_text(shown), h)
    if s > (0.15 if spk[idx] == "oxi" else 0.08): bad.append(idx)
    meta.append(dict(idx=idx, key=key, line=li, file=out, raw=raw, dur=len(seg) / SR, shown=shown, score=float(s), hyp=h, speaker=spk[idx]))
    print(f"{idx} {spk[idx]:6s} {key}/{li} {len(seg)/SR:5.2f}s CER {s*100:4.1f}%  {h}", flush=True)
json.dump(meta, open(f"{OUT}/meta_raw.json", "w"), indent=1, ensure_ascii=False)
print("speech total", round(sum(m["dur"] for m in meta), 1), "| lines over 8 % CER:", bad or "none")
