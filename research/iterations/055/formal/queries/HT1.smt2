(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const a Real)
(declare-const b Real)
(declare-const c Real)
(declare-const d Real)
; a
(assert (or (= a 0) (= a 1) (= a (- 1))))
; b
(assert (or (= b 0) (= b 1) (= b (- 1))))
; c
(assert (or (= c 0) (= c 1) (= c (- 1))))
; d
(assert (or (= d 0) (= d 1) (= d (- 1))))
; closure
(assert (= (+ (* 70 a) (* 52 b) (* 109 c) (* 105 d)) 197))
(check-sat)
