"""Optional. python extract.py GORILA-Vol1.pdf > patches.json. PyMuPDF and Pillow."""
import hashlib,fitz,io,json,sys
from pathlib import Path
from PIL import Image
d=Path(sys.argv[1]).read_bytes()
assert hashlib.sha256(d).hexdigest()=='89a38b7174893b47cf250d89f9b10bab556170d367653c44389dc6966c9b01e4'
doc=fitz.open(stream=d,filetype='pdf')
im=Image.open(io.BytesIO(doc.extract_image(doc[247].get_images()[0][0])['image']))
assert im.size==(1232,1618) and im.mode=='L'
out={}
for group,loc in [('photo',[(608,339),(574,417),(592,545),(587,568),(616,254)]),('drawing',[(605,1061),(569,1140),(584,1270),(578,1293),(616,979)])]:
 for name,(x,y)in zip(['b3','b4','b6a','b6b','b2'],loc):
  out[group+'_'+name]=[x,y,[list(im.crop((x-12,j,x+13,j+1)).getdata())for j in range(y-12,y+13)]]
print(json.dumps(out,separators=(',',':')))
