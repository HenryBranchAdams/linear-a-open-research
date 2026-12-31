"""Rate, rounding, status orientation and edition tests. Generate external QF_LRA cases."""
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / '056'))
from cases import Study


def generate(output):
    study=Study(output,'p q h x y')
    def ask(name,clauses,sat=True):
        study.test(name,clauses,'sat' if sat else 'unsat',core=not sat)
    def eq(name,val):
        return f'(= {name} {val})'
    def branch(name,base,fact,support=(True,True)):
        ask(name+'_base',base)
        ask(name+'_yes',{**base,'proposition':fact},support[0])
        ask(name+'_no',{**base,'opposite':f'(not {fact})'},support[1])

    # p,q heads per whole of plain and marked wool. Fit the projection, not an order.
    rates={'Dk920':'(= 60 (+ (* 8 p) (* 7 q)))',
           'Dk1070':'(= 100 (+ (* 7 p) (* 18 q)))'}
    branch('two_rates',rates,'(and (= p 4) (= q 4))',(True,False))
    ask('Dk945_exact',{**rates,'Dk945':'(= 110 (+ (* 8 p) (* 19 q)))'},False)
    ask('Dk1068_exact',{**rates,'Dk1068':'(= 114 (+ (* 26 p) (* 2 q)))'},False)

    # Fixed 4 heads per whole. h is M in whole units. v = 4*(N/4 - A - B).
    h={'proper_subunit':'(and (> h 0) (< h 1))'}
    sub={1065:(4,3),1071:(2,1),1072:(4,3)}
    exact={f'Dk{k}':f'(= {v} (* {4*m} h))' for k,(v,m) in sub.items()}
    branch('Dk1065_M',{**h,'Dk1065':exact['Dk1065']},eq('h','(/ 1 3)'),(True,False))
    ask('common_M_exact',{**h,**exact},False)
    half={f'Dk{k}_nearest_M':f'(and (>= (* {4*m+2} h) {v}) (<= (* {4*m-2} h) {v}))'
          for k,(v,m) in sub.items()}
    near={**h,**half}
    branch('nearest_M',near,'(and (>= (* 3 h) 1) (<= (* 5 h) 2))',(True,False))
    for name,v in [('third','(/ 1 3)'),('two_fifths','(/ 2 5)')]:
        ask(name+'_witness',{**near,name:eq('h',v)})
    no_flag={k:c for k,c in near.items() if not k.startswith('Dk1071')}
    branch('without_Dk1071',no_flag,'(and (>= (* 7 h) 2) (<= (* 5 h) 2))',(True,False))
    ask('two_sevenths_witness',{**no_flag,'lower':eq('h','(/ 2 7)')})
    ask('common_M_precision',{**near,'Dk945_nearest_M':'(>= (* 2 h) 2)'},False)
    unmarked={'M_from_external_measure':eq('h','(/ 1 3)'),
              'Dk1064_exact_four':'(= 100 (* 4 (+ 7 y (* 3 h))))'}
    branch('Dk1064_unmarked',unmarked,eq('y',17),(True,False))

    # x,y label the statuses. Which of the ordered amounts is the delivered amount?
    status={'Dk1076_expected':'(= (+ x y) 50)',
            'Dk1076_visible':'(or (and (= x 33) (= y 17)) (and (= x 17) (= y 33)))'}
    branch('Dk1076_received_plain',status,eq('x',33))
    ask('Dk1076_block_pair',{**status,'outside':'(and (not (= x 33)) (not (= x 17)))'},False)

    # In Dl p,q = wool per E and per R. Equal category totals give rank one.
    dl={'nonnegative':'(and (>= p 0) (>= q 0))',
        'Dl946':'(= (+ (* 70 p) (* 70 q)) 14)',
        'Dl933_gaps_empty':'(= (+ (* 60 p) (* 60 q)) 12)'}
    branch('Dl_rate',dl,'(= (+ p q) (/ 1 5))',(True,False))
    for name,v in [('ewes','(/ 1 5)'),('lambs','0'),('equal','(/ 1 10)')]:
        ask('Dl_'+name,{**dl,'rate_for_E':eq('p',v)})
    # Sign codes are finite alternatives. x = 1 is the LiBER f, x = 0 DĀMOS m.
    edit={'Dl948_second_sign':'(or (= x 1) (= x 0))',
          'Dl948_ewes':'(= p (+ 20 (ite (= x 1) 30 0)))',
          'Dl948_ki':'(= q 50)'}
    branch('Dl948_before_rule',edit,eq('x',1))
    branch('Dl948_after_rule',{**edit,'equal_groups':'(= p q)'},eq('x',1),(True,False))
    # Halstead's rival, in which the sex of an o animal is immaterial to the ewe quota.
    neutral={**edit,'Dl948_ewes':'(= p (+ 20 30))','equal_groups':'(= p q)'}
    branch('Dl948_neutral_o',neutral,eq('x',1))
    # In the next two tests y is a real amount absent at a break, not a restoration.
    closed={**edit,'equal_groups':'(= p q)','missing_nonnegative':'(>= y 0)'}
    branch('Dl948_close_five',{**closed,'five_rate':'(= p (* 5 (+ 2 y 8)))'},eq('y',0),(True,False))
    ask('Dl948_close_four',{**closed,'four_rate':'(= p (* 4 (+ 2 y 8)))'})
    branch('Dl949_gap',{'Dl949_E':'(= p (+ 40 20))','Dl949_W':'(= p (* 5 (+ 2 y)))'},
           eq('y',10),(True,False))

    # LiBER apparatus alternatives, scored outside the frozen clean set.
    edit943={'Dl943_LiBER':'(or (= y 7) (= y 8))','five_rate':'(= 90 (* 5 (+ 11 y)))'}
    branch('Dl943_wool',edit943,eq('y',7),(True,False))
    edit934={'Dl934_ewes':'(or (= x 16) (= x 17))',
             'Dl934_o_ewes':'(or (= y 18) (= y 19))'}
    ask('Dl934_without_WE',{**edit934,'equal_groups':'(= (+ x y) (+ 6 24))'},False)
    branch('Dl934_with_WE',{**edit934,'count_WE_as_R':'(= (+ x y) (+ 6 24 6))'},
           '(and (= x 17) (= y 19))',(True,False))
    edit463={'Dl463_candidates':'(or (= x 45) (= x 46) (= x 55) (= x 56) (= x 65) (= x 66))'}
    ask('Dl463_force_R',{**edit463,'ki_is_R':'(= (+ x 35) (+ 5 45))'},False)
    branch('Dl463_force_W',{**edit463,'W16_and_five':'(= (+ x 35) (* 5 16))'},
           eq('x',45),(True,False))
    study.save()


if __name__=='__main__':
    generate(Path(sys.argv[1]))
