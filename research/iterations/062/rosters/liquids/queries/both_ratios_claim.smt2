(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const M Real)
(declare-const K Real)
(declare-const T Real)
(declare-const S Real)
(declare-const H5 Real)
(declare-const H6 Real)
(declare-const H7 Real)
(declare-const H8 Real)
(declare-const X6 Real)
(declare-const X7 Real)
(declare-const Z Real)
; MY_hierarchy
(assert (and (> M T) (> T 1)))
; MY_101_1_to_10_against_15
(assert (= (+ M T 15 H5 H6 H7 H8) (+ (* 2 M) T 1)))
; MY_5_second_as_V1
(assert (= H5 1))
; MY_6_second_supply
(assert (= H6 1))
; MY_7_second_supply
(assert (= H7 1))
; MY_8_one_complete
(assert (= H8 1))
; KN_hierarchy
(assert (and (> K S) (> S 1)))
; KN_Fp1_2_to_10_against_12
(assert (= (+ K (* 4 S) X6 X7 8 Z) (+ (* 3 K) (* 2 S) 2)))
; KN_6_one_or_two
(assert (or (= X6 S) (= X6 (* 2 S))))
; KN_7_one_or_two
(assert (or (= X7 S) (= X7 (* 2 S))))
; no_other_contribution
(assert (= Z 0))
; transfer_full_to_V_ratio
(assert (= M K))
; integer_large_to_S_2_or_3
(assert (or (= K (* 2 S)) (= K (* 3 S))))
; second_bridge
(assert (= S T))
; claim
(assert (= T 6))
(check-sat)
(get-value (M K T S H5 H6 H7 H8 X6 X7 Z))
