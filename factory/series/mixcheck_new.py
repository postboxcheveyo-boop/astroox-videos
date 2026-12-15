"""Speech clarity in the final mix: CER per line (Whisper small). python mixcheck_new.py <name>"""
import sys
sys.path.insert(0, "/home/claude/fx/series")
import numpy as np, soundfile as sf
from common import Video
from asr import transcribe, cer, caption_text
name = sys.argv[1]; V = Video(name)
mix, sr = sf.read(f"/home/claude/fx/series/{name}/mix.wav"); mix = mix[:, 0]
errs = []
for sc in V.scenes:
    for L in sc["lines"]:
        seg = mix[int((L["t0"] - 0.1) * sr): int((L["t1"] + 0.2) * sr)]
        h = transcribe(seg, sr); e = cer(caption_text(L["shown"]), h); errs.append(e)
        print(f"{e*100:5.1f}%  {h}")
print(name, "MEAN CER mix:", round(float(np.mean(errs)) * 100, 2), "%  (ok <= 6 %)")
