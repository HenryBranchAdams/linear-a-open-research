"""HT 86, 95 and 106. Test common units and scope, never assume flow."""
from fractions import Fraction as Q
from pathlib import Path
from tempfile import TemporaryDirectory
import json
import sys
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parents[1]/'056'))
from cases import Study

# B = value of a b.2 onward unit in a.1 units, U and L for the two 86
# blocks respectively. V is the independent scale after SA-RU on b.1.
# A numeral at that spot can have any positive scale when counted.
DOMAIN=dict(unit_b='(> B 0)',upper_86='(> U 0)',lower_86='(> L 0)',b1='(> V 0)')
SAME=dict(b_same='(= B 1)',upper_same='(= U 1)',lower_same='(= L 1)',b1_same='(= V 1)')
TERMS=dict(
    KU_NI_SU=('(* 20 U)','10','(* 10 B)'),
    DI_DE_RU=('(* 20 U)','10','(* 10 B)'),
    DA_ME=('(* 20 L)','10','(* 10 B)'),
    MI_NU_TE=('(* 20 L)','10','(* 10 B)'),
    SA_RU=('(* 20 U)','20','(* 10 V)'),
    merged_QA_QE=('(* 10 U)','7','(* 10 B)'))


def label(i,k,relation='=',fee=None):
    row=TERMS[k]
    other=' '.join(a for j,a in enumerate(row) if j!=i)
    if fee:
        other+=' '+fee
    return f'({relation} {row[i]} (+ {other}))'


def run(out):
    st=Study(out,'B U L V J X R Y W Z P T E')
    def test(name,c,good=True):
        st.test(name,c,'sat' if good else 'unsat',core=not good)

    test('units_open',DOMAIN)
    for i,whole in enumerate(('HT86','HT95a','HT95b')):
        aligned={k:label(i,k) for k in list(TERMS)[:4]}
        allfive=aligned|dict(SA_RU=label(i,'SA_RU'))
        same_b=dict(scope_continuous='(= V B)')
        test(whole+'_four_same',DOMAIN|SAME|aligned,i==0)
        test(whole+'_four_open',DOMAIN|aligned)
        test(whole+'_all_same',DOMAIN|SAME|allfive,False)
        test(whole+'_all_open',DOMAIN|same_b|allfive,False)
        # a different article on b.1, still an additive contributor to
        # this very account. This costs a fourth independent relative scale.
        test(whole+'_all_b1_distinct',DOMAIN|allfive,True)
        test(whole+'_all_with_deficiencies',DOMAIN|SAME|
             {k:label(i,k,'>=') for k in allfive},False)
        test(whole+'_nonconstant_error',DOMAIN|same_b|dict(
             on_D=label(i,'DI_DE_RU'),on_S=label(i,'SA_RU')),False)
        test(whole+'_all_signed_fee',DOMAIN|same_b|dict(
             on_D=label(i,'DI_DE_RU',fee='E'),
             on_S=label(i,'SA_RU',fee='E')),False)
    upper=dict(DI_DE_RU=label(0,'DI_DE_RU'))
    lower=dict(DA_ME=label(0,'DA_ME'))
    fixed=DOMAIN|upper|lower
    test('same_charge_whole',DOMAIN|dict(cont='(= V B)',
        DI_DE_RU='(= (* 20 U) (+ 10 (* 10 B) E))',
        SA_RU='(= (* 20 U) (+ 20 (* 10 V) E))'),False)
    test('outside_b1',fixed)
    test('outside_b1_nonidentity',fixed|dict(different='(not (= B 1))'))
    test('outside_b1_unequal_86',fixed|dict(different='(not (= L U))'),False)
    test('outside_b1_merge_QA',fixed|dict(merge_QA_QE=label(0,'merged_QA_QE')),False)
    exhaustive=fixed|dict(a_exhausts_S='(= (* 20 U) 20)')
    test('b1_excluded_a_only',exhaustive)
    test('b1_excluded_other_conversion',exhaustive|dict(
         alternative='(not (and (= U 1) (= L 1) (= B 1)))'),False)
    test('b1_omitted_part',fixed|dict(S_missing='(= (* 20 U) (+ 20 E))',
        other='(> E 0)',costly='(= B 2)'))
    test('b1_omitted_part_B_under_one',fixed|dict(S_missing='(= (* 20 U) (+ 20 E))',
        nonnegative='(>= E 0)',cheap='(< B 1)'),False)
    test('b1_distinct_relative_value',fixed|dict(as_charge='(= (* 20 U) (+ 20 (* 10 V)))',
        different='(not (= B (+ V 1)))'),False)
    test('b1_same_no_overage',fixed|SAME|dict(no_overpayment='(>= (* 20 U) (+ 20 (* 10 V)))'),False)
    test('b1_same_overage',fixed|SAME|dict(overpayment='(= (+ (* 20 U) E) (+ 20 (* 10 V)))'))
    test('b1_same_under_ten_overage',fixed|SAME|dict(
         overpayment='(= (+ (* 20 U) E) (+ 20 (* 10 V)))',under='(< E 10)'),False)
    # A rate would forecast ten for all five followers including the
    # otherwise unmatched final QE-RA2-U. It does not equate QA with QE.
    rate=dict(saru='(= R 10)',next='(= X R)',end='(= Y R)')
    test('b1_tariff',rate|dict(next_seen='(= X 10)',end_seen='(= Y 10)'))
    test('b1_tariff_other_end',rate|dict(other='(not (= Y 10))'),False)
    test('b1_independent_other_end',dict(saru='(= R 10)',next_seen='(= X 10)',other='(not (= Y 10))'))
    test('same_tariff_on_a',rate|dict(end_seen='(= Y 7)'),False)

    # HT 106. X = top *303 amount, Y and P the adjacent SI amounts.
    # GORILA V 74 makes 6 a floor. J is not fixed to a half.
    top=dict(HT106_1='(>= X 6)',J_positive='(> J 0)',J_fraction='(< J 1)',
             SI_first='(= Y (+ 5 J))',SI_second='(= P 1)')
    closure=dict(whole_303='(= X (+ Y P))')
    test('ht106_observations',top)
    test('ht106_exhaustive',top|closure)
    test('ht106_independent',top|dict(no_closure='(not (= X (+ Y P)))'))
    test('ht106_exhaustive_not_J',top|closure|dict(no_J='(not (= X (+ 6 J)))'),False)
    for n in (6,7):
        test(f'ht106_{n}_exact',top|closure|dict(end=f'(= X {n})'),False)
        test(f'ht106_{n}_independent',top|dict(end=f'(= X {n})'))
        test(f'ht106_{n}_signed',top|dict(end=f'(= X {n})',remainder='(= X (+ Y P E))',nonnegative='(>= E 0)'),n==7)
        test(f'ht106_{n}_conversion',top|dict(end=f'(= X {n})',half='(= (* 2 J) 1)',
            per_SI='(= (* 2 X) (* 13 R))',positive='(> R 0)'))
    test('ht106_unknown_terminal_fraction',top|closure|dict(
         other_tail='(= X (+ 6 T))',different='(not (= T J))'),False)
    test('ht106_round_down_if_six',top|dict(drop='(and (<= X (+ Y P)) (< (+ Y P) (+ X 1)))',six='(= X 6)'))
    # Second entry after the ruling. Z and W are lower bounds. E is one
    # or several unseen amounts. Do not label the DA-[ ] restoration secure.
    bottom=dict(HT106_3='(>= Z 8)',HT106_4='(>= W 3)')
    extension=bottom|dict(same_rule='(= Z (+ W E))',missing_nonnegative='(>= E 0)')
    test('ht106_bottom_independent',bottom)
    test('ht106_bottom_visible_only',extension|dict(no_other='(= E 0)'))
    test('ht106_bottom_visible_only_small',extension|dict(no_other='(= E 0)',small='(< W 8)'),False)
    test('ht106_bottom_eight_three',extension|dict(eight='(= Z 8)',three='(= W 3)'))
    test('ht106_bottom_eight_three_not_five',extension|dict(eight='(= Z 8)',three='(= W 3)',other='(not (= E 5))'),False)
    test('ht106_bottom_one_other',extension|dict(one='(= E 1)'))
    test('ht106_bottom_one_small',extension|dict(one='(= E 1)',small='(< W 7)'),False)
    test('ht106_pair_equal_open',top|bottom|dict(equal_whole='(= Z X)'))
    test('ht106_pair_equal_closed',top|bottom|closure|dict(equal_whole='(= Z X)'),False)
    test('ht106_pair_equal_under_eight',top|bottom|dict(
         top_lt8='(< X 8)',equal_whole='(= Z X)'),False)
    st.save()


def verify():
    expected=HERE/'ht'
    with TemporaryDirectory() as t:
        out=Path(t)/'ht'
        run(out)
        assert {p.name:p.read_bytes() for p in (out/'queries').glob('*')}=={
            p.name:p.read_bytes() for p in (expected/'queries').glob('*')}
        assert json.loads((out/'results.json').read_text())==json.loads((expected/'results.json').read_text())


if __name__=='__main__':
    if sys.argv[1:]==['--write']:
        run(HERE/'ht')
    else:
        assert len(sys.argv)==1
        verify()
