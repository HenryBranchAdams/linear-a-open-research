from nodule import *
import csv
import numpy as np
from scipy.stats import fisher_exact
four=list(csv.DictReader((here/'../replicate/four.csv').open()))
book={int(x['Wa']):(int(x['Levi']),{'b.d.f.':'B','pyr.':'P','am.':'M','cône':'C','?':'?'}[x['genre']],{'α':'A','γ':'G'}.get(x['face'],x['face']),{'02':'RO','41':'SI','77':'KA','81':'KU'}[x['AB']]) for x in four}
for line in (here/'shape.tsv').read_text().splitlines():
 if line.startswith('#'):continue
 i,j,t,g,f,m,pg=line.split()
 for n in range(int(i),int(j)+1):
  if n==1845:continue # GORILA V 76-77, physical join
  assert n not in book
  book[n]=(0 if t=='-' else int(t),g,f,'*301' if n>=1623 else d['HTWa'+str(n)]['transliteratedWords'][0])
italy={x['id'] for x in rows() if re.search('flor|pigori',x['source'],re.I)}
old={x['id']:x for x in rows()};tags=['*301','ZE'];control=['KA','KU','SI','RO']
def pack(l):return dict(Counter(l))
def norm(k):return {'id':k,'levi':book[k][0],'genre':book[k][1],'face':book[k][2],'sign':book[k][3],'isItalian':k in italy}
ds=list(map(norm,sorted(book)))
def assess(z):
 T=[r for r in z if r['sign'] in tags+control and r['genre']!='?']
 def tab(ss):
  return [[sum((r['sign'] in tags)==g and (r['genre']=='P')==b for r in ss) for b in (0,1)]for g in (0,1)]
 by={a:tab([r for r in T if r['levi']==a]) for a in sorted({r['levi'] for r in T if r['levi']})}
 mixed={a:t for a,t in by.items() if all(map(sum,t))}
 # binary prediction exact errors, conditional mode, ties predict non-pyramid
 def err(ds,feat):
  return sum(min(v,t-v) for k in set(tuple(r[x]for x in feat) for r in ds) for t,v in [(sum(tuple(r[x]for x in feat)==k for r in ds),sum(tuple(r[x]for x in feat)==k and r['genre']=='P'for r in ds))])
 U=[dict(r,grp=int(r['sign']in tags)) for r in T if r['levi']]
 def risk(ds,feat):
  # hold out one seal in turn; each seal one vote in second score
  wrong=[]
  for a in set(r['levi']for r in ds):
   tr=[r for r in ds if r['levi']!=a]; te=[r for r in ds if r['levi']==a]
   e=0
   for r in te:
    sl=[s for s in tr if all(r[q]==s[q] for q in feat)]or tr
    e+=((sum(s['genre']=='P' for s in sl)>len(sl)/2)!=(r['genre']=='P'))
   wrong.append((e,len(te)))
  return [sum(x for x,n in wrong),len(ds),round(sum(x/n for x,n in wrong)/len(wrong),5)]
 return {'table':tab(T),'mixed_by_device':mixed,'flip_counts_by_feature':{'|'.join(f):err(U,f) for f in [[],['grp'],['sign'],['levi'],['levi','grp'],['levi','sign']]},'assigned_n':len(U),'leave_device_errors':{'|'.join(f):risk(U,f)for f in [[],['grp'],['sign']]} if U else {}}
def restricted(z):
 # fixed sign mix and face/shape margins per seal; how large is aggregate departure in all mixed blocks? shuffle labels within Levi
 rng=np.random.default_rng(883); active=[];runs=9999;trial=np.zeros(runs,dtype=int);gain=0;named=[r for r in z if r['levi'] and r['genre']!='?' and r['sign']in tags+control]
 for k in sorted(set(r['levi']for r in named)):
  s=[r for r in named if r['levi']==k]; n=len(s);count=sum(r['genre']=='P' for r in s);q=sum(r['sign']in tags for r in s);t=sum(r['sign']in tags and r['genre']=='P' for r in s)
  if not min(n-count,count,q,n-q):continue
  active.append((k,n,count,q,t));gain+=t;trial+=rng.hypergeometric(q,n-q,count,runs)
 return {'variable_blocks':active,'observed':gain,'upper':(int((trial>=gain).sum())+1)/(runs+1),'lower':(int((trial<=gain).sum())+1)/(runs+1)}
out={'n':len(ds),'sign_by_genre':{k:pack(r['genre'] for r in ds if r['sign']==k)for k in tags+control+['TE','I','TA']},'archive':assess(ds),'nonItalian':assess([r for r in ds if not r['isItalian']]),'drop13':assess([r for r in ds if r['levi']!=13]),'conditional':restricted(ds),'nonItalian_conditional':restricted([r for r in ds if not r['isItalian']]),'no_index':[r for r in ds if 'HTWa'+str(r['id']) not in d],'different':[dict(r,old=old[r['id']]['AT']) for r in ds if r['id'] in old and (int(old[r['id']]['AT'] or 0)!=r['levi'])]}
if __name__=='__main__':
 for k,v in out.items():print(k,str(v)[:640])
 with (here/'nine.csv').open('w') as f:
  w=csv.DictWriter(f,fieldnames=list(ds[0]));w.writeheader();w.writerows(ds)
 (here/'shape_results.json').write_text(json.dumps(out,indent=1,ensure_ascii=False)+'\n')
