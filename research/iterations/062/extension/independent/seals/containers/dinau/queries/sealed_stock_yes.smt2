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
; a
(assert (= A 4))
; b
(assert (= B 4))
; c
(assert (= C 1))
; f
(assert (and (> F 0) (< F 1)))
; stock
(assert (= X 200))
; goods
(assert (= Z 117))
; role
(assert (or (= T 0) (= T 1)))
; balance
(assert (= Y (ite (= T 1) (+ X Z) (- X Z))))
; valid
(assert (>= Y 0))
; independent
(assert (> Y X))
; test
(assert (= T 1))
(check-sat)
(get-value (A B C F J T X Y Z U0 U1 U2 U3 U4 U5 U6 U7 U8))
