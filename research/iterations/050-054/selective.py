from classes import *
from joint import solutions
def possibilities(cap,v=355):
 z=enumerate_cases(cap)
 kh=list(solutions())
 out=[]
 for x,y in product(z['X'],z['Y']):
  for i in range(int(F(39,4)/x[0])+1,min(1+cap*v,int(10/x[0]))):
   b=i*x[0]-F(39,4);j=(10+b)/y[0]
   if j.denominator!=1 or j>cap*v:continue
   ns=[t[0] for t in kh if t[6]==b and t[-1]>=0 and t[4]==2*t[5]]
   out.append(dict(B=b,X=x,Y=y,i=i,j=int(j),KH=sorted(set(ns))))
 wine=[t for t in z['W'] if (7/t[0]).denominator==1 and 7/t[0]<=cap*v]
 return out,wine
if __name__=='__main__':
 for cap in [2,3,4]:
  out,wine=possibilities(cap)
  kept=[r for r in out if r['KH']]
  print(cap,len(out),len(set(r['B'] for r in out)),len(kept),set(r['B'] for r in kept),len(wine))
  if cap==3:
   print(kept[:2],wine[:2])
   json.dump(dict(out=out,wine=wine),open('selective.json','w'),default=str,indent=1)
