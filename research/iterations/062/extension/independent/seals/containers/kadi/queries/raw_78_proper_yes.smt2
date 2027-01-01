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
(assert (and (> J 0) (< J 1)))
; gross
(assert (= G (+ 95 J)))
; test
(assert (= G 78))
(check-sat)
