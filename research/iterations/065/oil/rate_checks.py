"""C065. SMT checks for component choice and absent/unknown oil amounts."""
import json
import sys
from pathlib import Path
from tempfile import TemporaryDirectory

from scales import Study,HERE
from qe import lower_bounds


def run(folder):
    st=Study(folder,'G M D J L K U X A Q R H S')
    def test(name,c,ok=True):
        st.test(name,c,'sat' if ok else 'unsat',core=not ok)
    def claim(name,c,rule,yes,no):
        test(name,c|dict(rule=rule),yes)
        test(name+'_not',c|dict(other='(not '+rule+')'),no)
    for row in lower_bounds():
        name='plain_'+row['row']
        item=dict(grain='(= G '+str(row['G'])+')')
        for sign,v in [('M',row['MI']),('D',row['DI'])]:
            item[sign+'_obs' if v is not None else sign+'_open']=(
                f'(= {sign} {v})' if v is not None else f'(>= {sign} 0)')
        test(name+'_base',item)
        open_cell=row['MI'] is None or row['DI'] is None
        ok=row['unseen_nonnegative']
        formula='(= G (* 5 (+ M D)))'
        claim(name,item,formula,ok,open_cell or not ok)
        if open_cell:
            missing='D' if row['DI'] is None else 'M'
            zero=item|dict(omit=f'(= {missing} 0)')
            claim(name+'_omit',zero,formula,row['zero_missing'],not row['zero_missing'])
    # L and J proper. HT 101 amounts are separate from HT 28.
    for name,item,first,paired in [
        ('28a',dict(G='(= G 5)',M='(= M 1)',U='(= U 2)',KI='(= K J)',
          J_proper='(and (> J 0) (< J 1))',TU_proper='(and (> L 0) (< L 1))'),False,False),
        ('101',dict(G='(= G 40)',M='(= M 8)',U='(= U 8)',KI='(= K 2)',
          no_TU='(= L 0)'),True,False)]:
        test('QE_'+name+'_base',item)
        for model,rule,ok in [
                ('mi','(= G (* 5 M))',True),('first','(= G (* 5 U))',first),
                ('mi_u_tenths','(and (= G (* 10 M)) (= G (* 10 U)))',paired),
                ('pooled','(= G (* 5 (+ U K M L)))',False),
                ('all_but_mi','(= G (* 5 (+ U K L)))',False),
                ('mi_plus_ki','(= G (* 5 (+ M K)))',False)]:
            claim('QE_'+name+'_'+model,item,rule,ok,not ok)
    anchors=dict(at_28='(= 5 (* S 1))',positive='(> S 0)')
    claim('QE_train_28',anchors,'(= S 5)',True,False)
    test('QE_predict_101',anchors|dict(marked='(= G 40)',rule='(= G (* 5 M))'))
    test('QE_predict_101_other',anchors|dict(marked='(= G 40)',rule='(= G (* 5 M))',
         differing='(not (= M 8))'),False)
    no_record=dict(marked='(= G 20)',no_MI='(= M 0)')
    claim('QE18_omit',no_record,'(= G (* 5 M))',False,True)
    claim('QE18_unwritten',dict(marked='(= G 20)',nonnegative='(>= M 0)'),
          '(= G (* 5 M))',True,True)
    # HT 91, X and A as positive proper fractions. A common scale is
    # possible only if X = 15A for all three oils, or X = 5A for MI.
    fractions=dict(proper_A='(and (> A 0) (< A 1))',proper_X='(and (> X 0) (< X 1))')
    for n in (5,15):
        formula=f'(= X (* {n} A))'
        claim('91_'+str(n),fractions,formula,True,True)
        test('91_limit_'+str(n),fractions|dict(rule=formula,too_big=f'(>= (* {n} A) 1)'),False)
        test('91_sixth_'+str(n),fractions|dict(rule=formula,hypothetical='(= (* 6 A) 1)'),n==5)
    claim('91_complement',fractions,'(= (* 4 A) 15)',False,True)
    # Conditional tail on 129.3. A608 1[, A618 6. If a second DI
    # unit is lost, 5 * (DI+KI) can never equal G=40+proper J, unless
    # a fractional oil tail is also admitted.
    box=dict(G='(= G (+ 40 J))',J_proper='(and (> J 0) (< J 1))',KI='(= K 6)',
             DI_floor='(>= D 1)')
    both='(= G (* 5 (+ D K)))'
    claim('129_open',box,both,True,True)
    claim('129_two',box|dict(only_two='(= D 2)'),both,False,True)
    claim('129_small',box|dict(less='(<= D 2)'),both,False,True)
    claim('129_large',box|dict(more='(>= D 3)'),both,False,True)
    claim('129_forced',box|dict(rule2=both),'(= (* 5 (- D 2)) J)',True,False)
    st.save()


def verify():
    with TemporaryDirectory() as t:
        out=Path(t)/'rate'
        run(out)
        saved=HERE/'rate'
        assert json.loads((out/'results.json').read_bytes())==json.loads((saved/'results.json').read_bytes())
        assert {p.name:p.read_bytes() for p in (out/'queries').iterdir()}=={
               p.name:p.read_bytes() for p in (saved/'queries').iterdir()}


if __name__=='__main__':
    if sys.argv[1:]==['--write']:
        run(HERE/'rate')
    else:
        assert len(sys.argv)==1
        verify()
