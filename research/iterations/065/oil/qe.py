"""Exact alternative alignments and repeated rates, no restored cells."""
import json
from collections import Counter
from fractions import Fraction as F
from itertools import product, permutations, combinations
from pathlib import Path
from incidence import HERE,R,scan,ratios,D


def positions(glyph):
    return {k:[i for i,w in enumerate(v['words']) if glyph in w]
            for k,v in R['d'].items() if any(glyph in w for w in v['words'])}


def assignments(names,values,keep_whole=False):
    full=tuple(i for i,v in enumerate(values) if isinstance(v,int))
    for p in sorted(set(permutations(values)),key=str):
        if keep_whole and tuple(i for i,v in enumerate(p) if isinstance(v,int))!=full:
            continue
        yield dict(zip(names,p,strict=True))


def relabel(whole=False):
    first=assignments(('U','KI','MI','TU'),(2,'J',1,'L'),whole)
    second=assignments(('U','MI','KI'),(8,8,2),whole)
    hits=[]
    for x,y in product(first,second):
        # X=5 has to match quantity 1. J and L are positive proper
        # fractions, neither can take this value.
        matches=sorted(t for t in ('U','KI','MI') if x[t]==1 and y[t]==8)
        hits.append((tuple(matches),x['MI']==1,y['MI']==8))
    return dict(assignments=len(hits),mi=sum('MI' in z for z,_,_ in hits),
                any=sum(bool(z) for z,_,_ in hits),
                given_first=sum(a and b for _,a,b in hits),
                first_matches=sum(a for _,a,b in hits))


def alignments():
    # Relabel second row keeping the first fixed, including exact
    # modifiers. Separate repeated values, statuses and carrier totals.
    def compare(a,b):
        out=Counter()
        for p in set(permutations(b)):
            out['n']+=1
            out['common_rate']+=int(len({F(y,x) for x,y in zip(a,p)})==1)
            out['same_delta']+=int(len({y-x for x,y in zip(a,p)})==1)
            out['a_upper']+=int(all(x>=y for x,y in zip(a,p)))
            out['b_upper']+=int(all(x<=y for x,y in zip(a,p)))
        return out
    return dict(sara=compare([1,2,3],[5,2,4]),face=compare([14,2,9],[8,8,13]),
                face_strict_grain=compare([14,2,9,5],[8,8,13,20]),
                exclude_last=compare([4,2,9],[8,8,13]),
                keep_14_order=compare([30,3,3,9,13],[45,5,4,6,14]))


def incidence_checks():
    me=positions('𐜗')
    qe=positions('𐛱')
    assert sorted(qe)==['HT101','HT18','HT28a','HT36','HT99a']
    assert sorted(me.keys() & qe.keys())==['HT101','HT28a']
    assert [k for k in me if not k.startswith('HT')]==['TY3a','TY3b']
    byface={k:scan(k) for k in D}
    pair_rates={k:v for k,v in ratios(byface).items() if len(v)>1}
    assert set(pair_rates)=={'GRA+QE/OLE+MI=5','GRA/*304=1','GRA/NI=1','GRA/NI=10'}
    anchors=[]
    for k in qe:
        for b in byface[k]:
            if b[0][1]!='GRA+QE':continue
            g=b[0][2]
            oils={v[1][4:]:v[3] or v[2] for v in b if v[1].startswith('OLE+')}
            hits=[name for name,n in oils.items() if isinstance(n,int) and 5*n==g]
            anchors.append(dict(key=k,grain=g,oil=oils,hits=hits))
    assert [(d['key'],d['hits']) for d in anchors]==[
        ('HT18',[]),('HT28a',['MI']),('HT101',['U','MI'])]
    return dict(A578=qe,A622=me,integer_repeated=pair_rates,anchors=anchors)


def lower_bounds():
    """G = 5 * (MI + DI), other variants allowed outside the pair.

    Rows are inspected whole entries. A negative shortfall refutes even a
    generous model with unrecorded nonnegative contributions. Omitted terms
    are not inserted into the inscription. See REPORT for competing readings.
    """
    rows=[
        ('14_1',30,3,3),('14_2',45,5,4),
        ('28a_ARUDARA',5,None,3),('28b_SARA',20,None,5),
        ('90_SARA',20,None,3),('90_SIRUMARITA',1,1,None),
        ('116a_PURA',40,None,5),('116a_SI_SE',16,5,None),
        ('116a_SI_SE_old6',16,6,None),('116a_PI',5,1,None)]
    records=[]
    for k,g,mi,di in rows:
        need=F(g,5)-sum(x for x in (mi,di) if x is not None)
        records.append(dict(row=k,G=g,MI=mi,DI=di,remainder=str(need),
                            unseen_nonnegative=need>=0,zero_missing=need==0))
    return records


def decision():
    # Before/after imbalance for the erased row. Match the observation
    # that A608 in the overwritten entry is qualified in GORILA.
    stages=[]
    for keep_last,erased,extra_wine,split_A568 in product((False,True),repeat=4):
        a=[4+10*keep_last,2,3+6*split_A568]
        b=[8+2*erased,8,7+6*(not erased)]
        # Sensitivity only. This is one admissible illustrative E.
        b[2]=F(b[2])+F(int(extra_wine),4)
        gap=[x-y for x,y in zip(a,b)]
        stages.append(dict(I_TA_JA=keep_last,replace_b4_with_DI_2=erased,
                           attach_E_quarter=extra_wine,A568_VIN_6=split_A568,
                           a=a,b=list(map(str,b)),a_covers=min(gap)>=0,
                           b_covers=max(gap)<=0))
    assert not any(x['a_covers'] for x in stages)
    assert not any(x['b_covers'] and x['I_TA_JA'] for x in stages)
    return stages


def run():
    return dict(census=incidence_checks(),all_oils=relabel(),
                keep_whole=relabel(True),reassign=alignments(),
                plain_grain=lower_bounds(),revisions=decision())


if __name__=='__main__':
    print(json.dumps(run(),ensure_ascii=False,indent=1))
