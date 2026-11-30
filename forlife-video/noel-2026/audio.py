"""Bande son : musique (montage sur les mesures) + SFX synthétisés, -14 LUFS."""
import subprocess, json, numpy as np
SR = 48000; T = 32.0
def load(p):
    raw = subprocess.run(['ffmpeg','-v','quiet','-i',p,'-ac','2','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout
    return np.frombuffer(raw,np.float32).reshape(-1,2).copy()
m = load('audio/musA.mp3')
def seg(a,b): return m[int(a*SR):int(b*SR)]
def xjoin(parts, xf=0.015):
    n=int(xf*SR); out=parts[0]
    for p in parts[1:]:
        r=np.linspace(0,1,n)[:,None]; mid=out[-n:]*(1-r)+p[:n]*r
        out=np.concatenate([out[:-n],mid,p[n:]])
    return out
mus = xjoin([seg(0,10.0075), seg(6.0,10.0075), seg(10.0,32)])
N=int(T*SR); mus=mus[:N]; 
if len(mus)<N: mus=np.pad(mus,((0,N-len(mus)),(0,0)))
fade=np.ones(N); a=int(30.3*SR); fade[a:]=np.cos(np.linspace(0,np.pi/2,N-a))**2; mus*=fade[:,None]
out=mus*0.9
rng=np.random.default_rng(7)
def place(sig,t,g):
    pk=int(np.argmax(np.abs(sig))); s=int(t*SR)-pk
    s0=max(s,0); out[s0:s0+len(sig)-(s0-s)]+=g*sig[s0-s:][:N-s0,None] if sig.ndim==1 else 0
def whoosh(d=0.8):
    n=int(d*SR); x=rng.standard_normal(n); w=np.sin(np.linspace(0,np.pi,n))**3
    # balayage passe-bande grossier : filtrage par moyenne glissante variable
    y=np.convolve(x,np.ones(12)/12,'same')-np.convolve(x,np.ones(60)/60,'same')
    return (y*w/np.abs(y*w).max()).astype(np.float32)
def pop(f0=500,f1=900,d=0.12):
    tt=np.arange(int(d*SR))/SR; f=np.linspace(f0,f1,len(tt)); ph=2*np.pi*np.cumsum(f)/SR
    return (np.sin(ph)*np.exp(-tt*28)).astype(np.float32)
def tick(f=2400,d=0.05):
    tt=np.arange(int(d*SR))/SR; return (np.sin(2*np.pi*f*tt)*np.exp(-tt*90)).astype(np.float32)
def thump(d=0.35):
    tt=np.arange(int(d*SR))/SR; f=np.linspace(140,45,len(tt)); return (np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-tt*9)).astype(np.float32)
for tc in (2.0,14.0,19.5): place(whoosh(),tc-0.03,0.22)
place(thump(),14.02,0.30)
for tc in (11.03,12.0,13.0): place(pop(380,620),tc,0.10)
for tc in (6.5,9.0): place(tick(1800),tc,0.08)
place(tick(2600),16.75,0.12); place(pop(600,1200,.15),16.78,0.08)
for i in range(10): place(tick(3000,.03),20.72+i*0.045+(0.045 if i>1 else 0),0.035)
out=np.clip(out,-1,1).astype(np.float32)
out.tofile('audio/mix.f32')
cmd=['ffmpeg','-hide_banner','-nostats','-f','f32le','-ar',str(SR),'-ac','2','-i','audio/mix.f32']
st=subprocess.run(cmd+['-af','loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json','-f','null','-'],capture_output=True,text=True).stderr
j=json.loads(st[st.rfind('{'):])
af=f"loudnorm=I=-14:TP=-1.5:LRA=11:measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}:measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true"
subprocess.run(cmd+['-af',af,'-ar','48000','-y','audio/mix.wav'],check=True)
print('mix ok', j['input_i'])
