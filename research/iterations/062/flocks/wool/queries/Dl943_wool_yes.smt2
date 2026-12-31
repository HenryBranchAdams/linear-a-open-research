(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const p Real)
(declare-const q Real)
(declare-const h Real)
(declare-const x Real)
(declare-const y Real)
; Dl943_LiBER
(assert (or (= y 7) (= y 8)))
; five_rate
(assert (= 90 (* 5 (+ 11 y))))
; proposition
(assert (= y 7))
(check-sat)
(get-value (p q h x y))
