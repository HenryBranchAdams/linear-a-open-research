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
; floor_from_MY
(assert (> K 14))
; rival
(assert (not (>= K (* 4 S))))
(check-sat)
(get-value (M K T S H5 H6 H7 H8 X6 X7 Z))
