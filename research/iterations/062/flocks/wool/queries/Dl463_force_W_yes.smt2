(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const p Real)
(declare-const q Real)
(declare-const h Real)
(declare-const x Real)
(declare-const y Real)
; Dl463_candidates
(assert (or (= x 45) (= x 46) (= x 55) (= x 56) (= x 65) (= x 66)))
; W16_and_five
(assert (= (+ x 35) (* 5 16)))
; proposition
(assert (= x 45))
(check-sat)
(get-value (p q h x y))
