"""Explicit local correction, no extrapolation to all devices."""
import pathlib,csv,collections,json
p=pathlib.Path(__file__).resolve().parent
S=list(csv.DictReader((p/'nine.csv').open()))
def diagnostic(split,rome):
 g=collections.defaultdict(list)
 for a in S:
  n,t,z,i=int(a['id']),int(a['levi']),a['genre'],a['sign']
  if not t or z=='?' or i not in ('KA','KU','RO','SI','*301','ZE'):continue
  if split and n in (1817,1818,1819,1820):t=38 # CMS 84
  if split and n==1450:t=44 # CMS 88
  if rome and n==1779:z='P'
  g[t].append((n,int(i in ('*301','ZE')),int(z=='P')))
 out={}
 for t,u in g.items():
  if len(set(b for a,b,c in u))<2 or len(set(c for a,b,c in u))<2:continue
  c=collections.Counter(w-z for a,b,w in u if b for j,k,z in u if not k)
  out[t]=[c[1],c[0],c[-1]]
 return out
z={k:diagnostic(*bits) for k,bits in [('as_indexed',(0,0)),('device_repairs',(1,0)),('and_1779',(1,1))]}
print(json.dumps(z,indent=1))
