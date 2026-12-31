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
; Dk1068
(assert (= 114 (+ (* 26 p) (* 2 q))))
(check-sat)
