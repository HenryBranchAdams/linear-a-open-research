(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const p Real)
(declare-const q Real)
(declare-const h Real)
(declare-const x Real)
(declare-const y Real)
; Dl948_second_sign
(assert (or (= x 1) (= x 0)))
; Dl948_ewes
(assert (= p (+ 20 30)))
; Dl948_ki
(assert (= q 50))
; equal_groups
(assert (= p q))
; opposite
(assert (not (= x 1)))
(check-sat)
(get-value (p q h x y))
