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
; choose_14_PU
(assert (or (= R0 0) (= R0 1)))
; choose_14_AP
(assert (or (= R1 0) (= R1 1)))
; choose_21
(assert (or (= R2 0) (= R2 1)))
; choose_40_NU
(assert (or (= R3 0) (= R3 1)))
; choose_40_KI
(assert (or (= R4 0) (= R4 1)))
; choose_116_KU
(assert (or (= R5 0) (= R5 1)))
; choose_116_PU
(assert (or (= R6 0) (= R6 1)))
; choose_116_SI
(assert (or (= R7 0) (= R7 1)))
; choose_116_PI
(assert (or (= R8 0) (= R8 1)))
; choose_116_SK
(assert (or (= R9 0) (= R9 1)))
; choose_116_QA
(assert (or (= R10 0) (= R10 1)))
; choose_133
(assert (or (= R11 0) (= R11 1)))
; JE
(assert (and (> C 0) (< C 1)))
; grain
(assert (= H (+ (* 30 R0) (* 45 R1) (* 161 R2) (* 207 R3) (* 134 R4) (* 16 R5) (* 40 R6) (* 16 R7) (* 5 R8) (* 12 R9) (* 20 R10) (* 55 R11))))
; second
(assert (= D (+ (* 9 R0) (* 6 R1) (* 7 R2) (* 12 R9) (* 3 R10) (ite (= R2 1) C 0))))
; total
(assert (= (+ H U) 680))
; second_total
(assert (= (+ D F) 12))
; missing_first
(assert (>= U 0))
; missing_second
(assert (>= F 0))
(check-sat)
(get-value (H D U C S Y F R0 R1 R2 R3 R4 R5 R6 R7 R8 R9 R10 R11))
