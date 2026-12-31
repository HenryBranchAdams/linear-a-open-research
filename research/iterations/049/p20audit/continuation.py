"""Sensitivity to four second totals and omissions. Exact scaled real intervals."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
import json

# Each variable occurs at most once. Its feasible open interval enters
# one equation or neither. Thus two nontrivial row ranges are independent.
entries=('11','1JE','4','1','10','JL2','A','EF')
fixed=(88,14,32,8,80,4,0,3)
widths=(0,0,0,0,0,1,4,0)
H=(F(0),F(1,7),F(1,9),F(1,3))

def run():
    summary={str(h):Counter() for h in H}
    complete={str(h):[] for h in H}
    examples={str(h):{} for h in H}
    for b in product((1,2,-1,-2,0),repeat=8):
        low=[0,0,0]
        high=[0,0,0]
        for j,v,w in zip(b,fixed,widths):
            if j>0:
                low[j]+=v
                high[j]+=v+w
            elif j<0:
                low[-j]-=v+w
                high[-j]-=v
        if not(low[1]==high[1]==160 or low[1]<160<high[1]):
            continue
        for h in H:
            t=40+8*h
            if not(low[2]==high[2]==t or low[2]<t<high[2]):
                continue
            tag=str(h)
            key='omissions=%d negative=%d' % (b.count(0),sum(j<0 for j in b))
            summary[tag][key]+=1
            row={k:[('+' if j>0 else '-')+e for e,j in zip(entries,b) if abs(j)==i]
                 for i,k in [(1,'KU'),(2,'KI')]}
            if 0 not in b:
                complete[tag].append(row)
            else:
                examples[tag].setdefault(key,[]).append(row)
    assert [len(complete[str(h)]) for h in H]==[2,4,2,2]
    assert [sum(len(g) for g in examples[str(h)].values()) for h in H]==[8,5,4,4]
    assert 4+F(1,2)+F(1,24)+F(1,12)+F(3,8)==5
    return {'counts_by_omissions_and_negatives':summary,'complete_assignments':complete,
           'all_assignments_per_omission_cell':examples}

if __name__=='__main__':
    print(json.dumps(run(),indent=2))
