(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const A Real)
(declare-const B Real)
(declare-const C Real)
(declare-const U Real)
(declare-const W Real)
(declare-const D Real)
(declare-const N Real)
(declare-const F Real)
(declare-const J Real)
(declare-const E Real)
(declare-const K Real)
(declare-const P Real)
(declare-const R Real)
(declare-const T Real)
(declare-const S Real)
(declare-const X Real)
(declare-const Y Real)
(declare-const Z Real)
; ht29_positive
(assert (> A 0))
; ht99b_visible
(assert (>= B 1))
; za20
(assert (= C 3))
; missed_nonnegative
(assert (>= U 0))
; opening
(assert (= (+ 2 1 B U) 6))
; if_extended
(assert (=> (> B 1) (>= W 120)))
; even_five_pitches
(assert (<= W 75))
; cross_sum
(assert (= (+ A B) C))
; role
(assert (= D -1))
(check-sat)
(get-value (A B C U W D N F J E K P R T S X Y Z))
