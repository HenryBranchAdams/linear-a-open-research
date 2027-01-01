(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const B Real)
(declare-const E Real)
(declare-const U Real)
; opposite
(assert (not (= B (+ 2 E))))
(check-sat)
(get-value (B E U))
