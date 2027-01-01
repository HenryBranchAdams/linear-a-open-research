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
; scale
(assert (> B 0))
; a_SA_DI
(assert (= X (+ 1 3 I)))
; a_last_DI
(assert (= I 10))
; a_NI
(assert (= A 2))
; b_NI
(assert (= N (* 8 B)))
; a_VIN
(assert (= D (+ 3 6)))
; same_scale
(assert (= B 1))
; b_before
(assert (= V 7))
; additional_A608
(assert (= Y (+ 8 Z)))
; nonnegative
(assert (>= Z 0))
; old
(assert (= Z 2))
; negated
(assert (not (and (<= X Y) (<= A N) (<= D V))))
(check-sat)
(get-value (J L T B X Y Z N V O R A D I W U G M H P K S))
