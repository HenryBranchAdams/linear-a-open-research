(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const r Real)
(declare-const h Real)
; RA at PH Wa 32
(assert (= r 60))
; same third
(assert (= r h))
(check-sat)
(get-value (r h))
