"""Voice for a long video from ElevenLabs takes (Helmut + Oxi), replacing the Piper voice.
Needs <proj>/el/chunks.json (prep_el.py) and helmut_N.mp3/.words.json + oxi.mp3/.words.json (fetch_takes.py).
Cuts every take at the word timestamps, speeds Helmut up (default 1.1, like the Shorts), and writes
vo/{idx}.wav (mastered), vo/raw_{idx}.wav (for caption timing) and vo/meta_0.json.
One bad line: generate only that line again and save it as el/line_<idx>.mp3 (idx = number printed by CHECK);
it replaces the line from the take. Usage: make_vo_el.py <proj> [--tempo 1.1]"""
import sys, os, re, json, shutil, subprocess, importlib.util
import numpy as np, soundfile as sf
proj = sys.argv[1]; tempo = float(sys.argv[sys.argv.index("--tempo") + 1]) if "--tempo" in sys.argv else 1.1
base = f"/home/claude/fx/long/{proj}"; EL, OUT = f"{base}/el", f"{base}/vo"; SR = 44100
spec = importlib.util.spec_from_file_location("s", f"{base}/script.py"); S = importlib.util.module_from_spec(spec); spec.loader.exec_module(S)
L = S.LINES; ch = json.load(open(f"{EL}/chunks.json"))
if os.path.isdir(OUT) and not os.path.isdir(f"{base}/vo_piper"): shutil.move(OUT, f"{base}/vo_piper")   # keep the old voice once
shutil.rmtree(OUT, ignore_errors=True); os.makedirs(OUT)
AF = ("highpass=f=70,equalizer=f=320:t=q:w=1:g=-1.5,equalizer=f=2900:t=q:w=1.0:g=1.5,deesser=i=0.25,"
      "acompressor=threshold=-21dB:ratio=2.5:attack=5:release=120:makeup=2.5,alimiter=limit=0.89")

def load(p):
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", p, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True)
    return np.frombuffer(r.stdout, np.float32).astype(np.float64)
from num2words import num2words
def letters(t):   # Scribe writes numbers as digits, the script spells them out
    t = re.sub(r"\d+", lambda m: num2words(int(m.group()), lang="de"), t.lower().replace("ß", "ss").replace("'", ""))
    return re.sub(r"[^a-zäöü]", "", t)
def cut_by_pauses(x, idxs):
    """no word timestamps (ElevenLabs gives none for long takes): pick one pause per line boundary.
    Dynamic programming over all pauses >= 0.12 s: a cut should sit near where the text says it should
    (letters so far / all letters) and prefer long pauses (the blank line between two lines)."""
    hop = int(0.01 * SR); e = np.sqrt(np.convolve(x ** 2, np.ones(hop) / hop, "same")[::hop])
    sil = e < e.max() * 0.025; gaps, i = [], 0
    while i < len(sil):
        if sil[i]:
            j = i
            while j < len(sil) and sil[j]: j += 1
            if i > 0 and j < len(sil) and j - i >= 12: gaps.append(((i + j) / 2 * 0.01, (j - i) * 0.01, i * 0.01, j * 0.01))
            i = j
        else: i += 1
    nz = np.where(~sil)[0]; s0, s1 = nz[0] * 0.01, (nz[-1] + 1) * 0.01
    lens = [len(letters(L[i][1])) for i in idxs]; tot = sum(lens); cum = np.cumsum(lens)[:-1] / tot
    exp = s0 + cum * (s1 - s0); n, G = len(exp), len(gaps)
    if G < n: sys.exit(f"only {G} pauses for {n} cuts")
    INF = 1e18; best = np.full((n, G), INF); back = np.zeros((n, G), int)
    def cost(k, g): return abs(gaps[g][0] - exp[k]) / 1.5 - 2.5 * min(gaps[g][1], 1.2)
    for g in range(G): best[0, g] = cost(0, g)
    for k in range(1, n):
        run, arg = INF, -1
        for g in range(G):
            if g - 1 >= 0 and best[k - 1, g - 1] < run: run, arg = best[k - 1, g - 1], g - 1
            if arg >= 0: best[k, g] = run + cost(k, g); back[k, g] = arg
    g = int(np.argmin(best[n - 1])); sel = [g]
    for k in range(n - 1, 0, -1): g = back[k, g]; sel.append(g)
    sel = sel[::-1]; out, st = {}, max(0.0, s0 - 0.08)
    for i, g in zip(idxs, sel): out[i] = x[int(st * SR): int((gaps[g][2] + 0.15) * SR)]; st = gaps[g][3] - 0.08
    out[idxs[-1]] = x[int(st * SR): int(min(len(x) / SR, s1 + 0.2) * SR)]
    return out
def cut(take, idxs):
    x = load(f"{EL}/{take}.mp3"); wf = f"{EL}/{take}.words.json"
    words = [w for w in json.load(open(wf)) if w.get("type", "word") == "word"] if os.path.exists(wf) else []
    if not words: return cut_by_pauses(x, idxs)
    # a line re-generated as el/line_<idx>.mp3 at the END of a take may have a different text now:
    # drop it here (its words stay unused) and cut the previous line before the dropped words
    while idxs and os.path.exists(f"{EL}/line_{idxs[-1]}.mp3"): idxs = idxs[:-1]
    spans, p = [], 0
    for i in idxs:
        need, got, first = len(letters(L[i][1])), 0, p
        while p < len(words) and got < need: got += len(letters(words[p]["text"])); p += 1
        if got < need: sys.exit(f"{take}: words run out at line {i}")
        spans.append((i, words[first]["start"], words[p - 1]["end"]))
    out = {}
    for j, (i, a, b) in enumerate(spans):
        lo = 0.0 if j == 0 else (spans[j - 1][2] + a) / 2
        hi = (len(x) / SR if p >= len(words) else (b + words[p]["start"]) / 2) if j == len(spans) - 1 else (b + spans[j + 1][1]) / 2
        out[i] = x[int(max(lo, a - 0.08) * SR): int(min(hi, b + 0.18) * SR)]
    return out
segs = {}
for c, idxs in enumerate(ch["helmut"]): segs.update(cut(f"helmut_{c + 1}", idxs))
if ch["oxi"]: segs.update(cut("oxi", ch["oxi"]))
for idx in range(len(L)):                         # single lines that were generated again
    if os.path.exists(f"{EL}/line_{idx}.mp3"):
        x = load(f"{EL}/line_{idx}.mp3"); nz = np.where(np.abs(x) > np.abs(x).max() * 0.03)[0]
        segs[idx] = x[max(0, nz[0] - int(0.08 * SR)): nz[-1] + int(0.18 * SR)]; print(f"line {idx}: el/line_{idx}.mp3")
meta = []
for idx, l in enumerate(L):
    spk = l[3] if len(l) > 3 else "helmut"
    raw, out = f"{OUT}/raw_{idx}.wav", f"{OUT}/{idx}.wav"
    sf.write(raw, segs[idx], SR)
    if spk != "oxi" and tempo != 1.0:
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", raw, "-af", f"atempo={tempo}", f"{OUT}/_t.wav"], check=True); os.replace(f"{OUT}/_t.wav", raw)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", raw, "-af", AF, "-ac", "1", out], check=True)
    d = sf.info(raw).duration
    meta.append(dict(idx=idx, scene=l[0], spoken=l[1], shown=S.shown(l[1], l[2]), file=out, raw=raw, dur=d, speaker=spk))
sys.path.insert(0, "/home/claude/fx/series"); from asr import transcribe, cer
bad = []
for m in meta:
    y, sr = sf.read(m["raw"]); h = transcribe(y.astype(np.float32), sr); c = cer(m["spoken"], h); m["cer"], m["hyp"] = float(c), h
    if c > (0.2 if m["speaker"] == "oxi" else 0.12): bad.append(m["idx"]); print(f"CHECK {m['idx']} {c*100:.0f}%  want: {m['spoken']}\n          got:  {h}")
json.dump(meta, open(f"{OUT}/meta_0.json", "w"), indent=1, ensure_ascii=False)
print("lines to check:", bad or "none")
print(proj, len(meta), "lines, speech", round(sum(m["dur"] for m in meta) / 60, 2), "min")
