"""P25. Within-face controls on an exposed photograph. 0-area inputs are failures."""
import io,sys,contextlib,json,statistics
from pathlib import Path
from itertools import product
from collections import Counter
d=Path(__file__).resolve().parent
sys.path.insert(0,str(d))
with contextlib.redirect_stdout(io.StringIO()):
 import marks
data=marks.data
data.update(json.loads((d/'extra_samples.json').read_bytes()))
def test(case,div,top,low,probe=None):
 roles=[div,top,low]+([probe] if probe else [])
 rows=[]
 for r,b,c in product([6,8],[1,2],[.4,.5,.6,40,60,80]):
  values=[marks.measure(k,r,c,b,c<1) for k in roles]
  x,y,z=values[:3]
  outcome='zero' if min(x,y,z)==0 else ('less' if x<min(y,z) else ('larger' if x>max(y,z) else 'overlap'))
  rat=round(2*x/(y+z),4) if min(x,y,z)>0 else None
  q=None
  if probe:
   a=values[-1]
   q='unstable'
   if min(values)>0 and x<min(y,z):
    if abs(a-x)<min(abs(a-y),abs(a-z)):q='divider'
    if abs(a-x)>max(abs(a-y),abs(a-z)):q='ten'
  rows.append([r,b,c,values,outcome,rat,q])
 valid=[row[5]for row in rows if row[5]is not None]
 return dict(case=case,keys=roles,ranks=dict(Counter(t[4]for t in rows)),single=dict(Counter(t[-1]for t in rows)) if probe else {},median=statistics.median(valid) if valid else None,half=rows[1],rows=rows)
out=[]
for key in ['86a','120','13','104']:
 a=key+'_'
 single=a+'single' if a+'single' in data else None
 out.append(test(key,a+'div',a+'top',a+'low',single))
 if a+'div2' in data:
  out.append(test(key+'-next-divider',a+'div2',a+'top',a+'low',single))
  out.append(test(key+'-other-pair',a+'div',a+'top2',a+'low2',single))
out.append(test('123b','photo_b4','photo_b6a','photo_b6b','photo_b3'))
out.append(test('123b-second-control','photo_b2','photo_b6a','photo_b6b','photo_b3'))
print(json.dumps(out,indent=1))
