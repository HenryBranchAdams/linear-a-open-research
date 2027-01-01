(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const A Real)
(declare-const B Real)
(declare-const S Real)
(declare-const L Real)
(declare-const W Real)
(declare-const X Real)
(declare-const F Real)
(declare-const I Real)
(declare-const U Real)
(declare-const D Real)
(declare-const K Real)
(declare-const Z Real)
(declare-const V Real)
(declare-const N Real)
; mark
(assert (< A F))
; deposition
(assert (< F X))
; fired_before_arrival
(assert (< F I))
; received
(assert (< I X))
; opposite
(assert (not (< I A)))
(check-sat)
(get-value (A B S L W X F I U D K Z V N))
