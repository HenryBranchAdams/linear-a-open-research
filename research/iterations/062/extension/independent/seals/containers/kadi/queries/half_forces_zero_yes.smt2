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
; unconverted
(assert (= D (+ 34 J)))
; converted
(assert (= X 17))
; half
(assert (= (* 2 X) D))
; test
(assert (= J 0))
(check-sat)
(get-value (J D X A B C K G U V))
