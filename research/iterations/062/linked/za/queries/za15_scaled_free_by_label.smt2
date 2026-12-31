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
; z5_QE_unknown
(assert (>= M 0))
; z5_KA_unknown
(assert (>= N 0))
; unit
(assert (= C 1))
; X_role
(assert (= (* 6 C) (+ (* 13 A) (* 20 B) R)))
; Y_role
(assert (= (+ (* 2 C) U) (+ (* 5 A) (+ B T) S)))
; QE_role
(assert (= (* 57 C) (+ (* 4 A) M G)))
; KA_role
(assert (= (* 3 C) (+ (* 3 A) N H)))
; by_label
(assert (and (>= R 0) (>= S 0) (>= G 0) (>= H 0)))
; exhaustive_exact
(assert (= (+ (* 95 C) U) (+ (* 78 C) (* 17 C))))
(check-sat)
(get-value (A B C T U F M N R S G H))
