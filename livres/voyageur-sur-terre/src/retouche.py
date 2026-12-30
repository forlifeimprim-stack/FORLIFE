# Retouches et recadrages des originaux (orig/) vers brut/ : python src/retouche.py [cases…]
import sys,os
from PIL import Image,ImageDraw,ImageFilter,ImageOps,ImageChops
sys.path.insert(0,'src')
def o(k): return Image.open(f'orig/{k}.jpg').convert('RGB')
def masque(im,poly,f=2):
    m=Image.new('L',im.size,0);ImageDraw.Draw(m).polygon(poly,fill=255);return m.filter(ImageFilter.GaussianBlur(f))
def decale(im,poly,dx,dy=0,f=2):
    return Image.composite(ImageChops.offset(im,dx,dy),im,masque(im,poly,f))
def rond(x,y,r):
    import math;return [(x+r*math.cos(a/10),y+r*math.sin(a/10)) for a in range(63)]
def p5a():
    im=o('p5a');q=[(380+x*.64,500+y*.64) for x,y in [(300,330),(350,322),(420,375),(458,450),(452,535),(330,558),(312,535),(285,515),(235,498),(212,432),(260,390),(290,360)]]
    g=ImageOps.colorize(ImageOps.grayscale(im).point(lambda v:min(255,int(v*1.9))),(38,14,56),(200,140,235))
    return Image.composite(g,im,masque(im,q))
def p7c():
    im=o('p7c');return decale(im,rond(1008,163,57),118)
def p8b():
    import cv2,numpy as np
    im=o('p8b');P=lambda L:[(740+(x-560)/.944,400+(y-820)/.944) for x,y in L]
    m=Image.new('L',im.size,0);d=ImageDraw.Draw(m)
    d.polygon(P([(562,862),(620,862),(620,945),(633,952),(633,988),(652,994),(654,1036),(618,1036),(634,1262),(604,1262),(594,1040),(580,1000),(580,950),(588,930),(562,900)]),fill=255)
    a=cv2.cvtColor(np.asarray(im),cv2.COLOR_RGB2BGR);r=cv2.inpaint(a,np.asarray(m),5,cv2.INPAINT_TELEA).astype(float)
    n=np.random.default_rng(1).normal(0,7,r.shape[:2]);n=cv2.GaussianBlur(n,(3,3),0)*(np.asarray(m)>0)
    x=Image.fromarray(cv2.cvtColor(np.clip(r+n[...,None],0,255).astype('uint8'),cv2.COLOR_BGR2RGB))
    return decale(x,[(786,535),(822,535),(836,560),(838,628),(786,640)],58,f=3)
def p8d():
    im=o('p8d');v=im.crop((683,289,786,399)).resize((147,108));im.paste(v,(796,294))
    ImageDraw.Draw(im).rectangle((830,402,875,410),fill=im.getpixel((900,408)))
    return decale(im,rond(313,484,15),34,f=1)
def p12c():
    import cv2,numpy as np
    im=o('p12c');a=np.asarray(im);r,g,b=[a[...,i].astype(int) for i in range(3)]
    rouge=((r>120)&(r>g*2.75)&(r>b*2.6)).astype('uint8');z=np.zeros_like(rouge)
    for x0,y0,x1,y1 in [(300,340,560,680),(305,640,450,830),(310,790,400,985),(500,850,550,915),(600,850,665,930)]: z[y0:y1,x0:x1]=1
    for x0,y0,x1,y1 in [(180,280,330,720),(560,430,760,725)]: z[y0:y1,x0:x1]=1
    vol=((r>100)&(r>g*1.75)).astype('uint8');v=np.zeros_like(vol)
    for x0,y0,x1,y1 in [(180,280,322,705),(575,430,665,705),(660,430,760,620)]: v[y0:y1,x0:x1]=1
    vol=cv2.dilate(cv2.morphologyEx(vol*v,cv2.MORPH_OPEN,np.ones((3,3),'uint8')),np.ones((15,15),'uint8'))
    k=np.ones((7,7),'uint8');m=vol|cv2.dilate(cv2.morphologyEx(rouge*z,cv2.MORPH_CLOSE,k),k)
    return Image.fromarray(cv2.inpaint(a.copy(),m,4,cv2.INPAINT_TELEA))
def p15b(): return decale(o('p15b'),[(610,560),(640,540),(718,540),(718,650),(655,690),(626,672),(606,640)],0,135)
def p15d(): return decale(decale(o('p15d'),rond(605,182,72),130,f=8),rond(748,176,72),255,f=8)
def zone(k,b,mir=False):
    im=o(k).crop(b);return ImageOps.mirror(im) if mir else im
Z={'p11d':('p11d',(34,34,1246,926)),'p13a':('p13a',(34,34,1246,926)),'p15a':('p15a',(45,40,1235,920)),'p13e':('p13d',(770,230,1230,770)),'p14c':('p13d',(150,110,670,722)),'p11c':('p11c',(4,185,1042,660)),'p5e':('p5d',(745,30,1260,635)),'p6c':('p6d',(745,95,1255,695)),
   'p9b':('p9a',(830,60,1270,577)),'p10c':('p10b',(180,215,700,827),True)}
F={'p12c':p12c,'p15b':p15b,'p15d':p15d,'p11e':lambda:p7c().crop((960,60,1400,578)),'p7b':lambda:p7c().crop((585,60,945,483)),'p5a':p5a,'p7c':p7c,'p8b':p8b,'p8d':p8d,'p8a':lambda:o('p6a'),'p10a':lambda:ImageOps.mirror(o('p6a'))}
if __name__=='__main__':
    L=sys.argv[1:] or [k[5:-4] for k in map(lambda f:'orig/'+f,os.listdir('orig')) if k[5:6]=='p']+list(Z)+list(F)
    for k in sorted(set(L)):
        im=F[k]() if k in F else zone(*Z[k]) if k in Z else o(k)
        im.save(f'brut/{k}.jpg',quality=96);im.save(f'img/{k}.jpg',quality=95)
