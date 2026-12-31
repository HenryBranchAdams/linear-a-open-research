(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const A Real)
(declare-const B Real)
(declare-const C Real)
(declare-const T Real)
(declare-const U Real)
(declare-const F Real)
(declare-const M Real)
(declare-const N Real)
(declare-const R Real)
(declare-const S Real)
(declare-const G Real)
(declare-const H Real)
; A_scale_positive
(assert (> A 0))
; B_scale_positive
(assert (> B 0))
; C_scale_positive
(assert (> C 0))
; z5_positive
(assert (> T 0))
; z5_proper
(assert (< T B))
; z15_fraction_or_stop
(assert (>= U 0))
; z15_proper
(assert (< U C))
; X_same_whole
(assert (= (* 13 A) (+ (* 20 B) (* 6 C) F)))
; Y_same_whole
(assert (= (* 5 A) (+ (+ B T) (+ (* 2 C) U) F)))
; whole_sets_unit
(assert (= A 1))
; no_adjustment
(assert (= F 0))
(check-sat)
(get-value (A B C T U F M N R S G H))
