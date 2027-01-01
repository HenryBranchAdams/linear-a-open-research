(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const X Real)
(declare-const Y Real)
(declare-const Z Real)
(declare-const K Real)
(declare-const J Real)
; prior_grain
(assert (= K 14))
; RE_broken
(assert (and (>= Z 10) (<= Z 90)))
; link
(assert (= Z (* 4 K)))
; opposite
(assert (not (= Z 56)))
(check-sat)
