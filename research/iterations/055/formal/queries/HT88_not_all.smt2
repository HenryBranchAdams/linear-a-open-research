(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const a Real)
(declare-const b Real)
(declare-const c Real)
(declare-const d Real)
(declare-const e Real)
(declare-const f Real)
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
; f
(assert (or (= f 0) (= f 1) (= f (- 1))))
; closure
(assert (= (+ (* 1 a) (* 1 b) (* 1 c) (* 1 d) (* 1 e) (* 1 f)) 6))
; challenge
(assert (< (+ a b c d e f) 6))
(check-sat)
