(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const J Real)
(declare-const D Real)
(declare-const X Real)
(declare-const A Real)
(declare-const B Real)
(declare-const C Real)
(declare-const K Real)
(declare-const G Real)
(declare-const U Real)
(declare-const V Real)
; binary_A
(assert (or (= A 0) (= A 1)))
; binary_B
(assert (or (= B 0) (= B 1)))
; binary_C
(assert (or (= C 0) (= C 1)))
; binary_D
(assert (or (= D 0) (= D 1)))
; binary_G
(assert (or (= G 0) (= G 1)))
; binary_K
(assert (or (= K 0) (= K 1)))
; binary_U
(assert (or (= U 0) (= U 1)))
; binary_V
(assert (or (= V 0) (= V 1)))
; binary_X
(assert (or (= X 0) (= X 1)))
; tail
(assert (and (>= J 0) (< J 1)))
; raw_plain
(assert (= (+ (* 57 A) (* 10 B) (* 3 C) (* 6 D) (* 2 G) (* 5 K) (* 4 U) (* 5 V) (* 3 X) (ite (= G 1) J 0)) 61))
; test
(assert (and (= A 1) (= B 0) (= C 0) (= D 0) (= G 0) (= K 0) (= U 1) (= V 0) (= X 0)))
(check-sat)
(get-value (J D X A B C K G U V))
