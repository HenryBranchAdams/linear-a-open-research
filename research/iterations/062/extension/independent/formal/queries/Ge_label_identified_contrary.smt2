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
; row_1
(assert (or (= X1 1) (= X1 2) (= X1 3) (= X1 4) (= X1 5) (= X1 6) (= X1 7)))
; row_2
(assert (or (= X2 1) (= X2 2) (= X2 3) (= X2 4) (= X2 5) (= X2 6) (= X2 7)))
; row_3
(assert (or (= X3 1) (= X3 2) (= X3 3) (= X3 4) (= X3 5) (= X3 6) (= X3 7)))
; row_4
(assert (or (= X4 1) (= X4 2) (= X4 3) (= X4 4) (= X4 5) (= X4 6) (= X4 7)))
; row_5
(assert (or (= X5 1) (= X5 2) (= X5 3) (= X5 4) (= X5 5) (= X5 6) (= X5 7)))
; different_rows
(assert (and (not (= X1 X2)) (not (= X1 X3)) (not (= X1 X4)) (not (= X1 X5)) (not (= X2 X3)) (not (= X2 X4)) (not (= X2 X5)) (not (= X3 X4)) (not (= X3 X5)) (not (= X4 X5))))
; matches
(assert (= N (+ (ite (= X1 2) 1 0) (ite (= X1 3) 1 0) (ite (= X1 4) 1 0) (ite (= X1 5) 1 0) (ite (= X1 7) 2 0) (ite (= X2 1) 1 0) (ite (= X2 2) 3 0) (ite (= X2 3) 2 0) (ite (= X2 4) 3 0) (ite (= X2 5) 3 0) (ite (= X2 6) 2 0) (ite (= X2 7) 2 0) (ite (= X3 1) 1 0) (ite (= X3 3) 1 0) (ite (= X3 5) 1 0) (ite (= X3 6) 1 0) (ite (= X4 1) 1 0) (ite (= X4 3) 1 0) (ite (= X5 2) 3 0) (ite (= X5 6) 1 0))))
; equal_values
(assert (= E (+ (ite (= X1 3) 1 0) (ite (= X1 5) 1 0) (ite (= X1 7) 1 0) (ite (= X2 1) 1 0) (ite (= X2 2) 1 0) (ite (= X2 3) 1 0) (ite (= X2 4) 1 0) (ite (= X2 5) 1 0) (ite (= X2 5) 1 0) (ite (= X2 6) 1 0) (ite (= X2 7) 1 0) (ite (= X3 1) 1 0) (ite (= X3 3) 1 0) (ite (= X3 5) 1 0) (ite (= X3 6) 1 0) (ite (= X5 2) 1 0) (ite (= X5 2) 1 0) (ite (= X5 2) 1 0))))
; excesses
(assert (= D (+ (ite (= X4 1) 1 0) (ite (= X4 3) 1 0))))
; shared_rows
(assert (= R (+ (ite (= X1 2) 1 0) (ite (= X1 3) 1 0) (ite (= X1 4) 1 0) (ite (= X1 5) 1 0) (ite (= X1 7) 1 0) (ite (= X2 1) 1 0) (ite (= X2 2) 1 0) (ite (= X2 3) 1 0) (ite (= X2 4) 1 0) (ite (= X2 5) 1 0) (ite (= X2 6) 1 0) (ite (= X2 7) 1 0) (ite (= X3 1) 1 0) (ite (= X3 3) 1 0) (ite (= X3 5) 1 0) (ite (= X3 6) 1 0) (ite (= X4 1) 1 0) (ite (= X4 3) 1 0) (ite (= X5 2) 1 0) (ite (= X5 6) 1 0))))
; same_a_ke_re_wi_jo
(assert (= X4 5))
; four_criteria
(assert (and (>= N 5) (>= E 4) (= D 0) (>= R 2)))
; contrary
(assert (not (and (= X1 1) (= X2 3) (= X3 4) (= X4 5) (= X5 2))))
(check-sat)
(get-value (X1 X2 X3 X4 X5 N E D R P B Q U V F H O Z))
