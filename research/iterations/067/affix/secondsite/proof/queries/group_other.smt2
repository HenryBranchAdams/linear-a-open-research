(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const A Real)
(declare-const B Real)
(declare-const C Real)
(declare-const D Real)
(declare-const E Real)
(declare-const F Real)
(declare-const G Real)
(declare-const K Real)
(declare-const U Real)
(declare-const V Real)
(declare-const X Real)
(declare-const Y Real)
(declare-const R Real)
(declare-const T Real)
(declare-const M Real)
(declare-const Z Real)
(declare-const J Real)
(declare-const W Real)
(declare-const H Real)
; row_A
(assert (or (= A 0) (= A 12)))
; row_B
(assert (or (= B 0) (= B 12)))
; row_C
(assert (or (= C 0) (= C 6)))
; row_D
(assert (or (= D 0) (= D 24)))
; row_E
(assert (or (= E 0) (= E 5)))
; row_F
(assert (or (= F 0) (= F 3)))
; row_G
(assert (or (= G 0) (= G 4)))
; assigned
(assert (= (+ A B C D E F G) K))
; P
(assert (= B 12))
; group
(assert (= K 33))
; block
(assert (and (not (and (= A 12) (= B 12) (= C 0) (= D 0) (= E 5) (= F 0) (= G 4))) (not (and (= A 12) (= B 12) (= C 6) (= D 0) (= E 0) (= F 3) (= G 0)))))
(check-sat)
