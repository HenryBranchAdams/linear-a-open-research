(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const X Real)
(declare-const Y Real)
(declare-const Z Real)
(declare-const K Real)
(declare-const J Real)
; five
(assert (= Y 5))
; opposite
(assert (not (>= Y 10)))
(check-sat)
(get-value (X Y Z K J))
