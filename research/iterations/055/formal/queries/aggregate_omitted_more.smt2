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
; goods
(assert (= (+ 24 (* 3 e) j t m) (+ 25 h)))
; ratio
(assert (= (+ 93 j (+ 1 x q y (* 2 (+ j e))) 1.01) (* 4 (+ 25 h))))
; HT104
(assert (= (+ 45 j 20 j 29) 95))
; quarter
(assert (= e (/ 1 4)))
(check-sat)
(get-value (j e x y t h m q))
