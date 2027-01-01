(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const B Real)
(declare-const E Real)
(declare-const U Real)
; B_third
(assert (= (* 3 B) 1))
; E_quarter
(assert (= (* 4 E) 1))
; opposite
(assert (not (= (+ 0 0 0 2 0) (+ 3 E))))
(check-sat)
(get-value (B E U))
