"""Exact all-real solution counts for KH 7a assuming two discrete rates per person."""
from fractions import Fraction as F
from itertools import product
from collections import Counter
import json

J = F(1,2)
Ns = (18,28,38)
def solve(n,E):
    rows=[]
    t=1+J+E
    # d=K-l  and l=L2.
    c=10*t-(n-1)*J
    assert c!=0
    for p,r in product(range(11),range(n+1)):
        D=10*r-(n-1)*p
        if not D: continue
        d=c/D
        l=(J-p*d)/10
        K=l+d
        if not 0<l<K<E/2: continue
        for q in range(5):
            B=4*l+q*d
            if not 0<B<E: continue
            assert (p*K+(10-p)*l,q*K+(4-q)*l,r*K+(n-r)*l)==(J,B,t+l)
            rows.append((K,l,B,p,q,r))
    assert len(rows)==len({row[:3] for row in rows})
    return rows

def subset(rows,E,n_for_rows):
    def count(fn):
        return sum(bool(fn(*x)) for x in rows)
    def clashes(k,l,b,p,q,r):
        # Sensitivity only. Treat E/2 as a single sign value as well as a bound.
        names={'J':J,'E':E,'cap':E/2,'K':k,'L2':l,'B':b}
        compounds={'JE':J+E,'JEL2':J+E+l,'KL2':k+l,'JL2':J+l,
                   'JK':J+k,'JB':J+b,'EB':E+b,'JEB':J+E+b,'BB':2*b}
        singles=set(names.values())
        return len(singles)<len(names) or bool(singles.intersection(compounds.values()))
    pairs={x[:2] for x in rows}
    return {
     'distinct_triples':len(rows),'distinct_rate_pairs':len(pairs),
     'B_equals_K':count(lambda k,l,b,*_:b==k),
     'B_equals_cap':count(lambda k,l,b,*_:b==E/2),
     'B_equals_K_plus_L2':count(lambda k,l,b,*_:b==k+l),
     'pairwise_distinct_K_L2_B':count(lambda k,l,b,*_:k!=b),
     'no_local_single_collision_including_cap':count(lambda *x:not clashes(*x)),
     'both_rates_in_each_group':count(lambda k,l,b,p,q,r:0<p<10 and 0<q<4 and 0<r<n_for_rows),
     'small_group_only_lower_rate':count(lambda k,l,b,p,q,r:q==0),
     'B_1over5':count(lambda k,l,b,*_:b==F(1,5)),
     'B_1over6':count(lambda k,l,b,*_:b==F(1,6)),
     'all_reciprocal_integers':count(lambda k,l,b,*_:k.numerator==l.numerator==b.numerator==1),
     'Schrijver_three_fixed':count(lambda k,l,b,*_:(k,l,b)==(F(1,16),F(1,24),F(1,6))),
     'Corazza_three_fixed':count(lambda k,l,b,*_:(k,l,b)==(F(1,10),F(1,20),F(1,5)))}

def pack(E):
    sets={n:solve(n,E) for n in Ns}
    out={}
    for n,rows in sets.items():
        filters={'base':lambda k,l:True,'ratio_3_to_2':lambda k,l:2*k==3*l,
                 'L2_1over24':lambda k,l:l==F(1,24),'K_1over16':lambda k,l:k==F(1,16),
                 'ratio_and_L2':lambda k,l:2*k==3*l and l==F(1,24)}
        out[str(n)]={tag:subset([row for row in rows if pred(*row[:2])],E,n)
                     for tag,pred in filters.items()}
        out[str(n)]['all_rows_K_L2_B_p_q_r']=[[str(k),str(l),str(b),p,q,r] for k,l,b,p,q,r in rows]
    membership=Counter(x[:3] for rows in sets.values() for x in rows)
    out['union_size']=len(membership)
    out['among_n_counts']=dict(Counter(membership.values()))
    out['pairwise_intersections']={f'{m},{n}':len({x[:3] for x in sets[m]}&{x[:3] for x in sets[n]})
        for m,n in [(18,28),(18,38),(28,38)]}
    return out

if __name__=='__main__':
    result={str(E):pack(E) for E in [F(1,4),F(1,8)]}
    print(json.dumps(result,indent=1))
