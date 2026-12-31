(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const p Real)
(declare-const q Real)
(declare-const h Real)
(declare-const x Real)
(declare-const y Real)
; M_from_external_measure
(assert (= h (/ 1 3)))
; Dk1064_exact_four
(assert (= 100 (* 4 (+ 7 y (* 3 h)))))
; proposition
(assert (= y 17))
(check-sat)
(get-value (p q h x y))
