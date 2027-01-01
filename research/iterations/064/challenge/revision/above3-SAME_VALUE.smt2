(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const a Real)
(declare-const p Real)
(declare-const b Real)
(declare-const z Real)
; DOMAIN
(assert (and (> a 0) (> p 0) (> b 0) (> z 0)))
; K27_THREE
(assert (>= z (* 3 a)))
; J_HALF
(assert (= (* 2 b) p))
; HT102
(assert (> (* 67 a) 55))
; WIDE3
(assert (<= (* 67 p) 331))
; SAME_VALUE
(assert (= z b))
(check-sat)
(get-value (a p b z))
