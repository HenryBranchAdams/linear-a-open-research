"""C065 heading. Scope of 680, and an independent written unit at 12."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from pathlib import Path
from tempfile import TemporaryDirectory
import json
import sys
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parents[1]/'056'))
from cases import Study
from openings import T, TE, ADU, m, carrier

# Item A304 7+JE on HT 21 is represented by 7 and a separate tail.
# A zero here includes no visible posting. It never excludes possible lost material.
# The ledger is a deliberate expansion to subsequent entries on each selected face.
REG=[
 ('14_PU',30,9),('14_AP',45,6),('21',161,7),
 ('40_NU',207,0),('40_KI',134,0),
 ('116_KU',16,0),('116_PU',40,0),('116_SI',16,0),('116_PI',5,0),
 ('116_SK',12,12),('116_QA',20,3),('133',55,0)]
CAND=[k for k,g,z in REG]
SELECT=[f'R{i}' for i in range(len(REG))]
CUT={'HT1':'bottom','HT2':'right','HT4':'right','HT10':'bottom',
     'HT21':'lateral','HT43':'bottom','HT65':'bottom','HT92':'bottom',
     'HT133':'bottom','HT154b':'bottom'}


def enumerate_subsets():
    scenarios={}
    for rule in ['full','plain','no_40_KI','old47','whole_faces','room_7_9','first_only']:
        cnt=Counter()
        bounds=Counter()
        exact=[]
        factors=[]
        for flags in product((0,1),repeat=len(REG)):
            if rule=='plain' and flags[-1]: continue
            if rule=='no_40_KI' and flags[4]: continue
            if rule=='whole_faces' and any(len(set(flags[a:b]))>1 for a,b in ((0,2),(3,5),(5,11))):
                continue
            if rule=='room_7_9' and any(flags[:5]): continue
            if rule=='first_only' and any(flags[i] for i in [1,4,6,7,8,9,10]): continue
            sub=[REG[i] for i,y in enumerate(flags) if y]
            g=sum(r[1] for r in sub)+(2 if rule=='old47' and flags[1] else 0)
            whole=sum(r[2] for r in sub)
            q=whole+Q(3,4)*flags[2]
            cnt['vectors']+=1
            ids=[r[0] for r in sub]
            if g==680:
                cnt['G680']+=1
                exact.append([ids,whole,flags[2]])
            if q==12:
                cnt['A304_12']+=1
                bounds['grain_when_12']=max(g,bounds['grain_when_12'])
                cnt['both']+=int(g==680)
            if q<=12:
                bounds['grain_under_cap']=max(g,bounds['grain_under_cap'])
            if g>=680:
                bounds['minimum_second_for_at_least_680']=min(q,bounds.get('minimum_second_for_at_least_680',q))
            if g>0 and g*12==q*680:
                factors.append([ids,g,str(q),str(Q(680,g))])
            # Allow every strictly proper JE. For nonintegral q, the only candidate
            # tail is 12g/680 minus its integral part if these whole slots match.
            if flags[2] and 0<Q(12*g,680)-whole<1:
                cnt['open_tail_ratios']+=1
        scenarios[rule]=dict(counts=cnt,bounds={k:str(v) for k,v in bounds.items()},
                             grain_only=exact,nominal_shared_scale=factors)
    return scenarios


def contexts():
    source=[]
    for k,v in T.items():
        w=v['words']
        if not k.startswith('HT'): continue
        if carrier(k) not in CUT and TE not in w and ADU not in w: continue
        source.append(dict(key=k,carrier=carrier(k),cut=CUT.get(carrier(k)),
                           exact_te=TE in w,exact_adu=ADU in w,
                           grain='𐙉' in w,second='𐙘' in w,
                           gap=any(m['gap'](x) for x in w),
                           amounts=sum(m['whole'](x.strip('𐝫')) for x in w)))
    return source


def formal(out):
    s=Study(out,'H D U C S Y F '+' '.join(SELECT))
    def test(k,c,expect=True):
        s.test(k,c,'sat' if expect else 'unsat',core=not expect)

    # Scope lower on 86: A-DU, DA-ME and MI-NU-TE 20 each.
    # 95b can count all six tens, only b.1, the later five, or none here.
    base=dict(lost_A578='(>= H 0)',other_grain='(>= U 0)',other_304='(>= D 0)')
    test('open_base',base)
    for b in [0,10,50,60]:
        for unit in ['A580','broad','all_heads']:
            count=40+b+(0 if unit=='A580' else 55)+(137 if unit=='all_heads' else 0)
            # 'A580' already assumes comparison of 86 to 92, while keeping 133 apart.
            obs=base|dict(grain=f'(= (+ {count} H U) 680)',second='(= D 12)')
            name=f'{unit}_{b}'
            test(name+'_open',obs)
            test(name+'_closed',obs|dict(only='(= (+ H U) 0)'),False)
            test(name+'_fewer',obs|dict(bound=f'(< (+ H U) {680-count})'),False)
            test(name+'_only_99',obs|dict(elsewhere='(= U 0)'))
            test(name+'_missing_all_else',obs|dict(only='(= D 0)'),False)
    # Positive common scale for all extant broad counts, independent second unit.
    test('no_ancillary',dict(comparable='(> S 0)',other='(= (* S 0) 12)'),False)
    test('grain_only_arbitrary',dict(scale='(= (* S 155) 680)'))
    test('grain_only_twofold',dict(scale='(= (* S 155) 680)',cap='(<= S 2)'),False)
    test('either_status',base|dict(status='(or (= Y 1) (= Y (- 1)))',budget='(= (+ 155 H U) 680)'))
    for v in ('1','(- 1)'):
        test('to_or_from_'+('in' if v=='1' else 'out'),
             base|dict(status=f'(= Y {v})',budget='(= (+ 155 H U) 680)'))
    # A signed selection of the broader TE register, not of the A-DU subset.
    flags={f'choose_{k}':f'(or (= {x} 0) (= {x} 1))' for x,(k,g,z) in zip(SELECT,REG)}
    gs=' '.join(f'(* {g} {x})' for x,(k,g,z) in zip(SELECT,REG))
    ds=' '.join(f'(* {z} {x})' for x,(k,g,z) in zip(SELECT,REG) if z)
    options=flags|dict(JE='(and (> C 0) (< C 1))',
          grain=f'(= H (+ {gs}))',second=f'(= D (+ {ds} (ite (= R2 1) C 0)))')
    test('TE_any',options)
    test('TE_grain',options|dict(only='(= H 680)'))
    test('TE_second',options|dict(only='(= D 12)'))
    test('TE_grain_not_second',options|dict(only='(= H 680)',miss='(not (= D 12))'))
    test('TE_ge680_le12',options|dict(large='(>= H 680)',small='(<= D 12)'),False)
    test('TE_grain_alone_strict',options|dict(only='(= H 680)',plain='(= R11 0)'),False)
    test('TE_at_cap',options|dict(g='(= H 654)',d='(<= D 12)'))
    test('TE_over_cap',options|dict(g='(> H 654)',d='(<= D 12)'),False)
    test('TE_exact_second',options|dict(g='(= H 523)',d='(= D 12)'))
    test('TE_exact_second_above',options|dict(g='(> H 523)',d='(= D 12)'),False)
    test('TE_unknown',options|dict(total='(= (+ H U) 680)',second_total='(= (+ D F) 12)',
         missing_first='(>= U 0)',missing_second='(>= F 0)'))
    test('TE_shortfall',options|dict(total='(= (+ H U) 680)',second_total='(= (+ D F) 12)',
         small='(< U 26)',missing_second='(>= F 0)'),False)
    fixed=options|dict(half_quarter='(= (* 4 C) 3)',proportional='(= (* 12 H) (* 680 D))',used='(> H 0)')
    test('TE_proportional',fixed)
    test('TE_proportional_nonfour',fixed|dict(other='(not (= H 170))'),False)
    test('TE_proportional_no_40',fixed|dict(other='(= R4 0)'),False)
    test('TE_proportional_open_C',options|dict(
         proportional='(= (* 12 H) (* 680 D))',used='(> H 0)',other='(not (= H 170))'))
    s.save()


def verify():
    assert json.loads((HERE/'recap/subsets.json').read_text())==enumerate_subsets()
    assert json.loads((HERE/'recap/contexts.json').read_text())==contexts()
    with TemporaryDirectory() as t:
        out=Path(t)/'recap'
        formal(out)
        stored=HERE/'recap'
        assert {p.name:p.read_bytes() for p in (out/'queries').glob('*')}=={
               p.name:p.read_bytes() for p in (stored/'queries').glob('*')}
        assert json.loads((out/'results.json').read_text())==json.loads((stored/'results.json').read_text())


if __name__=='__main__':
    if sys.argv[1:]==['--write']:
        out=HERE/'recap'
        out.mkdir(exist_ok=True)
        for k,v in [('contexts',contexts()),('subsets',enumerate_subsets())]:
            (out/(k+'.json')).write_text(json.dumps(v,indent=1)+'\n')
        formal(out)
    else:
        assert len(sys.argv)==1
        verify()
