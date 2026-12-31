(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const p Real)
(declare-const q Real)
(declare-const h Real)
(declare-const x Real)
(declare-const y Real)
; proper_subunit
(assert (and (> h 0) (< h 1)))
; Dk1065
(assert (= 4 (* 12 h)))
; proposition
(assert (= h (/ 1 3)))
(check-sat)
(get-value (p q h x y))
