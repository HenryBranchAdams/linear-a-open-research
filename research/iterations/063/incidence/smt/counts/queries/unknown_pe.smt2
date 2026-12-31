(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const x Real)
(declare-const y Real)
(declare-const z Real)
(declare-const h Real)
; total_517_all
(assert (= 517 (+ 393 x y)))
; other_pe
(assert (= x 17))
; nonnegative
(assert (>= y 0))
(check-sat)
(get-value (x y z h))
