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
; first_amount
(assert (= Q 10))
; deficit
(assert (= B 2))
; unseen_credit
(assert (>= P 0))
; unseen_relief
(assert (>= E 0))
; target
(assert (= Q (+ P B E)))
; contrary
(assert (not (and (= P 0) (= E 0))))
(check-sat)
(get-value (X1 X2 X3 X4 X5 N E D R P B Q U V F H O Z))
