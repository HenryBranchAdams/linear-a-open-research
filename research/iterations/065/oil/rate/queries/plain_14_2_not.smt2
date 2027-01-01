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
; grain
(assert (= G 45))
; M_obs
(assert (= M 5))
; D_obs
(assert (= D 4))
; other
(assert (not (= G (* 5 (+ M D)))))
(check-sat)
