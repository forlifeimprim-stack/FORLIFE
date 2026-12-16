"""Musique originale afrobeat (afrobeats moderne), 100 BPM, mesures à 1,2 + 2,4k. La mineur : Am – F – C – G.
Kick syncopé, clap sur 2 et 4, rimshot en 3-3-2, shaker 16e, talking drum, basse sub glissée,
Rhodes en contretemps, marimba (motif accrocheur), nappe. Sections comme music2 : intro < 3,6 · plein < 18 ·
doux (témoignage) < 30 · plein < 37,2 · fin."""
import numpy as np
SR = 48000; T = 38.0; N = int(T * SR)
rng = np.random.default_rng(11)
BEAT = .6; S16 = BEAT / 4; BAR0 = 1.2; SW = .018  # swing des 16e impaires
L = np.zeros(N, np.float32); R = np.zeros(N, np.float32); C = np.zeros(N, np.float32)
def add(buf, sig, t, g=1.0):
    s = int(round(t * SR)); a = max(0, -s); s = max(0, s); n = min(len(sig) - a, len(buf) - s)
    if n > 0: buf[s:s + n] += g * sig[a:a + n]
mtof = lambda m: 440 * 2 ** ((m - 69) / 12)
TT = lambda d: np.arange(int(d * SR)) / SR

def kick():
    t = TT(.4); return (np.tanh(1.6 * np.sin(2 * np.pi * np.cumsum(45 + 110 * np.exp(-t * 32)) / SR)) * np.exp(-t * 7) * .8).astype(np.float32)
def clap():
    t = TT(.25); x = rng.standard_normal(len(t)); x -= np.convolve(x, np.ones(5) / 5, 'same')
    env = sum(np.exp(-np.maximum(t - o, 0) * 90) * (t >= o) for o in (0, .009, .018)) * .5 + np.exp(-t * 18) * .6
    return (x * env * .2).astype(np.float32)
def rim():
    t = TT(.08); x = np.sin(2 * np.pi * 1700 * t) + .6 * np.sin(2 * np.pi * 820 * t) + .3 * rng.standard_normal(len(t))
    return (x * np.exp(-t * 70) * .13).astype(np.float32)
def shaker(a=1.):
    n = int(.05 * SR); x = rng.standard_normal(n); x -= np.convolve(x, np.ones(3) / 3, 'same')
    return (x * np.sin(np.pi * np.arange(n) / n) ** 2 * .04 * a).astype(np.float32)
def tdrum(f0=200, bend=1.5):
    t = TT(.3); f = f0 * (1 + (bend - 1) * np.exp(-t * 14))
    return (np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 11) * .3).astype(np.float32)
def bass(m, dur, slide=0):
    t = TT(dur + .06); f = mtof(m) * 2 ** (slide / 12 * np.minimum(1, t / .08))
    ph = 2 * np.pi * np.cumsum(f) / SR; x = np.sin(ph) + .25 * np.sin(2 * ph)
    e = np.minimum(1, t / .005) * np.where(t < dur, 1 - .4 * t / dur, .6 * np.exp(-(t - dur) / .02))
    return (np.tanh(1.3 * x) * e * .34).astype(np.float32)
def rhodes(ms, dur=.35):
    t = TT(dur + .3); x = np.zeros(len(t))
    for m in ms:
        f = mtof(m); x += np.sin(2 * np.pi * f * t + 1.2 * np.exp(-t * 8) * np.sin(2 * np.pi * 7 * f * t)) * (1 + .15 * np.sin(2 * np.pi * 5 * t))
    e = np.minimum(1, t / .004) * np.exp(-t * 3) * np.where(t < dur, 1, np.exp(-(t - dur) / .06))
    return (x * e * .055).astype(np.float32)
def marimba(m, d=.5):
    t = TT(d); f = mtof(m)
    x = np.sin(2 * np.pi * f * t) * np.exp(-t * 7) + .35 * np.sin(2 * np.pi * 3.93 * f * t) * np.exp(-t * 30) + .1 * np.sin(2 * np.pi * 9.2 * f * t) * np.exp(-t * 60)
    return (x * np.minimum(1, t / .002) * .2).astype(np.float32)
def pad(ms, dur, g=1.):
    t = TT(dur); x = np.zeros(len(t))
    for m in ms:
        for det in (-.08, .08):
            ph = 2 * np.pi * mtof(m + det) * t; x += sum(np.sin(h * ph) / h for h in range(1, 8))
    e = np.minimum(1, t / .4) * np.minimum(1, (dur - t) / .4)
    return (x / (len(ms) * 6) * e * .1 * g).astype(np.float32)

CH = [[57, 60, 64], [53, 57, 60], [48, 52, 55], [55, 59, 62]]   # Am F C G
ROOT = [33, 29, 36, 31]
# basse : (pas 16e, intervalle, durée, glissé)
BL = [(0, 0, .3, 0), (3, 0, .12, 0), (6, 12, .2, -12), (10, 0, .25, 0), (13, 7, .12, 0), (14, 5, .12, 0)]
KICK = {0: 1., 6: .7, 8: .9, 11: .5}           # afrobeats syncopé
RIM = [3, 6, 10, 14]                            # 3-3-2
# marimba : motif 2 mesures en la pentatonique, répété (pas 16e, note)
MAR = [[(0, 76), (3, 72), (6, 74), (8, 69), (10, 72), (12, 76), (14, 79)],
       [(0, 77), (3, 76), (6, 72), (8, 74), (11, 72), (14, 69)],
       [(0, 76), (3, 72), (6, 74), (8, 79), (10, 76), (12, 74), (14, 72)],
       [(0, 74), (2, 71), (4, 74), (6, 79), (8, 74), (11, 71), (14, 67)]]
SECT = lambda t: 'intro' if t < 3.6 else 'full' if t < 18.0 else 'soft' if t < 30.0 else 'full' if t < 37.2 else 'end'
K, CL, RM = kick(), clap(), rim()
for b in range(-1, 17):
    t0 = BAR0 + b * 2.4; ci = b % 4
    if t0 >= T: break
    sb = SECT(max(t0, 0) + .01)
    if sb != 'end': add(C, pad([m + 12 for m in CH[ci]], 2.6, {'soft': 1.0, 'intro': .9}.get(sb, .55)), t0 - .1)
    for s in range(16):
        t = t0 + s * S16 + (SW if s % 2 else 0)
        if t < 0 or t >= T: continue
        sec = SECT(t)
        if sec == 'end': continue
        full = sec == 'full'
        if full:
            if s in KICK: add(C, K, t, KICK[s])
            if s in (4, 12): add(C, CL, t); add(L, CL, t + .012, .3)
            if s in RIM: add(R, RM, t, .9)
            for st, iv, d, sl in BL:
                if st == s: add(C, bass(ROOT[ci] + iv - sl, d, sl), t)
            if s % 4 == 2: add(L, rhodes(CH[ci], .18), t, .9); add(R, rhodes(CH[ci], .18), t + .01, .6)
            if b % 2 == 1 and s in (13, 14, 15) and ci == 3: add(R, tdrum(180 + 40 * (s - 13), 1.6), t, .7)
        if sec == 'soft':
            if s in (0, 8): add(C, K, t, .35)
            if s in RIM: add(R, RM, t, .45)
            if s in (0, 10): add(C, bass(ROOT[ci], .5), t, .55)
            if s in (2, 10): add(L, rhodes(CH[ci], .3), t, .55)
        # marimba : motif à partir du drop, plus discret sous le témoignage
        if sec in ('full', 'soft') and t >= 3.6:
            for st, m in MAR[ci]:
                if st == s:
                    g = .8 if full else .35
                    add(R, marimba(m), t, g); add(L, marimba(m), t + .014, g * .55)
                    if full and t0 >= 8.4: add(L, marimba(m - 12, .4), t, .3)
        if sec in ('full', 'soft', 'intro'):
            add(L if s % 2 else R, shaker(1. if s % 4 == 2 else .55), t, 1. if full else .55)
        if sec == 'intro' and t > .6 and s in (0, 6, 10): add(L, marimba(MAR[ci][0][1] - 12 + (s == 6) * 3, .6), t, .4)
# montée vers 3,6 : talking drum + souffle
for i in range(12):
    t = 2.4 + i * .1; add(L if i % 2 else R, tdrum(170 + 12 * i, 1.4), t, .25 + .5 * i / 12)
n = int(1.4 * SR); tt = np.arange(n) / SR; x = np.convolve(rng.standard_normal(n), np.ones(8) / 8, 'same') * (tt / tt[-1]) ** 2.5 * .1
add(C, x.astype(np.float32), 2.2)
add(C, K, 3.6, 1.2)
# fin : accord + marimba
for j, m in enumerate(CH[0]): add(L if j % 2 else R, marimba(m + 12, 1.5), 37.2 + j * .04, .8)
add(C, rhodes(CH[0], 1.0), 37.2, 1.2); add(C, K, 37.2, 1.); add(C, bass(33, .8), 37.2); add(C, pad([m + 12 for m in CH[0]], .8, 1.2), 37.2)
ir = (rng.standard_normal(int(1.0 * SR)) * np.exp(-np.arange(int(1.0 * SR)) / SR / .25) * .018).astype(np.float32)
def rev(x): return np.fft.irfft(np.fft.rfft(x, len(x) + len(ir)) * np.fft.rfft(ir, len(x) + len(ir)))[:len(x)].astype(np.float32)
wet = rev(L + R + .3 * C)
mus = np.stack([C + L + .3 * R + wet, C + R + .3 * L + wet], 1)
i1 = int(3.6 * SR)
def lp(x, k):
    c = np.cumsum(np.concatenate([[0], x])); y = (c[k:] - c[:-k]) / k
    return np.pad(y, (k // 2, len(x) - len(y) - k // 2)).astype(np.float32)
for ch in range(2):
    f = lp(mus[:i1, ch], 16); w = np.linspace(1, .25, i1) ** 1.5; mus[:i1, ch] = f * w + mus[:i1, ch] * (1 - w)
mus = np.tanh(mus * 1.4) / 1.4
a = int(37.4 * SR); mus[a:] *= np.linspace(1, 0, N - a)[:, None] ** 2
mus.astype(np.float32).tofile('audio/music3.f32'); print('ok', np.abs(mus).max())
