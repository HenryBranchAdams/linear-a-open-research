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
; b_SA_WI_DI
(assert (= Y (* 8 B)))
; a_NI
(assert (= A 2))
; b_NI
(assert (= N (* 8 B)))
; a_VIN
(assert (= D (+ 3 6)))
; b_VIN
(assert (= V (* 13 B)))
; same_scale
(assert (= B 1))
; direction
(assert (or (= S 1) (= S (- 1))))
; stocks
(assert (and (>= K 0) (>= H 0) (>= U 0)))
; all_DI
(assert (= K (+ 40 (* 22 S))))
; all_NI
(assert (= H (+ 40 (* 10 S))))
; all_VIN
(assert (= U (+ 40 (* 22 S))))
; negated
(assert (not (= S 1)))
(check-sat)
(get-value (J L T B X Y Z N V O R A D I W U G M H P K S))
