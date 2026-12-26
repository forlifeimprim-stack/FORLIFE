"""Texte découpé -> lettres/NN.json, avec l'instant de chaque sous-titre dans sa prise de voix.
Usage : python reperer.py NN DOSSIER_SEG
textes/NN.txt : 1re ligne « numéro titre », puis des blocs « clé source silence [=fin] » suivis des sous-titres séparés par « / »
(« | » = retour à la ligne, « @s » = instant imposé). DOSSIER_SEG/NN-k.seg : transcription Whisper, une ligne « début-fin texte » par
segment entre deux silences. Le texte écrit fait foi : la transcription ne sert qu'à trouver les instants."""
import json, re, sys, unicodedata
from difflib import SequenceMatcher
from pathlib import Path
nn, seg = sys.argv[1], Path(sys.argv[2]); ici = Path(__file__).parent
mots = lambda s: re.findall(r"[a-z0-9]+", unicodedata.normalize("NFD", s.lower()).encode("ascii", "ignore").decode())
tete, *corps = re.split(r"\n\s*\n", (ici / f"textes/{nn}.txt").read_text("utf-8").strip()); num, titre = tete.split(" ", 1)
R = []
for c in corps:
    h, txt = c.strip().split("\n", 1); h = h.split(); fin = [float(x[1:]) for x in h if x[0] == "="]
    R.append({"cle": h[0], "source": int(h[1]) if h[1].isdigit() else h[1], "plus": float(h[2]), **({"fin": fin[0]} if fin else {}), "blocs": [b.strip() for b in txt.split("/")]})
for s in {r["source"] for r in R if isinstance(r["source"], int)}:
    asr, debuts = [], []                                  # (mot, instant)
    for l in (seg / f"{nn}-{s}.seg").read_text("utf-8").splitlines():
        iv, t = l.split(" ", 1); a, b = map(float, iv.split("-")); m = mots(t); n = sum(map(len, m)) or 1; k = 0; debuts.append(a)
        for w in m: asr.append((w, a + (b - a) * k / n)); k += len(w)
    B = [(r, i) for r in R if r["source"] == s for i in range(len(r["blocs"]))]; ecrit, pos = [], []
    for r, i in B: pos.append(len(ecrit)); ecrit += mots(r["blocs"][i].split("@")[0])
    T = [None] * len(ecrit)
    for x, y, n in SequenceMatcher(None, ecrit, [w for w, _ in asr], autojunk=False).get_matching_blocks():
        for k in range(n): T[x + k] = asr[y + k][1]
    connus = [i for i, t in enumerate(T) if t is not None]
    for i, t in enumerate(T):
        if t is None:
            g = max([k for k in connus if k < i], default=None); d = min([k for k in connus if k > i], default=None)
            T[i] = 0. if g is None else T[g] + .3 * (i - g) if d is None else T[g] + (T[d] - T[g]) * (i - g) / (d - g)
    dern = -1
    for (r, i), p in zip(B, pos):
        t = T[p]; q = min(debuts, key=lambda d: abs(d - t)); cale = abs(q - t) < .45 and q > dern
        if i == 0 and not cale: print("À vérifier :", r["cle"], round(t, 2))
        t = q if cale else t; b, _, impose = r["blocs"][i].partition("@")
        t = float(impose) if impose else t; dern = t; r["blocs"][i] = [round(t, 2), b.strip()]
for r in R:
    r["blocs"] = [b if isinstance(b, list) else [float(b.split("@")[1]), b.split("@")[0].strip()] for b in r["blocs"]]
(ici / f"lettres/{nn}.json").write_text(json.dumps({"titre": titre.strip(), "numero": int(num), "repliques": R}, ensure_ascii=False, indent=1), "utf-8")
