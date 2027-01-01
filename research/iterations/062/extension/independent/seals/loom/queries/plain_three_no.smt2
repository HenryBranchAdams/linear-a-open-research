(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const B Real)
(declare-const E Real)
(declare-const U Real)
; b
(assert (and (> B 0) (< B 1)))
; e
(assert (and (> E 0) (< E 1)))
; opposite
(assert (not (or (= B 3) (= E 3) (= (+ B E) 3))))
(check-sat)
(get-value (B E U))
