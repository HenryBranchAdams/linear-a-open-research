(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const p Real)
(declare-const q Real)
(declare-const h Real)
(declare-const x Real)
(declare-const y Real)
; Dl934_ewes
(assert (or (= x 16) (= x 17)))
; Dl934_o_ewes
(assert (or (= y 18) (= y 19)))
; count_WE_as_R
(assert (= (+ x y) (+ 6 24 6)))
; proposition
(assert (and (= x 17) (= y 19)))
(check-sat)
(get-value (p q h x y))
