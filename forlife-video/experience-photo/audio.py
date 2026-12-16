"""Bande son « L'expérience photo » : musique afro-pop synthétisée (100 BPM, mesures à 1,2 + 2,4k),
voix off Piper siwis, témoignage (WA0017), SFX synthétisés, ducking, -14 LUFS (loudnorm 2 passes)."""
import subprocess, json, sys
import numpy as np
MG, TG = .55, .6
SR = 48000; T = 38.0; N = int(T * SR)
rng = np.random.default_rng(11)
BEAT = 0.6; S16 = BEAT / 4; BAR0 = 1.2

def load(p, ch=1, ss=None, t=None):
    cmd = ['ffmpeg', '-v', 'quiet']
    if ss is not None: cmd += ['-ss', str(ss)]
    if t is not None: cmd += ['-t', str(t)]
    cmd += ['-i', p, '-ac', str(ch), '-ar', str(SR), '-f', 'f32le', '-']
    return np.frombuffer(subprocess.run(cmd, capture_output=True).stdout, np.float32).reshape(-1, ch).copy()

def add(buf, sig, t, g=1.0):
    s = int(round(t * SR))
    if s >= len(buf): return
    a = max(0, -s); s = max(0, s); n = min(len(sig) - a, len(buf) - s)
    if n > 0: buf[s:s + n] += g * sig[a:a + n]

def env(n, a=.004, d=.3):
    tt = np.arange(n) / SR
    return np.minimum(1, tt / a) * np.exp(-tt / d)

def mtof(m): return 440 * 2 ** ((m - 69) / 12)

# ---------- instruments ----------
def rhodes(m, dur=.5, vel=1.0):
    n = int((dur + .6) * SR); tt = np.arange(n) / SR; f = mtof(m)
    mod = np.sin(2 * np.pi * f * 14 * tt) * 1.2 * np.exp(-tt * 18)
    x = np.sin(2 * np.pi * f * tt + mod) + .35 * np.sin(2 * np.pi * 2 * f * tt) * np.exp(-tt * 3) + .12 * np.sin(2 * np.pi * 3 * f * tt) * np.exp(-tt * 6)
    e = np.minimum(1, tt / .003) * np.exp(-tt / (.9 + 60 / f)) * np.where(tt < dur, 1, np.exp(-(tt - dur) / .08))
    return (x * e * (1 + .15 * np.sin(2 * np.pi * 4.5 * tt)) * vel * .16).astype(np.float32)

def pad(ms, dur):
    n = int(dur * SR); tt = np.arange(n) / SR; x = np.zeros(n)
    for m in ms:
        for det in (-.07, .07):
            ph = 2 * np.pi * mtof(m + det) * tt
            x += np.sin(ph) + .3 * np.sin(2 * ph) + .1 * np.sin(3 * ph)
    e = np.minimum(1, tt / .35) * np.minimum(1, (dur - tt) / .3)
    return (x * e * .018).astype(np.float32)

def bass(m, dur=.3):
    n = int((dur + .1) * SR); tt = np.arange(n) / SR; f = mtof(m)
    x = np.sin(2 * np.pi * f * tt) + .25 * np.sin(4 * np.pi * f * tt)
    e = np.minimum(1, tt / .005) * np.where(tt < dur, np.exp(-tt * 2), np.exp(-dur * 2) * np.exp(-(tt - dur) / .03))
    return (np.tanh(x * 1.5) * e * .32).astype(np.float32)

def kick():
    n = int(.4 * SR); tt = np.arange(n) / SR
    f = 45 + 110 * np.exp(-tt * 30)
    return (np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tt * 9) * .9).astype(np.float32)

def clap():
    n = int(.3 * SR); tt = np.arange(n) / SR; x = rng.standard_normal(n)
    x = x - np.convolve(x, np.ones(8) / 8, 'same')
    e = sum(np.exp(-np.maximum(0, tt - o) * 60) * (tt >= o) for o in (0, .011, .022)) * .4 + np.exp(-tt * 14) * .6
    return (x * e * .28).astype(np.float32)

def rim(f=1700):
    n = int(.08 * SR); tt = np.arange(n) / SR
    return ((np.sin(2 * np.pi * f * tt) + .5 * np.sin(2 * np.pi * 2.7 * f * tt)) * np.exp(-tt * 70) * .22).astype(np.float32)

def shaker(acc=1.0):
    n = int(.07 * SR); tt = np.arange(n) / SR; x = rng.standard_normal(n)
    x = x - np.convolve(x, np.ones(4) / 4, 'same')
    return (x * np.sin(np.pi * tt / tt[-1]) ** 2 * .05 * acc).astype(np.float32)

def conga(f=260):
    n = int(.25 * SR); tt = np.arange(n) / SR
    return (np.sin(2 * np.pi * np.cumsum(f * (1 + .5 * np.exp(-tt * 40))) / SR) * np.exp(-tt * 16) * .3).astype(np.float32)

def marimba(m):
    n = int(.6 * SR); tt = np.arange(n) / SR; f = mtof(m)
    x = np.sin(2 * np.pi * f * tt) + .3 * np.sin(2 * np.pi * 4 * f * tt) * np.exp(-tt * 30)
    return (x * np.exp(-tt * 7) * np.minimum(1, tt / .002) * .12).astype(np.float32)

CH = [[50, 57, 61, 64, 66], [47, 54, 57, 61, 62], [43, 50, 54, 57, 59], [45, 52, 55, 59, 62]]
ROOT = [38, 35, 31, 33]
MEL = [[74, None, 76, 78, None, 76, 74, None], [73, None, 74, 76, None, 73, 71, None],
       [71, None, 74, 76, None, 78, 76, None], [76, None, 74, 73, None, 69, 71, None]]

mus = np.zeros((N, 2), np.float32)
L = np.zeros(N, np.float32); R = np.zeros(N, np.float32); C = np.zeros(N, np.float32)
K = kick(); CL = clap(); SECT = lambda t: 'intro' if t < 3.6 else 'full' if t < 18.0 else 'soft' if t < 30.0 else 'full' if t < 37.2 else 'end'
for b in range(-1, 17):
    t0 = BAR0 + b * 2.4; ci = b % 4
    if t0 >= T: break
    sec = SECT(max(t0, 0) + .01)
    # nappe
    if sec in ('intro', 'soft', 'full'):
        add(C, pad([m + 12 for m in CH[ci][1:]], 2.45), t0, 1.0 if sec != 'full' else .7)
    for s in range(16):
        t = t0 + s * S16
        if t < 0 or t >= T: continue
        sec = SECT(t)
        if sec == 'end': continue
        sw = .012 if s % 2 else 0  # léger swing
        t += sw
        if sec in ('full',):
            if s in (0, 8, 11): add(C, K, t, 1.0 if s != 11 else .7)
            if s in (4, 12): add(C, CL, t)
            if s in (3, 6, 10, 13): add(L, rim(1700 if s != 10 else 2100), t, .9)
            if s in (2, 7, 9, 15): add(R, conga(250 if s in (2, 9) else 330), t, .9)
            if s in (0, 3, 6, 10, 12): add(C, bass(ROOT[ci] + (12 if s == 6 else 0) + (7 if s == 12 else 0), .22), t)
            if s % 2 == 0 and MEL[ci][s // 2] is not None and t > 4.8: add(R, marimba(MEL[ci][s // 2]), t, .8); add(L, marimba(MEL[ci][s // 2]), t + .15, .35)
        if sec in ('full', 'intro', 'soft'):
            add(L if s % 2 else R, shaker(1.0 if s % 4 == 2 else .55), t, .8 if sec != 'full' else 1.0)
        if s in (0, 3, 6, 8, 11, 14) and sec in ('full', 'soft', 'intro'):
            g = .55 if sec != 'full' else .8
            for j, m in enumerate(CH[ci]): add(L if j % 2 else R, rhodes(m + 12, .18 if s else .3), t + j * .004, g)
        if sec == 'soft' and s in (4, 12): add(L, rim(1500), t, .5)
# montée vers le drop + accord final
n = int(2.2 * SR); tt = np.arange(n) / SR; x = rng.standard_normal(n)
x = np.convolve(x, np.ones(6) / 6, 'same') * (tt / tt[-1]) ** 2.5 * .12
add(C, x.astype(np.float32), 3.6 - 2.2)
for j, m in enumerate(CH[0]): add(L if j % 2 else R, rhodes(m + 12, 1.4, 1.2), 37.2 + j * .01, .9)
add(C, pad([m + 12 for m in CH[0]], .8), 37.2, 1.2); add(C, K, 37.2, 1.1); add(C, bass(38, .8), 37.2)
# filtre passe-bas sur l'intro (simple moyenne glissante qui s'ouvre)
def lp(x, k):
    c = np.cumsum(np.concatenate([[0], x])); y = (c[k:] - c[:-k]) / k
    return np.pad(y, (k // 2, len(x) - len(y) - k // 2)).astype(np.float32)
i1 = int(3.6 * SR)
for arr in (L, R, C):
    f = lp(arr[:i1], 18); w = np.linspace(1, .3, i1) ** 1.5
    arr[:i1] = f * w + arr[:i1] * (1 - w)
# petite réverbération sur les canaux L/R
ir = (rng.standard_normal(int(.9 * SR)) * np.exp(-np.arange(int(.9 * SR)) / SR / .25) * .025).astype(np.float32)
def rev(x): return np.fft.irfft(np.fft.rfft(x, len(x) + len(ir)) * np.fft.rfft(ir, len(x) + len(ir)))[:len(x)].astype(np.float32)
mus[:, 0] = C + L + .35 * R + rev(L + R) ; mus[:, 1] = C + R + .35 * L + rev(R + L)
mus = np.tanh(mus * 1.2) / 1.2
a = int(37.4 * SR); mus[a:] *= np.linspace(1, 0, N - a)[:, None] ** 2
import os
if os.environ.get('MUSIC2', '1') == '1':
    m2 = np.fromfile(os.environ.get('MUSICF', 'audio/music3.f32'), np.float32).reshape(-1, 2)[:N]; mus = np.zeros((N, 2), np.float32); mus[:len(m2)] = m2 * 1.25

# ---------- voix off ----------
def trim(v, th=.01):
    idx = np.where(np.abs(v) > th)[0]
    return v[max(0, idx[0] - int(.03 * SR)): idx[-1] + int(.08 * SR)]
VO = [(0, .15), (1, 3.85), (2, 6.55), (3, 9.75), (4, 12.1), (5, 14.25), (6, 16.15), (7, 30.35), (8, 32.75)]
voice = np.zeros(N, np.float32)
for i, tg in VO:
    v = trim(load(f'vo/l{i}p.wav')[:, 0]); add(voice, v, tg); print('vo', i, tg, round(tg + len(v) / SR, 2))
# ---------- témoignage ----------
TM = [(21.0, 25.75, 18.75), (26.35, 30.35, 23.75), (30.5, 32.4, 27.95)]
temo = np.zeros(N, np.float32)
for a0, b0, tg in TM:
    s = load('vo/temo.wav', 1, a0, b0 - a0)[:, 0]; nf = int(.025 * SR)
    s[:nf] *= np.linspace(0, 1, nf); s[-nf:] *= np.linspace(1, 0, nf); add(temo, s, tg)
# ---------- ducking ----------
def mavg(x, k):
    c = np.cumsum(np.concatenate([[0], x])); y = (c[k:] - c[:-k]) / k
    return np.pad(y, (k // 2, len(x) - len(y) - k // 2), mode='edge')
sp = voice + temo
act = (mavg(np.abs(sp).astype(np.float64), int(.05 * SR)) > .01).astype(float)
act = mavg(act, int(.3 * SR)).clip(0, 1)
mus *= (10 ** (-10 * act / 20))[:, None]
out = mus * MG + voice[:, None] * 1.4 + temo[:, None] * TG
for nm,x in (("voix",voice*1.4),('temo',temo*TG)):
    m=np.abs(x)>.02; print(nm,'rms parole',round(20*np.log10(np.sqrt(np.mean(x[m]**2))),1))
mm=(mus*MG)[:,0]; a=act>.9; print('musique sous parole',round(20*np.log10(np.sqrt(np.mean(mm[a]**2))),1),'hors parole',round(20*np.log10(np.sqrt(np.mean(mm[~a]**2))),1))
# ---------- SFX ----------
def place(sig, t, g):
    pk = int(np.argmax(np.abs(sig))); add(out[:, 0], sig, t - pk / SR, g); add(out[:, 1], sig, t - pk / SR, g)
def click():
    n = int(.09 * SR); tt = np.arange(n) / SR; x = rng.standard_normal(n)
    y = x * np.exp(-tt * 120) + .6 * rng.standard_normal(n) * np.exp(-np.maximum(0, tt - .045) * 160) * (tt > .045)
    return (y / np.abs(y).max()).astype(np.float32)
def whoosh(d=.5):
    n = int(d * SR); x = rng.standard_normal(n); w = np.sin(np.linspace(0, np.pi, n)) ** 3
    y = np.convolve(x, np.ones(10) / 10, 'same') - np.convolve(x, np.ones(70) / 70, 'same'); y *= w
    return (y / np.abs(y).max()).astype(np.float32)
def thump(d=.35):
    tt = np.arange(int(d * SR)) / SR; return (np.sin(2 * np.pi * np.cumsum(np.linspace(140, 45, len(tt))) / SR) * np.exp(-tt * 9)).astype(np.float32)
def pop(f0=500, f1=900, d=.12):
    tt = np.arange(int(d * SR)) / SR; return (np.sin(2 * np.pi * np.cumsum(np.linspace(f0, f1, len(tt))) / SR) * np.exp(-tt * 28)).astype(np.float32)
def tick(f=2400, d=.05):
    tt = np.arange(int(d * SR)) / SR; return (np.sin(2 * np.pi * f * tt) * np.exp(-tt * 90)).astype(np.float32)
for tc, g in ((.6, .1), (1.2, .08), (1.8, .1)): place(click(), tc, g)
place(click(), 3.42, .14); place(click(), 3.62, .16); place(thump(), 3.62, .22)
for tc in (8.4, 15.6, 18.0): place(click(), tc + .01, .09)
for tc in (9.6, 10.8, 12.0, 13.2, 14.4): place(whoosh(.35), tc, .07)
for tc in (22.0, 23.9, 25.15): place(pop(420, 700), tc + .05, .06)
place(whoosh(.7), 29.85, .1); place(thump(), 30.02, .2)
for i in range(10): place(tick(2200 + 60 * i), 30.0 + 2.7 + i * .09 + .05, .025)
out = np.clip(out, -1, 1).astype(np.float32)
out.tofile('audio/mix.f32'); voice.tofile('audio/voice.f32')
cmd = ['ffmpeg', '-hide_banner', '-nostats', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', 'audio/mix.f32']
st = subprocess.run(cmd + ['-af', 'loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json', '-f', 'null', '-'], capture_output=True, text=True).stderr
j = json.loads(st[st.rfind('{'):])
af = f"loudnorm=I=-14:TP=-1.5:LRA=11:measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}:measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true"
subprocess.run(cmd + ['-af', af, '-ar', '48000', '-y', '-v', 'error', 'audio/mix.wav'], check=True)
# musique seule (pour les déclinaisons)
mus.astype(np.float32).tofile('audio/music.f32')
print('mix ok', j['input_i'])
