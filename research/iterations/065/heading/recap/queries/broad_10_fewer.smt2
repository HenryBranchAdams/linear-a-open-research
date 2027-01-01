(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const H Real)
(declare-const D Real)
(declare-const U Real)
(declare-const C Real)
(declare-const S Real)
(declare-const Y Real)
(declare-const F Real)
(declare-const R0 Real)
(declare-const R1 Real)
(declare-const R2 Real)
(declare-const R3 Real)
(declare-const R4 Real)
(declare-const R5 Real)
(declare-const R6 Real)
(declare-const R7 Real)
(declare-const R8 Real)
(declare-const R9 Real)
(declare-const R10 Real)
(declare-const R11 Real)
; lost_A578
(assert (>= H 0))
; other_grain
(assert (>= U 0))
; other_304
(assert (>= D 0))
; grain
(assert (= (+ 105 H U) 680))
; second
(assert (= D 12))
; bound
(assert (< (+ H U) 575))
(check-sat)
