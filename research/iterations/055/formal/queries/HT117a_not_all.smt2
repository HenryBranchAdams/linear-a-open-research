(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const a Real)
(declare-const b Real)
(declare-const c Real)
(declare-const d Real)
(declare-const e Real)
(declare-const f Real)
(declare-const g Real)
(declare-const h Real)
(declare-const i Real)
(declare-const j Real)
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
; g
(assert (or (= g 0) (= g 1) (= g (- 1))))
; h
(assert (or (= h 0) (= h 1) (= h (- 1))))
; i
(assert (or (= i 0) (= i 1) (= i (- 1))))
; j
(assert (or (= j 0) (= j 1) (= j (- 1))))
; closure
(assert (= (+ (* 1 a) (* 1 b) (* 1 c) (* 1 d) (* 1 e) (* 1 f) (* 1 g) (* 1 h) (* 1 i) (* 1 j)) 10))
; challenge
(assert (< (+ a b c d e f g h i j) 10))
(check-sat)
