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
; digits
(assert (< A B))
; contacts
(assert (< S L))
; paint1
(assert (< B W))
; paint2
(assert (< L W))
; damage
(assert (< W X))
; fire
(assert (< X F))
; trace
(assert (< S B))
; opposite
(assert (not (< B S)))
(check-sat)
(get-value (A B S L W X F I U D K Z V N))
