(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const y Real)
(declare-const p Real)
(declare-const q Real)
(declare-const z Real)
(declare-const a0 Real)
(declare-const b0 Real)
(declare-const a1 Real)
(declare-const b1 Real)
(declare-const a2 Real)
(declare-const b2 Real)
(declare-const a3 Real)
(declare-const b3 Real)
(declare-const a4 Real)
(declare-const b4 Real)
(declare-const a5 Real)
(declare-const b5 Real)
; units
(assert (and (> p 0) (> q 0) (> y 0)))
; mask_KU-NI-SU
(assert (and (or (= a0 0) (= a0 1)) (or (= b0 0) (= b0 1)) (> (+ a0 b0) 0)))
; amount_KU-NI-SU
(assert (= (* 20 p) (+ (* 10 a0) (ite (= b0 1) (* 10 y) 0))))
; mask_SA-RU
(assert (and (or (= a1 0) (= a1 1)) (or (= b1 0) (= b1 1)) (> (+ a1 b1) 0)))
; amount_SA-RU
(assert (= (* 20 p) (+ (* 20 a1) (ite (= b1 1) (* 10 y) 0))))
; mask_DI-DE-RU
(assert (and (or (= a2 0) (= a2 1)) (or (= b2 0) (= b2 1)) (> (+ a2 b2) 0)))
; amount_DI-DE-RU
(assert (= (* 20 p) (+ (* 10 a2) (ite (= b2 1) (* 10 y) 0))))
; mask_Q
(assert (and (or (= a3 0) (= a3 1)) (or (= b3 0) (= b3 1)) (> (+ a3 b3) 0)))
; amount_Q
(assert (= (* 10 p) (+ (* 7 a3) (ite (= b3 1) (* 10 y) 0))))
; mask_DA-ME
(assert (and (or (= a4 0) (= a4 1)) (or (= b4 0) (= b4 1)) (> (+ a4 b4) 0)))
; amount_DA-ME
(assert (= (* 20 q) (+ (* 10 a4) (ite (= b4 1) (* 10 y) 0))))
; mask_MI-NU-TE
(assert (and (or (= a5 0) (= a5 1)) (or (= b5 0) (= b5 1)) (> (+ a5 b5) 0)))
; amount_MI-NU-TE
(assert (= (* 20 q) (+ (* 10 a5) (ite (= b5 1) (* 10 y) 0))))
; at_least
(assert (>= (+ a0 b0 a1 b1 a2 b2 a3 b3 a4 b4 a5 b5) 10))
; different
(assert (not (and (= y 1) (= p 1) (= q 1) (= b1 0) (= a3 0))))
(check-sat)
