(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const x Real)
; min_start
(assert (>= x (/ 1769 960)))
; max_start
(assert (<= x (/ 2666 665)))
; left
(assert (>= x (/ 6235673749 670096000)))
; right
(assert (<= x (/ 1104331799 670096000)))
(check-sat)
