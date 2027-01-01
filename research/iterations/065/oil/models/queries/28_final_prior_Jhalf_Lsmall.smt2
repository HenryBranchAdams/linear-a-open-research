(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const J Real)
(declare-const L Real)
(declare-const T Real)
(declare-const B Real)
(declare-const X Real)
(declare-const Y Real)
(declare-const Z Real)
(declare-const N Real)
(declare-const V Real)
(declare-const O Real)
(declare-const R Real)
(declare-const A Real)
(declare-const D Real)
(declare-const I Real)
(declare-const W Real)
(declare-const U Real)
(declare-const G Real)
(declare-const M Real)
(declare-const H Real)
(declare-const P Real)
(declare-const K Real)
(declare-const S Real)
; J_frac
(assert (and (> J 0) (< J 1)))
; L_frac
(assert (and (> L 0) (< L 1)))
; before
(assert (= P (+ 2 J 1 L 1 3)))
; last
(assert (= I 10))
; include304
(assert (= I (+ P 2)))
; half
(assert (= (* 2 J) 1))
; small
(assert (< L J))
(check-sat)
