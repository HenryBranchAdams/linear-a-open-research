from challenge.audit import candidates
from joint import *
from collections import defaultdict
def HT(N,V):
 found=defaultdict(list)
 for low,step,a,b in candidates(n=N):
  base=V*low-F(39,4)
  c=max(0,(-base)//step+1)
  while c<=V and base+c*step<quarter:
   found[base+c*step].append((low,low+step,a,b,c))
   c+=1
 return found
if __name__=='__main__':
 kh=list(solutions())
 result={}
 for N,V in product([97,99],[355,335]):
  ht=HT(N,V)
  out={}
  print(N,V,len(ht))
  for name,condition in [('open',lambda t:True),('floor',lambda t:t[-1]>=0),('exact',lambda t:t[-1]==0),('exact2',lambda t:t[-1]==0 and t[4]==2*t[5]),('plusL2',lambda t:t[-1]==-t[5] and t[4]==2*t[5])]:
   pool=[t for t in kh if condition(t)]
   ok=[t for t in pool if t[6] in ht]
   vals=sorted(set(t[6] for t in ok))
   print(name,len(set(t[6] for t in pool)),len(vals),Counter(t[0] for t in ok),' '.join(map(str,vals))[:125])
   out[name]=[dict(B=B,KH7=sorted({t[0]for t in ok if t[6]==B}),HT_witness=ht[B][0])for B in vals]
  result[f'{N}_{V}']=out
 json.dump(result,open('bridge.json','w'),default=str,indent=1)
