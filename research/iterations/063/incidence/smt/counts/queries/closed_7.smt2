(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const x Real)
(declare-const y Real)
(declare-const z Real)
(declare-const h Real)
; Df1325_pe_examples
(assert (or (= x 4) (= x 7) (= x 8)))
; possible_contribution
(assert (>= y 0))
; total_517_all
(assert (= 517 (+ 393 x y)))
; point
(assert (and (= x 7) (= y 117)))
(check-sat)
(get-value (x y z h))
