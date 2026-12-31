(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const r Real)
(declare-const h Real)
; jar third
(assert (= h 53))
; same third
(assert (= r h))
(check-sat)
(get-value (r h))
