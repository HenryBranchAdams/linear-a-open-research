"""Numeric measurements on GORILA drawings. No images are written.
Usage: python graphic.py /path/to/GORILA-Vol1.pdf
For the archived measurements only, omit the argument."""
import numpy as np,sys,subprocess,csv,hashlib,json,itertools
from pathlib import Path
from collections import Counter
here=Path(__file__).resolve().parent
data=list(csv.reader((here/'boxes.tsv').open(),delimiter='\t'))[1:]
settings=list(itertools.product([140,160,180,200],[-1,0,1],[5,7,9],[.45,.55,.65]))
def measures(pdf):
 assert hashlib.sha256(Path(pdf).read_bytes()).hexdigest()=='89a38b7174893b47cf250d89f9b10bab556170d367653c44389dc6966c9b01e4'
 out={};cache={}
 for name,page,c,*box in data:
  x,X,y,Y=map(int,box)
  if page not in cache:
   raw=subprocess.check_output(['pdftoppm','-gray','-scale-to','1300','-singlefile','-f',page,'-l',page,pdf])
   typ,dims,dep,px=raw.split(b'\n',3);assert typ==b'P5' and dep==b'255'
   cache[page]=np.frombuffer(px,dtype='uint8').reshape(*map(int,dims.split()[::-1]))
  img=cache[page][y:Y,x:X];out[name]=[]
  for cutoff,shift,width,f in settings:
   ink=img<cutoff;mid=(X-x)//2+shift
   rows=np.where(ink[:,mid-width//2:mid+1+width//2].mean(1)>=f)[0]
   sy=np.flatnonzero(ink.sum(1)>=1)
   if len(rows)<2:out[name].append([None,[],int(sy[-1]-sy[0])]);continue
   clusters=np.split(rows,np.flatnonzero(np.diff(rows)>2)+1)
   centers=[float(np.median(cl)) for cl in clusters]
   spread=(centers[-1]-centers[0])/(sy[-1]-sy[0])
   out[name].append([round(float(spread),5),[ct+y for ct in centers],int(sy[-1]-sy[0])])
 return out
if len(sys.argv)>1:
 metrics=measures(sys.argv[1])
 (here/'ink.json').write_text(json.dumps(metrics,ensure_ascii=False)+'\n')
else:metrics=json.loads((here/'ink.json').read_text())
base=settings.index((180,0,7,.55))
controls={r[0]:int(r[2]) for r in data[:13] if r[2] in ('56','57')}
external={r[0]:int(r[2]) for r in data[13:20]}
def guess(i,d,remove=None):
 m={c:[metrics[z][i][0] for z,v in controls.items() if c==v and z.split('.')[0].rstrip('ab')!=remove and metrics[z][i][0]!=None] for c in (56,57)}
 if d==None or not all(m.values()):return 0
 return 57 if d>np.mean([np.median(v) for v in m.values()]) else 56
result={}
for name in metrics:
 key=name.split('.')[0].rstrip('ab')
 cls=next((int(r[2]) for r in data if r[0]==name and r[2] in ("56","57")),0)
 tested=[guess(i,v[0],key) for i,v in enumerate(metrics[name])]
 result[name]=tested
 print(name,cls,metrics[name][base],tested[base],dict(Counter(tested)))
for group in (controls,external,{r[0]:int(r[2]) for r in data[21:]}):
 good=[sum(result[nm][i]==ref for nm,ref in group.items()) for i in range(len(settings))]
 print('reference n',len(group),'base correct',good[base],'settings by n correct',dict(Counter(good)))
print('target using all controls',Counter(guess(i,d[0]) for i,d in enumerate(metrics['117a.5'])))
