(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const j Real)
(declare-const e Real)
(declare-const x Real)
(declare-const y Real)
(declare-const t Real)
(declare-const h Real)
(declare-const m Real)
(declare-const q Real)
(declare-const k1 Real)
(declare-const k2 Real)
(declare-const k3 Real)
(declare-const k4 Real)
(declare-const d1 Real)
(declare-const d2 Real)
(declare-const d3 Real)
(declare-const d4 Real)
(declare-const f1 Real)
(declare-const f2 Real)
(declare-const f3 Real)
(declare-const f4 Real)
; J
(assert (and (> j 0) (< j 1)))
; E
(assert (> e 0))
; JE
(assert (< (+ j e) 1))
; X1
(assert (and (> x 0) (< x 1)))
; X2
(assert (and (> y 0) (< y 1)))
; tail
(assert (and (> t 0) (< t 1)))
; H
(assert (and (> h 0) (< h 1)))
; extra
(assert (>= m 0))
; whole
(assert (or (= q 0) (= q 1) (= q 2)))
; HT104
(assert (= (+ 45 j 20 j 29) 95))
; quarter
(assert (= e (/ 1 4)))
; choice
(assert (= q 2))
; sumM
(assert (= (+ 24 (* 3 e) t m) (+ 25 h)))
; ceiling
(assert (<= (+ j h) 1))
; sumK
(assert (>= (+ 1 x q y (* 2 (+ j e))) 6))
; K1
(assert (= k1 (+ 1 x)))
; D1
(assert (> d1 0))
; F1
(assert (= f1 (+ (+ 8 e) d1)))
; K2
(assert (= k2 (+ q y)))
; D2
(assert (> d2 0))
; F2
(assert (= f2 (+ (+ 8 e) d2)))
; order21
(assert (and (= (< k2 k1) (< d2 d1)) (= (= k2 k1) (= d2 d1))))
; K3
(assert (= k3 (+ j e)))
; D3
(assert (> d3 0))
; F3
(assert (= f3 (+ (+ 4 t) d3)))
; order31
(assert (and (= (< k3 k1) (< d3 d1)) (= (= k3 k1) (= d3 d1))))
; order32
(assert (and (= (< k3 k2) (< d3 d2)) (= (= k3 k2) (= d3 d2))))
; K4
(assert (= k4 (+ j e)))
; D4
(assert (> d4 0))
; F4
(assert (= f4 (+ (+ 4 e) d4)))
; order41
(assert (and (= (< k4 k1) (< d4 d1)) (= (= k4 k1) (= d4 d1))))
; order42
(assert (and (= (< k4 k2) (< d4 d2)) (= (= k4 k2) (= d4 d2))))
; order43
(assert (and (= (< k4 k3) (< d4 d3)) (= (= k4 k3) (= d4 d3))))
; positive
(assert (> f4 0))
; increasing
(assert (and (< f4 f3) (< f3 f1) (< f1 f2)))
; early
(assert (= (* 15 (- f3 f4)) (- f1 f3)))
; late
(assert (= (- f1 f3) (* 30 (- f2 f1))))
; origin
(assert (= f4 (* 15 (- f3 f4))))
(check-sat)
(get-value (j e x y t h m q k1 k2 k3 k4 d1 d2 d3 d4 f1 f2 f3 f4))
