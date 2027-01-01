"""Group-size consequences of HT 85a and the equal A574 postings on HT 102."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
import json

LEDGER=(12,12,6,24,5,3,4)
LABELS=('DA-RI-DA','PA₃-NI','U-*325-ZA','DA-SI-*118','KU-*79-NI','TE-KE','DA-RE')


def subsets(vals):
    for flags in product([0,1],repeat=len(vals)):
        yield tuple(f*v for f,v in zip(flags,vals))


def ordered(row):
    ids=[i for i,v in enumerate(row) if v]
    return len(ids)==ids[-1]-ids[0]+1


def changes(row):
    return sum(bool(a)!=bool(b) for a,b in zip(row,row[1:]))


def whole(vals):
    n=sum(vals)
    hit=[]
    for row in subsets(vals):
        if sum(row)*2!=n: continue
        hit.append((row,ordered(row),changes(row)))
    return dict(n=n,oriented=len(hit),interval=sum(h[1] for h in hit),prefix=sum(h[2]==1 for h in hit),
                min_changes=min((h[2] for h in hit),default=None),examples=hit[:8])


def balanced():
    # Integral shares per row, with people exchangeable inside a group.
    score={key:Counter() for key in ['any','P','P_D_separated','P_D_together']}
    best={}
    text={}
    for inc in product(*(range(x+1) for x in LEDGER[:-1])):
        last=33-sum(inc)
        if not 0<=last<=LEDGER[-1]:continue
        x=inc+(last,)
        z=[min(v,w-v) for v,w in zip(x,LEDGER)]
        cost=(sum(bool(e) for e in z),sum(z))
        for name,valid in dict(any=True,P=x[1]==12,
                       P_D_separated=(x[0],x[1])==(0,12),
                       P_D_together=(x[0],x[1])==(12,12)).items():
            if not valid:continue
            score[name][cost]+=1
            if name not in best or cost<best[name]:
                best[name]=cost
                text[name]=[]
            if cost==best[name]:text[name].append(x)
    return {k:dict(n=sum(v.values()),cost=best[k],solutions=text[k]) for k,v in score.items()}


def rates():
    # k = first panel including PA₃-NI. The second must have at least
    # one member. Its known 33 fixes the common rate 33/(66-k).
    out=[]
    for k in range(33,66):
        u=Q(33,66-k)
        x=k*u
        options=[v for v in subsets(LEDGER) if v[1] and sum(v)==k]
        out.append(dict(k=k,rate=str(u),first=str(x),extra=str(x-33),groups=options,
                        no_D=[v for v in options if not v[0]]))
    assert all(Q(r['first'])*66/(Q(r['first'])+33)==r['k'] for r in out)
    return out


def closure():
    # The first quantity X can have lost any amount, X >= 33.
    # Test 1060 or 1070 with up to one further proper fraction.
    out=[]
    for r in rates():
        x=Q(r['first'])
        for d,w in product(range(2),repeat=2):
            total=976+x+33+10*d+3+10*w+5
            if any(0<=total-y<1 for y in [1060,1070]):
                out.append(dict(k=r['k'],first=str(x),D=d,W=w,total=str(total)))
    return out


def run():
    w=whole(LEDGER)
    assert w['n']==66 and w['oriented']==4 and w['interval']==0 and w['prefix']==0
    assert all(bool(v[0])==bool(v[1])!=bool(v[3]) for v,_,_ in w['examples'])
    a=balanced()
    assert a['any']['n']==136612 and a['P_D_separated']['cost']==(1,3)
    r=rates()
    assert Q(r[1]['first'])==Q(561,16)
    assert [x['first'] for x in r if x['no_D']][0]=='198/5'
    c=closure()
    assert len(c)==3 and {x['k'] for x in c}=={33}
    return dict(labels=LABELS,rows=LEDGER,intact=w,splits=a,variable_amount=r,at_par=c)


if __name__=='__main__':
    print(json.dumps(run(),ensure_ascii=False,separators=(',',':')))
