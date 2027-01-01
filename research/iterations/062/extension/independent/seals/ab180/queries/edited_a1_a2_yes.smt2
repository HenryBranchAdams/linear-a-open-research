(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const Q Real)
(declare-const X Real)
(declare-const Y Real)
; X_domain
(assert (or (= X 2)))
; Y_domain
(assert (or (= Y 2)))
; test
(assert (< X Y))
(check-sat)
