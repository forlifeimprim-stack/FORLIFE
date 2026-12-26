"""Musique originale synthétisée (kora, piano feutré, cordes), calée sur reperes.js et mixée sous la voix.
Usage : python musique.py vo/01.wav sortie.wav"""
import json, sys, numpy as np, soundfile as sf
from pathlib import Path
from functools import lru_cache
from scipy.signal import butter, sosfilt, lfilter, fftconvolve
SR = 44100; ICI = Path(__file__).parent
R = json.loads((ICI / "reperes.js").read_text("utf-8").split("=", 1)[1]); D = R["duree"]; N = int(D * SR)
rep = {r["cle"]: r for r in R["r"]}
rng = np.random.default_rng(7); f = lambda m: 440 * 2 ** ((m - 69) / 12)
P, K, C = (np.zeros((2, N + 8 * SR), np.float32) for _ in range(3))   # piano, kora, cordes (stéréo)
lp = lambda x, c: sosfilt(butter(2, c, fs=SR, output="sos"), x)

def pose(piste, t, y, pan=0.):
    i = max(0, int(t * SR)); m = min(len(y), piste.shape[1] - i)
    if m > 0:
        for c, g in enumerate((np.cos((pan + 1) * np.pi / 4), np.sin((pan + 1) * np.pi / 4))): piste[c, i:i + m] += y[:m] * g * 1.41

@lru_cache(None)
def n_piano(m):
    x = np.arange(int(4.5 * SR)) / SR; y = np.zeros(len(x))
    for k in range(1, 7):
        fk = f(m) * k * np.sqrt(1 + 4e-4 * k * k)
        if fk < 9000: y += np.sin(2 * np.pi * fk * x) * np.exp(-x * (.6 + .45 * k + (m - 50) * .02)) / k ** 1.9
    return (y * np.minimum(1, x / .007)).astype("f")

@lru_cache(None)
def n_kora(m):
    # corde pincée (Karplus-Strong), attaque adoucie
    p = SR / f(m) - .5; n = int(p); a = p - n   # boucle de retard n + a + 0,5 : note juste
    x = np.zeros(int(3 * SR)); x[:n] = lp(np.random.default_rng(m).uniform(-1, 1, n), 3200)
    den = np.zeros(n + 3); den[0] = 1; den[n:] = -.997 * np.convolve([1 - a, a], [.5, .5])
    y = lfilter([1], den, x); y *= np.exp(-np.arange(len(y)) / SR * .9); return (y / abs(y).max() * .8).astype("f")

def cordes(t, d, m, v, pan):
    n = int((d + 2.4) * SR); x = np.arange(n) / SR
    y = sum(np.sin(2 * np.pi * f(m) * (1 + q) * k * x + rng.uniform(0, 6) + .25 * np.sin(2 * np.pi * 4.6 * x + q * 900)) / k ** 1.7 for q in (-.0025, 0, .003) for k in range(1, 6))
    pose(C, t, (y * np.minimum(1, x / 1.7) * np.clip((d + 2.2 - x) / 2.2, 0, 1) * v).astype("f"), pan)

la, fa, do, sol, re, mi = (45, [57, 60, 64]), (41, [57, 60, 65]), (48, [55, 60, 64]), (43, [55, 59, 62]), (38, [57, 62, 65]), (40, [56, 59, 64])
DO, SOL, LA, FA = (48, [60, 64, 67]), (43, [59, 62, 67]), (45, [60, 64, 69]), (41, [60, 65, 69])
# (réplique où commence la section, accords, kora, cordes, piano) : l'histoire de l'oubli en mineur, la réponse de Dieu en majeur
S = [("auteur", [DO, FA, DO, SOL], .55, 0, .5), ("adresse", [LA, FA, DO, mi], .3, .3, .5),
     ("josue", [la, fa, do, sol], .35, .25, .5), ("mariage", [la, sol, fa, sol], .7, .3, .45),
     ("noms", [la, fa, re, mi], 0, .5, .4), ("soir", [la, fa, la, mi], 0, .35, .45),
     ("bethleem", [re, la, fa, sol], .45, .35, .4), ("refuse", [fa, sol, la, sol], .5, .6, .45),
     ("message", [DO, SOL, LA, FA], .55, .9, .5), ("piege1", [re, la, fa, mi], .25, .5, .45),
     ("faute", [fa, sol, LA, SOL], .4, .6, .45), ("faire", [DO, SOL, LA, FA], .7, .6, .45),
     ("verset", [FA, SOL, DO, LA], .5, 1.1, .5), ("lire", [DO, SOL, FA, SOL], .75, .8, .5)]
fin = rep["suite"]["fin"] + .2; deb = [max(0, rep[s[0]]["t"] - .35) for s in S]; deb[0] = 0
for (nom, acc, kk, kc, kp), t0, t1 in zip(S, deb, deb[1:] + [fin]):
    nb = max(1, round((t1 - t0) / 3.6)); mes = (t1 - t0) / nb
    for j in range(nb):
        t = t0 + j * mes; b, a = acc[j % 4]; h = lambda: rng.uniform(0, .014)
        pose(P, t, n_piano(b) * kp, -.1); pose(P, t + mes / 2 + h(), n_piano(b + 12) * kp * .4, -.1)
        for q, m in ((1, a[1]), (2.5, a[2]), (3, a[0] + 12)): pose(P, t + q * mes / 4 + h(), n_piano(m) * kp * rng.uniform(.38, .5), .15)
        if kk:
            for q, m in enumerate([a[0], a[2], a[1] + 12, a[2], a[0] + 12, a[1], a[2] + 12, a[1] + 12] if kk > .4 else [None, a[2], None, a[0] + 12, None, None, a[1] + 12, None]):
                if m: pose(K, t + q * mes / 8 + h(), n_kora(m) * kk * rng.uniform(.3, .46), .45 if q % 2 else -.45)
        if kc:
            for i, m in enumerate([b + 12] + a): cordes(t, mes, m, .04 * kc, (-.5, -.2, .2, .5)[i])
for i, m in enumerate((36, 48, 55, 60, 64, 72)): pose(P, fin + i * .05, n_piano(m) * .32); 
pose(K, fin + .4, n_kora(76) * .25, .3)
ir = rng.standard_normal((2, int(2.4 * SR))) * np.exp(-np.arange(int(2.4 * SR)) / SR * 2.8); ir /= np.sqrt((ir ** 2).sum(1, keepdims=True))
st = np.stack([(m := lp(P[c], 2600) + .8 * lp(K[c], 4200) + lp(C[c], 1600)) + .38 * lp(fftconvolve(m, ir[c])[:len(m)], 4000) for c in (0, 1)], 1)[:N]
st *= np.minimum(1, (D - np.arange(N) / SR) / 1.6)[:, None]; st = np.tanh(st / np.percentile(abs(st), 99.95) * .75)
vo, s = sf.read(sys.argv[1]); assert s == SR; vo = np.pad(vo, (0, max(0, N - len(vo))))[:N]; vo = sosfilt(butter(2, 70, "high", fs=SR, output="sos"), vo); vo /= abs(vo).max()
# la musique descend de 7 dB sous la voix et remonte dans les respirations
parle = np.zeros(N)
for r in R["r"]: parle[int(max(0, r["t"] - .2) * SR):int((r["fin"] + .2) * SR)] = 1
k = int(.45 * SR); parle = np.convolve(np.pad(parle, k, "edge")[::441], np.ones(k // 441) / (k // 441), "same"); parle = np.interp(np.arange(N) + k, np.arange(len(parle)) * 441, parle)
MUS = .2; sous = st * (MUS * 10 ** (-7 * parle / 20))[:, None]; mix = .8 * vo[:, None] + sous
e = np.convolve(vo ** 2, np.ones(4410) / 4410, "same") > 1e-3; rms = lambda x: 20 * np.log10(np.sqrt(np.mean(x[e] ** 2)))
print("voix/musique (dB) :", round(rms(.8 * vo) - rms(sous[:, 0]), 1), "| durée", round(D, 2))
sf.write(sys.argv[2], mix / abs(mix).max() * .9, SR)
if len(sys.argv) > 3: sf.write(sys.argv[3], st * .7, SR)   # musique seule
