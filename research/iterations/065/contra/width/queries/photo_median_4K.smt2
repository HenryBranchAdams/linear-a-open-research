(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const x Real)
; min_start
(assert (>= x (/ 1769 960)))
; max_start
(assert (<= x (/ 2666 665)))
; left
(assert (>= x (/ 1554707 1139200)))
; right
(assert (<= x (/ 2824049 427200)))
(check-sat)
(get-value (x))
