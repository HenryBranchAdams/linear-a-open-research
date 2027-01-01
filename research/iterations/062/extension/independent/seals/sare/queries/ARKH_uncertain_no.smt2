(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const X Real)
(declare-const Y Real)
(declare-const Z Real)
(declare-const K Real)
(declare-const J Real)
; five
(assert (= Y 5))
; RE_or_other
(assert (or (= J 0) (= J 1)))
; opposite
(assert (not (=> (= J 1) (>= Y 10))))
(check-sat)
(get-value (X Y Z K J))
