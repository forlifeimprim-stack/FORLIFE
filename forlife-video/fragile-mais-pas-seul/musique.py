"""Musique originale synthétisée (piano feutré + cordes) calée sur reperes.js, mixée sous la voix. -> mixage.wav
Usage : python musique.py vo/01.wav sortie.wav"""
import json, sys, re, numpy as np, soundfile as sf
from pathlib import Path
from scipy.signal import butter, sosfilt, fftconvolve
SR = 44100; R = json.loads((Path(__file__).parent / "reperes.js").read_text("utf-8").split("=", 1)[1]); D = R["duree"]; N = int(D * SR)
rng = np.random.default_rng(7); G = np.zeros(N + 8 * SR, np.float32); C = np.zeros_like(G)
f = lambda m: 440 * 2 ** ((m - 69) / 12)
lp = lambda x, c: sosfilt(butter(2, c, fs=SR, output="sos"), x)

def piano(t, m, v):
    n = int(4 * SR); x = np.arange(n) / SR; y = np.zeros(n)
    for k in range(1, 7):
        fk = f(m) * k * np.sqrt(1 + 4e-4 * k * k)
        if fk < 9000: y += np.sin(2 * np.pi * fk * x) * np.exp(-x * (.7 + .45 * k + (m - 50) * .02)) / k ** 1.9
    y *= np.minimum(1, x / .006) * v; i = int(t * SR); G[i:i + n] += y[:max(0, len(G) - i)]

def cordes(t, d, m, v):
    n = int((d + 2) * SR); x = np.arange(n) / SR; y = sum(np.sin(2 * np.pi * f(m) * (1 + q) * k * x + rng.uniform(0, 6)) / k ** 1.6 for q in (-.0025, 0, .003) for k in range(1, 6))
    env = np.minimum(1, x / 1.6) * np.clip((d + 1.8 - x) / 1.8, 0, 1); i = int(t * SR); m2 = min(n, len(C) - i); C[i:i + m2] += (y * env * v)[:m2]

# la mineur, dépouillé -> do majeur, ouvert, à partir de « tu n'y es pour rien »
bascule = R["r"][8]["t"]; fin = R["r"][12]["fin"] + .4; mes = 60 / 72 * 4
triste = [(45, [57, 60, 64]), (41, [57, 60, 65]), (48, [55, 60, 64]), (43, [55, 59, 62])]
clair = [(48, [60, 64, 67]), (43, [59, 62, 67]), (45, [60, 64, 69]), (41, [60, 65, 69])]
t = bascule - np.ceil(bascule / mes) * mes; i = 0
while t < fin - 1:
    espoir = t >= bascule - .01; b, a = (clair if espoir else triste)[i % 4]
    if t >= 0: piano(t, b, .5)
    motif = [a[0], a[1], a[2], a[1] + 12, a[2], a[1], a[0] + 12, a[2]] if espoir else [a[0], None, a[2], None, a[1], None, a[2], None]
    for k, m in enumerate(motif):
        if m and 0 <= t + k * mes / 8 < fin: piano(t + k * mes / 8 + rng.uniform(0, .012), m, rng.uniform(.2, .28))
    if t > 8: [cordes(max(t, 0), mes, m, .05 if espoir else .024) for m in [b + 12] + a]
    t += mes; i += 1; 
    if abs(t - bascule) < .01: i = 0
for m in (36, 48, 55, 60, 64, 72): piano(fin, m, .3)
mus = lp(G, 2600) + lp(C, 1500)
ir = rng.standard_normal((2, int(2.2 * SR))) * np.exp(-np.arange(int(2.2 * SR)) / SR * 3); ir /= np.sqrt((ir ** 2).sum(1, keepdims=True))
st = np.stack([mus + .35 * lp(fftconvolve(mus, ir[c])[:len(mus)], 4000) for c in (0, 1)], 1)[:N]
st *= np.minimum(1, (D - np.arange(N) / SR) / 1.6)[:, None]; st /= abs(st).max()
vo, s = sf.read(sys.argv[1]); assert s == SR; vo = np.pad(vo, (0, max(0, N - len(vo))))[:N]; vo = sosfilt(butter(2, 70, "high", fs=SR, output="sos"), vo); vo /= abs(vo).max()
parle = np.zeros(N)
for r in R["r"]: parle[int((r["t"] - .15) * SR):int((r["fin"] + .15) * SR)] = 1
k = int(.35 * SR); c = np.cumsum(np.pad(parle, (k, 0))); parle = (c[k:] - c[:-k]) / k
mix = .8 * vo[:, None] + st * (.42 * 10 ** (-7 * parle / 20))[:, None]
actif = parle > .9; rms = lambda x: 20 * np.log10(np.sqrt(np.mean(x[actif] ** 2)))
print("voix/musique (dB) :", round(rms(.8 * vo) - rms((st * .42 * 10 ** (-7 / 20))[:, 0]), 1))
sf.write(sys.argv[2], mix / abs(mix).max() * .9, SR)
