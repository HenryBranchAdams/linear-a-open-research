(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const G Real)
(declare-const M Real)
(declare-const D Real)
(declare-const J Real)
(declare-const L Real)
(declare-const K Real)
(declare-const U Real)
(declare-const X Real)
(declare-const A Real)
(declare-const Q Real)
(declare-const R Real)
(declare-const H Real)
(declare-const S Real)
; at_28
(assert (= 5 (* S 1)))
; positive
(assert (> S 0))
; marked
(assert (= G 40))
; rule
(assert (= G (* 5 M)))
; differing
(assert (not (= M 8)))
(check-sat)
