(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const a Real)
(declare-const b Real)
(declare-const c Real)
(declare-const d Real)
(declare-const e Real)
; a
(assert (or (= a 0) (= a 1) (= a (- 1))))
; b
(assert (or (= b 0) (= b 1) (= b (- 1))))
; c
(assert (or (= c 0) (= c 1) (= c (- 1))))
; d
(assert (or (= d 0) (= d 1) (= d (- 1))))
; e
(assert (or (= e 0) (= e 1) (= e (- 1))))
; closure
(assert (= (+ (* 23 a) (* 22 b) (* 24 c) (* 13 d) (* 5 e)) 87))
; challenge
(assert (< (+ a b c d e) 5))
(check-sat)
