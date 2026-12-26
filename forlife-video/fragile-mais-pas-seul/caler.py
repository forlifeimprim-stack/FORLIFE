"""Assemble les enregistrements d'une lettre (vo/NN-1.mp3, NN-2.mp3…) -> vo/NN.wav + reperes/NN.js
Usage : python caler.py lettres/NN.json
Dans le JSON, chaque réplique donne sa source, l'instant de chaque bloc de sous-titre DANS cette source, et « plus » :
le silence ajouté après elle. « source » : 1, 2… pour les prises de la lettre, "01-4" pour reprendre celle d'une autre lettre (« fin » obligatoire). On coupe toujours dans un silence, 60 ms avant la réplique."""
import json, sys, subprocess, numpy as np, soundfile as sf
from pathlib import Path
SR, AV = 44100, .06
L = json.loads(Path(sys.argv[1]).read_text("utf-8")); nn = f"{L['numero']:02d}"; R = L["repliques"]; ici = Path(__file__).parent
son = {s: np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", ici / f"vo/{s if isinstance(s, str) else f'{nn}-{s}'}.mp3", "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout, "f")
       for s in {r["source"] for r in R}}
# même niveau pour toutes les prises
for s, y in son.items(): son[s] = y * .08 / np.sqrt(np.mean(y[abs(y) > .01] ** 2))
sortie, reps, t = [np.zeros(int(.4 * SR), "f")], [], .4
for i, r in enumerate(R):
    y = son[r["source"]]; suite = [q["blocs"][0][0] for q in R if q["source"] == r["source"] and q["blocs"][0][0] > r["blocs"][-1][0]]
    a = max(0, r["blocs"][0][0] - AV); b = r.get("fin") or (min(suite) - AV if suite else len(y) / SR)
    x = y[int(a * SR):int(b * SR)].copy(); n = int(.008 * SR); x[:n] *= np.linspace(0, 1, n); x[-n:] *= np.linspace(1, 0, n)
    e = np.sqrt(np.convolve(x ** 2, np.ones(882) / 882, "same")); voix = np.nonzero(e > .012)[0]
    if i and R[i - 1]["source"] != r["source"]: sortie.append(np.zeros(int(.35 * SR), "f")); t += .35
    reps.append({"cle": r["cle"], "t": round(t + r["blocs"][0][0] - a, 3), "fin": round(t + voix[-1] / SR, 3), "blocs": [[round(t + b0 - a, 3), txt] for b0, txt in r["blocs"]]})
    sortie += [x, np.zeros(int(r["plus"] * SR), "f")]; t += len(x) / SR + int(r["plus"] * SR) / SR
y = np.concatenate(sortie); sf.write(ici / f"vo/{nn}.wav", y / abs(y).max() * .9, SR)
(ici / f"reperes/{nn}.js").write_text("window.REP=" + json.dumps({"duree": round(len(y) / SR, 2), "titre": L["titre"], "numero": L["numero"], "r": reps}, ensure_ascii=False, indent=1), "utf-8")
print(round(len(y) / SR, 2), "s"); [print(q["cle"], q["t"], q["fin"]) for q in reps]
