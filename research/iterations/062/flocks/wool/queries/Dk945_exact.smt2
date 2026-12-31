(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const p Real)
(declare-const q Real)
(declare-const h Real)
(declare-const x Real)
(declare-const y Real)
; Dk920
(assert (= 60 (+ (* 8 p) (* 7 q))))
; Dk1070
(assert (= 100 (+ (* 7 p) (* 18 q))))
; Dk945
(assert (= 110 (+ (* 8 p) (* 19 q))))
(check-sat)
