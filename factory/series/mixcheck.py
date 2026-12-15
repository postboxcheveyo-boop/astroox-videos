import sys
name = sys.argv[1]
sys.argv = [sys.argv[0], name]
exec(open("/home/claude/fx/series/make_vo.py").read().split("ONLY = set")[0])
from common import Video
V = Video(name)
mix, sr = sf.read(f"/home/claude/fx/series/{name}/mix.wav"); mix = mix[:, 0]
errs = []
for sc in V.scenes:
    for L in sc["lines"]:
        seg = mix[int((L["t0"] - 0.1) * sr): int((L["t1"] + 0.2) * sr)]
        ref = caption_text(L["shown"]); h = transcribe(ASR_S, seg, sr); e = cer(ref, h); errs.append(e)
        print(f"{e*100:5.1f}%  {h}")
print(name, "MEAN CER mix:", round(float(np.mean(errs)) * 100, 2), "%")
