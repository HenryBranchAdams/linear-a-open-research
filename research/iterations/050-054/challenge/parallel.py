from audit import candidates,Q
from collections import defaultdict
def pool(P,v,base):
    vals=defaultdict(list)
    for low,step,a,b in P:
        start=v*low-base
        c=max(0,(-start)//step+1)
        while c<=v and start+c*step<Q(1,4):
            vals[start+c*step].append((low,low+step,a,b,c))
            c+=1
    return vals

def both(n,v,d,e=Q(9,4)):
    x=pool(candidates(n=n),v,Q(39,4))
    y=pool(candidates(m=n,n=87,t=2+2*d,u=e),v,Q(10))
    return x,y,sorted(set(x)&set(y))
if __name__=='__main__':
 for n in [97,99]:
  for v in [335,355]:
   for d in [Q(1,6),Q(1,5)]:
    x,y,z=both(n,v,d)
    print(n,v,d,len(x),len(y),len(z),[str(i) for i in z if i.denominator<=80],len(y.get(Q(1,5),[])))
