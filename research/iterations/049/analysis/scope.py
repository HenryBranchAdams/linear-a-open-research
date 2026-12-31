import csv,json,pathlib,collections,itertools
p=pathlib.Path(__file__).resolve().parents[1]
raw={v['id']:v['tokens'] for v in map(json.loads,(p/'reader/annotated.jsonl').read_text().splitlines())}
a=list(csv.DictReader((p/'reader/aggregate_positions.csv').open()))
def trials(t):
 hits=collections.Counter();runs=collections.Counter();out=[]
 for r in t:
  z=raw[r['id']][:int(r['i'])]
  values=[(j,int(g))for j,x,ab,y,g in z if y=='integer']
  obs=int(r['obs']);floor=sum(i for n,i in values)
  assert floor==int(r['pred'])
  cut=max([j for j,x,ab,y,g in z if x=='𐄁']+[-1])
  ki=max([j for j,x,ab,y,g in z if x=='𐘸𐘁' and next((u[1]for u in z[j+1:]if u[1]!='\n'),'')=='𐄁']+[-1])
  v=[i for n,i in values];ones=len(list(itertools.takewhile(lambda i:i==1,reversed(v))))
  rset=[i for n,i in values if n>cut]; kset=[i for n,i in values if n>ki]
  tests=dict(raw=floor,terminal_ones=ones if ones>=2 else None,reset_any=sum(rset) if len(rset)>=2 else None,reset_KIRO=sum(kset) if len(kset)>=2 else None)
  for m,b in tests.items():
   if b==None:continue
   runs[m]+=1
   if b==obs:hits[m]+=1
  if r['label']=='KU-RO' or obs in tests.values():out.append([r['id'],r['label'],obs,ki,cut,*tests.values()])
 return dict(n=len(t),attempts=runs,correct=hits,detail=out)
print(json.dumps({u:trials(t)for u,t in [('selected',[r for r in a if r['label']=='KU-RO']),('controls',[r for r in a if r['label']!='KU-RO'])]},indent=1,ensure_ascii=False))
