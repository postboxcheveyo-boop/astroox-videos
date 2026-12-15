"""Whisper (sherpa-onnx) helpers without the Piper voice: transcribe and character error rate."""
import re, os
import numpy as np
from scipy.signal import resample_poly
from num2words import num2words
import sherpa_onnx

MODELS = os.environ.get("ASTROOX_MODELS", "/tmp/sx")
_asr = {}
def asr(n="small"):
    if n not in _asr:
        d = f"{MODELS}/sherpa-onnx-whisper-{n}/{n}"
        _asr[n] = sherpa_onnx.OfflineRecognizer.from_whisper(encoder=d + "-encoder.int8.onnx", decoder=d + "-decoder.int8.onnx",
                                                             tokens=d + "-tokens.txt", language="de", task="transcribe", num_threads=2)
    return _asr[n]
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
def transcribe(wav, sr, n="small"):
    a = asr(n); st = a.create_stream(); st.accept_waveform(16000, resample_poly(wav, 16000, sr).astype(np.float32)); a.decode_stream(st)
    return st.result.text.strip()
def caption_text(shown): return re.sub(r"\{\d+\}", "", shown)
