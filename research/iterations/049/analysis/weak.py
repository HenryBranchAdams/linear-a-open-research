"""Integer grid, no float rounding. Independent proper tails, a.4 k=2 maximizes KI. Test 1/24 grid, then 1/48."""
import json
def sweep(n):
 stats={}
 for keepJ in (1,0):
  nbase=intersect=equal=twice=twice_le=small=asym=0;first={}
  for j in range(1,n):
   for e in range(1,n-j):
    for t in range(1,n):
     h=keepJ*j+3*e+t-n
     if not 0<h<n-j:continue
     nbase+=(n-1)**2
     # x+y >= 3n-2(j+e); both proper, response at least 6
     threshold=3*n-2*(j+e)
     if threshold>2*n-2: continue
     for x in range(1,n):
      low=max(1,threshold-x); z=max(0,n-low)
      if not z:continue
      intersect+=z
      equal+=z if x==t else int(t>=low)
      twice+=int(x==2*t and x>=low)
      twice_le+=int(x==2*t and x>=low and t<=e)
      small+=max(0,min(n,n+1-x)-low)
      asym+=z if x<=e+t else max(0,min(n,t+e+1)-low)
      for name,ok in [('any',True),('share',x==t or t>=low),('twice',x==2*t and x>=low),('twice_small',x==2*t and x>=low and t<=e)]:
       if ok and name not in first:
        y=x if 'twice' in name else t if name=='share' and x!=t else low
        first[name]=[j,e,h,t,x,y]
  if keepJ:assert not (equal or small or asym or twice_le)
  stats['EJ' if keepJ else 'E_only']=dict(assignments=nbase,at_least_six=intersect,one_shared=equal,bothKI_twice_t=twice,both_twice_t_with_t_lte_E=twice_le,KI_tails_sum_lte_one=small,either_KI_tail_lte_E_plus_t=asym,examples_numerators_J_E_H_t_x_y=first)
 return stats
print(json.dumps({str(n):sweep(n)for n in (24,48)},indent=1))
