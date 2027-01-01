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
; J
(assert (and (>= J 0) (< J 1)))
; source
(assert (= D (+ 14 (* 0 J))))
; needed
(assert (= (+ X 81 (* 1 J)) 61))
; opposite
(assert (not (and (> D 0) (> X 0))))
(check-sat)
(get-value (J D X A B C K G U V))
