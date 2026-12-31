(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const K Real)
(declare-const L Real)
(declare-const B Real)
(declare-const A Real)
(declare-const J Real)
(declare-const H Real)
(declare-const U Real)
(declare-const V Real)
(declare-const R Real)
; U
(assert (>= U 0))
; V
(assert (>= V 0))
; R
(assert (>= R 0))
; U_digit
(assert (or (= U (/ 0 1)) (= U (/ 1 1)) (= U (/ 2 1)) (= U (/ 3 1)) (= U (/ 4 1)) (= U (/ 5 1)) (= U (/ 6 1)) (= U (/ 7 1)) (= U (/ 8 1)) (= U (/ 9 1))))
; V_digit
(assert (or (= V (/ 0 1)) (= V (/ 1 1)) (= V (/ 2 1)) (= V (/ 3 1)) (= V (/ 4 1)) (= V (/ 5 1))))
; denial
(assert (not (and (= (* 17 (+ 20 U)) (* 20 17)) (= (* 17 (+ 54 V)) (* 20 47)))))
(check-sat)
