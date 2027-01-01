(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const x Real)
; min_start
(assert (>= x (/ 1769 960)))
; max_start
(assert (<= x (/ 2666 665)))
; left
(assert (>= x (- (/ 236457629 577147200))))
; right
(assert (<= x (/ 3961671883 865720800)))
(check-sat)
(get-value (x))
