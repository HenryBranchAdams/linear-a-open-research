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
(assert (= J 0))
; gross
(assert (= G (+ 95 J)))
; opposite
(assert (not (= G 95)))
(check-sat)
