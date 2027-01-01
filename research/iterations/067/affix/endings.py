"""Type-level scan of overrepresented terminal pairs under a fixed final-sign shuffle."""
from collections import defaultdict, Counter
from fractions import Fraction as Q
from screen import tokens,distribution,SE
import json
ZA='𐘍'
TARGET=ZA+SE


def rows_for(table,site,minlen):
    return [r for r in table if not r['cut'] and len(r['word'])>=minlen and
            (not site or r['site']==site)]


def strata_for(table,site,minlen):
    strata=defaultdict(dict)
    for r in rows_for(table,site,minlen):
        strata[r['site'],len(r['word'])][r['word']]=r['id']
    return strata


def scan(table,site=None,minlen=3):
    strata=strata_for(table,site,minlen)
    endings=Counter(w[-2:] for v in strata.values() for w in v)
    triplets=Counter(w[-3:] for v in strata.values() for w in v if len(w)>=3)
    # Account for every eligible combination, even if never observed together.
    all_tests={x[-2]+y[-1] for v in strata.values() for x in v for y in v}
    result={}
    # A possible pair may be repeated by chance even if seen once or never.
    family_bound=Q(0)
    target=4
    for pair in sorted(all_tests):
        hist=Counter({0:Q(1)})
        expected=Q(0)
        cases=[]
        evidence=[]
        for (key,length),v in sorted(strata.items()):
            n=len(v)
            t=sum(w[-2]==pair[0] for w in v)
            k=sum(w[-1]==pair[1] for w in v)
            if not (k and t):
                continue
            hits=[v[w] for w in v if w.endswith(pair)]
            cases.append([key,length,n,t,k,len(hits)])
            evidence+=hits
            expected+=Q(t*k,n)
            n_hist=Counter()
            for i,p in hist.items():
                for a,q in distribution(n,t,k).items(): n_hist[i+a]+=p*q
            hist=n_hist
        assert sum(hist.values())==1 and sum(i*p for i,p in hist.items())==expected
        obs=endings[pair]
        family_bound+=sum(p for i,p in hist.items() if i>=target)
        if obs>=2 or pair==TARGET:
            result[pair]=dict(observed=obs,expected=str(expected),
                             p=str(sum(p for i,p in hist.items() if i>=obs)),
                             examples=evidence,strata=cases)
    assert sum(endings.values())==sum(map(len,strata.values()))
    return dict(types=sum(endings.values()),possible=len(all_tests),
                n_ending=len(endings),family_upper_4=str(min(1,family_bound)),
                ranked=dict(sorted(result.items(),key=lambda kv:(-kv[1]['observed'],kv[0]))),
                triples={p:count for p,count in sorted(triplets.items()) if count>=2})


def run():
    table=list(tokens())
    tablets=[r for r in table if r['support']=='Tablet']
    raw=[r for r in table if r['word'].endswith(ZA) or r['word'].endswith(TARGET)]
    return dict(raw=raw,all=scan(table),tabs=scan(tablets),zakros=scan(tablets,'Zakros'),
                long=scan(tablets,'Zakros',4),short=scan(tablets,'Zakros',2))


if __name__=='__main__':
    print(json.dumps(run(),ensure_ascii=False,separators=(',',':')))
