"""Bande son v2 : musique (hit 2,5 s, montée 16,5 s) + voix off Elisa (ElevenLabs) placée phrase par phrase,
musique baissée sous la voix (~-9 dB), SFX synthétisés, -14 LUFS."""
import subprocess, json, numpy as np
SR = 48000; T = 38.0; N = int(T * SR)
def load(p, ch=2):
    raw = subprocess.run(['ffmpeg','-v','quiet','-i',p,'-ac',str(ch),'-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout
    return np.frombuffer(raw,np.float32).reshape(-1,ch).copy()
m = load('audio/musA.mp3')
def seg(a,b): return m[int(a*SR):int(b*SR)]
def xjoin(parts, xf=0.015):
    n=int(xf*SR); out=parts[0]
    for p in parts[1:]:
        r=np.linspace(0,1,n)[:,None]; out=np.concatenate([out[:-n],out[-n:]*(1-r)+p[:n]*r,p[n:]])
    return out
mus = np.concatenate([np.zeros((int(1.0*SR),2),np.float32), xjoin([seg(0,10.0075), seg(2.0,10.0075), seg(10.0,32)])])[:N]
mus = np.pad(mus,((0,max(0,N-len(mus))),(0,0)))
a=int(36.4*SR); fade=np.ones(N); fade[a:]=np.cos(np.linspace(0,np.pi/2,N-a))**2; mus*=fade[:,None]
# voix : (début coupe, fin coupe, attaque de la parole, cible dans le film)
v = load('vo/elisaA.mp3', 1)[:,0]
PL = [(0,2.2,0.0,0.4),(2.2,5.8,2.35,3.2),(5.8,7.3,6.01,6.5),(7.3,8.53,7.47,7.75),(8.53,10.45,8.68,12.15),
      (10.45,13.38,10.67,14.6),(13.38,15.40,13.50,17.6),(15.40,17.69,15.55,19.4),(17.69,20.31,17.80,21.5),
      (20.31,26.2,20.49,24.2),(26.2,29.35,26.40,30.1),(29.35,len(v)/SR,29.49,33.2)]
voice=np.zeros(N,np.float32)
for a0,b0,on,tg in PL:
    s=v[int(a0*SR):int(b0*SR)].copy(); n=int(.01*SR); s[:n]*=np.linspace(0,1,n); s[-n:]*=np.linspace(1,0,n)
    st=int((tg-(on-a0))*SR); voice[st:st+len(s)]+=s[:N-st]
# ducking : enveloppe lissée de la voix
def mavg(x,k):
    c=np.cumsum(np.concatenate([[0],x])); y=(c[k:]-c[:-k])/k; return np.pad(y,(k//2,len(x)-len(y)-k//2),mode='edge')
env=mavg(np.abs(voice).astype(np.float64),int(.05*SR)); act=(env>0.01).astype(float)
act=mavg(act,int(.25*SR)).clip(0,1)
gain=10**(-15*act/20); mus*=gain[:,None]
out=mus*0.8+voice[:,None]*2.2
rng=np.random.default_rng(7)
def place(sig,t,g):
    pk=int(np.argmax(np.abs(sig))); s=int(t*SR)-pk; s0=max(s,0)
    out[s0:s0+len(sig)-(s0-s)]+=g*sig[s0-s:][:N-s0,None]
def whoosh(d=0.8):
    n=int(d*SR); x=rng.standard_normal(n); w=np.sin(np.linspace(0,np.pi,n))**3
    y=np.convolve(x,np.ones(12)/12,'same')-np.convolve(x,np.ones(60)/60,'same'); return (y*w/np.abs(y*w).max()).astype(np.float32)
def pop(f0=500,f1=900,d=0.12):
    tt=np.arange(int(d*SR))/SR; return (np.sin(2*np.pi*np.cumsum(np.linspace(f0,f1,len(tt)))/SR)*np.exp(-tt*28)).astype(np.float32)
def tick(f=2400,d=0.05):
    tt=np.arange(int(d*SR))/SR; return (np.sin(2*np.pi*f*tt)*np.exp(-tt*90)).astype(np.float32)
def thump(d=0.35):
    tt=np.arange(int(d*SR))/SR; return (np.sin(2*np.pi*np.cumsum(np.linspace(140,45,len(tt)))/SR)*np.exp(-tt*9)).astype(np.float32)
for tc in (19.0,24.0): place(whoosh(),tc-0.03,0.18)
place(thump(),19.02,0.28)
place(whoosh(1.2),2.95,0.12)
for tc in (14.6,15.54,16.45,17.05): place(pop(380,620),tc,0.07)
for tc in (9.0,9.5): place(tick(1800),tc,0.06)
place(tick(2600),21.5,0.1)
out=np.clip(out,-1,1).astype(np.float32); out.tofile('audio/mix_v3.f32'); voice.astype(np.float32).tofile('audio/voice_v3.f32')
cmd=['ffmpeg','-hide_banner','-nostats','-f','f32le','-ar',str(SR),'-ac','2','-i','audio/mix_v3.f32']
st=subprocess.run(cmd+['-af','loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json','-f','null','-'],capture_output=True,text=True).stderr
j=json.loads(st[st.rfind('{'):])
af=f"loudnorm=I=-14:TP=-1.5:LRA=11:measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}:measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true"
subprocess.run(cmd+['-af',af,'-ar','48000','-y','-v','error','audio/mix_v3.wav'],check=True)
print('mix ok', j['input_i'])
