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
; proper_A
(assert (and (> A 0) (< A 1)))
; proper_X
(assert (and (> X 0) (< X 1)))
; rule
(assert (= X (* 15 A)))
; hypothetical
(assert (= (* 6 A) 1))
(check-sat)
