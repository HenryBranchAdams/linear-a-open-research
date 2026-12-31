"""Post-result checks on site contrast, swap dependence and seed variation."""
import json,itertools,hashlib
import numpy as np
from pathlib import Path
import test as t
O=json.loads((t.ROOT/'result.json').read_text())
def swap(z,source,key):
    key=np.pad(key,((0,0),(0,1)),constant_values=t.N)
    p,x,y=t.events(z)
    base=np.log2(t.model(source))
    obs=base[p,key[:,x],key[:,y]]
    vals=np.zeros(len(key))
    pairs=list(itertools.combinations(np.nonzero(t.counts(z)>=5)[0],2))
    for i,j in pairs:
        idx=(x==i)|(x==j)|(y==i)|(y==j)
        m=np.arange(t.N+1);m[i],m[j]=j,i
        diff=(obs[:,idx]-base[p[idx],key[:,m[x[idx]]],key[:,m[y[idx]]]]).sum(axis=1)
        vals+=(diff>1e-10)+0.5*(np.abs(diff)<=1e-10)
    return vals/len(pairs)
def contrast(a):
    # Distinct hits in a single site only, conditional on observed length and exact B type overlap.
    b1=set(t.K)-set(t.P);b2=set(t.P)-set(t.K)
    counts={};prob=1.0
    for L in [3,4,5]:
        h=lambda b:len({w for w in b if len(w)==L})
        n=h(a&b1);m=h(a&b2);N=h(b1);M=h(b2)
        assert m==0
        for q in range(n):prob*=(N-q)/(N+M-q)
        counts[str(L)]=[n,m,N,M]
    return {'lengths_A_KNonly_PYonly_totalKNonly_totalPYonly':counts,'conditional_KN_only':prob}
def percentile(vals):
    return np.percentile(vals,[5,50,95]).tolist()
def run():
    out={}
    out['site_length_allocation']=contrast(set(t.A))
    out['KN_PY_overlap_by_length']=t.hist(set(t.K)&set(t.P))
    # Fixed novel slice for a test of optimistic pair-choice diagnostic under the hard shuffle.
    t.B=999
    for j,site in enumerate(('A','KN')):
        row=O['transfer']['novel'][site]
        z=[t.code(w) for w in row['sample']]
        a=swap(z,t.P,t.perms(z,True,t.rng(7,j)))
        assert abs(a[0]-row['recovery']['binary']['rate'])<1e-7
        out[site+'_swaps_hard']=t.summary(a,2)
    # Draw multiple matched targets and fold assignments. Never count repeats as independent tablets.
    t.B=99
    rows={site:[] for site in ('A','KN')}
    for j in range(40):
        t.seed=148234+j
        for site,z in t.paired(1,'novel').items():
            if site=='pylos_train':continue
            d=z['hard']
            rows[site].append([d['observed'],d['observed']-d['expected'],z['recovery']['exact'],z['recovery']['eligible']])
    for site,draws in rows.items():
        out[site+'_sensitivity']={'gain_p5_50_95':percentile([d[0] for d in draws]),
            'gain_minus_hard_p5_50_95':percentile([d[1] for d in draws]),
            'over_hard':len([d for d in draws if d[1]>0]),
            'assignment_p5_50_95':percentile([d[2]/d[3] for d in draws]),'draws':draws}
    (t.ROOT/'sensitivity.json').write_text(json.dumps(out,indent=2)+'\n')
    for k,z in out.items():print(k,{i:j for i,j in z.items() if i!='draws'})
if __name__=='__main__':run()
