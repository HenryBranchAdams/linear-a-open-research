(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const B Real)
(declare-const E Real)
(declare-const U Real)
; test
(assert (= B (+ 2 E)))
(check-sat)
(get-value (B E U))
