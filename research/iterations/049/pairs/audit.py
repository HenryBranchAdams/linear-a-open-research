"""Retrospective audit of repeated tablet accounts. Python 3.10+, standard library.
python audit.py PATH_TO_Linear_A_Research_Current > results.json
Sign and reading choices are in NOTES.md. No corpus writes.
"""
import collections as co
from fractions import Fraction as F
import hashlib
import itertools as it
import json
from pathlib import Path
import random
import re
import sys

ROOT = Path(sys.argv[1])
SOURCES = ['corpus/discovery_snapshot.json', 'iterations/047/analysis/overlays/working_discovery_snapshot.json']
raw, working = (json.loads((ROOT/f).read_bytes()) for f in SOURCES)

def tablets(data):
    return {k:v['transliteratedWords'] for k,v in data.items()
            if v['support']=='Tablet' and not re.match(r'^(?:KH105|KNZg5[78])',k)}

x = tablets(working)
assert len(x)==434 and 'KH105' not in x
def site(k):
    return re.match('[A-Z]+',k)[0]

def obj(k):
    return re.sub(r'(?<=\d)[ab]$','',k)

# Exact adjacency, one complete unsigned integer followed by indexed end,
# newline, section rule or word divider. No dropping an unknown/fractional tail.
def cells(w):
    for i,v in enumerate(w[:-1]):
        if not re.fullmatch(r'[A-Za-z*][^ ]*',v) or v in ('KU-RO','PO-TO-KU-RO'): continue
        if not re.fullmatch(r'[0-9]+',w[i+1]): continue
        if i+2 < len(w) and w[i+2] not in ('\n','—','𐄁'): continue
        yield v, int(w[i+1])

def family(label):
    return 'OLIV' if label.startswith('*OLIV') else label.split('+')[0]

def multigroup(x, allow_dividers=False):
    out={}
    for k,ws in x.items():
        if k=='HT86b': continue  # erased
        w=[v for v in ws if not allow_dividers or v!='𐄁']
        rows=[(v,q) for v,q in cells(w) if '-' in v and '+' not in v and '[' not in v
              and v not in ('KI-RO','SA-RA₂')]
        counts=co.Counter(a for a,b in rows)
        out[k]={a:b for a,b in rows if counts[a]==1}
    return out

def roster(x,drop_dividers=False,reps=30000):
    # Indexed face is the search unit. No reassembly or broken-face repair.
    D=multigroup(x,drop_dividers)
    pairs=[]
    for i,j in it.combinations(D,2):
        if site(i)!=site(j) or obj(i)==obj(j): continue
        labels=sorted(set(D[i])&set(D[j]))
        if len(labels)>=2:
            pairs.append((i,j,labels))
    active=sorted({k for i,j,t in pairs for k in (i,j)})
    def match(a,b):
        # A single multiplicative constant, informative only when both vectors vary.
        return len(set(a))>1 and len(set(b))>1 and all(
            x*b[0]==y*a[0] for x,y in zip(a,b))
    def trials(d):
        for i,j,labels in pairs:
            a,b=[[d[k][l] for l in labels] for k in (i,j)]
            yield (i,j,labels,a,b,match(a,b))
    exact=list(trials(D))
    # Each draw permutes or rotates the full vector of eligible amounts within
    # each face, including non-shared labels. The set of shared labels is fixed.
    # The maximum is recomputed over the entire search. No pairwise independence.
    nulls={}
    for rule in ('shuffle','rotate'):
        rng=random.Random(4997)
        tails=co.Counter()
        for rep in range(reps):
            d={}
            for k in active:
                val=list(D[k].values())
                if rule=='shuffle': rng.shuffle(val)
                else:
                    cut=rng.randrange(len(val))
                    val=val[cut:]+val[:cut]
                d[k]=dict(zip(D[k],val))
            m=max((len(t) for i,j,t,a,b,ok in trials(d) if ok),default=0)
            tails[m]+=1
        nulls[rule]={'draws':reps,'maximum_nonconstant_proportional_overlap':dict(tails),
                     'at_least_two':reps-tails[0]}
    return dict(faces_in_search=len(D),overlap_table=exact,nulls=nulls)

def mask_search(x):
    """Only first two post-KU-RO family names feed discovery, all amounts and
    third family identity withheld. Output a candidate for every fitting source.
    Uses index order, not an inference of ancient summary boundaries.
    """
    heads=[]
    sources={k:tuple((family(v),q) for v,q in cells(w)) for k,w in x.items() if k!='HT86b'}
    keys=set(sources)
    pairs=[]
    for k,w in x.items():
        for i,v in enumerate(w):
            if v!='KU-RO': continue
            end=next((j for j in range(i+1,len(w)) if w[j] in ('—','PO-TO-KU-RO','KU-RO')),len(w))
            post=[(family(l),q) for l,q in cells(w[i+1:end])]
            if len(post)<3: continue
            # A third integer is structurally present. Mask its identity and all
            # numerical values in both candidate selection and family prediction.
            visible=[l for l,q in post[:2]]
            heads.append((k,i,post))
            if len(set(visible))!=2: continue
            for src in sorted(keys):
                if site(k)!=site(src): continue
                data=sources[src] if k!=src else tuple((family(l),q) for l,q in cells(w[:i]))
                numbers=co.Counter(l for l,q in data)
                if not set(visible)<=numbers.keys(): continue
                # Unique most frequent remaining family, ties produce no prediction.
                remaining=sorted([(n,l) for l,n in numbers.items() if l not in visible],reverse=True)
                pred=remaining[0][1] if remaining and (len(remaining)==1 or remaining[0][0]>remaining[1][0]) else None
                sums={l:sum(q for g,q in data if g==l) for l in sorted(numbers)}
                pairs.append(dict(source=src,head=k,visible=visible,predict=pred,
                                  forecast=sums.get(pred),actual=post[2],sums=sums,
                                  predictions_for_first_two=[sums[l] for l in visible],
                                  actual_first_two=[q for l,q in post[:2]]))
    return dict(windows=heads,opportunities=pairs)

def anchor_compatible(r):
    # Source qualification applies only to HT116b first (100[).
    a,b=r['predictions_for_first_two']
    x,y=r['actual_first_two']
    return (a>=x if r['head']=='HT116b' else a==x) and b==y

def trial(r):
    return anchor_compatible(r) and r['predict']==r['actual'][0] and abs(r['forecast']-r['actual'][1])<=1

def summary_nulls(found):
    # Anchor 1 quantities and all labels remain fixed. Shuffle other values.
    # Every source but HT116a fails anchor 1 or cannot reach anchor 2.
    possible=[]
    for r in found['opportunities']:
        a,b=r['predictions_for_first_two']
        u,v=r['actual_first_two']
        if (a>=u if r['head']=='HT116b' else a==u):
            if len(r["sums"])==2 and b!=v: continue
            if sum(r["sums"].values())-a<v: continue
            possible.append(r)
    assert [r['source'] for r in possible]==['HT116a']
    row=possible[0]
    assert row['predict']=='OLE' and row['actual']==('OLE',17)
    # In the only viable source the nine non-GRA cells have family sequence
    # O O O L O O L A A (O=A302, L=olive, A=A304). Shuffle across all or
    # within each GRA-defined registration, preserving all non-GRA quantities.
    non=[q for g,q in cells(x['HT116a']) if family(g)!='GRA']
    assert non==[5,1,6,3,5,1,2,12,3]
    others=[r for r in found['opportunities'] if r is not row]
    assert not any(trial(r) for r in others)
    def count(perm):
        counts=co.Counter({'opportunities':0,'first_two_fit':0,'hit':0,'exact':0})
        for q in perm:
            row2=dict(row,predictions_for_first_two=[109,sum(q[7:9])],forecast=sum(q[t] for t in (0,1,2,4,5)))
            counts['opportunities']+=1
            counts['first_two_fit']+=int(anchor_compatible(row2))
            counts['hit']+=int(trial(row2))
            counts['exact']+=int(trial(row2) and row2['forecast']==row['actual'][1])
        return dict(counts)
    # Indexed permutations, including repeated values with equal multiplicity.
    return {'shuffle_non_GRA':count(it.permutations(non)),
            'within_registration':count(non[:1]+list(j)+list(k)+non[7:]
                 for j,k in it.product(it.permutations(non[1:4]),it.permutations(non[4:7])))}

def powerset(s):
    return [list(a) for n in range(len(s)+1) for a in it.combinations(s,n)]

def ht116():
    assert list(cells(x['HT116a']))==[
        ('GRA',16),('GRA',40),('OLE+DI',5),('GRA',16),('OLE+KI',1),
        ('OLE+MI',6),('OLIV',3),('GRA',5),('OLE',5),('OLE+MI',1),
        ('*OLIV+TU',2),('GRA',12),('*304',12),('GRA',20),('*304',3)]
    assert list(cells(x['HT116b']))==[('GRA',100),('*304',15),('OLE',17)]
    # Editorial row order, not physical line numbers.
    grain=(16,40,16,5,12,20)
    aa=(0,0,0,0,12,3)
    cases=[]
    for z in (5,6):
        amounts=[5,1,z,5,1]
        rows=(0,5,1+z,6,0,0)
        rr=tuple(range(1,7))
        def sums(rowids):
            return tuple(sum(vector[j-1] for j in rowids) for vector in (grain,rows,aa))
        for tol in (0,1):
            ok=[s for s in powerset(list(range(5))) if abs(sum(amounts[i] for i in s)-17)<=tol]
            oil=[s for s in powerset(rr) if abs(sums(s)[1]-17)<=tol]
            grain_only=[s for s in powerset(rr) if sums(s)[0]>=100]
            assert grain_only==[[1,2,3,5,6],list(rr)]
            assert {sums(s)[2] for s in grain_only}=={15} # *304 hidden
            joint=[s for s in oil if sums(s)[0]>=100] # still hidden
            assert {sums(s)[0] for s in grain_only}=={104,109}
            assert all(set((2,3,4))<=set(s) for s in oil)
            assert joint==([list(rr)] if z==5 or tol==1 else [])
            cases.append(dict(a3=z,tolerance=tol,
                          compatible_cell_ids_one_based=[[i+1 for i in s] for s in ok],
                          compatible_joint_rows=joint, implied_sums=[sums(s) for s in joint],
                          grain_only_rows=grain_only,grain_only_predicts_A304=[sums(s)[2] for s in grain_only]))
    # All same-class subtype policies. D/K/M = *608/*618/*622,
    # X is a fourth class. X->M is a stress test, not a proposed reading.
    mult=[]
    for z,h in it.product((5,6),'KDXM'):
        labels=['D','K','M',h,'M']
        Q=[5,1,z,5,1]
        weights={k:sum(q for l,q in zip(labels,Q) if l==k) for k in sorted(set(labels))}
        full=sum(Q)
        # The maximum with a specified proper submultiple is attained at 1/2
        # for that class, 1 elsewhere, all entries included.
        caps={k:str(F(full)-F(w,2)) for k,w in weights.items()}
        assert all(F(c)<16 for k,c in caps.items() if k!='K' or h=='K')
        # Only a singleton KI could shrink. In the 6 branch, with all entries
        # included this gives 17+1/n >17 for every finite n. In the 5 branch
        # it gives 16+1/n <17 for n>1.
        if h!='K': assert weights['K']==1 and full-1==11+z
        include=[s for s in powerset(weights) if sum(weights[l] for l in s)==17]
        witnesses=[]
        for factors in it.product((F(1,2),F(1),F(2)),repeat=len(weights)):
            if sum(w*t for w,t in zip(weights.values(),factors))==17:
                witnesses.append(dict(zip(weights,map(str,factors))))
        mult.append(dict(a3=z,a5=h,weights=weights,proper_submultiple_ceiling=caps,
                         exact_equal_rate_whole_subtype_sets=include,half_full_double_solutions=witnesses))
    assert 5*2+6+6*F(1,6)==17
    assert 5+6+7*F(6,7)==17
    return dict(joint_cases=cases,subtype_cases=mult,
                stress='5*2+6+6/6 = 17 and 5+6+7*(6/7) = 17',
                HT102_control=dict(other_max=976+28,AB120plusPA_max_exclusive=67,
                  half_rate_max_exclusive='1037.5', rate_lower_exclusive_assuming_1059=str(F(1059-1004,67))))

out=dict(inputs={f:hashlib.sha256((ROOT/f).read_bytes()).hexdigest() for f in SOURCES},
         tablet_rows=len(x),differences=[k for k in x if raw[k]!=working[k]],
         math=ht116(),masked=mask_search(x),
         rosters=roster(x),drop_dividers=roster(x,True))
out['nulls']=summary_nulls(out['masked'])
assert out['masked']==mask_search(tablets(raw))
assert multigroup(x)==multigroup(tablets(raw))
assert multigroup(x,True)==multigroup(tablets(raw),True)
print(json.dumps(out,ensure_ascii=False,indent=2))
