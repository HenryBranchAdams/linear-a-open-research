(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const X1 Real)
(declare-const X2 Real)
(declare-const X3 Real)
(declare-const X4 Real)
(declare-const X5 Real)
(declare-const N Real)
(declare-const E Real)
(declare-const D Real)
(declare-const R Real)
(declare-const P Real)
(declare-const B Real)
(declare-const Q Real)
(declare-const U Real)
(declare-const V Real)
(declare-const F Real)
(declare-const H Real)
(declare-const O Real)
(declare-const Z Real)
; printed6
(assert (= Q 58))
; printed7
(assert (= B 31))
; fourth_row
(assert (= V 11))
; additional_nonnegative
(assert (>= Z 0))
; member_payments
(assert (= P (+ U V Z)))
; row3_open
(assert (= X1 2))
; row4_open
(assert (>= X2 1))
; unassigned_balance_nonnegative
(assert (>= X3 0))
; member_balances
(assert (= B (+ X1 X2 X3)))
; line6_as_target
(assert (>= Q (+ P B)))
; row3_uncertain_positive
(assert (> U 0))
; contrary
(assert (not (and (>= U 4) (>= Z 13) (>= X3 11))))
(check-sat)
(get-value (X1 X2 X3 X4 X5 N E D R P B Q U V F H O Z))
