(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const r Real)
(declare-const h Real)
; two candidate readings
(assert (or (= r 53) (= r 60)))
; jar third
(assert (= h 53))
; same sign at position three
(assert (= r h))
(check-sat)
(get-value (r h))
