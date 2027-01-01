(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const Q Real)
(declare-const X Real)
(declare-const Y Real)
; Q_domain
(assert (or (= Q 2)))
; opposite
(assert (not (>= Q 100)))
(check-sat)
(get-value (Q X Y))
