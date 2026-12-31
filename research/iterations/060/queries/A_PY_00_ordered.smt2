(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const a Real)
(declare-const b Real)
; A_choice
(assert (or (= a 0) (= a 1)))
; B_choice
(assert (or (= b 0) (= b 1)))
; groupA
(assert (= a 0))
; groupB
(assert (= b 0))
; order
(assert (= a b))
(check-sat)
(get-value (a b))
