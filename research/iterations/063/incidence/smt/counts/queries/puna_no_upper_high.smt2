(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const x Real)
(declare-const y Real)
(declare-const z Real)
(declare-const h Real)
; visible_others
(assert (= x (+ 80 70 100 51 21)))
; still_missing
(assert (>= h 0))
; Dn1096_capacity
(assert (<= (+ x h) 330))
; nine_more
(assert (>= h 9))
(check-sat)
