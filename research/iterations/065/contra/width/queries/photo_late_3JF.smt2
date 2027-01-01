(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const x Real)
; min_start
(assert (>= x (/ 1769 960)))
; max_start
(assert (<= x (/ 2666 665)))
; left
(assert (>= x (/ 694902709 115429440)))
; right
(assert (<= x (/ 1883309371 1731441600)))
(check-sat)
