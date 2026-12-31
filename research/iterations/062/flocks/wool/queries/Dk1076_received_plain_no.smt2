(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const p Real)
(declare-const q Real)
(declare-const h Real)
(declare-const x Real)
(declare-const y Real)
; Dk1076_expected
(assert (= (+ x y) 50))
; Dk1076_visible
(assert (or (and (= x 33) (= y 17)) (and (= x 17) (= y 33))))
; opposite
(assert (not (= x 33)))
(check-sat)
(get-value (p q h x y))
