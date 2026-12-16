import onnxruntime as ort, numpy as np, soundfile as sf, sys
from piper import PiperVoice
M='/tmp/w/models/kokoro-multi-lang-v1_0/'
pv=PiperVoice.load('/tmp/w/models/vits-piper-fr_FR-siwis-medium/fr_FR-siwis-medium.onnx')
tok={}
for l in open(M+'tokens.txt',encoding='utf-8'):
    l=l.rstrip('\n'); 
    if not l: continue
    k,v=l.rsplit(' ',1); tok[k if k else ' ']=int(v)
V=np.fromfile(M+'voices.bin',np.float32).reshape(54,510,256)[int(sys.argv[3]) if len(sys.argv)>3 else 30]
s=ort.InferenceSession(M+'model.onnx',providers=['CPUExecutionProvider'])
sp=float(sys.argv[2]); out=sys.argv[4] if len(sys.argv)>4 else '/tmp/w/vo2/k'
for i,l in enumerate([l for l in open(sys.argv[1]).read().split('\n') if l.strip()]):
    ph=' '.join(''.join(p) for p in pv.phonemize(l)).replace('-','').replace('fˈɔːlaɪf','fɔʁlˈajf')
    unk={c for c in ph if c not in tok}
    ids=[tok[c] for c in ph if c in tok]
    a=s.run(None,{'tokens':np.array([[0]+ids+[0]],np.int64),'style':V[len(ids)][None],'speed':np.array([sp],np.float32)})[0]
    sf.write(f'{out}{i}.wav',a,24000); print(i,round(len(a)/24000,2),ph,unk)
