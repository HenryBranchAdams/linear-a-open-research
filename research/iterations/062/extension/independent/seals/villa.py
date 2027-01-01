"""Do the Villa rooms and exact commodity pairs support one receipt cycle?"""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations,product
from unicodedata import name

from kh import R
from paseja import SUITE,SIG,MON,HANDS,write
from stampcheck import Tests,replay

# Offset, sign identity and attached graphic count. The HT 14 ledger flags the
# older catalogue 47 that GORILA V corrects to 45.
ROWS={
    'HT14':[(4,'AB120','30'),(7,'A622','3'),(10,'A608','3'),(13,'A304','9'),(16,'AB122','13'),
            (20,'AB120','45'),(23,'A622','5'),(26,'A608','4'),(29,'A304','6'),(32,'AB122','14')],
    'HT18':[(1,'A578','20'),(4,'A618','2'),(7,'A304','3'),(11,'AB120','10'),(14,'AB030','10')],
    'HT21':[(4,'AB120','161'),(7,'A610','11'),(10,'A613','3 T'),(14,'A304','7 T'),(18,'AB122','1 E')],
    'HT50a':[(4,'AB120',']E'),(8,'A618','E'),(11,'A622',']J'),(15,'A613','J'),
             (18,'A304','1 J['),(22,'AB122','3'),(25,'A587','EF')],
    'HT50b':[(4,'A618','?'),(8,'A608','1[')]}
FRACTIONS={'𐝃':'E','𐝄':'F','𐝆':'J','𐝕':'T'}
GAP=chr(0x1076b)


def audit(out):
    rows=[]
    contexts=[]
    for k,entries in ROWS.items():
        ts=R[k]['tokens']
        for i,sign,q in entries:
            original=ts[i][1]
            code=name(original.strip(GAP)).split()[-1]
            assert code==sign,(k,i,code)
            j=i+1
            while ts[j][3]=='delimiter':
                j+=1
            t=ts[j]
            if q=='?':
                assert t[1]==GAP
            elif q[0].isdigit():
                n=q.split()[0].strip('[')
                assert n==t[2]
                if len(q.split())>1:
                    assert FRACTIONS[ts[j+1][1].strip(GAP)]==q.split()[1].strip('[')
            else:
                assert ''.join(FRACTIONS[c] for c in t[1].strip(GAP))==q.lstrip(']')
            rows.append([k,i,sign,q,'72?' if k.startswith('HT50') else '59?',
                         '47 in I' if k=='HT14' and i==20 else ''])
    write(out,'items','face x sign count area caveat',rows)
    target=set(z[1] for z in ROWS['HT50a'])
    for k,start,end in [('HT14',0,5),('HT14',5,10),('HT18',0,3),('HT18',3,5),('HT21',0,5)]:
        signs=[z[1] for z in ROWS[k][start:end]]
        contexts.append([k,start,' '.join(signs),' '.join(t for t in signs if t in target)])
    write(out,'overlap','face start_row sequence common_with_50a',contexts)


def rooms(out):
    # E and M are complete editions. Do not move the classification of
    # individual objects between groups to improve agreement.
    pairs=[(1,2),(4,5),(7,8)]
    all_splits=[set(c) for c in combinations(range(1,13),5)]
    block=lambda c:Counter(HANDS[i-1].rstrip('?') for i in c)
    grouped=[g for g in all_splits if block(g)==block(SUITE)]
    summary=[]
    small=[]
    for key,raw in [('catalogue',SIG[:12]),('table',MON[:12])]:
        def score(g):
            n=sum(raw[i-1] for i in g)
            labels=[(1,2),(4,5),(7,8),(11,12)]
            cuts=[(a,b) if a in g else (b,a) for a,b in labels if (a in g)!=(b in g)]
            low=sum(raw[a-1]<raw[b-1] for a,b in cuts)
            high=sum(raw[a-1]>raw[b-1] for a,b in cuts)
            return n,sum(raw)-n,len(cuts),low,high
        x,y,cuts,lo,hi=score(SUITE)
        for strata,splits in [('all',all_splits),('hand',grouped)]:
            counts=[score(g) for g in splits]
            conditioning=[z for z in counts if z[2]==3]
            summary.append([key,strata,x,y,F(x,5),F(y,7),len(splits),
                            sum(z[0]<=x for z in counts),sum(z[0]>=x for z in counts),
                            len(conditioning),lo,hi,
                            sum(z[3]==3 for z in conditioning),
                            sum(z[4]==3 for z in conditioning)])
        for a,b in pairs:
            i,j=(a,b) if a in SUITE else (b,a)
            assert i in SUITE and j not in SUITE
            small.append([key,3000+i,3000+j,raw[i-1],raw[j-1],F(raw[j-1],raw[i-1])])
    write(out,'splits','edition strata suite5 pool7 mean5 mean7 N le ge cuts3 low high all_low all_high',summary)
    write(out,'paired','edition suite pool n_suite n_pool pool_over_suite',small)


def proportion(out):
    # Independent finite audit. Counts below describe sensitivity grid
    # points. The exact rational threshold is checked by SMT separately.
    points=[]
    for j,t,e in product((F(i,12) for i in range(1,12)),repeat=3):
        ratio=j/(3+t)
        m=(7+t)*ratio
        assert (m>=1+j)==(4*j>=3+t)
        assert (m==1+j)==(4*j==3+t)
        if t>=j:
            assert m<1+j
        assert ((1+j)/3==e/2)==(2*(1+j)==3*e)
        if (m==1+j and e==F(1,4)) or (t==j+e and j==F(1,2)):
            points.append([j,t,e,ratio,m,1+j])
    # Independent positive comparator recovered from two other entries.
    j,t=F(7,8),F(1,2)
    assert j/(3+t)==(1+j)/(7+t)==F(1,4)
    assert F(1,2)/3==F(3,2)/9!=F(3,13)
    write(out,'ratios','J T E scale_21_50 predicted304 lower304',points)


def models(s):
    frac={v+'_proper':f'(and (> {v} 0) (< {v} 1))' for v in ('T','J','E')}
    # The observed HT 21 first oil is 11, the other 3+T. Their sum is <15.
    obs=frac|{'grain':'(= G 161)','first':'(= A 11)','second':'(= B (+ 3 T))'}
    s.check('HT21',obs)
    for tag,x in [('first','A'),('second','B'),('pooled','(+ A B)')]:
        s.pair('oil_tenth_'+tag,obs,f'(= G (* 10 {x}))',False,True)
    # Let C be the minimum target count for *304, 1+J. An exact
    # proportional transfer using A613 forces scale J/(3+T) and hence
    # m=J*(7+T)/(3+T). Test m>=C by cancelling J*T.
    s.check('HT21_to_50',frac)
    s.pair('HT21_to_50_exact',frac,'(= (* 4 J) (+ 3 T))')
    s.pair('HT21_to_50_lower',frac,'(>= (* 4 J) (+ 3 T))')
    weak=frac|{'JE_not_smaller':'(>= T J)'}
    s.check('JE_order',weak)
    s.pair('JE_link',weak,'(>= (* 4 J) (+ 3 T))',False,True)
    s.pair('half_link',frac|{'half':'(= J (/ 1 2))'},'(>= (* 4 J) (+ 3 T))',False,True)
    # A further monotonicity check uses the marked AB122 labels. Any
    # positive proportional map preserves this ordering.
    olive=frac|{'source_oil':'(= A (+ 3 T))','source_olive':'(= B (+ 1 E))',
                'target_oil':'(= U J)','target_olive':'(= V 3)'}
    s.check('olive_21',olive)
    s.pair('olive_21_order',olive,'(=> (> A B) (> U V))',False,True)
    # HT 18 A618 2 and *304 3, compared to E and >=1+J.
    s.pair('HT18_to_50_lower',frac,'(>= (* 3 E) (* 2 (+ 1 J)))')
    bounded=frac|{'moderate_J':'(>= J (/ 1 4))','joint':'(<= (+ E J) 1)'}
    s.check('HT18_moderate',bounded)
    s.pair('HT18_moderate_link',bounded,'(>= (* 3 E) (* 2 (+ 1 J)))',False,True)
    # HT 14 A622 amount on 50a is itself broken. The J-only condition
    # makes the attractive first combination exact, but misses olives.
    for label,x,y,z in [('first',3,9,13),('second',5,6,14)]:
        premise=frac|{'scale':'(> K 0)','no_missing_units':f'(= (* {x} K) J)'}
        lower=premise|{'target_at_least':f'(>= (* {y} K) (+ 1 J))'}
        s.check('HT14_'+label,premise)
        s.pair('HT14_'+label+'_two',premise,f'(= (* {y} K) (+ 1 J))',label=='first',True)
        if label=='first':
            exact=premise|{'same_304':f'(= (* {y} K) (+ 1 J))'}
            s.check('HT14_exact',exact)
            s.pair('HT14_half',exact,'(= J (/ 1 2))',True,False)
            s.pair('HT14_olive',exact,f'(= (* {z} K) 3)',False,True)
            s.pair('HT14_lost304',lower,f'(= (* {z} K) 3)')
            proper_tail=lower|{'one_whole_with_proper_tail':f'(< (* {y} K) 2)'}
            s.check('HT14_regular',proper_tail)
            s.pair('HT14_regular_olive',proper_tail,f'(= (* {z} K) 3)',False,True)
    # Different aggregate and mean orders. A stamp-model may be weakened
    # by the J on Wc 3001. It cannot repair the TA/WA disagreement.
    for key,pa,ta,wa in [('catalogue',2,4,2),('table',3,5,4)]:
        pair={'scale_positive':'(> K 0)','PA':f'(= (* {pa} K) 3)',
              'TA':f'(= (* 2 K) {ta})','WA':f'(= (* {wa} K) 3)'}
        s.check('paired_'+key,pair,False)
        s.check('other_pairs_'+key,{k:v for k,v in pair.items() if k!='PA'},False)
    # Direction changes only the latent history. The same marks, object
    # placements and positive certified quantities can accompany either
    # chronological assignment of whose storage account is represented.
    custody=frac|{'villa_room59_21':'(= P 59)','villa_room72_50':'(= R 72)',
                  'heading_21':'(= X (+ 3 T))','heading_50':'(= Y J)',
                  'flow':'(or (= D 1) (= D 0))','start_59':'(= A 8)','start_72':'(= B 8)',
                  'end_59':'(= U (+ A (ite (= D 1) (- X Y) (- Y X))))',
                  'end_72':'(= V (+ B (ite (= D 1) Y (- Y))))',
                  'viable':'(and (>= U 0) (>= V 0))'}
    s.check('rooms',custody)
    s.pair('villa_receives',custody,'(= D 1)')
    s.pair('sealed_72_gain',custody|{'new_observation':'(> V B)'},'(= D 1)',True,False)


def run(out):
    s=Tests(out,'G A B T J E K P R D X Y U V')
    audit(out)
    rooms(out)
    proportion(out)
    models(s)
    s.save()


if __name__=='__main__':
    replay('villa',run)
