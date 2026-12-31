(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const p Real)
(declare-const q Real)
(declare-const h Real)
(declare-const x Real)
(declare-const y Real)
; nonnegative
(assert (and (>= p 0) (>= q 0)))
; Dl946
(assert (= (+ (* 70 p) (* 70 q)) 14))
; Dl933_gaps_empty
(assert (= (+ (* 60 p) (* 60 q)) 12))
; rate_for_E
(assert (= p (/ 1 10)))
(check-sat)
(get-value (p q h x y))
