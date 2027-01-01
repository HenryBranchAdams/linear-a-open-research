(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const J Real)
(declare-const D Real)
(declare-const X Real)
(declare-const A Real)
(declare-const B Real)
(declare-const C Real)
(declare-const K Real)
(declare-const G Real)
(declare-const U Real)
(declare-const V Real)
; tail
(assert (and (>= J 0) (< J 1)))
; converted
(assert (> X 0))
; rest
(assert (= A (+ 78 J)))
; opposite
(assert (not (= (+ A X) 78)))
(check-sat)
(get-value (J D X A B C K G U V))
