(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const A Real)
(declare-const B Real)
(declare-const C Real)
(declare-const F Real)
(declare-const J Real)
(declare-const T Real)
(declare-const X Real)
(declare-const Y Real)
(declare-const Z Real)
(declare-const U0 Real)
(declare-const U1 Real)
(declare-const U2 Real)
(declare-const U3 Real)
(declare-const U4 Real)
(declare-const U5 Real)
(declare-const U6 Real)
(declare-const U7 Real)
(declare-const U8 Real)
; category_0
(assert (or (= U0 0) (= U0 1)))
; category_1
(assert (or (= U1 0) (= U1 1)))
; category_2
(assert (or (= U2 0) (= U2 1)))
; category_3
(assert (or (= U3 0) (= U3 1)))
; category_4
(assert (or (= U4 0) (= U4 1)))
; category_5
(assert (or (= U5 0) (= U5 1)))
; category_6
(assert (or (= U6 0) (= U6 1)))
; category_7
(assert (or (= U7 0) (= U7 1)))
; category_8
(assert (or (= U8 0) (= U8 1)))
; sum
(assert (= (+ (* 57 U0) (* 10 U1) (* 3 U2) (* 6 U3) (* 2 U4) (* 5 U5) (* 4 U6) (* 5 U7) (* 3 U8)) 17))
; plain
(assert (= (- 95 (+ (* 57 U0) (* 10 U1) (* 3 U2) (* 6 U3) (* 2 U4) (* 5 U5) (* 4 U6) (* 5 U7) (* 3 U8))) 78))
; test
(assert (or (and (= U0 0) (= U1 0) (= U2 0) (= U3 0) (= U4 0) (= U5 1) (= U6 1) (= U7 1) (= U8 1)) (and (= U0 0) (= U1 0) (= U2 0) (= U3 1) (= U4 1) (= U5 0) (= U6 1) (= U7 1) (= U8 0)) (and (= U0 0) (= U1 0) (= U2 0) (= U3 1) (= U4 1) (= U5 1) (= U6 1) (= U7 0) (= U8 0)) (and (= U0 0) (= U1 0) (= U2 1) (= U3 0) (= U4 0) (= U5 1) (= U6 1) (= U7 1) (= U8 0)) (and (= U0 0) (= U1 0) (= U2 1) (= U3 0) (= U4 1) (= U5 0) (= U6 1) (= U7 1) (= U8 1)) (and (= U0 0) (= U1 0) (= U2 1) (= U3 0) (= U4 1) (= U5 1) (= U6 1) (= U7 0) (= U8 1)) (and (= U0 0) (= U1 0) (= U2 1) (= U3 1) (= U4 0) (= U5 0) (= U6 0) (= U7 1) (= U8 1)) (and (= U0 0) (= U1 0) (= U2 1) (= U3 1) (= U4 0) (= U5 1) (= U6 0) (= U7 0) (= U8 1)) (and (= U0 0) (= U1 1) (= U2 0) (= U3 0) (= U4 0) (= U5 0) (= U6 1) (= U7 0) (= U8 1)) (and (= U0 0) (= U1 1) (= U2 0) (= U3 0) (= U4 1) (= U5 0) (= U6 0) (= U7 1) (= U8 0)) (and (= U0 0) (= U1 1) (= U2 0) (= U3 0) (= U4 1) (= U5 1) (= U6 0) (= U7 0) (= U8 0)) (and (= U0 0) (= U1 1) (= U2 1) (= U3 0) (= U4 0) (= U5 0) (= U6 1) (= U7 0) (= U8 0))))
(check-sat)
(get-value (A B C F J T X Y Z U0 U1 U2 U3 U4 U5 U6 U7 U8))
