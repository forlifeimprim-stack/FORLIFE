import glob,sys
from PIL import Image
D=glob.glob('/tmp/claude-tool-results/*/')[0]
m={'perso':('l2ex1k',0),'p1a':('hka1ij',0),'p1b':('5y2p81',1),'p1c':('jl4rhh',1),'p1d':('etyimt',1),'p1e':('gsgw81',0),
'p2a':('xwkghz',1),'p2b':('v9f5qc',1),'p2c':('dotiyv',1),'p2d':('cumc9x',1),'p2e':('31lbxk',2),
'p3a':('0g8pf1',1),'p3b':('2vly82',1),'p3c':('kfsg1x',1),'p3d':('jor43s',1)}
for k,(t,c) in m.items():
    im=Image.open(glob.glob(D+'*'+t+'*')[0]).convert('RGB');w,h=im.size
    if c==1:
        d=36 if (w,h)==(1024,768) else 28; im=im.crop((d,d,w-d,h-d))
    if c==2: im=im.crop((125,30,908,738))
    im.save(f'img/{k}.jpg',quality=95); print(k,im.size)
