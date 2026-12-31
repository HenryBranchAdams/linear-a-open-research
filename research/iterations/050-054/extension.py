from bridge import *
def check(n,v,b,d,Y=F(9,4)):
 # 87 figs Y, n figs 2+2d, v figs 10+B
 out=[]
 for i,j in product(range(88),range(n+1)):
  det=87*j-i*n
  if det==0:continue
  # clear denominators
  diff=87*(2+2*d)-n*Y
  low=(Y*j-i*(2+2*d))/det
  step=diff/det
  if low<=0 or step<=0:continue
  z=(10+b-v*low)/step
  if 0<=z<=v and z.denominator==1:
   a=(2*d-11*low)/step
   out.append((low,low+step,i,j,int(z),int(a) if a.denominator==1 and 0<=a<=11 else None))
 return out
if __name__=='__main__':
 n,v,b=97,355,F(2,9)
 dset=defaultdict(list)
 for l,k,*gr in HT(n,v)[b]:
  for a in range(12):
   d=(11*l+a*(k-l))/2
   if d<quarter:dset[d].append((l,k,a))
 for d,x in sorted(dset.items()):
  z=check(n,v,b,d)
  print(d,len(x),len(z),sum(t[-1]!=None for t in z))
