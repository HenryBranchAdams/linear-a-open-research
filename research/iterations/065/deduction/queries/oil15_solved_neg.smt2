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
; first
(assert (= (* 17 (+ 20 U)) (* 20 17)))
; second
(assert (= (* 17 (+ 54 V)) (* 20 47)))
; denial
(assert (not (and (= U 0) (= V (/ 22 17)))))
(check-sat)
