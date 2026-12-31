"""A finite test of a deliberately strengthened paired model. See notes.md.
No external data fetched. Run from any working directory, requires numpy/scipy/pandas."""
from four import four,fields
import pandas as pd
import numpy as np
from scipy.special import xlogy, gammaln, logsumexp
d=pd.DataFrame(four(),columns=fields)
signs=['77','81','41','02']
matches = [[0,1,2,3],[0,3,2,1],[0,2,1,3]]
def table(d):
    return pd.crosstab(d.Levi,d.AB)[signs].to_numpy()
def dev(x):
    """Log likelihood ratio G, fixed margins and no stratum interaction, vectorized."""
    exp=x.sum(axis=-1,keepdims=True)*x.sum(axis=-2,keepdims=True)/x.sum(axis=(-2,-1),keepdims=True)
    return 2*(xlogy(x,x)-xlogy(x,exp)).sum(axis=(-2,-1))
def simulate(x,rep=100000,rng=None):
    """Conditional simulation of action proportions given each seal's pair totals and global sign counts."""
    if rng is None: rng=np.random.default_rng(2026)
    if rep>5000: return np.concatenate([simulate(x,min(5000,rep-start),rng) for start in range(0,rep,5000)])
    result=np.zeros(rep)
    for ab in (x[:,:2],x[:,2:]):
        rows=ab.sum(axis=1)
        a=rng.multivariate_hypergeometric(rows,ab[:,0].sum(),rep)
        group=np.stack((a,rows-a),axis=-1)
        result+=dev(group)
    return result
def compare(d,rep):
    arr=table(d)
    print('N=',arr.sum(),'K=',len(arr),'77 81 41 02=',arr.sum(axis=0))
    print('unpaired global G vs saturated',dev(arr))
    for order in matches:
        x=arr[:,order]
        base=dev(x[:,:2])+dev(x[:,2:])
        df=(x[:,:2].sum(1)>0).sum()+(x[:,2:].sum(1)>0).sum()-2
        # Minimum unmatched token count for within-seal one-to-one pairing
        missed=abs(x[:,0]-x[:,1]).sum()+abs(x[:,2]-x[:,3]).sum()
        results=simulate(x,rep)
        p=(1+(results>=base-1e-8).sum())/(1+len(results))
        # leave one token out conditional predicted sign, omitting combinatorial terms
        scores=[]
        for prior in [.5,1,2]:
            x1=x.reshape(-1,2,2)
            group=x1.sum(axis=2)
            # group prediction by die × conditional sign by group's pooled tokens
            estimate=(group-1+prior*2)/(group.sum(1)[:,None]-1+prior*4)
            second=(x1.sum(axis=0)-1+prior)/(x1.sum(axis=(0,2))[:,None]-1+prior*2)
            scores.append(float((xlogy(group,estimate).sum()+xlogy(x1.sum(0),second).sum()).round(3)))
        print(' '.join(signs[i] for i in order), 'G=%.5f df=%d p=%.7f unmatched=%d (%0.3f) loo='%(base,df,p,missed,missed/x.sum()),scores)
    print('LOO saturated', [round(float(xlogy(arr,(arr-1+prior)/(arr.sum(axis=1,keepdims=True)-1+4*prior)).sum()),3) for prior in [.5,1,2]])
    print('LOO global', [round(float(xlogy(arr.sum(0),(arr.sum(0)-1+prior)/(arr.sum()-1+4*prior)).sum()),3) for prior in [.5,1,2]])
def joint(x):
    """For each polarity alignment, test common polarity bias across both dyads within seal.
    Fisher-Freeman-style exact joint tail, conditional on both margins per 2x2,
    independent strata. Convolve discrete deviances, not individual p-values.
    """
    total=0;groups=[]
    for row in x:
        a,b,c,e=row
        if min(a+b,c+e,a+c,b+e)==0:continue
        ss=[]
        for aa in range(max(0,a-e),min(a+b,a+c)+1):
            ss.append([[aa,a+b-aa],[a+c-aa,e-a+aa]])
        ss=np.array(ss)
        l=-gammaln(ss+1).sum((1,2))
        groups.append((dev(ss),l-logsumexp(l)))
        total+=dev(row.reshape(2,2))
    products=[(np.array([0.]),np.array([0.])),(np.array([0.]),np.array([0.]))]
    for ds,logs in sorted(groups,key=lambda g:-len(g[0])):
        i=int(len(products[0][0])>len(products[1][0]))
        products[i]=tuple(np.add.outer(pr,v).ravel() for pr,v in zip(products[i],[ds,logs]))
    (d1,l1),(d2,l2)=products
    idx=np.argsort(d2)
    tail=np.r_[np.cumsum(np.exp(l2[idx][::-1]))[::-1],0.]
    p=tail[np.searchsorted(d2[idx],total-1e-8-d1)]@np.exp(l1)
    return float(total),min(1.,float(p)),len(d1)*len(d2)
def subset(num,rows):
    arr=table(rows)
    print(num)
    compare(rows,100000)
    for order in [[0,1,2,3],[0,1,3,2],[0,3,2,1]]:
        x=arr[:,order]
        print('joint test products',signs[order[0]],'×',signs[order[3]],'=',signs[order[1]],'×',signs[order[2]],joint(x))
if __name__=='__main__':
    got=d[d.Levi!=0]
    subset('identified seals',got)
    subset('major',got[got.Levi.isin([125,95,105,79])])
    subset('major except 105',got[got.Levi.isin([125,95,79])])
    subset('without 19',got[got.Levi!=19])
    subset('without 125',got[got.Levi!=125])
    subset('MUSINT 125 two reattributions',d.assign(Levi=np.where(d.Wa.isin([1266,1470]),125,d.Levi)).query('Levi!=0'))
    subset('exclude AT45',got[got.Levi!=45])
