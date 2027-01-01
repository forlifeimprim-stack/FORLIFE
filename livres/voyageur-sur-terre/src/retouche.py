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
def p18c(): return decale(o('p18c'),[(921,434),(963,434),(990,672),(938,672)],48,f=2)
def p21d():
    import cv2,numpy as np
    a=np.asarray(o('p21d')).copy();h,w=a.shape[:2];m=((a[...,2]>85)&(a[...,1]>95)).astype('uint8')
    z=np.zeros((h,w),'uint8');z[318:347,452:485]=1;z[312:336,496:517]=1
    oeil=np.zeros((h,w),'uint8')
    for c,r in [((475,326),(9,8)),((508,322),(8,9))]: cv2.ellipse(oeil,c,r,0,0,360,1,-1)
    m=cv2.dilate(m*z,np.ones((3,3),'uint8'))*(1-oeil)*z
    r=cv2.inpaint(a,m,4,cv2.INPAINT_TELEA)
    cv2.ellipse(r,(475,326),(9,8),0,20,230,(40,18,12),1,cv2.LINE_AA);cv2.ellipse(r,(508,322),(8,9),0,20,230,(40,18,12),1,cv2.LINE_AA)
    return Image.fromarray(r)
def p16a(): return decale(o('p16a'),[(812,377),(844,377),(844,395),(812,395)],0,-20,f=1)
def p20a(): return decale(o('p20a'),rond(484,514,12),-24,f=1)
def p2a(): return decale(decale(o('p2a'),rond(430,423,18),38,-1,f=1),rond(1233,430,12),-30,0,f=1)
def p2d(): return decale(o('p2d'),rond(164,772,19),45,-2,f=1)
def p22d(): return decale(o('p22d'),rond(1268,456,18),34,0,f=1)
def p1e():
    im=o('p1e');b=Image.open('ref/p1e-ancienne.jpg').convert('RGB')
    return Image.composite(ImageChops.offset(b,3,18),im,masque(im,rond(254,850,70),.7))
def p22b():
    import cv2,numpy as np
    im=o('p22b');P=[(520+x/2,500+y/2) for x,y in [(222,120),(265,140),(345,130),(350,195),(425,232),(360,285),(355,345),(310,420),(325,470),(300,492),(232,490),(232,440),(140,400),(145,345),(240,360),(155,205),(165,192),(240,215)]]
    m=Image.new('L',im.size,0);ImageDraw.Draw(m).polygon(P,fill=255);m=cv2.dilate(np.asarray(m),np.ones((15,15),'uint8'))
    a=np.asarray(im).copy();y0=584
    t=a[560:y0,560:584];t=np.concatenate([t,t[:,::-1]]*2,1)[:,:84];c=m[560:y0,626:710]>0;z=a[560:y0,626:710];z[c]=t[c];a[y0-2:y0,626:710]=(40,20,12)
    H,W=a.shape[:2];tuile=lambda p:np.tile(np.concatenate([np.concatenate([p,p[:,::-1]],1),np.concatenate([p,p[:,::-1]],1)[::-1]],0),(60,60,1))[:H,:W].astype(float)
    terre=tuile(a[596:640,742:800]);motte=tuile(a[756:766,600:640]);y=np.arange(H)[:,None]
    r=a.astype(float)
    for zone_,t in [((y>=y0)&(y<742),terre),((y>=742)&(y<762),motte)]:
        k=cv2.GaussianBlur(((m>0)&zone_).astype('float32'),(5,5),0)[...,None];k[:y0]=0;r=r*(1-k)+t*k
    im=Image.fromarray(r.clip(0,255).astype('uint8'));c=im.crop((610,720,710,770)).resize((400,200),Image.LANCZOS)
    ImageDraw.Draw(c).line([(64,106),(90,92),(130,86),(170,90),(200,84),(226,90)],fill=(25,12,8),width=12,joint='curve')
    im.paste(c.resize((100,50),Image.LANCZOS),(610,720));return im
def p23b():
    import numpy as np
    im=o('p23b');a=np.asarray(im).astype(float);h=np.asarray(im.convert('HSV')).astype(int)
    m=Image.new('L',im.size,0);ImageDraw.Draw(m).polygon([(480+x/2,480+y/2) for x,y in [(85,165),(150,130),(215,125),(222,175),(200,225),(208,315),(95,300)]],fill=255)
    jaune=(np.asarray(m)>0)&(h[...,0]>19)&(h[...,0]<100)&(h[...,1]>80)
    l=a@[.3,.59,.11];g=np.stack([l*.62,l*.86,l*.30],-1);a[jaune]=g[jaune]
    return Image.fromarray(a.clip(0,255).astype('uint8'))
def p3d():
    im=o('p3d');P=lambda L:[(620+x/3,340+y/3) for x,y in L]
    f=Image.new('RGB',im.size);t=im.crop((668,362,760,400))
    for i in range(8):
        for j in range(5): f.paste(ImageOps.mirror(t) if i%2 else t,(620+i*92-46,400+j*38))
    im=Image.composite(f,im,masque(im,P([(122,222),(172,215),(250,225),(300,200),(352,196),(376,255),(392,262),(372,330),(350,440),(338,525),(350,560),(338,588),(213,588),(218,545),(222,500),(196,440),(165,400),(138,340)]),.7))
    c=im.crop((620,340,760,560)).resize((560,880),Image.LANCZOS);d=ImageDraw.Draw(c);e=(25,12,8);q=lambda L:[(x*4/3,y*4/3) for x,y in L]
    for L,w in [([(394,250),(378,310),(360,400),(346,470),(338,522),(352,552),(347,588)],13),([(200,588),(280,586),(350,589)],11)]:
        d.line(q(L),fill=e,width=w,joint='curve')
        for x,y in q(L): d.ellipse((x-w/2,y-w/2,x+w/2,y+w/2),fill=e)
    im.paste(c.resize((140,220),Image.LANCZOS),(620,340));return im
def zone(k,b,mir=False):
    im=o(k).crop(b);return ImageOps.mirror(im) if mir else im
Z={'p19d':('p19d',(30,30,1372,676)),'p17a':('p16d',(960,180,1290,568)),'p21c':('p21d',(760,235,1040,565)),'p11d':('p11d',(34,34,1246,926)),'p13a':('p13a',(34,34,1246,926)),'p15a':('p15a',(45,40,1235,920)),'p13e':('p13d',(770,230,1230,770)),'p14c':('p13d',(150,110,670,722)),'p11c':('p11c',(4,185,1042,660)),'p5e':('p5d',(745,30,1260,635)),'p6c':('p6d',(745,95,1255,695)),
   'p9b':('p9a',(830,60,1270,577)),'p10c':('p10b',(180,215,700,827),True)}
F={'p2a':p2a,'p2d':p2d,'p22d':p22d,'p1e':p1e,'p22b':p22b,'p23b':p23b,'p3d':p3d,'p16a':p16a,'p20a':p20a,'p16b':lambda:p16a().crop((640,20,1350,572)),'p18c':p18c,'p21d':p21d,'p12c':p12c,'p15b':p15b,'p15d':p15d,'p11e':lambda:p7c().crop((960,60,1400,578)),'p7b':lambda:p7c().crop((585,60,945,483)),'p5a':p5a,'p7c':p7c,'p8b':p8b,'p8d':p8d,'p8a':lambda:o('p6a'),'p10a':lambda:ImageOps.mirror(o('p6a'))}
if __name__=='__main__':
    L=sys.argv[1:] or [k[5:-4] for k in map(lambda f:'orig/'+f,os.listdir('orig')) if k[5:6]=='p']+list(Z)+list(F)
    for k in sorted(set(L)):
        im=F[k]() if k in F else zone(*Z[k]) if k in Z else o(k)
        im.save(f'brut/{k}.jpg',quality=96);im.save(f'img/{k}.jpg',quality=95)
