(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const Q Real)
(declare-const X Real)
(declare-const Y Real)
; Q_domain
(assert (or (= Q 2) (= Q 15) (= Q 100) (= Q 102) (= Q 105)))
; test
(assert (= Q 1))
(check-sat)
