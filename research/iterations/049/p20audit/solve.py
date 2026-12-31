"""HT 123b conditional signed partitions, solved over open real intervals.
Each integer here is in eighths. No numerical gridding or floating point.
"""
from itertools import product
import json

names = ('11','1JE','4','1','10','JL2','A','EF')
fixed = (88,14,32,8,80,4,0,3)
choices = ((0,1),(0,-1),(1,1),(1,-1))

def assignments(top=160, bottom=40):
    checked=0
    for branch in product(choices,repeat=len(names)):
        checked+=1
        i,s = branch[5]
        j,t = branch[6]
        # A separate L2 needs to equal an integer multiple of 1/8.
        if i!=j:
            continue
        residual=[top,bottom]
        groups=[[],[]]
        for (account,sign),value,name in zip(branch,fixed,names):
            residual[account]-=sign*value
            groups[account].append(('+' if sign>0 else '-')+name)
        if residual[1-i]!=0:
            continue
        # r=s*l+t*a, so a=t*r-s*t*l. 0<l<1, 0<a<4.
        q = t*residual[i]
        slope = -s*t
        low=max(0,min(-q*slope,(4-q)*slope))
        high=min(1,max(-q*slope,(4-q)*slope))
        if low<high:
            yield {'KU-RO':groups[0],'KI-RO':groups[1],
                 'equation':'8A = %d %+d * (8L2)' % (q,slope),
                 'open_interval_for_8L2':[low,high]}
    assert checked==65536

def main():
    found=list(assignments())
    assert len(found)==2
    assert all(r['equation']=='8A = 1 +1 * (8L2)' and r['open_interval_for_8L2']==[0,1] for r in found)
    cases = {'%d/8' % n:list(assignments(bottom=n)) for n in range(41,48)}
    from fractions import Fraction as F
    A,L=F(1,12),F(1,24)
    p,q,r = F(7,4), F(1,2)+L, F(3,8)
    assert p+4-q-A+r == F(11,2) and 11-1+10==20
    assert 11+p+4+1+q+A+r+F(5,4)==20
    assert 17+2*F(1,2)+2*F(1,4)+F(1,8)+F(1,2)+F(1,8)==F(77,4)<20
    print(json.dumps({'evaluated_assignments':4**8,'baseline':found,
       'diagnostic_if_KI_continued_by_one_to_seven_eighths':cases},indent=2))

if __name__=='__main__':
    main()
