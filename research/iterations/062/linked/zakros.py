"""Test shared stages and common or converted written units at Zakros.

Conditional readings and references in ZAKROS.md. All variables are rational
witnesses in quantifier-free linear real arithmetic. T and U are the amount
of each disputed mark in converted units. Every rescaled positive witness
is divided back to the original units and checked with fractions.Fraction.
"""
from fractions import Fraction as Q
from itertools import product
from math import floor,ceil
from pathlib import Path
from tempfile import TemporaryDirectory
import json
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parents[1]/'056'))
from cases import Study
from engine import read,ev

# 4, 5 and 15. Exact sources III 149, 155, 183, 185 and V 79.
KEY = ('A','B','C')
NAMES = ('za4','za5','za15')
X = ('(* 13 A)','(* 20 B)','(* 6 C)')       # Iᵇ-NU-MA-RE
Y = ('(* 5 A)','(+ B T)','(+ (* 2 C) U)')  # SI-PI?-KI
QES = ('(* 4 A)','M','(* 57 C)')          # QE-SI-*79-E
KAD = ('(* 3 A)','N','(* 3 C)')           # KA-DI
SCALES = {v+'_scale_positive':f'(> {v} 0)' for v in KEY}
PROPER = dict(z5_positive='(> T 0)',z5_proper='(< T B)',
              z15_fraction_or_stop='(>= U 0)',z15_proper='(< U C)')
DOMAIN = dict(SCALES,**PROPER)
IDENTICAL = {v+'_in_same_units':f'(= {v} 1)' for v in KEY}
EXACT = dict(no_adjustment='(= F 0)')
ONE = dict(one_unit='(= F 1)')
NONNEG = dict(common_nonnegative='(>= F 0)')
BRIDGE = dict(z5_QE_unknown='(>= M 0)',z5_KA_unknown='(>= N 0)')
CLOSING = dict(exhaustive_exact='(= (+ (* 95 C) U) (+ (* 78 C) (* 17 C)))')
HALF = dict(z5_half='(= (* 2 T) B)')
UNIT = dict(DOMAIN,**IDENTICAL)


def eq(amounts,i,fee='F'):
    source = ' '.join(e for j,e in enumerate(amounts) if j!=i)
    return f'(= {amounts[i]} (+ {source} {fee}))'


def fraction(q):
    assert q>=0
    if q.denominator==1:
        return str(q.numerator)
    return f'(/ {q.numerator} {q.denominator})'


def point(var,q):
    return f'(* {fraction(Q(q))} {var})'


def original(answer,improper=False):
    v = {k:Q(x) for k,x in answer['values'].items()}
    A,B,C,T,U,M,N = (v[k] for k in 'ABCTUMN')
    assert min(A,B,C)>0
    j5,j15,q5,k5 = T/B,U/C,M/B,N/B
    assert 0<j5<=1 and 0<=j15<1
    assert (j5==1) == improper
    assert (j5*B,j15*C,q5*B,k5*B)==(T,U,M,N)
    # M,N need not be meaningful if no bridge is being asserted.
    return dict(z5_tail=str(j5),z15_tail=str(j15),q5=str(q5),k5=str(k5))


def separate(i,which=('X','Y','QES','KAD'),bound=True):
    pairs = dict(X=X,Y=Y,QES=QES,KAD=KAD)
    p = {k+'_same_whole':eq(pairs[k],i) for k in which}
    if bound:
        p['whole_sets_unit']=f'(= {KEY[i]} 1)'
    if 'QES' in which or 'KAD' in which:
        p.update(BRIDGE)
    return p


def intervals(f):
    # Assume ZA 15 whole and no fractional tail there.
    # 13A + 20B = 6-f, 5A + B + T = 2-f with 0 < T < B
    # hence (4+8f)/87 < B < (4+8f)/74.
    low,high=Q(4+8*f,87),Q(4+8*f,74)
    def missing(b):
        a=(6-f-20*b)/13
        return (57-f-4*a)/b,(3-f-3*a)/b
    # Both strictly decrease on this interval for f=0 and f=1.
    return dict(B=(low,high),M=tuple(x[0] for x in (missing(high),missing(low))),
                N=tuple(x[1] for x in (missing(high),missing(low))))


def integer_candidates(f):
    lo,hi=intervals(f)['N']
    for n in range(floor(lo)+1,ceil(hi)):
        b=Q(21-10*f,13*n-60)
        a=(6-f-20*b)/13
        j=(2-f-5*a-b)/b
        m=(57-f-4*a)/b
        assert 0<j<1 and min(a,b)>0
        assert 13*a+20*b+f==6 and 5*a+(1+j)*b+f==2
        assert 4*a+m*b+f==57 and 3*a+n*b+f==3
        yield dict(A=a,B=b,J=j,QE=m,KA=Q(n))


def run(out):
    st=Study(out,'A B C T U F M N R S G H')
    recovered={}
    def test(name,clauses,ok=True):
        st.test(name,clauses,'sat' if ok else 'unsat',core=not ok)
        a=st.answers[name]
        if ok:
            v={k:Q(x) for k,x in a['values'].items()}
            assert all(ev(read(x),v) for x in clauses.values())
            if DOMAIN.keys()<=clauses.keys():
                r=original(a,improper=name=='change_stage_full_recap_if_z5_tail_one')
                if not BRIDGE.keys()<=clauses.keys():
                    del r['q5'],r['k5']
                recovered[name]=r

    test('unit_observations',UNIT)
    for i,name in enumerate(NAMES):
        both=separate(i,('X','Y'),False)
        u=UNIT|both
        test(name+'_unit_exact',u|EXACT,False)
        test(name+'_unit_charge',u|ONE,False)
        test(name+'_unit_signed_common',u,False)
        test(name+'_unit_independent_exclusions',UNIT|dict(
             X_role=eq(X,i,'R'),Y_role=eq(Y,i,'S'),X_release='(>= R 0)',Y_release='(>= S 0)'),False)
        test(name+'_unit_only_X',UNIT|ONE|dict(X_role=eq(X,i)),i==1)
        test(name+'_unit_only_Y',UNIT|ONE|dict(Y_role=eq(Y,i)),i==0)
        test(name+'_outside_joint_rule',UNIT|dict(free='(not (and '+eq(X,i)+' '+eq(Y,i)+'))'))
        # Force the same stage for all entries. Extra positive scales cost two
        # continuous parameters. First use the two complete rows, then carry
        # over every overlapping labeled quantity from the same tablets.
        scaled=DOMAIN|separate(i)
        test(name+'_scale_free_xy',DOMAIN|separate(i,('X','Y'))|EXACT,i!=1)
        for model,fee in (('strict',EXACT),('plus_one',ONE),('nonnegative',NONNEG)):
            test(name+'_scaled_'+model,scaled|fee,i==2)
        independent=DOMAIN|BRIDGE|dict(unit=f'(= {KEY[i]} 1)',
            X_role=eq(X,i,'R'),Y_role=eq(Y,i,'S'),QE_role=eq(QES,i,'G'),KA_role=eq(KAD,i,'H'),
            by_label='(and (>= R 0) (>= S 0) (>= G 0) (>= H 0))')
        test(name+'_scaled_free_by_label',independent|CLOSING)
        # Dividing by the chosen B or C reverses no inequalities.
        test(name+'_scaled_x_absent',DOMAIN|separate(i,('Y','QES','KAD'))|EXACT,
             True)
        test(name+'_scaled_y_absent',DOMAIN|separate(i,('X','QES','KAD'))|EXACT,
             True)
    # Exchange labels on one or both other objects. Exact arithmetic here is
    # independent of SMT. A charged cell can close only if the recorded residual
    # is exactly the chosen charge. For the half convention both fractions sum
    # to one, even if their column is reversed in different source tablets.
    permuted=[]
    for shift_b,shift_c in product((0,1),repeat=2):
        x,y=list(X),list(Y)
        vals=[[Q(13),Q(5)],[Q(20),Q(3,2)],[Q(6),Q(5,2)]]
        for j,shift in enumerate((0,shift_b,shift_c)):
            if shift:
                x[j],y[j]=y[j],x[j]
                vals[j].reverse()
        for i,name in enumerate(NAMES):
            res=[2*vals[i][k]-sum(a[k] for a in vals) for k in (0,1)]
            permuted.append([shift_b,shift_c,name,*map(str,res)])
            test(f'swap_{shift_b}{shift_c}_{name}',UNIT|dict(X_role=eq(x,i),Y_role=eq(y,i))
                 |HALF|dict(z15_half='(= (* 2 U) C)'),res[0]==res[1])
    # A one-unit discrepancy selected separately by row.
    switched=UNIT|dict(X_za5_whole=eq(X,1),Y_za4_whole=eq(Y,0))
    test('change_stage',switched)
    test('change_stage_not_one',switched|dict(no_one='(not (= F 1))'),False)
    test('change_stage_other_fraction_sum',switched|dict(other='(not (= (+ T U) 1))'),False)
    test('change_stage_same_mark_not_half',switched|dict(same='(= T U)',other='(not (= (* 2 T) 1))'),False)
    test('change_stage_same_mark_half',switched|HALF|dict(same='(= T U)'))
    test('change_stage_full_recap',switched|CLOSING,False)
    test('change_stage_drop_tail',switched|dict(round_down='(and (>= (+ 95 U) 95) (< (+ 95 U) 96))'))
    test('change_stage_full_recap_if_z5_tail_one',switched|dict(z5_proper='(<= T B)')|CLOSING)
    test('change_stage_two_more_rows',switched|BRIDGE|dict(
        QE_za15_whole=eq(QES,2),KA_za5_whole=eq(KAD,1),observed_conditions='(and (= M 52) (= N 7))'))
    for label,x,allowed in [('QE',QES,[52,62]),('KA',KAD,[7])]:
        var='M' if label=='QE' else 'N'
        xscope='(or '+' '.join(eq(x,i) for i in range(3))+')'
        exclude='(and '+' '.join(f'(not (= {var} {n}))' for n in allowed)+')'
        test('changed_'+label+'_other',switched|BRIDGE|dict(whole_anywhere=xscope,outside=exclude),False)
        for n in allowed:
            test('changed_'+label+'_'+str(n),switched|BRIDGE|dict(whole_anywhere=xscope,pin=f'(= {var} {n})'))

    common=DOMAIN|separate(2)
    base=common|EXACT
    test('z15_positive_requires_small_tail',base|dict(large_tail='(>= (* 13 U) 4)'),False)
    test('z15_tail_inside',base|dict(positive='(and (> U 0) (< (* 13 U) 4))'))
    test('z15_both_half',base|HALF|dict(half='(= (* 2 U) C)'),False)
    test('z15_z5_half_z15_stop',base|CLOSING|HALF)
    test('z15_z5_half_other_projection',base|CLOSING|HALF|dict(other=
         '(not (and (= (* 161 A) 62) (= (* 161 B) 8) (= (* 161 M) 8929) (= (* 161 N) 297)))'),False)
    # No charge. Dropping the exact closing keeps the strict lower floors.
    for v,k in [('M',Q(2053,2)),('N',Q(69,2))]:
        test('z15_floor_'+v,base|dict(too_small=f'(<= {v} {point("B",k)})'),False)
    exact=common|CLOSING
    test('fee_arbitrary',exact|NONNEG)
    for v,k in [('M',Q(499,2)),('N',Q(23,4))]:
        test('arbitrary_floor_'+v,exact|NONNEG|dict(too_small=f'(<= {v} {point("B",k)})'),False)
        test('arbitrary_bound_near_'+v,exact|NONNEG|dict(near=f'(< {v} {point("B",k+Q(1,1000))})'))

    projections=[]
    for f,fee in ((0,EXACT),(1,ONE)):
        locked=exact|fee
        test(f'conversion_{f}_base',locked)
        bounds=intervals(f)
        for x,(lo,hi) in bounds.items():
            scale='B' if x in 'MN' else 'C'
            test(f'conversion_{f}_{x}_low',locked|dict(low=f'(<= {x} {point(scale,lo)})'),False)
            test(f'conversion_{f}_{x}_high',locked|dict(high=f'(>= {x} {point(scale,hi)})'),False)
        for a in integer_candidates(f):
            aid=f"integer_{f}_{a['KA']}"
            ka=dict(integral_KA=f"(= N {point('B',a['KA'])})")
            block=(f"(not (and (= A {fraction(a['A'])}) (= B {fraction(a['B'])}) "
                   f"(= T {point('B',a['J'])}) (= M {point('B',a['QE'])})))")
            test(aid,locked|ka)
            test(aid+'_other',locked|ka|dict(different=block),False)
            projections.append(dict(fee=f,**{k:str(v) for k,v in a.items()}))
    both_integral=[r for r in projections if Q(r['QE']).denominator==1]
    assert both_integral==[dict(fee=0,A='12/31',B='3/62',J='1/3',QE='1146',KA='38')]
    # If the whole also has to report a positive allocation for every source
    # group, even a scaled E-*82 would require a slot. This assumption is
    # deliberately stronger than the matched-row test.
    test('whole_named_E82',common|NONNEG|dict(no_row_for_E82='(= (+ (* 50 A) F) 0)'),False)
    # Conditional third label on an alternative segmentation, see ZAKROS.md.
    # 24*S4 + 3*S5 = 248 would require a multiple of 3 to equal 248.
    test('sami_continuous',base|CLOSING|dict(
         pin='(and (= (* 31 A) 12) (= (* 62 B) 3))',possible_terms='(and (>= G 0) (>= H 0))',
         za15_4='(= (+ G H) 4)'))
    assert 248%3==2
    st.save()
    return dict(permutations=permuted,integer_projection=projections,reconstructed=recovered)


def verify():
    with TemporaryDirectory() as t:
        out=Path(t)/'zakros'
        actual=run(out)
        assert actual==json.loads((HERE/'za_details.json').read_text())
        expected=HERE/'za'
        for p in sorted((out/'queries').glob('*.smt2')):
            assert p.read_bytes()==(expected/'queries'/p.name).read_bytes()
        assert len(list((out/'queries').glob('*.smt2')))==len(list((expected/'queries').glob('*.smt2')))
        assert json.loads((out/'results.json').read_text())==json.loads((expected/'results.json').read_text())


if __name__=='__main__':
    if sys.argv[1:]==['--write']:
        data=run(HERE/'za')
        (HERE/'za_details.json').write_text(json.dumps(data,indent=1)+'\n')
    else:
        assert len(sys.argv)==1
        verify()
