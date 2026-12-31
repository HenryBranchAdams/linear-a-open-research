(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const r Real)
(declare-const h Real)
; two candidate readings
(assert (or (= r 53) (= r 60)))
; jar third
(assert (= h 53))
; exclude assignment 1
(assert (not (and (= r 53) (= h 53))))
; exclude assignment 2
(assert (not (and (= r 60) (= h 53))))
(check-sat)
