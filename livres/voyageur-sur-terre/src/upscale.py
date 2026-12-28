import sys,time,numpy as np,torch
from PIL import Image
from spandrel import ModelLoader
torch.set_num_threads(4)
m=ModelLoader().load_from_file('anime.pth').eval()
def up(im,t=256,p=12):
    a=torch.from_numpy(np.asarray(im.convert('RGB')).copy()).permute(2,0,1).float()[None]/255
    _,_,H,W=a.shape;o=torch.zeros(1,3,H*4,W*4)
    for y in range(0,H,t):
        for x in range(0,W,t):
            y0,x0=max(0,y-p),max(0,x-p);y1,x1=min(H,y+t+p),min(W,x+t+p)
            with torch.inference_mode(): r=m(a[:,:,y0:y1,x0:x1])
            ye,xe=min(H,y+t),min(W,x+t)
            o[:,:,y*4:ye*4,x*4:xe*4]=r[:,:,(y-y0)*4:(ye-y0)*4,(x-x0)*4:(xe-x0)*4]
    return Image.fromarray((o[0].clamp(0,1)*255).byte().permute(1,2,0).numpy())
if __name__=='__main__':
    s,d=sys.argv[1:3];t=time.time();up(Image.open(s)).save(d,quality=92);print(d,round(time.time()-t))
