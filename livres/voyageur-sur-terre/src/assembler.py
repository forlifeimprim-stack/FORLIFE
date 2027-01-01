# Album de lecture : 1re de couverture + 32 pages + 4e
from pypdf import PdfReader,PdfWriter,Transformation
from pypdf.generic import RectangleObject as B
m=72/25.4;w=PdfWriter()
def plat(x):
    p=PdfReader('out/couverture.pdf').pages[0];p.add_transformation(Transformation().translate(-x*m,-3*m))
    for a in('mediabox','cropbox','trimbox','bleedbox','artbox'): setattr(p,a,B((0,0,210*m,297*m)))
    w.add_page(p)
plat(213)
for p in PdfReader('out/album.pdf').pages: w.add_page(p)
plat(3);w.add_metadata({'/Title':'Voyageur sur terre','/Author':'Kouadio Koffi Elisée'});w.compress_identical_objects();w.write('out/voyageur-sur-terre-album-complet.pdf')
print(len(w.pages),'pages')
