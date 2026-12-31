"""Independent Greek target and changed source diagnostic. Read RECHECK_DESIGN.md."""
import sys,json,itertools
import numpy as np
import test as t, extract as ex, sensitivity as s
def other(db=None):
    if db:
        ds=ex.read(db,'eab9ccdfc4324b62f015bccd5e3f917f256cab8c058840842127eadecfbca2d2')
        dd={}
        for d in ds['documents']:
            if d['support']!='tablet' or d['site'] in ('Knossos','Pylos','Khania'):continue
            for i,l in enumerate(d['content'].splitlines(),1):
                for w in l.split():
                    if ex.word(w):dd.setdefault(w,[]).append([d['id'],d['heading_short'],i,d['site']])
        (t.ROOT/'other.json').write_text(json.dumps(dd,ensure_ascii=False,sort_keys=True)+'\n')
    return t.convert(json.loads((t.ROOT/'other.json').read_text()))
def delta(z,source):
    x,y,w=t.events(z);u=np.log2(t.model(source));pairs=[]
    for a,b in itertools.combinations(np.nonzero(t.counts(z)>=5)[0],2):
        k=np.arange(t.N+1);k[a],k[b]=b,a
        pairs.append(float(np.sum(u[x,y,w]-u[x,k[y],k[w]])))
    return {'n':len(pairs),'wins':sum(v>1e-10 for v in pairs),
             'positive_margin':sum(v for v in pairs if v>0),'negative_margin':sum(v for v in pairs if v<0)}
def check(z,src,sid):
    fm=t.rng(2,sid).permutation(len(z))%t.folds
    pr=[];ev=[]
    for f in range(t.folds):
        train=[x for i,x in enumerate(z) if fm[i]!=f]
        test=[x for i,x in enumerate(z) if fm[i]==f]
        p,x,y=t.events(test)
        ev.append(np.stack([p,x,y]))
        pr.append(t.model(train)[p,x,y])
    p,x,y=np.concatenate(ev,axis=1);pr=np.hstack(pr)
    keys=t.perms(z,True,t.rng(3,sid,1))
    kk=np.pad(keys,((0,0),(0,1)),constant_values=t.N)
    sc=t.model(src)[p,kk[:,x],kk[:,y]]
    perf=(np.log2(.75*pr[None,:]+.25*sc)-np.log2(pr)[None,:]).mean(axis=1)
    binary=s.swap(z,src,keys)
    out={}
    for k,v in [('gain',perf),('pair',binary)]:
        out[k]=t.summary(v,8);out[k]['charge34']=min(1.,out[k]['frac']*34)
    out['swap_margins']=delta(z,src)
    return out
def run(db=None):
    o=other(db)
    source=set(t.P+t.K)
    a=[w for w in t.A if w not in source]
    m=[w for w in o if w not in source]
    g=t.rng(91);u=[];v=[]
    for L in sorted(set(map(len,a))):
        aa=[w for w in a if len(w)==L];mm=[w for w in m if len(w)==L]
        n=min(len(aa),len(mm));g.shuffle(aa);g.shuffle(mm)
        u+=aa[:n];v+=mm[:n]
    assert t.hist(u)==t.hist(v)
    print(len(o),len(a),len(m),len(u),t.hist(u),sum(map(len,u)))
    t.B=999
    out={'other_hist':t.hist(o),'other_novel_hist':t.hist(m),'matched_hist':t.hist(u),'sample':{},'results':{}}
    for j,(tar,z) in enumerate([('A',u),('other',v)]):
        out['sample'][tar]=[t.render(w) for w in z]
        for sr,b in [('PY',t.P),('KN',t.K)]:
            result=check(z,b,91+j)
            out['results'][tar+'_'+sr]=result
            print(tar,sr,result)
    (t.ROOT/'recheck.json').write_text(json.dumps(out,indent=2)+'\n')
if __name__=='__main__':run(sys.argv[1] if len(sys.argv)>1 else None)
