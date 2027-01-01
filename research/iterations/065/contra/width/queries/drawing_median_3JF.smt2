(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const x Real)
; min_start
(assert (>= x (/ 1769 960)))
; max_start
(assert (<= x (/ 2666 665)))
; left
(assert (>= x (/ 29946534551 4020576000)))
; right
(assert (<= x (/ 427602893 241234560)))
(check-sat)
