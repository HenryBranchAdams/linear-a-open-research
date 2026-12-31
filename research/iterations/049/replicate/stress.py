"""Sensitivity of 2x2 polarity factorization by Levi die, from inventories.py.
For a fixed order, a,b,c,d stand for the four sign counts on one die.
The strengthened hypothesis imposes ad=bc in expected counts on each die.
Testing every alignment compatible with a 77–41 combination gives three
distinct independence equations. Only the first two are Weingarten's pairing.
"""
from contrasts import joint, signs, table, dev
from inventories import inventories
from itertools import product
from collections import defaultdict
from math import prod,ceil
from functools import lru_cache
from scipy.special import gammaln,logsumexp
import numpy as np
import pandas as pd
from pathlib import Path
orders=[[0,1,2,3],[0,1,3,2],[0,3,2,1]]
subsets={'named':None,'large':(79,95,105,125),'ex105large':(79,95,125),'105':(105,),'125':(125,),'95':(95,),'79':(79,)}
def get(d,load):
    if load=='ex105':return d[d.Levi!=105]
    return d if subsets[load] is None else d[d.Levi.isin(subsets[load])]
def simplify(d,columns):
    return d.drop_duplicates(columns)
def pvals(d):
    t=table(d)
    return [(n,*joint(t[:,order])) for n,order in enumerate(orders)]
def unit_counts(d,k):
    """By sign, inventory prefix and seal retain ceil(n/k) independent groups."""
    i=d.groupby(['Levi','inventory','AB']).cumcount()
    return d[i%k==0]
def summarize(d):
    sets={'object':d,
        'prefix_sign_face_genre':simplify(d,['Levi','inventory','AB','face','genre']),
        'prefix_sign':simplify(d,['Levi','inventory','AB']),
        'seal_sign':simplify(d,['Levi','AB'])}
    sets.update({f'block{k}':unit_counts(d,k) for k in [2,3,4,5,8,10]})
    rows=[]
    for name,data in sets.items():
        for pop in [*subsets,'ex105']:
            ss=get(data,pop)
            counts=ss['AB'].value_counts()
            for test,g,p,n in pvals(ss):
                rows.append([name,pop,len(ss),*([counts.get(j,0) for j in signs]),test,g,p,n])
    return pd.DataFrame(rows,columns=['unit','sample','n',*signs,'alignment','G','exact_p','tables'])
@lru_cache(maxsize=None)
def local(row):
    a,b,c,e=row
    if min(a+b,c+e,a+c,b+e)==0:return None
    ss=np.array([[[aa,a+b-aa],[a+c-aa,e-a+aa]] for aa in range(max(0,a-e),min(a+b,a+c)+1)])
    l=-gammaln(ss+1).sum((1,2))
    return dev(np.array(row).reshape(2,2)),dev(ss),np.exp(l-logsumexp(l))
@lru_cache(maxsize=None)
def combine(rows):
    if not rows:return np.array([0.]),np.array([1.]),0.
    old,p,g=combine(rows[:-1])
    nm,ds,ps=local(rows[-1])
    return np.add.outer(old,ds).ravel(),np.multiply.outer(p,ps).ravel(),g+nm
def pval_small(rows):
    ordered=tuple(row for row in rows if local(row)!=None)
    if not ordered:return 1.
    # Cache all but last set of products
    A,B,C=combine(ordered[:-1])
    g,ds,ps=local(ordered[-1])
    return float(((A[:,None]+ds>=C+g-1e-8)*ps).sum(1)@B)
def bydie(d):
    """Map possible aggregated counts under one uniform random object per inventory prefix."""
    ans=[]
    for seal,sub in d.groupby('Levi'):
        states={(0,0,0,0):1.}
        for _,rows in sub.groupby('inventory'):
            news=defaultdict(float)
            for k,p in rows.AB.value_counts(normalize=True).items():
                i=signs.index(k)
                for row,prob in states.items():
                    vals=list(row);vals[i]+=1
                    news[tuple(vals)]+=prob*p
            states=news
        ans.append(states)
    return sorted(ans,key=len)
def choices(d):
    """Enumerate every distinct aggregate table, retaining exact probabilities (up to float error)."""
    options=bydie(d)
    rows=[]
    for i,order in enumerate(orders):
        choices=[[(tuple(values[k] for k in order),w) for values,w in sub.items()] for sub in options]
        ps=defaultdict(float)
        for sets in product(*choices):
            r,weights=zip(*sets)
            p=pval_small(r)
            ps[round(p,12)]+=prod(weights)
        assert abs(sum(ps.values())-1)<1.e-7
        xs=np.array(sorted(ps))
        ws=np.cumsum([ps[x] for x in xs])
        quantiles=xs[np.searchsorted(ws,[.05,.5,.95])]
        rows.append([d.inventory.nunique(),prod(map(len,options)),i,xs.min(),*quantiles,xs.max(),sum(v for p,v in ps.items() if p<=.05)])
    return rows
if __name__=='__main__':
    output=Path(__file__).resolve().parent
    d=inventories().query('Levi!=0')
    tab=summarize(d)
    tab.to_csv(output/'unit_sensitivity.csv',index=False)
    print(tab[tab['sample'].isin(['named','large','105'])].pivot(index=['sample','unit','n'],columns='alignment',values='exact_p').to_string())
    allrows=[]
    for group in ['105','large','named']:
        for row in choices(get(d,group)):
            allrows.append([group,*row])
    dt=pd.DataFrame(allrows,columns=['sample','n_prefix','n_aggregate_tables','alignment','min_p','p05','median','p95','max_p','Pr(p<=.05)'])
    dt.to_csv(output/'prefix_choice.csv',index=False)
    print(dt.to_string(index=False))
