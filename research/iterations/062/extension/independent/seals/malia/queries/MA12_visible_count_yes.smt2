(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const Q Real)
(declare-const N Real)
(declare-const D Real)
(declare-const J Real)
(declare-const R Real)
(declare-const F Real)
(declare-const P Real)
; preserved_impressions
(assert (>= N 4))
; no_visible_numeral
(assert (= P 0))
; test
(assert (=> (> N 1) (= P 1)))
(check-sat)
