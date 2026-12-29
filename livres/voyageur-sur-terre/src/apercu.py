# Aperçu rapide : cases sans bordure dans img/ (avant agrandissement)
import glob,os,re
src=open('src/hd.py').read();exec("import numpy as np\n"+src[src.index('def bord'):src.index('os.makedirs')])
from PIL import Image
for f in glob.glob('brut/p*.jpg'):
    k=os.path.basename(f)
    if int(re.match(r'p(\d+)',k)[1])>3: bord(Image.open(f).convert('RGB'))[0].save('img/'+k,quality=95)
