"""HT 93 and the talismanic fly. Keep location, arithmetic and agency separate."""
from collections import Counter,defaultdict
from fractions import Fraction as F
from itertools import combinations,product
import re

from kh import R,csvtext
from za import sigla
from stampcheck import Tests,replay

# CMS II,6.142, Wc 3001–3012 and 3023. Cf. PASEJA.md on source dependence.
# Count readings are tied by edition, never chosen separately for a fit.
INDEX=(*range(1,13),23)
MUSEUM=(79,80,77,64,75,66,76,63,67,72,74,70,1177)
HANDS=('107','107','','108','108','','109','109','109?','109?','110','110','')
SIG=(3,2,3,4,2,2,2,3,4,4,2,2,1)
MON=(3,3,3,5,2,2,4,3,4,4,2,2,None)
SUITE={2,5,7,9,10}  # Group number, not a dating inference.
OTHER_POOL={1,3,4,6,8,11,12,13,14,15,16,17}
Q=20


def write(out,filename,header,rows):
    (out/(filename+'.csv')).write_text(csvtext(header.split(),rows))


def sources(out):
    assert SUITE.isdisjoint(OTHER_POOL)
    entries=[]
    pairs=defaultdict(list)
    tags={}
    for rec in sigla():
        m=re.fullmatch(r'HT Wc (30\d\d)(?:-latus|[ab])?',rec['document_face'])
        if not m:
            continue
        i=int(m[1])-3000
        if i in INDEX:
            meta=rec['metadata_text']
            assert 'CMS II,6 no. 142' in meta
            assert 'talismanic fly' in meta
            count=int(re.search(r'Seal impressions: (\d+)',meta)[1])
            assert tags.setdefault(i,count)==count
    assert tags==dict(zip(INDEX[:-1],SIG[:-1])),tags
    for i,hm,hand,n,m in zip(INDEX,MUSEUM,HANDS,SIG,MON):
        if i==23:
            first=''
            loc='uncertain'
        else:
            r=R['HTWc'+str(3000+i)]
            first=r['tokens'][0][2]
            assert i in SUITE|OTHER_POOL
            loc='4-49-12' if i in SUITE else '11_or_57a'
            pairs[first].append(i)
        entries.append([3000+i,hm,hand,first,loc,n,m,'rim_J' if i==1 else ''])
    write(out,'matrix','Wc HM hand first_word location Younger_SigLA Montecchi303 mark',entries)
    assert R['HTWc3001']['tokens'][1][1]=='𐝆'
    token='𐘂𐘈𐘱'
    assert all(R['HTWc'+str(i)]['tokens'][0][1]==token for i in (3001,3002))
    a=R['HT93a']['tokens']
    assert a[51][1]=='\U0001076b'+token and a[51][3]=='qualified_or_gap'
    assert a[52][3]=='integer' and int(a[52][2])==Q
    assert a[49][3]=='qualified_or_gap' and a[49][2]==a[0][2]
    d=next(d for d in sigla() if d['document_face']=='HT 93a')
    assert [x['form'] for x in d['sequences']][-3:-1]==['*56-NI-NA[',']PA-SE-JA']
    numbers=[int(t[2]) for t in a if t[3]=='integer']
    assert numbers==[12,43,5,26,20,5,6,1,3,2,2,20,10,4] and sum(numbers)==159
    assert [a[k][1].strip('\U0001076b') for k in (11,15,21,36,56)]==[
        '𐝆','𐝆𐝅','𐝕','𐝆','𐝄']
    assert R['HT93b']['tokens'][0][2]=='165' and R['HT93b']['tokens'][1][1]=='𐝅'
    grouped={w:p for w,p in pairs.items() if len(p)>1}
    assert list(grouped.values())==[[1,2],[4,5],[7,8],[11,12]]
    return grouped


def pair_controls(out,pairs):
    rows=[]
    def cut(pair,rooms):
        i,j=pair
        return (i in rooms)!=(j in rooms)
    for first,(i,j) in pairs.items():
        assert HANDS[i-1]==HANDS[j-1]
        rows.append([first,3000+i,3000+j,HANDS[i-1],int(cut((i,j),SUITE)),
                     SIG[i-1],SIG[j-1],MON[i-1],MON[j-1]])
    write(out,'pairs','word x y hand split S_x S_y M_x M_y',rows)
    controls=[]
    perms=[set(c) for c in combinations(range(1,13),5)]
    assert len(perms)==792
    # Two uncertain 109? assignments are grouped with 109 in the strict
    # hand sensitivity. Treat unattached hands as a separate stratum.
    strata=lambda c:Counter(HANDS[i-1].rstrip('?') for i in c)
    by_hand=[c for c in perms if strata(c)==strata(SUITE)]
    for name,groups in [('all',perms),('hand',by_hand)]:
        for typ,extra in [('exact',[]),('also_near',[(9,10)])]:
            candidates=list(pairs.values())+extra
            nc=lambda g:sum(cut(p,g) for p in candidates)
            obs=nc(SUITE)
            hist=Counter(nc(g) for g in groups)
            controls.append([name,typ,len(groups),obs,
                             sum(v for k,v in hist.items() if k>=obs),
                             *[hist[k] for k in range(6)]])
    write(out,'locations','strata words n observed ge n0 n1 n2 n3 n4 n5',controls)


def subset_controls(out):
    summary=[]
    for name,raw in [('catalogue',SIG),('table',MON)]:
        # Wc 3023 is absent in the second distribution. Compare twelve for
        # both editions first and add the uninscribed control only on SIG.
        for size in ([12,13] if name=='catalogue' else [12]):
            amounts=raw[:size]
            hits=[]
            for bits in product((0,1),repeat=size):
                if sum(a*b for a,b in zip(amounts,bits))==Q:
                    hits.append(bits)
            both=[row for row in hits if row[0] and row[1]]
            neither=[r for r in hits if not r[0] and not r[1]]
            assert both and neither
            witness=min(both,key=sum)
            ids=lambda row:' '.join(str(3000+n) for n,b in zip(INDEX,row) if b)
            summary.append([name,size,sum(amounts),2**size,len(hits),len(both),len(neither),
                            sum(witness)-2,ids(witness),ids(neither[0])])
    write(out,'subsets','edition n sum subsets matches both neither minimum_extra with_pair without_pair',summary)


def histories(out):
    rows=[]
    calls=[]
    for name,n in [('catalogue',2),('table',3)]:
        for mark,u in [('whole',3),('replace',2+F(1,2)),('augment',3+F(1,2))]:
            # Two histories per amount model. Initial stores are explicit
            # equal arbitrary endowments. A third component covers the
            # residual subject quantity, not another observed object.
            v=Q-u-n
            calls.append([name,mark,u,n,u+n,v,F(Q)/(u+n)])
            assert v>0
            for sign in (-1,1):
                archive=party=F(30)
                for step,q in [('Wc3001',u),('Wc3002',n),('other',v)]:
                    archive+=q*sign
                    party-=q*sign
                    assert min(archive,party)>=0 and archive+party==60
                    rows.append([name,mark,'into' if sign==1 else 'out',step,q,archive,party,Q])
                assert archive==30+Q*sign and party==30-Q*sign
    write(out,'histories','edition rim archive_flow component amount archive_stock party_stock posted',rows)
    write(out,'amounts','edition rim Wc3001 Wc3002 sum missing ratio_to20',calls)


def models(s):
    proper=lambda x:f'(and (> {x} 0) (< {x} 1))'
    base={'HT93a8':'(= Q 20)','J_proper':proper('J')}
    s.check('base',base)
    for name,term in [('one_die','1'),('carriers_or_single','2'),('single_three','3'),
                      ('single_replace','(+ 2 J)'),('single_augment','(+ 3 J)')]:
        s.pair(name,base,f'(= Q {term})',False,True)
    for version,n in [('catalogue',2),('table',3)]:
        for mark,term in [('whole','3'),('replace','(+ 2 J)'),('augment','(+ 3 J)')]:
            key=version+'_'+mark
            obs=base|{'Wc3001_reading':f'(= A {term})','Wc3002_reading':f'(= B {n})'}
            s.check(key,obs)
            s.pair(key+'_sum',obs,'(= Q (+ A B))',False,True)
            s.pair(key+'_copy',obs,'(= A B)',n==3 and mark=='whole',
                   not (n==3 and mark=='whole'))
            # Common unit multiplication by 4 is a post-hoc diagnostic.
            s.pair(key+'_times4',obs,'(= Q (* 4 (+ A B)))',
                   n==2 and mark=='whole',not (n==2 and mark=='whole'))
            linked=obs|{'extra_nonnegative':'(>= R 0)','post':'(= Q (+ A B R))'}
            s.check(key+'_link',linked)
            s.pair(key+'_extra',linked,'(> R 13)',True,False)
    # Compare reverse flows while keeping all the observed fields identical.
    stock=base|{'Wc3001_rim':'(= A (+ 2 J))','half':'(= J (/ 1 2))',
                'Wc3002':'(= B 2)','other':'(>= R 0)','sum':'(= Q (+ A B R))',
                'flow':'(or (= D 1) (= D (- 1)))','start':'(= S 30)',
                'store_after':'(= U (+ S (ite (= D 1) Q (- Q))))',
                'party_after':'(= V (- S (ite (= D 1) Q (- Q))))',
                'solvent':'(and (>= U 0) (>= V 0))'}
    s.check('stock',stock)
    s.pair('store_receives',stock,'(= D 1)')
    s.pair('inbound_measurement',stock|{'new_observation':'(> U S)'},'(= D 1)',True,False)
    s.pair('outbound_measurement',stock|{'new_observation':'(< U S)'},'(= D 1)',False,True)
    twin=stock|{'opposite_flow':'(= D2 (- D))',
                'mirror_store':'(= U2 (+ S (ite (= D2 1) Q (- Q))))',
                'mirror_party':'(= V2 (- S (ite (= D2 1) Q (- Q))))',
                'mirror_solvent':'(and (>= U2 0) (>= V2 0))'}
    s.check('twins',twin)
    s.pair('distinct_direction',twin,'(not (= D D2))',True,False)
    s.pair('same_inventory',twin,'(= U U2)',False,True)
    # Aggregate membership is a separate unobserved variable.
    unlinked=base|{'composition':'(= Q (+ R (ite (= D 1) (+ A B) 0)))',
                   'membership':'(or (= D 0) (= D 1))','other':'(>= R 0)',
                   'Wc3001':'(= A (+ 2 J))','Wc3002':'(= B 2)'}
    s.check('membership',unlinked)
    s.pair('included',unlinked,'(= D 1)')
    # The locations are category labels only. A=11/57a, B=4–49–12,
    # Q=room 7 in the other building. Time order does not follow.
    loc={'Wc3001':'(or (= A 11) (= A 57))','Wc3002':'(= B 4)','HT93':'(= Q 7)'}
    s.check('location',loc)
    s.pair('both_roundels',loc,'(= A B)',False,True)
    s.pair('either_with_tablet',loc,'(or (= A Q) (= B Q))',False,True)
    # A deliberately stronger whole-tablet rival. Preserve every visible
    # quantity and give a putative missing roundel aggregate the full gap.
    closure={x+'_proper':proper(x) for x in 'JEFH'}|{
        'recto':'(= U (+ 159 (* 4 J) E F H))','verso':'(= V (+ 165 H))',
        'difference':'(= R (- V U))'}
    s.check('closure',closure)
    s.pair('closure_equal',closure,'(= R 0)',False,True)
    s.pair('closure_catalogue_replace',closure,'(= R (+ 4 J))')
    half=closure|{'J_half':'(= J (/ 1 2))'}
    s.check('closure_half',half)
    s.pair('closure_gap',half,'(and (> R 2) (< R 4))',True,False)
    s.pair('closure_both',half,'(>= R (+ 4 J))',False,True)
    s.pair('closure_discrete',half|{'E_quarter':'(= E (/ 1 4))',
           'F_eighth':'(= F (/ 1 8))'},'(= R (/ 29 8))',True,False)


def run(out):
    s=Tests(out,'Q J A B R D S U V E F H D2 U2 V2')
    pair_controls(out,sources(out))
    subset_controls(out)
    histories(out)
    models(s)
    s.save()


if __name__=='__main__':
    replay('paseja',run)
