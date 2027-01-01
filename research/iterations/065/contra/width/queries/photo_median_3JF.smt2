(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const x Real)
; min_start
(assert (>= x (/ 1769 960)))
; max_start
(assert (<= x (/ 2666 665)))
; left
(assert (>= x (/ 4347136859 989395200)))
; right
(assert (<= x (/ 15403240751 6925766400)))
(check-sat)
