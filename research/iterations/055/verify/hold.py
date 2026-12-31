from ending import *
def transforms():
 for u,v in itertools.product(itertools.permutations('dmns'),itertools.permutations('krt')):
  dx=dict(zip('dmnskrt',u+v))
  yield ''.join(u+v),{s:dx.get(s[:-1],s[:-1])+s[-1] for s in V}
def rank(out):
 P=bystem([w for w in k if split(w)[0] not in out]);hits=[]
 for name,trans in transforms():
  map_h=lambda h:'-'.join(trans[s] for s in h.split('-'))
  x=[(map_h(h),s,t) for h,s in map(split,a) if h not in out for t in P.get(map_h(h),())]
  one,two,z=scores(x); win=max(one[0][0], two[0][0] if two else 0)
  best=[(s,r,t) for n,s,r,t in two if n==win]+[(s,s,t) for n,s,t in one if n==win]
  w=[(h,s) for h,s in map(split,a) if h in out and s in ('re','ru')]
  calls=[[map_h(h)+'-'+t if s in (u,v) else None for h,s in w] for u,v,t in best]
  hits.append(dict(name=name,score=win,choices=len(best),calls=calls))
 top=max(row['score'] for row in hits);us=hits[0]['score']
 assert hits[0]['name']=='dmnskrt'
 return dict(removed=sorted(out),chart=us,better=sum(r['score']>us for r in hits),tied=sum(r['score']==us for r in hits),best=top,winning=[r for r in hits if r['score']==top])
if __name__=='__main__':
 H=summarize(pairs(a,k))['matched']
 res=[rank([])]+[rank([h]) for h in H]+[rank(H)]
 for r in res:
  print(r['removed'],r['chart'],r['better'],r['tied'],r['best'],collections.Counter(v for row in r['winning'] for call in row['calls'] for v in call) if len(r['removed'])==1 else '')
 (here/'hold.json').write_text(json.dumps(res,indent=2)+'\n')
