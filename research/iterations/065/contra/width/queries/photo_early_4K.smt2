(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const x Real)
; min_start
(assert (>= x (/ 1769 960)))
; max_start
(assert (<= x (/ 2666 665)))
; left
(assert (>= x (- (/ 352763 854400))))
; right
(assert (<= x (/ 12271801 1424000)))
(check-sat)
(get-value (x))
