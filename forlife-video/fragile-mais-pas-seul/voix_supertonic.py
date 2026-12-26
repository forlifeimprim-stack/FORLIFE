"""Voix off d'une lettre : lettres/NN.json -> vo/NN.wav + reperes.js (début de chaque réplique et de chaque sous-titre).
Voix : Supertonic 3 (licence MIT), voix 8. Usage : python voix.py lettres/01.json DOSSIER_MODELE"""
import json, sys, numpy as np, soundfile as sf, sherpa_onnx
from pathlib import Path
ICI = Path(__file__).parent; L = json.load(open(sys.argv[1], encoding="utf-8")); D = sys.argv[2]
tts = sherpa_onnx.OfflineTts(sherpa_onnx.OfflineTtsConfig(model=sherpa_onnx.OfflineTtsModelConfig(
    supertonic=sherpa_onnx.OfflineTtsSupertonicModelConfig(duration_predictor=f"{D}/duration_predictor.int8.onnx",
    text_encoder=f"{D}/text_encoder.int8.onnx", vector_estimator=f"{D}/vector_estimator.int8.onnx", vocoder=f"{D}/vocoder.int8.onnx",
    tts_json=f"{D}/tts.json", unicode_indexer=f"{D}/unicode_indexer.bin", voice_style=f"{D}/voice.bin"), num_threads=4)))
g = sherpa_onnx.GenerationConfig(); g.sid = 8; g.num_steps = 16; g.speed = 1.0; g.extra["lang"] = "fr"
sr = tts.sample_rate; t = 0.4; morceaux = [np.zeros(int(sr * t), np.float32)]; rep = []

def silences(w):
    h = int(sr * .01); e = np.array([np.sqrt(np.mean(w[i:i + h] ** 2)) for i in range(0, len(w) - h, h)]); s = e < .012; out = []; a = None
    for i, v in enumerate(list(s) + [False]):
        if v and a is None: a = i
        if not v and a is not None:
            if i - a >= 7: out.append((a * .01, i * .01))
            a = None
    return out

for i, r in enumerate(L["repliques"]):
    w = np.array(tts.generate(r["dit"], g).samples, np.float32); e = np.where(abs(w) > .006)[0]; w = w[max(0, e[0] - 400):e[-1] + 2500]
    d = len(w) / sr; bl = r["ecrit"].split("|"); n = np.cumsum([0] + [len(b) for b in bl]); sil = silences(w); st = [0.0]
    for k in range(1, len(bl)):
        p = d * n[k] / n[-1]
        c = [b for a, b in sil if abs(b - p) < .55 and b > st[-1] + .4 and b < d - .3]
        st.append(min(c, key=lambda b: abs(b - p)) if c and bl[k - 1].rstrip(" »")[-1] in ".,:!" else p)
    rep.append({"t": round(t, 3), "fin": round(t + d, 3), "blocs": [[round(t + s, 3), b] for s, b in zip(st, bl)]})
    morceaux += [w, np.zeros(int(sr * r["pause"]), np.float32)]; t += (len(w) + int(sr * r["pause"])) / sr
nom = Path(sys.argv[1]).stem
sf.write(ICI / f"vo/{nom}.wav", np.concatenate(morceaux), sr)
(ICI / "reperes.js").write_text("window.REP=" + json.dumps({"duree": round(t, 2), "titre": L["titre"], "numero": L["numero"], "r": rep}, ensure_ascii=False, indent=1), encoding="utf-8")
print("durée", round(t, 2))
