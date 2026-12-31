(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const x Real)
(declare-const y Real)
(declare-const z Real)
(declare-const h Real)
; other_membership
(assert (= (+ 393 y) 517))
; outside
(assert (not (= y 124)))
(check-sat)
