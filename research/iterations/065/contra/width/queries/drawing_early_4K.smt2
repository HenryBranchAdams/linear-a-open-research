(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const x Real)
; min_start
(assert (>= x (/ 1769 960)))
; max_start
(assert (<= x (/ 2666 665)))
; left
(assert (>= x (/ 4819 11904)))
; right
(assert (<= x (/ 145402701 17657600)))
(check-sat)
(get-value (x))
