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
; hither_total
(assert (= Q 1239))
; hither_nongiving
(assert (= E 457))
; further_minimum
(assert (>= H 200))
; two_register_ceiling
(assert (<= H 899))
; Nn_228_total
(assert (= B 239))
; unseen_nonnegative
(assert (>= Z 0))
; candidate_floor
(assert (= F 1413))
; overlap
(assert (and (>= O 0) (<= O B) (<= O E)))
; scope
(assert (= (+ Q H O) (+ F B E Z)))
; claim
(assert (=> (< H 870) (> O 0)))
(check-sat)
(get-value (X1 X2 X3 X4 X5 N E D R P B Q U V F H O Z))
