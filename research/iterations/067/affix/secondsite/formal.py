"""Scope, disjoint groups, redundant entry and converted units."""
from pathlib import Path
from tempfile import TemporaryDirectory
import json
import sys
from fractions import Fraction as Q
from panels import LEDGER
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parents[2]/'056'))
from cases import Study


def model(folder):
    s=Study(folder,'A B C D E F G K U V X Y R T M Z J W H')
    def check(key,obs,ok=True):
        s.test(key,obs,'sat' if ok else 'unsat',core=not ok)

    # Partition: K people associated with X (first, under PA₃-NI).
    # U = marked quantity per person. Whole feasible sizes 1..65.
    # A..G = number in each of the seven groups assigned to X.
    pairs=' '.join(f'(and (= K {k}) (= X (* {k} U)) (= Y (* {66-k} U)))' for k in range(1,66))
    split=dict(fixed_total_equal_rate=f'(or {pairs})',unit='(> U 0)',
               first='(>= X 33)',second='(= Y 33)')
    exact=split|dict(equal='(= X Y)')
    partial=split|dict(proper='(< X 34)')
    check('panel_base',split)
    check('panel_equal',exact)
    check('panel_continues',split|dict(tail='(> X 33)'))
    check('panel_proper',partial)
    check('panel_proper_positive',partial|dict(tail='(> X 33)'),False)
    check('panel_next',split|dict(next='(= K 34)',low='(= (* 16 X) 561)'))
    check('panel_cheaper',split|dict(higher='(> X 33)',low='(< (* 16 X) 561)'),False)
    check('panel_equal_rate_one',exact|dict(other='(not (= U 1))'),False)
    check('panel_half',split|dict(half='(= (* 2 U) 1)'),False)
    check('panel_own',split|dict(own='(= K 12)'),False)
    rows={f'row_{c}':f'(or (= {c} 0) (= {c} {v}))' for c,v in zip('ABCDEFG',LEDGER)}
    rows['assigned']='(= (+ A B C D E F G) K)'
    rows['P']='(= B 12)'
    fixed=rows|dict(group='(= K 33)')
    check('group_fixed',fixed)
    check('group_separate',fixed|dict(separate='(= A 0)'),False)
    check('group_DASIsame',fixed|dict(together='(= D 24)'),False)
    blocks=[]
    for i,vec in enumerate(((12,12,0,0,5,0,4),(12,12,6,0,0,3,0))):
        projection='(and '+' '.join(f'(= {c} {v})' for c,v in zip('ABCDEFG',vec))+')'
        check(f'group_solution_{i}',fixed|dict(project=projection))
        blocks.append('(not '+projection+')')
    check('group_other',fixed|dict(block='(and '+' '.join(blocks)+')'),False)
    change=rows|dict(separate='(= A 0)')
    check('group_expand',change|split)
    check('group_bound',change|split|dict(cap='(< (* 5 X) 198)'),False)
    check('group_min',change|split|dict(edge='(= (* 5 X) 198)'))
    # Shared unmarked unit. H is an optional fraction at the total.
    close=dict(counting='(or (= M 0) (= M 10) (= M 20))',
               visible='(or (= T 1060) (= T 1070))',fraction='(and (>= H 0) (< H 1))',
               at_par='(= (+ 976 X Y M 3 5) (+ T H))')
    check('group_close',close|split)
    check('group_close_larger',close|split|dict(tail='(> X 33)'),False)
    check('group_close_lower',close|split|dict(small='(= T 1060)'))
    check('group_close_upper',close|split|dict(high='(= T 1070)'))
    check('group_open_total',close|split|dict(fraction='(>= H 0)',tail='(> X 33)'))

    # Independent panels each reproducing the whole population.
    repeat=dict(population='(= K 66)',one='(= X 33)',two='(= Y 33)',
                per_head='(and (= (* 66 U) X) (= (* 66 U) Y))')
    check('round_two_complete',repeat|close)
    check('round_rate_different',repeat|dict(other='(not (= (* 2 U) 1))'),False)
    # DA-RI-DA vs PA₃-NI, both on their own twelve.
    label=dict(personal='(= X (* 12 U))',first='(>= X 33)')
    check('label',label)
    for n in (2,4,6,12):
        check(f'label_same_{n}',label|dict(direct=f'(= (* 12 U) {n})'),False)
    check('label_different',label|dict(another='(= (* 12 V) 2)'))
    check('label_factor',label|dict(another='(= (* 12 V) 4)',small='(<= U (* 8 V))'),False)
    check('label_half',label|dict(half='(= (* 2 U) 1)'),False)
    check('label_one',label|dict(one='(= U 1)'),False)

    # Single charge (X = 33) in another unit R > 0. HT 102 can treat
    # every one of the other 28 as marked if R > 1, all as plain if R <= 1.
    # Z = proper continuation in the total's unit, zero for exact duplicate.
    # M denotes extras in 102 in plain units. T is open above 1060.
    solo=dict(rate='(> R 0)',close='(>= T 1060)',first='(= X 33)',
        top='(<= T (+ 976 (* 33 R) Z M (ite (> R 1) (* 28 R) 28)))',
        extras='(= M 0)',continuation='(and (>= Z 0) (< Z R))')
    high=dict(positive_tails='(=> (>= R 1) (< (+ 128 (* 31 R)) 165))')
    check('one_base',solo)
    check('one_hi_alone',high|dict(rate='(> R 0)'))
    check('one_duplicate',solo|dict(exact='(= Z 0)'))
    check('one_at_par',solo|dict(unit='(= R 1)'),False)
    check('one_cheap',solo|dict(small='(<= R 1)'),False)
    check('one_high',solo|high,False)
    for drop in range(3):
        rate=f'(=> (>= R 1) (< (+ {128-2*drop} (* 31 R)) 165))'
        n=37+2*drop
        bounds=solo|dict(positive_tails=rate)
        check(f'one_even_skipping_{drop}',bounds,False)
        check(f'one_exact_margin_{drop}',bounds|dict(continuation='(= Z 0)',
             extras=f'(<= (* 31 M) {84*31-61*n})'),False)
        check(f'one_loose_margin_{drop}',bounds|dict(
             extras=f'(<= (* 31 M) {84*31-62*n})'),False)
    check('one_no_high_total',solo|dict(continuation='(= Z 0)',rate='(= (* 33 R) 56)'))
    check('one_at_par_minimal_extra',solo|dict(unit='(= R 1)',continuation='(= Z 0)',extras='(= M 23)'))
    # Exact rational reconstructed examples, low 16 and high 26.
    # W = E. The chart values are sensitivity witnesses only.
    witnesses=[
        ('one_sixteen',21,Q(56,33),Q(1,4),Q(167,1792),Q(1,32),976+28,33),
        ('two_twenty_six',31,Q(42,37),Q(1,3),Q(13,48),Q(1,8),976,74)]
    for key,m,r,j,e,f,base,b in witnesses:
        assert 128+3*j+f+(m+j+e)*r==165 and 0<f<e<j and j+e<1
        assert base+b*r==1060
        case=dict(rate=f'(= (* {r.denominator} R) {r.numerator})',
                  chart=f'(and (= (* {j.denominator} J) {j.numerator}) (= (* {e.denominator} W) {e.numerator}) (= (* {f.denominator} F) {f.numerator}))',
                  high=f'(= (+ 128 (* 3 J) F (* {m} R) (* (/ {r.numerator} {r.denominator}) (+ J W))) 165)',
                  close=f'(= (+ {base} (* {b} R)) 1060)')
        check(key,case)
        for direction in (-1,1):
            move=dict(start='(= K 1060)',end='(= T (+ K (* H 1060)))',
                      stock='(and (>= T 0) (<= T 2120))',
                      flow='(= H 1)' if direction==1 else '(= H (- 1))')
            check(key+('_in' if direction==1 else '_out'),case|move)
    s.save()


def verify():
    with TemporaryDirectory() as tmp:
        folder=Path(tmp)/'proof'
        model(folder)
        stored=HERE/'proof'
        assert {p.name:p.read_bytes() for p in (folder/'queries').glob('*')}=={
            p.name:p.read_bytes() for p in (stored/'queries').glob('*')}
        assert json.loads((folder/'results.json').read_text())==json.loads((stored/'results.json').read_text())


if __name__=='__main__':
    if sys.argv[1:]==['--write']: model(HERE/'proof')
    else:
        assert len(sys.argv)==1
        verify()
