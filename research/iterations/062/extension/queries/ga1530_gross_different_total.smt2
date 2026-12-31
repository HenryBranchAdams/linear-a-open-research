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
; reported
(assert (= Q 58))
; reported_opero
(assert (= B 31))
; paid_ra
(assert (= U 11))
; paid_pu
(assert (= V 11))
; other_paid_nonnegative
(assert (>= X 0))
; paired
(assert (= P (+ U V X)))
; open_1
(assert (>= E 1))
; other_open
(assert (>= D 0))
; both_open
(assert (= B (+ 2 E D)))
; no_other_status
(assert (= A (+ P B)))
; first_recap
(assert (= Q A))
; different
(assert (not (= A 58)))
(check-sat)
