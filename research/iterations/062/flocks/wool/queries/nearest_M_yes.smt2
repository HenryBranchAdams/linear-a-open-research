(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const p Real)
(declare-const q Real)
(declare-const h Real)
(declare-const x Real)
(declare-const y Real)
; proper_subunit
(assert (and (> h 0) (< h 1)))
; Dk1065_nearest_M
(assert (and (>= (* 14 h) 4) (<= (* 10 h) 4)))
; Dk1071_nearest_M
(assert (and (>= (* 6 h) 2) (<= (* 2 h) 2)))
; Dk1072_nearest_M
(assert (and (>= (* 14 h) 4) (<= (* 10 h) 4)))
; proposition
(assert (and (>= (* 3 h) 1) (<= (* 5 h) 2)))
(check-sat)
(get-value (p q h x y))
