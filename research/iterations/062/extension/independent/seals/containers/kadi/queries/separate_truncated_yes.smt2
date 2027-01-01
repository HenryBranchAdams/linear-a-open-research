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
; gross
(assert (= G (+ 95 J)))
; balance
(assert (= A (- G 78)))
; test
(assert (and (>= A 17) (< A 18)))
(check-sat)
(get-value (J D X A B C K G U V))
