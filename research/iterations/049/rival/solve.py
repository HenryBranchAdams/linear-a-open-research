"""Exact arithmetic, retrospective model checks, local inputs only. No names inferred."""
from fractions import Fraction as Q
from pathlib import Path
from itertools import combinations, product
import json, hashlib,sys
HERE=Path(__file__).resolve().parent
# The C045 domain, fixed values (D varied), phrases and order including HT34 HK.
domain=list(map(Q,('5/6 2/3 1/3 1/5 1/6 3/20 1/7 1/9 1/10 1/12 1/15 1/16 '
 '1/20 1/24 1/30 1/32 1/36 1/40 1/48 1/50 1/60 1/64 1/70 1/72 1/80 1/84 '
 '1/90 1/96 1/108 1/100 1/120 1/160 1/200 1/240 1/300 1/320').split()))
fixed=dict(J=Q(1,2),E=Q(1,4),F=Q(1,8),B=Q(1,5),K=Q(1,10),L2=Q(1,20),
           L3=Q(1,30),L4=Q(1,40),L6=Q(1,60),A=Q(1,24))
phrases=[x.split() for x in 'J E,D D,B B,E F,K L2,E L2,J B,J E L2,J L2,A A,D D D D,E B,E L4,E L6,F K,J A,J E B,J F,J H,J K,L2 L4,H K'.split(',')]
def legal(h,d):
    v=fixed|dict(H=h,D=d)
    if len(set(v.values()))!=len(v):return False
    for p in phrases:
        total=sum(v[k] for k in p)
        if total>=1 or total in v.values():return False
        if any(v[s]<v[t] for s,t in zip(p,p[1:])):return False
    return True
def analyse():
    j=fixed['J'];e=fixed['E'];x=2*fixed['A']
    admissible=[h for h in domain if h<j and h+j<1 and h>j+3*e-1]
    assert admissible==[Q(1,3)]
    h=admissible[0]
    assert h+1==j+3*e+x
    ds=[d for d in domain if legal(h,d)]
    assert len(ds)==15 and Q(1,6) not in ds
    assert [a for a in domain if legal(a,Q(1,6))]==[Q(1,7),Q(1,9)]
    # Montecchi 2019, p.147. Resolve uncertain line .4 as 2 X and .5 as X with no further fraction.
    olive=[31,31+j,16,15]
    s=[8+e,8+e+j,4+x,4+e]
    k=[1+x,2+x,j+e,j+e]
    assert sum(s)==25+h and sum(olive)==93+j
    assert sum(k)==5+2*h-4*e
    base=[int(v) for v in s];f=[v-int(v) for v in s]
    full=sum(f)+sum(k)
    assert full==sum(base)/Q(4)==6
    gross=sum(k)+sum(s)
    after_pooling=gross-int(sum(s))
    rowwise=gross-sum(base)
    assert (gross,after_pooling,rowwise)==(30,5,6) and rowwise==full
    errors=[ki+fi-Q(bi,4) for ki,fi,bi in zip(k,f,base)]
    # Every subset is counted once. No selective supplementation in the uniform pool proposal.
    variants=[dict(rows=[i+1 for i,z in enumerate(choices) if z],
                   result=sum(k)+sum(fi*w for fi,w in zip(f,choices)))
              for choices in product([0,1],repeat=4)]
    # Reverse from GORILA I p.213. Enumerate all subsets of strictly positive integer components.
    # Positions 2 and 4 have identical integer value 1 but denote distinct registrations.
    rev=[11,1,4,1,10]
    reverse={str(t):[[i+1 for i,z in enumerate(bits) if z] for bits in product([0,1],repeat=5)
                   if sum(v*z for v,z in zip(rev,bits))==t] for t in [20,25]}
    # HT118, 15 is a lower reading only for the damaged footer.
    w118=[{'primary':sum([15,6,third,10]),'second_KI':sum([10,4,1]),
            'pool_quarter':Q(sum([15,6,third,10]),4)} for third in [4,5]]
    return dict(assumptions='Montecchi 2019 summary rows, empty lacuna after X, additive subunits, nominal whole base. X treated as AA. See REPORT.md.',
        domain=domain,H_domain_given_positive_X_and_JH=admissible,X=x,D_choices=ds,
        primary=s,olive=olive,secondary=k,total_primary=sum(s),total_olive=sum(olive),total_secondary=sum(k),
        base=base,remainders=f,gross=gross,after_pooling=after_pooling,rowwise=rowwise,quota_row_errors=errors,subset_sensitivity=variants,
        reverse_integer_parts=rev,reverse_scope_hits=reverse,HT118=w118)
def screen(root):
    def read(p,h):
        b=(root/p).read_bytes();assert hashlib.sha256(b).hexdigest()==h
        return json.loads(b)
    d=read('corpus/discovery_snapshot.json','9b293509ab0ff928564c924e41f2c7da97e024ff28ac9b196e25cec638a2629b')
    n=read('iterations/046/semantics/data/navarre_corpus_e4cb48b.json','1fc20814f4030f190704dff1d1ab81a25ee2d75dd1658657c8df56e6600524a8')
    rows=[(k,v['transliteratedWords']) for k,v in d.items() if k.startswith('HT') and v['support']=='Tablet']
    fracs=[k for k,w in rows if 'KU-RO' in w and any(0x10740<=ord(c)<=0x10755
           for el in d[k]['words'][:w.index('KU-RO')] for c in el)]
    return dict(n_faces=len(rows),fraction_before_first_KURO=fracs,dual=[k for k,w in rows if 'KU-RO' in w and ('KI' in w or 'KI-RO' in w)],
                secondary_after_total=[k for k,w in rows if 'KU-RO' in w and any(x in w[w.index('KU-RO')+1:] for x in ('KI','KI-RO'))],
                sign_308=[k for k,w in rows if '*308' in w],
                hand6=sorted(k for k,w in n.items() if k.startswith('HT ') and
                      (w.get('scribe')=='HT Scribe 6' or w.get('gorila_scribe')=='6 HT')))
if __name__=='__main__':
    o=analyse()
    (HERE/'result.json').write_text(json.dumps(o,default=str,indent=2)+'\n')
    if len(sys.argv)>1:
        d=screen(Path(sys.argv[1]))
        (HERE/'screen.json').write_text(json.dumps(d,indent=2)+'\n')
