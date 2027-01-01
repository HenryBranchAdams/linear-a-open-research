(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const X Real)
(declare-const Y Real)
(declare-const Z Real)
(declare-const K Real)
(declare-const J Real)
; WA_SA
(assert (= X 4))
; WA_RE
(assert (= Y 70))
; second_RE
(assert (= Z 40))
; opposite
(assert (not (= Y Z)))
(check-sat)
(get-value (X Y Z K J))
