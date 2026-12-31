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
; separate
(assert (not (= 517 (+ 393 x y))))
(check-sat)
(get-value (x y z h))
