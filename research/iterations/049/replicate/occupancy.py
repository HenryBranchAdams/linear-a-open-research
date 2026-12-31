"""Exact degree-conditioned randomization of four-column binary incidence.
Rows are distinct seals and columns are sign presence. Enumerate matrices
uniformly with observed row sums (number of sign types per die) and column
sums (number of dies per sign). Do not assume tokens independent or treat
presence/absence as evidence for direction. Conditioning discards
multiplicity, and assumes exchangeability of incidence patterns within margins.
"""
from collections import Counter
from functools import lru_cache
from itertools import combinations
from pathlib import Path
import pandas as pd
from contrasts import d,table,signs
orders=[[0,1,2,3],[0,3,2,1],[0,2,1,3]]
def exact(arr):
    k=arr.sum(1)
    counts=arr.sum(axis=0)
    # All 4-sign rows have no freedom. No zero rows in input.
    degrees=sorted((int(i) for i in k if i!=4),reverse=True)
    counts=tuple(int(i-(k==4).sum()) for i in counts)
    @lru_cache(maxsize=None)
    def enumerate_remaining(i,totals):
        if i==len(degrees):return {(0,0,0,0,0,0):1} if not any(totals) else {}
        result=Counter()
        for choice in combinations(range(4),degrees[i]):
            rem=tuple(t-int(j in choice) for j,t in enumerate(totals))
            if min(rem)<0 or max(rem)>len(degrees)-i-1:continue
            if len(choice)==2:
                index=[(0,1),(2,3),(0,3),(1,2),(0,2),(1,3)].index(choice)
            else:index=-1
            for vec,n in enumerate_remaining(i+1,rem).items():
                if index!=-1:vec=vec[:index]+(vec[index]+1,)+vec[index+1:]
                result[vec]+=n
        return dict(result)
    hist=enumerate_remaining(0,counts)
    scores=[]
    for order in orders:
        x=arr[:,order]
        a=((x[:,:2].sum(1)==2)&(k==2)).sum()
        b=((x[:,2:].sum(1)==2)&(k==2)).sum()
        scores.extend((int(a),int(b)))
    assert tuple(scores) in hist
    n=sum(hist.values())
    p=lambda fn:sum(w for h,w in hist.items() if fn(h))/n
    print('observed scores (A-only,B-only), (C-only,D-only), (E-only,F-only)',scores)
    print('n matrices',n,'exact score probability',hist[tuple(scores)]/n)
    print('P(Weingarten score >=observed)',p(lambda h:h[0]+h[1]>=sum(scores[:2])))
    print('P(Alternative score >=observed)',p(lambda h:h[2]+h[3]>=sum(scores[2:4])))
    print('P(Weingarten score - alternative >=observed)',p(lambda h:h[0]+h[1]-h[2]-h[3]>=sum(scores[:2])-sum(scores[2:4])))
    print('P(AB41,02 never alone)',p(lambda h:h[1]==0))
    print('P(>=observed AB77,81 alone, and AB41,02 never alone)',p(lambda h:h[0]>=scores[0] and h[1]==0))
    print('P(max compatible >=observed)',p(lambda h:max(h[0]+h[1],h[2]+h[3])>=max(sum(scores[:2]),sum(scores[2:4]))))
    return hist
if __name__=='__main__':
    elite=(19,32,34,79,95,105,116,125)
    for label,dd in [('all',d.query('Levi>0')),('elite',d[d.Levi.isin(elite)]),
                     ('non_elite',d[(d.Levi>0)&~d.Levi.isin(elite)]),('groupI',d[(d.Levi>0)&(d.Levi!=45)])]:
        inc=(table(dd)>0).astype(int)
        print(label,'row distribution',Counter(inc.sum(1)),'column totals',inc.sum(0))
        hist=exact(inc)
        out=Path(__file__).with_name('occupancy_'+label+'.csv')
        pd.DataFrame([(*h,n) for h,n in hist.items()],columns=['77_81','41_02','77_02','41_81','77_41','81_02','weight']).to_csv(out,index=False)
