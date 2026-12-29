# Recadre les bordures puis agrandit : python src/hd.py  (ne refait que ce qui manque)
import os,glob,time,numpy as np
from PIL import Image
from upscale import up
REC={'p2e':(156,38,1135,922)}
def bord(im):
    """Retire la marge claire et le filet noir dessinés autour de certaines cases."""
    a=np.asarray(im.convert('L')).astype(float);h,w=a.shape;lim=int(.055*min(h,w))
    def cote(f):
        s=[f(i) for i in range(lim)];i=[k for k,v in enumerate(s) if v<75]
        return (max(i)+4) if i else 0
    m=slice(h//6,5*h//6);n=slice(w//6,5*w//6)
    l=cote(lambda i:np.percentile(a[m,i],85));r=cote(lambda i:np.percentile(a[m,w-1-i],85))
    t=cote(lambda i:np.percentile(a[i,n],85));b=cote(lambda i:np.percentile(a[h-1-i,n],85))
    return im.crop((l,t,w-r,h-b)),(l,t,r,b)
os.makedirs('hd',exist_ok=True)
for f in sorted(glob.glob('brut/*.*')):
    k=os.path.splitext(os.path.basename(f))[0];d=f'hd/{k}.jpg'
    if os.path.exists(d): continue
    t=time.time();im=Image.open(f).convert('RGB')
    if k in REC: im=im.crop(REC[k]);c='manuel'
    else: im,c=bord(im)
    im.resize((im.width,im.height)).save(f'img/{k}.jpg',quality=95)
    u=up(im);M=2900 if u.width/u.height>1.7 else 2300;s=min(1,M/max(u.size))
    u.resize((round(u.width*s),round(u.height*s)),Image.LANCZOS).save(d+'.tmp','JPEG',quality=90);os.rename(d+'.tmp',d)
    print(k,c,u.size,round(time.time()-t),flush=True)
