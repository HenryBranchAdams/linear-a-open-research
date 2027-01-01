(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const X Real)
(declare-const Y Real)
(declare-const Z Real)
(declare-const K Real)
(declare-const J Real)
; five
(assert (= Y 5))
; test
(assert (>= Y 10))
(check-sat)
