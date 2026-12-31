import fitz
from pathlib import Path
import sys
root=Path(sys.argv[1])
def view(source,page,box,r,k,label):
 d=fitz.open(source); p=d[page-1]
 # Viewport coords on upright source, in pixels after scale.
 m=fitz.Matrix(k,k).prerotate(r)
 if r: m.e=p.rect.height*k
 loc=fitz.Rect(box)*~m
 pm=p.get_pixmap(matrix=m,clip=loc,colorspace=fitz.csGRAY)
 print(label,pm.x,pm.y,pm.width,pm.height)
 pm.save(label+'.png')
view(str(root/'G4.pdf'),155,[530,360,1210,925],90,4.4,'photoZA')
view(str(root/'G4.pdf'),155,[530,1620,1210,2110],90,4.4,'facZA')
view(str(root/'Best.pdf'),2,[400,3045,1080,3540],0,8.333333,'briceZA')
view(str(root/'G4.pdf'),155,[1170,300,2790,1040],90,4.4,'photoZA2')
view(str(root/'G4.pdf'),155,[1170,1330,2790,2230],90,4.4,'facZA2')
view(str(root/'Best.pdf'),2,[1060,3010,2795,3790],0,8.333333,'briceZA2')
