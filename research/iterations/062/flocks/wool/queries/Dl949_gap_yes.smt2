(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const p Real)
(declare-const q Real)
(declare-const h Real)
(declare-const x Real)
(declare-const y Real)
; Dl949_E
(assert (= p (+ 40 20)))
; Dl949_W
(assert (= p (* 5 (+ 2 y))))
; proposition
(assert (= y 10))
(check-sat)
(get-value (p q h x y))
