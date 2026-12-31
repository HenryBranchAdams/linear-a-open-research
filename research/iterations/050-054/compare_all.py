from joint import *
z=json.load(open('coupled.json'));kh=list(solutions())
for name,v in z.items():
 n,w,y=map(int,name.split('_'))
 for t in v['pairs']:
  B=F(t['B']);D=F(t['D'])
  for key,T in [('x',[F(11,4),F(21,4),F(39,4)+B,2*D]),('y',[F(y,4),2+2*D,10+B,2*D])]:
   a,b,*rest=t[key];a,b=F(a),F(b)
   assert 0<a<b and 0<B<quarter and 0<D<quarter
   for count,i,amount in zip([87,n,w,11],rest,T):assert 0<=i<=count and count*a+i*(b-a)==amount
 allpairs={(F(t['B']),F(t['D']))for t in v['pairs']}
 print(name,len(allpairs),len({b for b,d in allpairs}))
 for mode,fn in [('open',lambda t:True),('floor',lambda t:t[-1]>=0),('exact',lambda t:not t[-1]),('double',lambda t:t[4]==2*t[5]),('both',lambda t:t[4]==2*t[5] and t[-1]>=0)]:
  q={(b,d) for b,d in allpairs if b in {r[6] for r in kh if fn(r)}}
  print(mode,len(q),' '.join(str(b)+','+str(d) for b,d in sorted(q)[:9]))
