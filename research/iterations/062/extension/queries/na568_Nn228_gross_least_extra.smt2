(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const A Real)
(declare-const Q Real)
(declare-const P Real)
(declare-const E Real)
(declare-const B Real)
(declare-const D Real)
(declare-const U Real)
(declare-const V Real)
(declare-const X Real)
; A_nonnegative
(assert (>= A 0))
; Q_nonnegative
(assert (>= Q 0))
; P_nonnegative
(assert (>= P 0))
; E_nonnegative
(assert (>= E 0))
; B_nonnegative
(assert (>= B 0))
; Na568_active
(assert (= Q 20))
; released_once
(assert (= E 50))
; enlarged_schedule
(assert (= A (+ Q D)))
; extra_nonnegative
(assert (>= D 0))
; ro_o_wa_restored_and_same_period
(assert (= B 35))
; account
(assert (= A (+ P E B)))
; least
(assert (= D 65))
(check-sat)
(get-value (A Q P E B D U V X))
