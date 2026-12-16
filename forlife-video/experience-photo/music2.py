"""Musique originale « esprit ivoirien » (highlife / gospel ivoirien), 100 BPM, mesures à 1,2 + 2,4k.
Guitares en arpèges chantants (Karplus-Strong), guitare rythmique, basse ronde, djembé, cloche, shaker, chœurs « aah ».
Sections : intro < 3,6 · plein < 18,0 · doux (témoignage) < 30,0 · plein < 37,2 · accord final 37,2 → 38,0."""
import numpy as np
SR = 48000; T = 38.0; N = int(T * SR)
rng = np.random.default_rng(5)
BEAT = .6; S16 = BEAT / 4; BAR0 = 1.2
L = np.zeros(N, np.float32); R = np.zeros(N, np.float32); C = np.zeros(N, np.float32)
def add(buf, sig, t, g=1.0):
    s = int(round(t * SR)); a = max(0, -s); s = max(0, s); n = min(len(sig) - a, len(buf) - s)
    if n > 0: buf[s:s + n] += g * sig[a:a + n]
mtof = lambda m: 440 * 2 ** ((m - 69) / 12)

_ks = {}
def pluck(m, dur=.6, bright=.5, damp=.996):
    key = (m, dur, bright, damp)
    if key in _ks: return _ks[key]
    f = mtof(m); p = int(SR / f); n = int(dur * SR)
    buf = rng.uniform(-1, 1, p) * 1.0
    buf = np.convolve(buf, [bright, 1 - bright], 'same')
    out = np.zeros(n); b = buf.copy(); i = 0
    # Karplus-Strong vectorisé par période
    k = 0
    while k < n:
        seg = b[:min(p, n - k)]; out[k:k + len(seg)] = seg
        b = damp * .5 * (b + np.roll(b, -1)); k += p
    e = np.minimum(1, np.arange(n) / (.002 * SR)) * np.minimum(1, (n - np.arange(n)) / (.02 * SR))
    y = (out * e * .35).astype(np.float32); _ks[key] = y; return y

def choir(ms, dur, g=1.0):
    n = int(dur * SR); tt = np.arange(n) / SR; x = np.zeros(n)
    for m in ms:
        for det in (-.12, 0, .12):
            f = mtof(m + det); vib = 1 + .004 * np.sin(2 * np.pi * 5.2 * tt + m)
            ph = 2 * np.pi * np.cumsum(f * vib) / SR
            x += sum(np.sin(h * ph) / h for h in range(1, 14))
    X = np.fft.rfft(x); fr = np.fft.rfftfreq(n, 1 / SR)
    H = sum(a * np.exp(-((fr - fc) / bw) ** 2) for fc, bw, a in ((750, 110, 1), (1150, 120, .55), (2800, 200, .22), (300, 120, .4)))
    y = np.fft.irfft(X * H, n)
    e = np.minimum(1, tt / .5) * np.minimum(1, (dur - tt) / .5)
    return (y / (np.abs(y).max() + 1e-9) * e * .12 * g).astype(np.float32)

def bassn(m, dur=.28):
    n = int((dur + .08) * SR); tt = np.arange(n) / SR; f = mtof(m)
    x = np.sin(2 * np.pi * f * tt) + .3 * np.sin(4 * np.pi * f * tt) + .1 * np.sin(6 * np.pi * f * tt)
    e = np.minimum(1, tt / .006) * np.where(tt < dur, np.exp(-tt * 2.5), np.exp(-dur * 2.5) * np.exp(-(tt - dur) / .03))
    return (np.tanh(1.4 * x) * e * .3).astype(np.float32)
def kick():
    tt = np.arange(int(.35 * SR)) / SR
    return (np.sin(2 * np.pi * np.cumsum(48 + 100 * np.exp(-tt * 28)) / SR) * np.exp(-tt * 10) * .85).astype(np.float32)
def snare():
    n = int(.22 * SR); tt = np.arange(n) / SR; x = rng.standard_normal(n); x -= np.convolve(x, np.ones(6) / 6, 'same')
    return ((x * .6 + np.sin(2 * np.pi * 190 * tt)) * np.exp(-tt * 22) * .22).astype(np.float32)
def djembe(kind):
    n = int(.3 * SR); tt = np.arange(n) / SR
    if kind == 'B': f, d, g = 80, 12, .5
    elif kind == 'T': f, d, g = 210, 18, .32
    else: f, d, g = 380, 35, .3
    x = np.sin(2 * np.pi * np.cumsum(f * (1 + .6 * np.exp(-tt * 50))) / SR)
    if kind == 'S': nz = rng.standard_normal(n) * np.exp(-tt * 60); x = x * .6 + nz * .5
    return (x * np.exp(-tt * d) * g).astype(np.float32)
def bell(f=1250):
    tt = np.arange(int(.25 * SR)) / SR
    return ((np.sin(2 * np.pi * f * tt) + .5 * np.sin(2 * np.pi * f * 2.76 * tt)) * np.exp(-tt * 16) * .07).astype(np.float32)
def shaker(a=1.):
    n = int(.06 * SR); x = rng.standard_normal(n); x -= np.convolve(x, np.ones(3) / 3, 'same')
    return (x * np.sin(np.pi * np.arange(n) / n) ** 2 * .045 * a).astype(np.float32)

# sol majeur : G – Em – C – D
CH = [[55, 59, 62, 67], [52, 55, 59, 64], [48, 52, 55, 60], [50, 54, 57, 62]]
ROOT = [43, 40, 36, 38]
# arpège highlife en tierces (pas de 16e, indice de note dans l'accord + octave)
ARP = [(0, 2), (2, 1), (3, 3), (5, 2), (6, 1), (8, 3), (10, 2), (11, 1), (12, 3), (14, 2)]
# mélodie de guitare solo (motif chantant, 2 mesures), (pas 16e, note, durée)
LEAD = [[(0, 74, .5), (4, 76, .3), (6, 74, .3), (8, 71, .5), (12, 69, .3), (14, 71, .3)],
        [(0, 71, .5), (4, 67, .3), (6, 69, .3), (8, 71, .8), (14, 74, .2)],
        [(0, 72, .5), (4, 71, .3), (6, 69, .3), (8, 67, .5), (12, 64, .3), (14, 67, .3)],
        [(0, 69, .6), (6, 71, .3), (8, 74, .4), (10, 72, .3), (12, 71, .3), (14, 69, .3)]]
DJ = {0: 'B', 3: 'T', 4: 'S', 6: 'T', 7: 'T', 10: 'S', 11: 'T', 12: 'B', 14: 'S'}
BELL = [0, 3, 6, 8, 10, 12, 14]
SECT = lambda t: 'intro' if t < 3.6 else 'full' if t < 18.0 else 'soft' if t < 30.0 else 'full' if t < 37.2 else 'end'
K, SN = kick(), snare()
for b in range(-1, 17):
    t0 = BAR0 + b * 2.4; ci = b % 4
    if t0 >= T: break
    secb = SECT(max(t0, 0) + .01)
    if secb in ('soft', 'intro'): add(C, choir([m + 12 for m in CH[ci][1:]], 3.1, .9 if secb == 'soft' else .6), t0 - .35)
    if secb == 'full' and t0 > 3.5: add(C, choir([m + 12 for m in CH[ci][1:]], 3.1, .45), t0 - .35)
    for s in range(16):
        t = t0 + s * S16 + (.01 if s % 2 else 0)
        if t < 0 or t >= T: continue
        sec = SECT(t)
        if sec == 'end': continue
        if sec == 'full':
            if s in (0, 6, 8, 11): add(C, K, t, 1. if s in (0, 8) else .6)
            if s in (4, 12): add(C, SN, t)
            if s in DJ: add(L, djembe(DJ[s]), t, .9)
            if s in BELL: add(R, bell(1250 if s in (0, 8) else 1480), t, 1.0)
            if s in (0, 3, 6, 8, 10, 12, 14):
                m = ROOT[ci] + {0: 0, 3: 7, 6: 12, 8: 0, 10: 7, 12: 10 if ci == 3 else 9, 14: 7}[s]
                add(C, bassn(m, .2), t)
            # guitare rythmique (étouffée, contretemps)
            if s % 4 == 2:
                for j, m in enumerate(CH[ci]): add(L, pluck(m + 12, .12, .3, .99), t + j * .006, .5)
            # lead : à partir de la 2e mesure pleine
            if t0 >= 6.0:
                for st, m, d in LEAD[ci]:
                    if st == s: add(R, pluck(m, d + .4, .6, .9975), t, .75); add(L, pluck(m, d + .4, .6, .9975), t + .012, .35)
        if sec in ('full', 'soft', 'intro'):
            # arpège highlife (guitare principale)
            for st, k in ARP:
                if st == s:
                    m = CH[ci][k] + 12; g = .55 if sec == 'full' else .45
                    add(L, pluck(m, .5, .55, .9965), t, g); add(R, pluck(m + 4 if k < 3 else m - 3, .5, .55, .9965), t + .008, g * .6)
            add(L if s % 2 else R, shaker(1. if s % 4 == 2 else .5), t, 1. if sec == 'full' else .6)
            if sec == 'soft' and s in (0, 8): add(L, djembe('B'), t, .6)
            if sec == 'soft' and s in (4, 12): add(R, djembe('S'), t, .35)
# montée vers 3,6 (roulement de djembé + souffle)
for i in range(16):
    t = 3.6 - 1.2 + i * .075; add(L if i % 2 else R, djembe('T' if i % 3 else 'S'), t, .3 + .5 * i / 16)
n = int(1.6 * SR); tt = np.arange(n) / SR; x = np.convolve(rng.standard_normal(n), np.ones(8) / 8, 'same') * (tt / tt[-1]) ** 2.5 * .1
add(C, x.astype(np.float32), 2.0)
# accord final
for j, m in enumerate(CH[0]): add(L if j % 2 else R, pluck(m + 12, 1.8, .6, .9985), 37.2 + j * .03, .8)
add(C, choir([m + 12 for m in CH[0][1:]], .8, 1.2), 37.2); add(C, K, 37.2, 1.0); add(C, bassn(43, .8), 37.2); add(R, bell(1250), 37.2, 1.5)
ir = (rng.standard_normal(int(1.1 * SR)) * np.exp(-np.arange(int(1.1 * SR)) / SR / .3) * .02).astype(np.float32)
def rev(x): return np.fft.irfft(np.fft.rfft(x, len(x) + len(ir)) * np.fft.rfft(ir, len(x) + len(ir)))[:len(x)].astype(np.float32)
wet = rev(L + R + .5 * C)
mus = np.stack([C + L + .35 * R + wet, C + R + .35 * L + wet], 1)
# intro filtrée
i1 = int(3.6 * SR)
def lp(x, k):
    c = np.cumsum(np.concatenate([[0], x])); y = (c[k:] - c[:-k]) / k
    return np.pad(y, (k // 2, len(x) - len(y) - k // 2)).astype(np.float32)
for ch in range(2):
    f = lp(mus[:i1, ch], 14); w = np.linspace(1, .2, i1) ** 1.5; mus[:i1, ch] = f * w + mus[:i1, ch] * (1 - w)
mus = np.tanh(mus * 1.3) / 1.3
a = int(37.4 * SR); mus[a:] *= np.linspace(1, 0, N - a)[:, None] ** 2
mus.astype(np.float32).tofile('audio/music2.f32'); print('ok', np.abs(mus).max())
