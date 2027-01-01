(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const X Real)
(declare-const W Real)
(declare-const L Real)
(declare-const R Real)
(declare-const E Real)
(declare-const B Real)
(declare-const M Real)
(declare-const H Real)
(declare-const U Real)
(declare-const V Real)
(declare-const C Real)
(declare-const N Real)
(declare-const D Real)
(declare-const A Real)
(declare-const J Real)
(declare-const T Real)
(declare-const P Real)
(declare-const K Real)
(declare-const S Real)
(declare-const Y Real)
; flag_C
(assert (or (= C 0) (= C 1)))
; flag_N
(assert (or (= N 0) (= N 1)))
; flag_D
(assert (or (= D 0) (= D 1)))
; flag_A
(assert (or (= A 0) (= A 1)))
; flag_J
(assert (or (= J 0) (= J 1)))
; flag_T
(assert (or (= T 0) (= T 1)))
; flag_P
(assert (or (= P 0) (= P 1)))
; flag_K
(assert (or (= K 0) (= K 1)))
; flag_S
(assert (or (= S 0) (= S 1)))
; flag_Y
(assert (or (= Y 0) (= Y 1)))
; right_margin
(assert (= D 0))
; left_margin
(assert (= A 0))
; immediate
(assert (=> (and (= C 1) (= N 1)) (or (= D 1) (= A 1))))
; different_rows
(assert (=> (= C 1) (= J 0)))
; separate
(assert (= C 0))
; near
(assert (=> (= T 1) (= J 0)))
; reconstructed
(assert (= T 0))
; choice
(assert (= J 1))
(check-sat)
(get-value (X W L R E B M H U V C N D A J T P K S Y))
