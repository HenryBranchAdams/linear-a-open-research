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
; HT106_3
(assert (>= Z 8))
; HT106_4
(assert (>= W 3))
; same_rule
(assert (= Z (+ W E)))
; missing_nonnegative
(assert (>= E 0))
; eight
(assert (= Z 8))
; three
(assert (= W 3))
(check-sat)
(get-value (B U L V J X R Y W Z P T E))
