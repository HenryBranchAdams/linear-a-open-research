(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const x Real)
; min_start
(assert (>= x (/ 1769 960)))
; max_start
(assert (<= x (/ 2666 665)))
; left
(assert (>= x (/ 8627047 2563200)))
; right
(assert (<= x (/ 397949 71200)))
(check-sat)
(get-value (x))
