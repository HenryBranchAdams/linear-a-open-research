"""Run all comparisons on the bundled derived type index. Python 3.11+, NumPy, SciPy."""
from pathlib import Path
from collections import Counter
import json,hashlib,itertools
import numpy as np
from scipy.optimize import linear_sum_assignment
ROOT=Path(__file__).resolve().parent
F=json.loads((ROOT/'index.json').read_text())
V=F['inventory'];N=len(V)
seed=148233
B=4999
folds=5
known=set('pa-i-to da-i-pi-ta su-ki-ri-ta se-to-i-ja ta-na-ti ki-da-ro i-ta-ja pa-ra-ne ka-pa ma-di'.split())
def code(w):return tuple(V.index(i) for i in w.split('-'))
def render(row):return '-'.join(V[i] for i in row)
def special(s):return len(s)==1 or s[0] in 'jw'
def convert(d):return sorted(code(k) for k in d)
A,K,P=map(lambda x:convert(F['data'][x]),('A','KN','PY'))
def rng(*args):return np.random.default_rng([seed,*args])
def hist(t):return {str(i):sum(len(x)==i for x in t) for i in sorted(set(map(len,t)))}
def counts(t):return np.bincount([x for y in t for x in y],minlength=N)
def perms(t,hard,g):
    c=counts(t)
    keys=np.broadcast_to(np.arange(N),(B+1,N)).copy()
    # low-frequency ranks tie-broken deterministically, groups of five
    ix=[int(i) for i in np.argsort(-c,kind='stable') if c[i]>0 and (not hard or not special(V[i]))]
    for block in ([ix] if not hard else [ix[j:j+5] for j in range(0,len(ix),5)]):
        keys[1:,block]=g.permuted(keys[1:,block],axis=1)
    return keys
def summary(a,m):
    hit=int(sum(a[1:]>=a[0]-1e-10))
    return dict(observed=float(a[0]),expected=float(np.mean(a[1:])),p95=float(np.quantile(a[1:],0.95)),atleast=hit,
            frac=(1+hit)/(B+1),bonferroni=min(1.,m*(1+hit)/(B+1)))
def hits(t,b,mode,g):
    vals=np.zeros(B+1,dtype='int64')
    keys=perms(t,mode=='hard',g)
    for L in sorted(set(map(len,t))):
        r=np.array([w for w in t if len(w)==L])
        ref=np.array([w for w in b if len(w)==L])
        if not len(ref):continue
        if mode!='position':a=keys[:,r]
        else:
            a=np.broadcast_to(r,(B+1,*r.shape)).copy()
            a[1:]=g.permuted(a[1:],axis=1)
        powers=N**np.arange(L)
        hh=np.where(np.isin(a@powers,ref@powers),a@powers,-1)
        hh.sort(axis=1)
        vals+=((hh[:,0]>=0).astype('int64')+np.sum(hh[:,1:]!=hh[:,:-1],1))
    return summary(vals,12)
def overlap():
    o={}
    for i,(k,t) in enumerate([('all',A),('remove_named',[x for x in A if render(x) not in known])]):
        t=[w for w in t if len(w)>=3]
        for j,(s,b) in enumerate([('KN',K),('PY',P)]):
            z=dict(n=len(t),other=sum(len(w)>=3 for w in b),types=sorted(render(y) for y in set(t)&set(b)))
            for m,label in enumerate(['free','hard','position']):
                z[label]=hits(t,b,label,rng(1,i,j,m))
            o[k+'_'+s]=z
    return o
def events(t):
    # Position index 0 initial, 1 interior, 2 terminal. N denotes the start history.
    return np.array([(0 if j==0 else 2 if j==len(w)-1 else 1,N if j==0 else w[j-1],v)
                     for w in t for j,v in enumerate(w)],int).T
def model(t):
    p,x,y=events(t)
    u=np.zeros((3,N+1,N))
    np.add.at(u,(p,x,y),1)
    marginal=u.sum(axis=1)+0.5
    marginal/=marginal.sum(axis=1,keepdims=True)
    return (u+10*marginal[:,None,:])/(u.sum(axis=2,keepdims=True)+10)
def pred(t,source,sid):
    source_prob=model(source)
    perm=rng(2,sid).permutation(len(t))%folds
    f=np.vstack([np.arange(N+1),np.arange(N+1)])
    ev=[];pr=[]; ff=[]
    for f in range(folds):
        train=[x for i,x in enumerate(t) if perm[i]!=f]
        test=[x for i,x in enumerate(t) if perm[i]==f]
        p,x,y=events(test)
        ev.append(np.stack([p,x,y]))
        pr.append(model(train)[p,x,y]);ff.extend([f]*len(p))
    p,x,y=np.concatenate(ev,axis=1)
    pr=np.hstack(pr);ff=np.array(ff)
    local=-np.log2(pr)
    o={'n_types':len(t),'n_signs':len(y),'lengths':hist(t),'target_bits':local.mean()}
    for j,k in enumerate(['free','hard']):
        keys=perms(t,k=='hard',rng(3,sid,j))
        keys=np.pad(keys,((0,0),(0,1)),constant_values=N)
        score=source_prob[p,keys[:,x],keys[:,y]]
        blend=-np.log2(0.75*pr[None,:]+0.25*score)
        gain=local[None,:]-blend
        o[k]=summary(gain.mean(axis=1),12)
        if not j:
            o.update(blend_bits=blend[0].mean(),foreign_bits=-np.log2(score[0]).mean(),
                     total_gain=gain[0].sum(),folds_gain=[gain[0,ff==f].mean() for f in range(folds)])
    return o
def profile(t):
    p,x,y=events(t)
    a=np.full((N,3),0.5)
    np.add.at(a,(y,p),1)
    return a/a.sum(axis=1,keepdims=True)
def decode(t,source,sid):
    # t is an anonymous recoding. Only evaluation below receives the true key.
    key=rng(4,sid).permutation(N)
    recoded=[tuple(key[s] for s in x) for x in t]
    # scramble order too, so no signal from lexical sorting can leak into fitting
    rng(5,sid).shuffle(recoded)
    eligible=np.nonzero(counts(recoded)>=5)[0]
    a=profile(recoded)[eligible];b=profile(source)
    cost=-(np.sqrt(a)@np.sqrt(b.T))
    sel,assigned=linear_sum_assignment(cost)
    original=np.argsort(key)[eligible[sel]]
    ranks=[1+int(sum(row<row[q]-1e-10)) for row,q in zip(cost[sel],original)]
    exact=int(sum(original==assigned))
    # conditional swap diagnostic with all other labels supplied
    u=np.log2(model(source));p,x,y=events(t)
    pair=[]
    for i,j in itertools.combinations(sorted(original),2):
        k=np.arange(N+1);k[i],k[j]=j,i
        pair.append((V[i],V[j],float(np.sum(u[p,x,y]-u[p,k[x],k[y]]))))
    z=sum(v>1e-10 for i,j,v in pair);tie=sum(abs(v)<=1e-10 for i,j,v in pair)
    return {'eligible':len(original),'expected_random':len(original)/N,'exact':exact,
            'median_best_rank':float(np.median(ranks)),'correct':[V[i] for i,j in zip(original,assigned) if i==j],
            'assignment':{V[i]:V[j] for i,j in zip(original,assigned)},
            'binary':{'pairs':len(pair),'win':z,'tie':tie,'rate':(z+0.5*tie)/len(pair),
             'worst':[e for e in sorted(pair,key=lambda a:a[2])[:5]]}}
def paired(i,mode):
    source=P
    a=A;k=K
    if mode!='all':
        a=[w for w in a if w not in set(P)]
        k=[w for w in k if w not in set(P)]
    if mode=='ordinary':
        def keep(l):return [w for w in l if not any(special(V[s]) for s in w)]
        a=keep(a);k=keep(k);source=keep(P)
    g=rng(6,i);a1=[];k1=[]
    for n in sorted(set(map(len,a))):
        aa=[w for w in a if len(w)==n]
        kk=[w for w in k if len(w)==n]
        minimum=min(len(aa),len(kk))
        g.shuffle(aa);g.shuffle(kk)
        a1+=aa[:minimum];k1+=kk[:minimum]
    out={'pylos_train':len(source)}
    for j,(s,seq) in enumerate([('A',a1),('KN',k1)]):
        out[s]=pred(seq,source,2*i+j)
        out[s]['recovery']=decode(seq,source,2*i+j)
        out[s]['sample']=[render(w) for w in seq]
    return out
def go():
    result={'B':B,'seed':seed,'index_hash':hashlib.sha256((ROOT/'index.json').read_bytes()).hexdigest(),
            'overlap':overlap(),'transfer':{k:paired(i,k) for i,k in enumerate(['all','novel','ordinary'])}}
    (ROOT/'result.json').write_text(json.dumps(result,indent=2)+'\n')
    for k,row in result['overlap'].items():
        print(k,row['n'],row['other'],row['types'])
        print('  ',[(l,round(row[l]['expected'],3),row[l]['frac'],row[l]['bonferroni']) for l in ['free','hard','position']])
    for k,rows in result['transfer'].items():
        for name in ['A','KN']:
            row=rows[name];a=row['recovery']
            print(k,name,row['n_types'],row['n_signs'],round(row['target_bits'],4),round(row['blend_bits'],4),round(row['total_gain'],3))
            print('  ',[(l,round(row[l]['expected'],3),round(row[l]['observed'],3),row[l]['frac'],row[l]['bonferroni']) for l in ['free','hard']])
            print('  ',a['eligible'],a['exact'],a['correct'],a['binary']['win'],a['binary']['pairs'],a['binary']['rate'])
if __name__=='__main__':go()
