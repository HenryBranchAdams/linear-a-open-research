"""Order-only reconstruction. Uses the same exploratory motif inventory as masked_study.py."""
from masked_study import TEXT,CODES,SCHEMA,matches,dump
from collections import defaultdict,Counter
from itertools import combinations,permutations
from math import factorial
def chunks():
    order=defaultdict(list)
    extra=defaultdict(list)
    for i,s in TEXT.items():
        x=matches(s).split()
        touched=set()
        for c,n in zip(CODES,[4,5,0,1,2]):
            for pat in SCHEMA[n]['groups']:
                p=pat.split(); k=len(p)
                for j in range(len(x)-k+1):
                    if x[j:j+k]==p:
                        order[i].append((j,c))
                        touched.update(range(j,j+k))
        for j in range(len(x)-2):
            w=x[j:j+3]
            if all(v.isdigit() for v in w) and not touched.intersection(range(j,j+3)):
                extra[' '.join(w)].append((i,j))
    accepted={w:v for w,v in extra.items() if len(set(i for i,j in v))>=3}
    # Explicit checks to detect corpus changes.
    # Keep exactly the two extension trigrams fixed in the first pass.
    dump('extension_support.json', {w:sorted(set(i for i,j in v)) for w,v in accepted.items()})
    for c,pat in [('C','60 58 33'),('D','43 32 08')]:
        for i,j in accepted[pat]:order[i].append((j,c))
    return {i:''.join(c for j,c in sorted(o)) for i,o in order.items()}
def order_score(chunks):
    scores={}
    for i,q in chunks.items():
        if len(q)<2:continue
        assert len(set(q))==len(q)
        # The unordered set is supplied. The order is hidden.
        targets=sorted(q)
        donors=[''.join(c for c in x if c in targets) for j,x in chunks.items() if i!=j]
        votes=Counter(p for d in donors for p in combinations(d,2))
        edges={(u,v) for u,v in votes if votes[u,v]>votes[v,u]}
        consistent=[''.join(p) for p in permutations(targets) if all(p.index(u)<p.index(v) for u,v in edges)]
        best=max(map(len,donors));closest=[d for d in donors if len(d)==best]
        nearest=sum(''.join(c for c in q if c in d)==d for d in closest)/len(closest)*factorial(best)/factorial(len(q))
        scores[i]=dict(order=q,covered=len(edges),pair_hits=sum(q.index(u)<q.index(v) for u,v in edges),out_of=len(q)*(len(q)-1)//2,
            predicted_orders=len(consistent),grammar_credit=(1/len(consistent) if q in consistent else 0),copy_credit=nearest)
    return dict(objects=scores,aggregate={key:sum(x[key] for x in scores.values()) for key in ['covered','pair_hits','out_of','grammar_credit','copy_credit']})
if __name__=='__main__':
    full=chunks()
    main={i:''.join(c for c in q if c in CODES) for i,q in full.items()}
    dump('order_results.json',{'base':order_score(main),'expanded':order_score(full)})
