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
; A_in_same_units
(assert (= A 1))
; B_in_same_units
(assert (= B 1))
; C_in_same_units
(assert (= C 1))
; X_za5_whole
(assert (= (* 20 B) (+ (* 13 A) (* 6 C) F)))
; Y_za4_whole
(assert (= (* 5 A) (+ (+ B T) (+ (* 2 C) U) F)))
; z5_QE_unknown
(assert (>= M 0))
; z5_KA_unknown
(assert (>= N 0))
; whole_anywhere
(assert (or (= (* 4 A) (+ M (* 57 C) F)) (= M (+ (* 4 A) (* 57 C) F)) (= (* 57 C) (+ (* 4 A) M F))))
; pin
(assert (= M 52))
(check-sat)
(get-value (A B C T U F M N R S G H))
