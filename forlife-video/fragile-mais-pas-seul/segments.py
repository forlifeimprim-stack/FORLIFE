"""Transcrit une prise segment par segment (Whisper small via sherpa-onnx) : python segments.py prise.mp3 > NN-k.seg"""
import sherpa_onnx,glob,sys,subprocess,re,numpy as np
d=glob.glob('/tmp/asr/sherpa*')[0];r=sherpa_onnx.OfflineRecognizer.from_whisper(encoder=d+'/small-encoder.int8.onnx',decoder=d+'/small-decoder.int8.onnx',tokens=d+'/small-tokens.txt',language='fr',num_threads=2)
f=sys.argv[1];y=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout,'f')
o=subprocess.run(['ffmpeg','-hide_banner','-i',f,'-af','silencedetect=n=-38dB:d=0.3','-f','null','-'],capture_output=True,text=True).stderr
s=[0.]+[float(x) for x in re.findall(r'silence_(?:start|end): ([\d.]+)',o)]+[len(y)/16000]
for a,b in zip(s[::2],s[1::2]):
    if b-a<.15: continue
    st=r.create_stream();st.accept_waveform(16000,np.concatenate([np.zeros(3200,'f'),y[int(a*16000):int(b*16000)],np.zeros(16000,'f')]));r.decode_stream(st);print(f'{a:.2f}-{b:.2f}',st.result.text)
