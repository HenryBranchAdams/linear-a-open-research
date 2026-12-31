"""Optional. python profile_extract.py GORILA-Vol1.pdf > extra_samples.json. PyMuPDF and Pillow."""
import hashlib,fitz,io,json,sys
from pathlib import Path
from PIL import Image
d=Path(sys.argv[1]).read_bytes()
assert hashlib.sha256(d).hexdigest()=='89a38b7174893b47cf250d89f9b10bab556170d367653c44389dc6966c9b01e4'
doc=fitz.open(stream=d,filetype='pdf')
controls=[
(170,'86a',{'div':(391,219),'top':(349,296),'low':(355,316),'single':(507,385),'div2':(303,478),'top2':(481,297),'low2':(480,316)}),
(240,'120',{'div':(432,215),'top':(455,486),'low':(453,513)}),
(62,'13',{'div':(529,200),'top':(464,355),'low':(460,374),'single':(625,449),'div2':(578,231),'top2':(583,273),'low2':(587,294)}),
(206,'104',{'div':(360,952),'top':(368,1152),'low':(370,1176),'div2':(390,975),'top2':(399,1026),'low2':(404,1044)})]
out={}
for sheet,obj,points in controls:
 im=Image.open(io.BytesIO(doc.extract_image(doc[sheet-1].get_images()[0][0])['image']))
 assert im.size==(1232,1618) and im.mode=='L'
 for k,(x,y) in points.items():
  out[obj+'_'+k]=[x,y,[list(im.crop((x-12,j,x+13,j+1)).getdata())for j in range(y-12,y+13)]]
print(json.dumps(out,separators=(',',':')))
