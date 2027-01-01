(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const x Real)
; min_start
(assert (>= x (/ 1769 960)))
; max_start
(assert (<= x (/ 2666 665)))
; left
(assert (>= x (/ 8643314839 1154294400)))
; right
(assert (<= x (/ 389700281 288573600)))
(check-sat)
