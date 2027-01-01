(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const Q Real)
(declare-const X Real)
(declare-const Y Real)
; Q_domain
(assert (or (= Q 2)))
; test
(assert (<= Q 6))
(check-sat)
(get-value (Q X Y))
