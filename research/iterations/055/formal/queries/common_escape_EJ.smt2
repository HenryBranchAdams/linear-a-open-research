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
; E_quarter
(assert (= e (/ 1 4)))
; goods
(assert (= (+ 24 (* 3 e) j t m) (+ 25 h)))
; H_cap
(assert (<= (+ j h) 1))
; sumK
(assert (>= (+ 1 x q y (* 2 (+ j e))) 6))
; common
(assert (and (= x y) (<= x t)))
; other
(assert (not (and (= x (/ 3 4)) (= h (/ 1 2)) (= q 2) (= m 0) (= t x))))
(check-sat)
