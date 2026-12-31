"""Post hoc audit of a broader recipe. Two rates and explicit subunits."""
from fractions import Fraction as F
from itertools import combinations
from pathlib import Path
import json
import sys

from mask import prepare,selected
from linkage import front,OVIS


def bundles(doc, symbols, marked=True):
    terms = list(front(doc,symbols))
    groups = []
    for i,(kind,val,flags) in enumerate(terms):
        if kind!='item':
            continue
        if flags or val not in OVIS|{'LANA'}:
            return None
        n = terms[i+1]
        if n[0]!='number' or n[2]:
            return None
        unit = 0
        j=i+2
        if j<len(terms) and terms[j][0]=='unit':
            if terms[j][1:]!=('M',[]) or terms[j+1][0]!='number' or terms[j+1][2]:
                return None
            unit=terms[j+1][1]
        prev=terms[i-1] if i else None
        status = bool(prev and prev[:2]==('word','o'))
        if status and prev[2]:
            return None
        groups.append((val,status,n[1],unit))
    if [v[:2] for v in groups]!=[('OVIS:m',False),('LANA',False),('LANA',marked)] or groups[0][3]:
        return None
    return [groups[0][2],*groups[1][2:],*groups[2][2:]]


def reg(files, marked=True):
    ref=files['key']['documents']
    groups={}
    for fold in ('development','test'):
        for doc in files[fold]['documents']:
            r=ref[doc['id']]
            if r['group']!='Dk':
                continue
            cells=bundles(doc,files['key']['symbols'],marked)
            if cells is not None:
                groups[r['heading']]=dict(damos=r['id'],fold=fold,raw=cells)
    return dict(sorted(groups.items()))


def audit(rows):
    # N = p L1 + q L2 + c M. Keep only M-free entries for the two-amount fit.
    unweighted=[]
    masks=[]
    for name,doc in rows.items():
        n,x,u,y,v=doc['raw']
        if u+v==0:
            unweighted.append((name,n,x,y))
        masks.append((name,F(n,4),x+F(u,3),y+F(v,3)))
    pair_fit={}
    for (_,n,x,y),(_,m,r,t) in combinations(unweighted,2):
        det=x*t-y*r
        if not det:
            continue
        p,q=F(n*t-m*y,det),F(m*x-n*r,det)
        names=[name for name,N,L,R in unweighted if N==p*L+q*R]
        pair_fit[(p,q)]=names
    best=max(map(len,pair_fit.values()))
    winners=[(p,q) for (p,q),names in pair_fit.items() if len(names)==best]
    # Every fit to >=2 non-collinear rows is among these candidates.
    assert winners==[(4,4)] and all(x*t-y*r for (_,n,x,y),(_,m,r,t) in combinations(unweighted,2))
    residuals={name:str(rate-a-b) for name,rate,a,b in masks}
    swaps={}
    for k,selector in enumerate((lambda a,b:a+b, lambda a,b:a, lambda a,b:b,
                                 lambda a,b:a-b,lambda a,b:b-a)):
        right=[name for name,rate,a,b in masks if selector(a,b)==rate]
        off=sum(selector(a,B)==rate for i,rate,a,b in masks for j,R,A,B in masks if i!=j)
        full=sum(selector(A,B)==rate for i,rate,a,b in masks for j,R,A,B in masks if i!=j)
        swaps[['sum','plain','marked','difference','reverse'][k]] = [right,off,full]
    return dict(best_pair_fit=[list(map(str,coeff)) for coeff in winners], best_support=best,
                names=pair_fit[winners[0]], unweighted=len(unweighted),
                all=len(masks), residuals=residuals, forecasts=swaps,
                ordered_cross_pairs=len(masks)*(len(masks)-1))


if __name__=='__main__':
    files=prepare(selected(Path(sys.argv[1])))
    rows=reg(files)
    print(json.dumps(dict(rows=rows,scores=audit(rows),unmarked=reg(files,False)),indent=2))
