# Images réduites pour le PDF de lecture : hd/ vers leger/
import glob,os
from multiprocessing import Pool
from PIL import Image
def f(p):
    im=Image.open(p).convert('RGB');im.thumbnail((1500,1500),Image.LANCZOS);im.save('leger/'+os.path.basename(p),quality=80)
if __name__=='__main__':
    os.makedirs('leger',exist_ok=True);Pool(4).map(f,glob.glob('hd/*.jpg'))
