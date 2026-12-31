(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const B Real)
(declare-const U Real)
(declare-const L Real)
(declare-const V Real)
(declare-const J Real)
(declare-const X Real)
(declare-const R Real)
(declare-const Y Real)
(declare-const W Real)
(declare-const Z Real)
(declare-const P Real)
(declare-const T Real)
(declare-const E Real)
; HT106_1
(assert (>= X 6))
; J_positive
(assert (> J 0))
; J_fraction
(assert (< J 1))
; SI_first
(assert (= Y (+ 5 J)))
; SI_second
(assert (= P 1))
; end
(assert (= X 7))
; half
(assert (= (* 2 J) 1))
; per_SI
(assert (= (* 2 X) (* 13 R)))
; positive
(assert (> R 0))
(check-sat)
(get-value (B U L V J X R Y W Z P T E))
