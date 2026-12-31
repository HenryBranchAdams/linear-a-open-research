"""Affine account, finite incidence and semantic alternatives. No metric on sign codes."""
from collections import defaultdict
from itertools import product
from pathlib import Path
import json
import sys
BASE=Path(__file__).resolve().parent
sys.path.insert(0,str(BASE.parents[1]/'056'))
from cases import Study


def signs(third,reverse,both):
    # PH map. B ranks are distinct nominal constants: SU=1, A=2, KI=3, RI=4,
    # WA=5, RO=6, TA=7, DA=8. No operations other than equality on these labels.
    ph=(1,3,4,7)
    ht=(2,3,5,7)
    if reverse:
        ph,ht=ht,ph
    pairs=[('PH',(58,67,third,59),ph), ('HT_ZA',(8,53,30,59),ht)]
    if both:
        pairs.extend([('KI_HT',(67,1,2),(3,8,6)),('KI_LA',(53,1,10),(3,8,6))])
    return [(name+'_'+str(i),a,b) for name,src,tgt in pairs
            for i,(a,b) in enumerate(zip(src,tgt),1)]


def enumerate_cost(edges,injective):
    # Each A sign may choose its own fresh label, or any incident B label.
    # Replacing any non-incident assignment by a unique fresh value preserves
    # every hit and can only help distinctness. This suffices for minimum cost.
    domain=defaultdict(set)
    for _,a,b in edges:
        domain[a].update([b,100+a])
    best=len(edges)+1
    for vals in product(*(sorted(v) for v in domain.values())):
        if injective and len(set(vals))!=len(vals):
            continue
        mapping=dict(zip(domain,vals))
        best=min(best,sum(mapping[a]!=b for _,a,b in edges))
    return best


def mismatches():
    cases={}
    for third,reverse,both,inj in product((53,60),(False,True),(False,True),(False,True)):
        label=('PH'+str(third)+('_reversed' if reverse else '_ordered')+
               ('_both' if both else '_five')+('_injective' if inj else '_mergers'))
        edges=signs(third,reverse,both)
        minimum=enumerate_cost(edges,inj)
        assert minimum==((3 if both else 1) if inj else int(third==53))
        cases[label]=[edges,minimum,inj]
    return cases


def maps(dest):
    s=Study(dest,'a1 a2 a8 a10 a30 a53 a58 a59 a60 a67')
    # One orientation is shown in SMT. Exhaustive checks cover both orientations.
    for label,(edges,minimum,inj) in mismatches().items():
        if '_reversed' in label:
            continue
        costs='(+ '+' '.join(f'(ite (= a{a} {b}) 0 1)' for _,a,b in edges)+')'
        clauses={}
        if inj:
            # Explicit pairwise distinctness avoids a nonportable SMT operator.
            ids=sorted({a for _,a,_ in edges})
            clauses['injective']='(and '+' '.join(f'(not (= a{i} a{j}))'
                            for i in ids for j in ids if i<j)+')'
        s.test(label+'_feasible',{**clauses,'budget':f'(<= {costs} {minimum})'},'sat')
        if minimum:
            s.test(label+'_below',{**clauses,'budget':f'(< {costs} {minimum})'},'unsat',True)
        # Independent labels per token show the smaller conflict when exactness fails.
    pairs=signs(53,False,True)
    s.test('ordered_collision',{key:f'(= a{a} {b})' for key,a,b in pairs},'unsat',True)
    s.save()


def choices(dest):
    s=Study(dest,'p b a')
    # p: matching A word 1=PH / 0=HT-ZA, b: B comparator 1=SU / 0=A.
    # a: proposed function for that A token: 1 place, 0 personal.
    base={k:f'(or (= {k} 0) (= {k} 1))' for k in ('p','b','a')}
    for mode,more in [('free',{}),('transfer',{'role_preserved':'(= b a)'}),
                      ('localized',{'role_preserved':'(= b a)','place_in_A':'(= a 1)'}),
                      ('localized_PH',{'role_preserved':'(= b a)','place_in_A':'(= a 1)',
                                       'PH_required':'(= p 1)'})]:
        facts={**base,**more}
        s.test(mode+'_base',facts,'sat')
        accepted=[]
        for v in product((0,1),repeat=3):
            p,b,a=v
            ok=(mode=='free' or (b==a and (mode=='transfer' or
                       (a==1 and (mode=='localized' or p==1)))))
            assignment='(and '+' '.join(f'(= {k} {x})' for k,x in zip('pba',v))+')'
            s.test(mode+'_'+''.join(map(str,v)),{**facts,'point':assignment},
                   'sat' if ok else 'unsat')
            if ok:
                accepted.append(assignment)
        s.test(mode+'_blocked',{**facts,'outside_projection':'(not (or '+
               ' '.join(accepted)+'))'},'unsat',True)
    s.save()


def counts(dest):
    s=Study(dest,'x y z h')
    # x is the disputed yearling count and y the missing additional contribution.
    core={'Df1325_pe_examples':'(or (= x 4) (= x 7) (= x 8))',
          'possible_contribution':'(>= y 0)'}
    last={'total_517_all':'(= 517 (+ 393 x y))'}
    s.test('open',core,'sat')
    s.test('closed',{**core,**last},'sat')
    s.test('no_closure',{**core,'separate':'(not (= 517 (+ 393 x y)))'},'sat')
    points=[]
    for interest in (4,7,8):
        y=124-interest
        point=f'(and (= x {interest}) (= y {y}))'
        s.test('closed_'+str(interest),{**core,**last,'point':point},'sat')
        points.append(point)
    s.test('block_all',{**core,**last,'outside':'(not (or '+' '.join(points)+'))'},'unsat',True)
    s.test('unknown_pe',{**last,'other_pe':'(= x 17)','nonnegative':'(>= y 0)'},'sat')
    s.test('other_entries',{**core,'more':'(>= h 0)','sum':'(= 517 (+ 393 x y h))',
                            'outside':'(= y 100)'},'sat')
    for label,m in [('exclude_pe',393),('male',281)]:
        other={'other_membership':f'(= (+ {m} y) 517)'}
        s.test(label,other,'sat')
        s.test(label+'_blocked',{**other,'outside':f'(not (= y {517-m}))'},'unsat',True)
    # x,y,z now lower bounds in heads. All three must belong for this contradiction.
    forced={'Da5234':'(>= x 80)','Dd1376':'(>= y 70)','De1381':'(>= z 192)',
            'Dn1096_capacity':'(<= (+ x y z) 330)'}
    s.test('puna_pool',forced,'unsat',True)
    # Removing the upper-line party may retain Da1588, even with the two
    # damaged Dd quantities at their visible minima, at least 51 and 21.
    without={'visible_others':'(= x (+ 80 70 100 51 21))','still_missing':'(>= h 0)',
             'Dn1096_capacity':'(<= (+ x h) 330)'}
    s.test('puna_no_upper',without,'sat')
    s.test('puna_no_upper_high',{**without,'nine_more':'(>= h 9)'},'unsat',True)
    s.save()


def generate(dest):
    maps(dest/'maps')
    choices(dest/'choices')
    counts(dest/'counts')


if __name__=='__main__':
    generate(Path(sys.argv[1]))
