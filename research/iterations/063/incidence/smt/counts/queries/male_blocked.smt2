(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const x Real)
(declare-const y Real)
(declare-const z Real)
(declare-const h Real)
; other_membership
(assert (= (+ 281 y) 517))
; outside
(assert (not (= y 236)))
(check-sat)
