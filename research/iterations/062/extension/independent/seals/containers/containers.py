"""Compare pre-firing marks, paired processes, number readings and bounded volumes."""
from fractions import Fraction as F
from itertools import product, combinations
from pathlib import Path
import re
import sys

sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from kh import R
from stampcheck import Tests,replay
from paseja import write

# Nominal litres from Christakis 2010, 51–52. Only ZA's relative range
# is published (Stronk, as cited in Nestor 1978, pp.1225–26).
KN,ZA,MED=34,556,516
ZLO,ZHI=ZA*F(89,100),ZA*F(111,100)
# Deliberately widen the rounded KN point estimate, without claiming
# the experiment's interval is an archaeological measurement.
KLO,KHI=17,68
WINE='𐙍'


def term(q):
    q=F(q)
    return str(q) if q.denominator==1 else f'(/ {q.numerator} {q.denominator})'


def interval(v,lo,hi):
    return f'(and (>= {v} {term(lo)}) (<= {v} {term(hi)}))'


def census(out):
    # Lossy derivation. Include embedded number characters and false positives.
    rows=[]
    targets=set()
    for k,d in R.items():
        if ('vessel' not in d['genre'].lower() and
                d['genre'] not in ('Graffito','Inked inscription') and
                not re.match('[A-Z]+Z[bcg]',k)):
            continue
        ts=d['tokens']
        hits=[(i,t,y,c) for i,t,y,c,n in ts if c in ('integer','fraction_group')
              or any(0x10107<=ord(ch)<=0x10133 for ch in t)]
        if hits:
            targets.add(k)
        rows.append([k,d['genre'],int(d['lacuna_proxy']),d['source'],
                     ' '.join(str(i) for i,*_ in hits),
                     ' '.join(str(y) for _,_,y,_ in hits),
                     ' '.join(str(y) for i,t,y,c,n in ts if 'VIN' in str(y))])
    assert len(rows)==176 and len(targets)==17
    write(out,'screen','record genre gap_proxy reader_locator hit_indices hit_labels VIN_candidates',rows)
    assert sorted(k for k in targets if any(t==WINE for i,t,*_ in R[k]['tokens']))==[
        'KNZb<27>','ZAZb3']
    for k,raw in [('THEZb13',[120,120]),('KNZb<27>',[17]),
                  ('KNZb35',[100,2]),('ZAZb3',[32])]:
        assert [int(y) for i,t,y,c,n in R[k]['tokens'] if c=='integer']==raw
    assert R['THEZb13']['tokens'][0][1].endswith('𐛻')
    # A second independent check on what the search can and cannot see.
    write(out,'matches','record token index context',[
        [k,t,i,' '.join(str(v[2]) for v in d['tokens'][max(i-1,0):i+3] if v[3]!='delimiter')]
        for k,d in R.items() for i,t,y,c,n in d['tokens']
        if ('𐛻' in t or (t==WINE and k in targets))])


def process(s,out):
    # S=start and L=last seal contact, A and B first and last number strokes.
    # W=paint, X=distortion, F=firing, I=first liquid issue or measurement.
    base={'digits':'(< A B)','contacts':'(< S L)','paint1':'(< B W)',
          'paint2':'(< L W)','damage':'(< W X)','fire':'(< X F)'}
    s.check('rim',base)
    s.pair('all_digits_first',base,'(< B S)')
    s.pair('orders_overlap',base,'(and (< A S) (< S B) (< B L))')
    s.pair('stamped_after_firing',base,'(> S F)',False,True)
    s.pair('close_when_filled',base,'(and (> I F) (<= I L))',False,True)
    s.pair('other_container',base,'(<= I L)')
    s.pair('actual_pot',base|{'usable':'(> I F)'},'(> I L)',True,False)
    s.pair('observed_interleave',base|{'trace':'(< S B)'},'(< B S)',False,True)
    # An unfired arrival remains possible if no transport premise is used.
    kn={'mark':'(< A F)','deposition':'(< F X)'}
    s.check('kn',kn)
    s.pair('local_mark',kn,'(< I A)')
    s.pair('abroad',kn|{'fired_before_arrival':'(< F I)','received':'(< I X)'},
           '(< I A)',False,True)
    # 12 counted tens, 12 designated batch stamps. Is order constrained just
    # by the two endpoints? Compare all ordered interleavings and a strict pair rule.
    n=12
    words=[]
    for m in range(1,n+1):
        # Exact number of shuffles with m initial strokes, first contact next.
        from math import comb
        words.append([m,comb(2*n-m-1,n-1),int(m==1),int(m==n)])
    assert sum(x[1] for x in words)*2==comb(24,12)
    write(out,'order','initial_strokes shuffles permits_strict_alternation block_order',words)


def stamps(s,out):
    # U=additional counted seal contacts, D=contacts with another job.
    # U and D are reals in the SMT relaxation. Each admissible minimum
    # has an integer witness constructed below, and the equalities bound all others.
    rows=[]
    for q,d in product((120,130,220,240),(0,1)):
        key=f'count_{q}_{d}'
        obs={'upper':'(= A 9)','outer':'(= B 4)','other':f'(= D {d})',
             'additional':'(>= U 0)','total':'(= L (- (+ A B U) D))'}
        s.check(key,obs)
        h=f'(= (* 10 L) {q})'
        u=q//10+d-13
        s.pair(key+'_match',obs,h,u>=0,True)
        if u>=0:
            s.pair(key+'_necessary',obs|{'hypothesis':h},f'(= U {u})',True,False)
            assert 10*(9+4+u-d)==q
        rows.append([q,d,u,int(u>=0),int(u>=1)])
    write(out,'tallies','quantity exempt required_added fits fits_if_more',rows)
    s.pair('faint_counted',{'extra_upper':'(>= U 1)','delimiter':'(= D 1)'},
           '(= (- (+ 13 U) D) 12)',False,True)
    s.pair('one_exemption',{'upper_and_outer':'(= L 13)','one_ten_each':'(= (- L D) 12)'},
           '(= D 1)',True,False)
    # A count can force an exemption, never which impression it was.
    sets=[]
    for a in combinations(range(13),1):
        sets.append([a[0],('top' if a[0]<9 else 'front'),13-len(a)])
    assert len(sets)==13 and {r[2] for r in sets}=={12}
    write(out,'exemptions','index surface remaining',sets)


def volumes(s,out):
    rows=[]
    for kn,za in product((17,117),(22,32)):
        k=f'common_{kn}_{za}'
        base={'KN':interval('K',KLO,KHI),'ZA':interval('Z',ZLO,ZHI),'unit':'(> U 0)'}
        s.check(k,base)
        full=f'(and (= K (* {kn} U)) (= Z (* {za} U)))'
        partial=f'(and (>= K (* {kn} U)) (>= Z (* {za} U)))'
        assert F(KHI,kn)<ZLO/za
        s.pair(k+'_full',base,full,False,True)
        s.pair(k+'_underfill',base,partial)
        s.pair(k+'_za_full',base|{'exact_za':f'(= Z (* {za} U))'},
               f'(>= K (* {kn} U))',False,True)
        # Ratio is strictly monotone in each independent bound.
        rows.append([kn,za,F(KN,kn),F(ZA,za),F(ZA*kn,KN*za),ZLO*kn/(KHI*za),
                     ZHI*kn/(KLO*za),F(KHI,kn)*za/ZLO])
    write(out,'full','KN_n ZA_n KN_nominal ZA_nominal unit_ratio minimum maximum maximum_ZA_fraction',rows)
    # A useful falsifiable family. If ZA 32 is a full label and KN 117
    # labels a group of N equal full containers of nominal 34 L, what N work?
    obs={'unit':'(> U 0)','ZA':interval('Z',ZLO,ZHI),'za_full':'(= Z (* 32 U))',
         'kn_group':f'(= (* {KN} N) (* 117 U))'}
    s.check('group',obs)
    s.pair('group_60',obs,'(= N 60)')
    s.pair('group_four',obs,'(<= N 4)',False,True)
    s.pair('group_100',obs,'(= N 100)',False,True)
    mult=[]
    for n in range(1,201):
        u=F(KN*n,117)
        mult.append([n,u,32*u,int(ZLO<=32*u<=ZHI)])
    assert [n for n,u,z,b in mult if b]==list(range(54,67))
    assert 34*201*32>117*ZHI
    write(out,'groups','containers unit_litres predicted_ZA_litres feasible',mult)
    s.pair('group_real_bounds',obs,
           f'(and (>= N {term(ZLO*117/(32*KN))}) (<= N {term(ZHI*117/(32*KN))}))',
           True,False)
    # Five amphorae at Chalara are a comparator, not five unit observations.
    for label,lo,hi in [('chalara',17,18),('linear_b',F(144,5),F(144,5))]:
        b={'candidate':interval('U',lo,hi)}
        s.check(label,b)
        for place,num,limits in [('KN',117,(KLO,KHI)),('ZA',32,(ZLO,ZHI)),
                                 ('medallion',100,(MED,MED))]:
            low,high=limits
            eq=f'(= V (* {num} U))'
            s.pair(label+'_'+place,b|{'capacity':interval('V',low,high)},eq,
                   num*lo<=high and low<=num*hi,True)
    # Same inscription, rival processes, same observables. D encodes orientation
    # of future or external goods, NOT of the separately tracked inscribed vessel.
    both=obs|{'sixty':'(= N 60)','origin':'(< A F)','fired_transport':'(< F I)',
              'deposit':'(< I X)','goods_direction':'(or (= D 1) (= D 0))'}
    s.check('transfer',both)
    s.pair('wine_toward_site',both,'(= D 1)')
    s.pair('closed_incoming',both|{'independent_gain':'(= (* 34 D) 34)'},'(= D 1)',True,False)


def envelope(s,out):
    # Litres = pi/4 * diameter(m)^2 * height(m) * 1000. Use pi<22/7
    # for an enclosing cylinder at h<=1.2. No lower bound from the mouth.
    rows=[]
    for q,width in product((120,130,220,240),(50,75,100,120,140,150,180,200)):
        lim=F(22,7)*F(width,100)**2*300
        rows.append([q,width,lim,lim/q,int(q*ZLO/32<lim),int(q*F(144,5)<lim)])
    write(out,'envelope','quantity diameter_cm upper_litres max_unit may_fit_ZA_lower may_fit_LinearB',rows)
    b={'ZA':interval('Z',ZLO,ZHI),'full':'(= Z (* 32 U))','at_least_120':'(>= V (* 120 U))'}
    s.check('vessel_bounds',b)
    for width in (120,140,150):
        bound=F(22,7)*F(width,100)**2*300
        s.pair(f'diameter_{width}',b,f'(< V {term(bound)})',120*ZLO/32<bound,True)
    # Under a generous 120 cm diameter, 1.2 m height, even two equal fills
    # can be arithmetically possible. The loose cylinder cannot show physical fit.
    bound=F(22,7)*F(120,100)**2*300
    s.pair('two_fills',b,f'(< V {term(2*bound)})')


def run(out):
    s=Tests(out,'A B S L W X F I U D K Z V N')
    census(out)
    process(s,out)
    stamps(s,out)
    volumes(s,out)
    envelope(s,out)
    s.save()


if __name__=='__main__':
    replay('containers/tests',run)
