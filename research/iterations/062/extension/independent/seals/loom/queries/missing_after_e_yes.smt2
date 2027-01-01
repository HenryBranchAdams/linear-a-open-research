(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const B Real)
(declare-const E Real)
(declare-const U Real)
; b
(assert (and (> B 0) (< B 1)))
; e
(assert (and (> E 0) (< E 1)))
; posting
(assert (= (+ U E) (+ 2 E)))
; test
(assert (= U 2))
(check-sat)
(get-value (B E U))
