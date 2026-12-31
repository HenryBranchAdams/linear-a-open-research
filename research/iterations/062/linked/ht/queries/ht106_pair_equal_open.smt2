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
; HT106_3
(assert (>= Z 8))
; HT106_4
(assert (>= W 3))
; equal_whole
(assert (= Z X))
(check-sat)
(get-value (B U L V J X R Y W Z P T E))
