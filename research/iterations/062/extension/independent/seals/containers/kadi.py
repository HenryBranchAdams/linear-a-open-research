"""ZA 15. Competing boundaries, unknown rates, remainders and last-row forecasts."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from containers import R,Tests,replay,write,term,ZHI,ZLO,KLO,KHI

# Row order in dinau/order.csv. Q[4] has the disputed additional mark J.
Q=(57,10,3,6,2,5,4,5,3)
VARS='J D X A B C K G U V'
Q17=17
T=(78,95,61)
MENU=sorted({F(i,j) for i,j in product(range(1,13),repeat=2)})
TAIL=[F(i,24) for i in range(1,24)]
JHALF=F(1,2)
GROUPS={
    'SA':(0,1),'ME':(2,3,4,5,6,7),'both':tuple(range(8)),
    'SI':(4,),'suffix':(5,6,7),'fraction':(),
    'SA_KA':(0,1,8),'ME_KA':tuple(range(2,9)),'both_KA':tuple(range(9)),
    'SI_KA':(4,8),'suffix_KA':tuple(range(5,9)),'KA':(8,)
}
ZERO='(= J 0)'
PROPER='(and (> J 0) (< J 1))'
ALL='(and (>= J 0) (< J 1))'
FIT='(and (> D 0) (> X 0))'


def span(mask,amounts=Q):
    return sum(amounts[i] for i in mask)


def components(name,ids,subset=None):
    chosen=set(ids)
    if subset is not None:
        chosen.intersection_update(subset)
    delta=int((4 in chosen or name=='fraction') and (subset is None or 4 in subset))
    return span(chosen),delta


def rate(q,d,j,t,gross=95):
    divisor=q+d*j
    if divisor==0:
        return None
    r=(t-(gross-q)-(1-d)*j)/divisor
    assert isinstance(r,F) and r*divisor+gross-q+(1-d)*j==t
    return r if r>0 else None


def solved_tail(q,d,r,t,gross=95):
    """Exact inverse for a positive rational r. The denominator is r or 1."""
    assert r>0
    j=(t-(gross-q)-r*q)/(r*d+1-d)
    if 0<=j<1 and q+d*j>0:
        assert r==rate(q,d,j,t,gross)
        return j


def census():
    a,b=R['ZA15a']['tokens'],R['ZA15b']['tokens']
    assert tuple(int(a[i][2]) for i in (4,7,12,15,18,22,25,28))+(int(b[3][2]),)==Q
    assert [a[i][1] for i in (1,9,19)]==['𐘞𐙍','𐘋𐙍','𐝆']
    assert [b[i][1] for i in (0,2,5,7,9,12)]==['𐘾𐘆','𐙍','—','𐙂𐘁','𐙍','𐛿']
    assert [int(b[i][2]) for i in (10,13)]==[78,Q17]
    assert len(MENU)==91


def windows(s,out):
    rows=[]
    for start in range(9):
        for stop in range(start+1,10):
            amount=sum(Q[start:stop])
            d=int(start<=4<stop)
            rows.append([start,stop-1,amount,d,int(amount==78),int(amount==78 and not d),
                         int(amount==17),int(amount==17 and not d),int(stop==9)])
    write(out,'windows','begin end whole tail eq78_noJ eq78_proper eq17_noJ eq17_proper ends_KA',rows)
    assert [(a,b) for a,b,q,d,*_ in rows if q==78]==[(0,4)]
    s.check('unconverted',{'tail':ALL,'gross':'(= G (+ 95 J))'})
    for t in T:
        for name,expr in [('zero',ZERO),('proper',PROPER)]:
            b={'tail':expr,'gross':'(= G (+ 95 J))'}
            s.check(f'init_{t}_{name}',b)
            s.pair(f'raw_{t}_{name}',b,f'(= G {t})',name=='zero' and t==95,
                   not(name=='zero' and t==95))
    s.pair('separate_78',{'tail':ALL,'gross':'(= G (+ 95 J))','balance':'(= A (- G 78))'},
           '(= A 17)')
    s.pair('separate_truncated',{'tail':ALL,'gross':'(= G (+ 95 J))','balance':'(= A (- G 78))'},
           '(and (>= A 17) (< A 18))',True,False)
    for ends,sub in [('any',rows),('ends',[row for row in rows if row[-1]])]:
        h='(or '+' '.join(f'(= (+ {q} (* {d} J)) 78)' for _,_,q,d,*_ in sub)+')'
        s.pair('section_'+ends,{'tail':ALL},h,ends=='any',True)
    # Exactly one initial segment works, ending on the qualified J-like sign.
    sole='(or '+' '.join(f'(= (+ {q} (* {d} J)) 78)' for _,_,q,d,*_ in rows)+')'
    s.pair('section_forces_punctuation',{'tail':ALL,'exact':sole},ZERO,True,False)


def single_rate(s,out):
    choices=[]
    rows=[]
    witnesses=[]
    checks=[]
    pressure=[]
    # Observed jar ratios as a deliberately severe stress test. No claim
    # that modifier and geographical differences are the same distinction.
    low=ZLO*117/(KHI*32)
    high=ZHI*117/(KLO*32)
    for name,ids in GROUPS.items():
        q,d=components(name,ids)
        for t in T:
            key=f'{name}_{t}'
            # D = source amount to convert. X = converted amount required
            # by the chosen closure. Reconstruct r=X/D for positive models.
            b={'J':ALL,'source':f'(= D (+ {q} (* {d} J)))',
               'needed':f'(= (+ X {95-q} (* {1-d} J)) {t})'}
            s.check('obs_'+key,b)
            z=rate(q,d,F(0),t)
            half=rate(q,d,JHALF,t)
            exists=z is not None or half is not None
            # D is positive for q>0 or d=1 with J>0. X is an integer
            # minus either 0 or J. Thus feasibility is constant on 0<J<1.
            s.pair('positive_'+key,b,FIT,exists,z is None or half is None)
            simple=[(r,solved_tail(q,d,r,t)) for r in MENU]
            simple=[(r,j) for r,j in simple if j is not None]
            grid=[(r,j) for r,j in simple if j==0 or j in TAIL]
            # This second check scans the tails, without inverting the rate.
            forward={(r,j) for j in [F(0),*TAIL] if (r:=rate(q,d,j,t)) in MENU}
            assert forward==set(grid)
            for r,j in simple:
                choices.append([name,t,r,j,int(j==0 or j in TAIL),int(j==JHALF)])
            menu='(or '+' '.join(f'(= X (* D {term(r)}))' for r in MENU)+')'
            # Validate rare exact rates and all small-rate exclusions in the
            # primary one-closure branches. Other rows remain exactly enumerated.
            if t==78 or name in ('ME','SA','both','SI'):
                s.pair('small_'+key,b,f'(and {FIT} {menu})',bool(simple),True)
            # Endpoint ratio bounds over J in [0,1). The ratio is decreasing
            # wherever it is positive, including q=0,d=1 as a one-sided limit.
            upper=z if z is not None else ('infinite' if half is not None else '')
            lower=(F(t-95+q-(1-d),q+d) if half is not None else '')
            rows.append([name,t,q,d,lower,upper,half,len(simple),len(grid),
                         sum(j==JHALF for _,j in simple),int(8 in ids)])
            if exists:
                for code,lo,hi in [('ZA_over_KN',low,high),('KN_over_ZA',1/high,1/low)]:
                    possible=(lower<hi and (upper=='infinite' or upper>=lo))
                    pressure.append([name,t,code,lo,hi,int(possible)])
                    if t==78 and 8 not in ids:
                        h=f'(and {FIT} (>= X (* D {term(lo)})) (<= X (* D {term(hi)})))'
                        s.pair('pressure_'+key+'_'+code,b,h,possible,True)
            checks.append((name,t,key,q,d))
    # For each feasible transformed witness, exhibit the original rate and
    # re-evaluate the accounting identity. This is independent of model syntax.
    for name,t,key,q,d in checks:
        for query,entry in s.answers.items():
            if (key not in query or not query.startswith(('positive_','small_','pressure_'))
                    or entry['status']!='sat' or not query.endswith('_yes')):
                continue
            if not (query in ('positive_'+key+'_yes','small_'+key+'_yes') or
                    query.startswith('pressure_'+key+'_')):
                continue
            vals={k:F(v) for k,v in entry['values'].items()}
            j=vals['J']
            r=vals['X']/vals['D']
            assert r==rate(q,d,j,t)
            if query.startswith('small_'):
                assert r in MENU
            # Save a canonical witness independent of solver version.
            if query.startswith('small_'):
                r,j=next((a,b) for a in MENU if (b:=solved_tail(q,d,a,t)) is not None)
            elif query.startswith('pressure_'):
                # A generic deterministic point in the intersection.
                lo,hi=(low,high) if 'ZA_over_KN' in query else (1/high,1/low)
                ll=max(lo,F(t-95+q-(1-d),q+d))
                uu=min(hi,F(t-95+q,q)) if q else hi
                r=(ll+uu)/2
                j=solved_tail(q,d,r,t)
                assert j is not None and lo<=r<=hi
            else:
                j=F(0) if rate(q,d,F(0),t) is not None else JHALF
                r=rate(q,d,j,t)
            assert r and r*(q+d*j)+95-q+(1-d)*j==t
            witnesses.append([query,name,t,j,q+d*j,r*(q+d*j),r])
    write(out,'one','group target q d lower_open upper_at_zero r_half menu_count grid_count half_count changes_KA',rows)
    write(out,'simple','group target r J on_grid half',choices)
    write(out,'recovered','query group target J D X r',witnesses)
    write(out,'jar','group target orientation ratio_low ratio_high overlaps',pressure)


def paired(s,out):
    # 17 as raw disjoint subset or as a converted component included in 78.
    raw=[]
    included=[]
    other=[]
    for bits in product((0,1),repeat=9):
        ids={i for i,v in enumerate(bits) if v}
        m=''.join('R' if v else 'P' for v in bits)
        q=span(ids)
        transitions=sum(i!=j for i,j in zip(bits,bits[1:]))
        if q==17:
            raw.append([m,int(4 not in ids),int(8 not in ids),transitions])
            if 4 not in ids:
                plain=set(range(9))-ids
                for name,group in GROUPS.items():
                    if 8 in group:
                        continue
                    z,d=components(name,group,plain)
                    if not z and not d:
                        continue
                    # 95+J minus the raw 17 gives a pool of 78+J.
                    for r in MENU:
                        j=solved_tail(z,d,r,78,gross=78)
                        if j is not None and j>0:
                            other.append([m,name,z,d,j,r,int(j in TAIL),int(j==JHALF),
                                          int(8 in plain),transitions])
        # The 17 is already converted and part of a total 78.
        if 95-q==61:
            included.append([m,int(4 in ids),int(8 not in ids),transitions,q,
                             F(17,q),F(17,1)/(q+JHALF) if 4 in ids else None])
    write(out,'separate','mask possible_with_J KA_plain switches',raw)
    write(out,'included','mask possible_with_J KA_plain switches marked r0 r_half',included)
    write(out,'mixed','mask convert q d J rate grid half KA_plain switches',other)
    assert len(raw)==12 and len(included)==1
    # If 17 raw is a proper subcategory, converting only it cannot
    # lower the total to 78 while keeping every other quantity literal.
    s.pair('raw_inside',{'tail':ALL,'converted':'(> X 0)','rest':'(= A (+ 78 J))'},
           '(= (+ A X) 78)',False,True)
    # The dual alternative requires a literal plain subtotal 61. That forces
    # rows 0 and 6. Check independently of treating J as zero.
    vv=['A','B','C','D','G','K','U','V','X']
    base={f'binary_{v}':f'(or (= {v} 0) (= {v} 1))' for v in vv}
    base['tail']=ALL
    sm='(+ '+' '.join(f'(* {x} {v})' for x,v in zip(Q,vv))+' (ite (= G 1) J 0))'
    base['raw_plain']=f'(= {sm} 61)'
    s.check('component',base)
    fixed='(and '+' '.join(f'(= {v} {int(i in (0,6))})' for i,v in enumerate(vv))+')'
    s.pair('component_forced',base,fixed,True,False)
    s.pair('included_KA',base,'(= X 1)',False,True)
    b={'tail':ALL,'unconverted':'(= D (+ 34 J))','converted':'(= X 17)'}
    s.pair('half_if_zero',b,'(= (* 2 X) D)')
    s.pair('half_forces_zero',b|{'half':'(= (* 2 X) D)'},ZERO,True,False)


def forecast(s,out):
    # All eligible positive integers for the withheld last row in the
    # single-rate theories over J=0 or J=n/24, n=1..23. No rounding.
    rows=[]
    linked=[]
    for t in T:
        for name,ids in GROUPS.items():
            if 8 in ids:
                continue
            q,d=components(name,ids)
            found=Counter()
            for r,j in product(MENU,[F(0),*TAIL]):
                k=t-((92-q)+(1-d)*j+r*(q+d*j))
                if k>0 and k.denominator==1 and q+d*j>0:
                    found[int(k)]+=1
                    if k==3:
                        linked.append([name,t,r,j])
            rows.append([name,t,' '.join(str(x) for x in sorted(found)),len(found),found[3]])
    write(out,'predict','group target possible_KA n_distinct fits_three',rows)
    write(out,'three','group target rate J',linked)
    # Relax the one-rate restriction symmetrically in the narrative heading blocks.
    # Two rates must be independently specified to predict K. Here we measure
    # overfitting exposure by counting exact small-ratio assignments.
    pairs=[]
    for j in [F(0),*TAIL]:
        for a in MENU:
            m=(75-67*a)/(25+j)
            if m in MENU:
                assert 67*a+(25+j)*m+3==78
                pairs.append([j,a,m,int(a==m)])
    write(out,'two','J SA ME equal',pairs)
    # Explicit original-rate witness on the chosen lattice, if any.
    if pairs:
        j,a,m,_=pairs[0]
        b={'sa':f'(= A {term(a)})','me':f'(= B {term(m)})','raw_ka':'(= K 3)'}
        s.check('pair_rates',b)
        s.pair('pair_amount',b,f'(= (+ (* 67 A) (* {term(25+j)} B) K) 78)',True,False)


def run(out):
    census()
    s=Tests(out,VARS)
    windows(s,out)
    single_rate(s,out)
    paired(s,out)
    forecast(s,out)
    s.save()


if __name__=='__main__':
    replay('containers/kadi',run)
