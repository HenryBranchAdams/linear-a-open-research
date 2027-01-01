(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const x Real)
; min_start
(assert (>= x (/ 1769 960)))
; max_start
(assert (<= x (/ 2666 665)))
; left
(assert (>= x (/ 223792361 75385800)))
; right
(assert (<= x (/ 12533791 3141075)))
(check-sat)
(get-value (x))
