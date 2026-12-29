import sys
from PIL import Image
L=sys.argv[1:]
for j in range(0,len(L),2):
    W=Image.new('RGB',(1600,1131))
    for i,p in enumerate(L[j:j+2]): W.paste(Image.open(f'out/page-{p}.png').resize((800,1131)),(i*800,0))
    W.save(f'/tmp/v{j//2}.png')
