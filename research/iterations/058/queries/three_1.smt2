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
; exclude assignment 1
(assert (not (and (= r 53) (= h 53))))
(check-sat)
