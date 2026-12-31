(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const a1 Real)
(declare-const a2 Real)
(declare-const a8 Real)
(declare-const a10 Real)
(declare-const a30 Real)
(declare-const a53 Real)
(declare-const a58 Real)
(declare-const a59 Real)
(declare-const a60 Real)
(declare-const a67 Real)
; PH_1
(assert (= a58 1))
; PH_2
(assert (= a67 3))
; PH_3
(assert (= a53 4))
; PH_4
(assert (= a59 7))
; HT_ZA_1
(assert (= a8 2))
; HT_ZA_2
(assert (= a53 3))
; HT_ZA_3
(assert (= a30 5))
; HT_ZA_4
(assert (= a59 7))
; KI_HT_1
(assert (= a67 3))
; KI_HT_2
(assert (= a1 8))
; KI_HT_3
(assert (= a2 6))
; KI_LA_1
(assert (= a53 3))
; KI_LA_2
(assert (= a1 8))
; KI_LA_3
(assert (= a10 6))
(check-sat)
