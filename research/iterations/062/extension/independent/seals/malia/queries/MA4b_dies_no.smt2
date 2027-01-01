(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const Q Real)
(declare-const N Real)
(declare-const D Real)
(declare-const J Real)
(declare-const R Real)
(declare-const F Real)
(declare-const P Real)
; six_impressions
(assert (= N 6))
; one_matrix
(assert (= D 1))
; five_variant
(assert (= F 5))
; positive_quantity
(assert (> Q 0))
; MA4b_high_place
(assert (>= Q 100))
; opposite
(assert (not (= Q D)))
(check-sat)
(get-value (Q N D J R F P))
