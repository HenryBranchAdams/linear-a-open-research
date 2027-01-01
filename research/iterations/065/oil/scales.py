"""C065. HT 14 and 28 with open scales, missing terms and corrected readings."""
import json
from pathlib import Path
import sys
from tempfile import TemporaryDirectory

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parents[1]/'056'))
from cases import Study


def run(folder):
    st=Study(folder,'J L T B X Y Z N V O R A D I W U G M H P K S')
    def test(label,clauses,sat=True):
        st.test(label,clauses,'sat' if sat else 'unsat',core=not sat)
    def both(label,base,claim,sat=True,notsat=True):
        test(label,base|dict(claim=claim),sat)
        test(label+'_not',base|dict(negated='(not '+claim+')'),notsat)

    # X and Y in this section are whole-face A608 totals. A, D the
    # AB30 and AB131a totals on a. N, V the B-equivalent totals on b.
    # O is a pooled A302 amount. B converts one b unit to a units.
    obs=dict(scale='(> B 0)',a_SA_DI='(= X (+ 1 3 I))',a_last_DI='(= I 10)',
         b_SA_WI_DI='(= Y (* 8 B))',a_NI='(= A 2)',b_NI='(= N (* 8 B))',
         a_VIN='(= D (+ 3 6))',b_VIN='(= V (* 13 B))')
    same=dict(same_scale='(= B 1)')
    limited=dict(twofold='(and (<= 1 (* 2 B)) (<= B 2))')
    fractions=dict(J_frac='(and (> J 0) (< J 1))',L_frac='(and (> L 0) (< L 1))')
    pooled=dict(a_extra_oil='(= O (+ X 2 J 1 L))')|fractions
    sa=dict(SA_D='(= X 1)',SA_D_b='(= Y (* 5 B))',SA_N='(= A 2)',
            SA_N_b='(= N (* 2 B))',SA_V='(= D 3)',SA_V_b='(= V (* 4 B))',positive='(> B 0)')
    test('28_observed',obs|same|pooled)
    equal='(and (= X Y) (= A N) (= D V))'
    both('28_ratio_free',obs,equal,False)
    both('28_SA_ratio_free',sa,equal,False)
    both('28_absolute_change',obs|same,'(and (= (- X Y) (- A N)) (= (- A N) (- D V)))',False)
    both('28_SA_absolute_change',sa|same,'(and (= (- X Y) (- A N)) (= (- A N) (- D V)))',False)
    for side,rel in [('a','>='),('b','<=')]:
        def test_order(oil='X'):
            return f'(and ({rel} {oil} Y) ({rel} A N) ({rel} D V))'
        t='28_'+side+'_upper'
        both(t,obs|same,test_order(),False)
        # Omit any disputed AB131a on either face or its tail.
        both(t+'_no_VIN',obs|same,f'(and ({rel} X Y) ({rel} A N))',False)
        both(t+'_SA',sa|same,test_order(),side=='b',side!='b')
        both(t+'_free',obs,test_order())
        both(t+'_scale_two',obs|limited,test_order(),side=='b')
        both(t+'_all_oils_scale_two',obs|pooled|limited,test_order('O'),False)
        both(t+'_all_oils_open',obs|pooled,test_order('O'))
        both(t+'_joint',obs|dict(strict_sa_DI=f'({rel} 1 (* 5 B))',
             strict_sa_NI=f'({rel} 2 (* 2 B))',strict_sa_VIN=f'({rel} 3 (* 4 B))'),
             test_order(),True,side=='b')
        sensitivity={k:v for k,v in obs.items() if k!='a_last_DI'}|same
        both(t+'_without_I',sensitivity|dict(outside='(= I 0)'),test_order(),side=='b',side!='b')
        # Earlier erased item modeled only conditionally, preceding the
        # surviving VIN 6 in that same location. Do not add both.
        prior={k:v for k,v in obs.items() if k not in ('b_SA_WI_DI','b_VIN')}
        prior|=same|dict(b_before='(= V 7)',additional_A608='(= Y (+ 8 Z))',
                         nonnegative='(>= Z 0)')
        both(t+'_before_open_DI',prior,test_order(),False)
        both(t+'_before_DI_2',prior|dict(old='(= Z 2)'),test_order(),False)
        # Canceled DI 2 counted instead of VIN 6 can still leave the
        # constraints incomplete. Two additional VIN units would be needed
        # if the erased oil were large enough and b were the whole.
    test('28_a_upper_max_scale',obs|dict(oil='(>= X Y)',fig='(>= A N)',wine='(>= D V)',
         greater='(> (* 4 B) 1)'),False)
    test('28_a_upper_endpoint',obs|dict(oil='(>= X Y)',fig='(>= A N)',wine='(>= D V)',
         endpoint='(= (* 4 B) 1)'))
    test('28_b_upper_min_scale',obs|dict(oil='(<= X Y)',fig='(<= A N)',wine='(<= D V)',
         lower='(< (* 4 B) 7)'),False)
    test('28_b_upper_endpoint',obs|dict(oil='(<= X Y)',fig='(<= A N)',wine='(<= D V)',
         endpoint='(= (* 4 B) 7)'))
    test('28_b_pooled_min_scale',obs|pooled|dict(oil='(<= O Y)',
         lower='(<= (* 8 B) 17)'),False)
    test('28_a_joint_min_correction',obs|dict(oil='(>= X Y)',fig='(>= A N)',
         sa='(>= 1 (* 5 B))',greater='(> (* 5 B) 1)'),False)
    for i in (False,True):
        z='no' if not i else 'with'
        b={k:v for k,v in obs.items() if k!='a_last_DI'}|same|dict(I_scope='(= I '+('10' if i else '0')+')')
        both('28_'+z+'_I_pooled_at_par',b|pooled,'(<= O Y)',not i,True)
    missing_a=obs|same|dict(n='(>= (+ A R) N)',v='(>= (+ D W) V)',x='(>= X Y)')
    missing_b=obs|same|dict(n='(<= A N)',v='(<= D V)',x='(<= X (+ Y R))')
    both('28_unwritten_a',missing_a,'(and (= R 6) (= W 4))')
    test('28_unwritten_a_too_small',missing_a|dict(less='(or (< R 6) (< W 4))'),False)
    both('28_unwritten_b',missing_b,'(= R 6)')
    test('28_unwritten_b_too_small',missing_b|dict(less='(< R 6)'),False)
    base=fractions|dict(before='(= P (+ 2 J 1 L 1 3))',last='(= I 10)')
    both('28_final_prior_oil',base,'(= I P)',False)
    both('28_final_prior_with304',base,'(= I (+ P 2))')
    both('28_final_prior_induced',base|dict(include304='(= I (+ P 2))'),
        '(= (+ J L) 1)',True,False)
    test('28_final_prior_Jhalf_Lsmall',base|dict(include304='(= I (+ P 2))',
          half='(= (* 2 J) 1)',small='(< L J)'),False)

    # S=+1 inflow (starting stocks 40 before the first face), S=-1 issue. Same
    # observations, unrelated posting status, exact A608, NI and VIN view.
    history=obs|same|dict(direction='(or (= S 1) (= S (- 1)))',
        stocks='(and (>= K 0) (>= H 0) (>= U 0))',
        # (a+b)=22,10,22. K,H,U are closing stocks in three pools.
        all_DI='(= K (+ 40 (* 22 S)))',all_NI='(= H (+ 40 (* 10 S)))',
        all_VIN='(= U (+ 40 (* 22 S)))')
    both('28_histories',history,'(= S 1)')

    # HT 14 second vector. G is ambiguous only in the counterfactual
    # pre-correction experiment. T is a scale or fee depending on query.
    original=dict(first_G='(= X 30)',first_MI='(= Y 3)',first_DI='(= Z 3)',
                  first_304='(= A 9)',first_olives='(= V 13)')
    second=dict(MI='(= M 5)',DI='(= D 4)',A304='(= R 6)',olives='(= O 14)')
    ratio='(= G (* 5 (+ M D)))'
    complement='(= (+ M D R) 15)'
    first_ratio='(= X (* 5 (+ Y Z)))'
    first_complement='(= (+ Y Z A) 15)'
    third='(= (+ G (* 5 R)) 75)'
    both('14_control',original,f'(and {first_ratio} {first_complement})',True,False)
    for g in (45,47,None):
        name='14_'+str(g if g else 'width_open')
        item=original|second|dict(grain=f'(= G {g})' if g else '(> G 0)')
        test(name+'_base',item)
        both(name+'_oil_rule',item,ratio,g!=47,g!=45)
        both(name+'_complement',item,complement,True,False)
        both(name+'_consequence',item,third,g!=47,g!=45)
        both(name+'_reciprocal',item,'(= (* 6 G) 270)',g!=47,g!=45)
        both(name+'_common_multiplier',item|dict(positive='(> T 0)'),
             '(and (= G (* 30 T)) (= M (* 3 T)) (= D (* 3 T)) (= R (* 9 T)) (= O (* 13 T)))',False)
        both(name+'_flat_change',item,'(and (= (- G X) T) (= (- M Y) T) (= (- D Z) T) (= (- R A) T))',False)
        both(name+'_first_upper',item,'(and (>= X G) (>= Y M) (>= Z D) (>= A R) (>= V O))',False)
        both(name+'_second_upper',item,'(and (<= X G) (<= Y M) (<= Z D) (<= A R) (<= V O))',False)
        both(name+'_pooled_endpoint',item,'(and (<= X G) (<= (+ Y Z A) (+ M D R)) (<= V O))',True,g is None)
    both('14_predict_width',second|dict(rule=ratio),'(= G 45)',True,False)
    both('14_no_width_no_rule',second|dict(positive='(> G 0)'),'(= G 45)')
    both('14_predict_304',dict(grain='(= G 45)',rule=ratio,complement=complement),
        '(= R 6)',True,False)
    both('14_split_unfixed',dict(grain='(= G 45)',rule=ratio,complement=complement,
        positive='(and (> M 0) (> D 0))'),'(and (= M 5) (= D 4))')
    # 21, T = the entire proper JE tail. No conversion needed.
    h21=dict(grain='(= G 161)',u='(= U 11)',e='(= W (+ 3 T))',
         A304='(= R (+ 7 T))',tail='(and (> T 0) (< T 1))')
    both('21_rate',h21,'(= G (* 5 (+ U W)))',False)
    both('21_complement',h21,'(= (+ U W R) 15)',False)
    both('21_consequence',h21,third,False)
    both('21_double15',h21,'(= (+ U W R) 30)',False)
    # Even different readings of the two proper tails and explicit
    # first oil 10 rather than 11 (line-wrap sensitivity) cannot help.
    diff=dict(grain='(= G 161)',u='(or (= U 10) (= U 11))',e='(= W (+ 3 T))',
          A304='(= R (+ 7 J))',t='(and (> T 0) (< T 1))',j='(and (> J 0) (< J 1))')
    both('21_rate_detached',diff,'(= G (* 5 (+ U W)))',False)
    both('21_complement_detached',diff,'(= (+ U W R) 15)',False)
    st.save()


def verify():
    with TemporaryDirectory() as t:
        out=Path(t)/'models'
        run(out)
        for part in ('results.json','queries'):
            a,b=(p/part for p in (out,HERE/'models'))
            if part.endswith('.json'):
                assert json.loads(a.read_bytes())==json.loads(b.read_bytes())
            else:
                assert {p.name:p.read_bytes() for p in a.iterdir()}=={p.name:p.read_bytes() for p in b.iterdir()}


if __name__=='__main__':
    if sys.argv[1:]==['--write']:
        run(HERE/'models')
    else:
        assert len(sys.argv)==1
        verify()
