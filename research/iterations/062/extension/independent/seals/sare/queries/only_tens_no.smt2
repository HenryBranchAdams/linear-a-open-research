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
; tens
(assert (or (= Z 10) (= Z 20) (= Z 30) (= Z 40) (= Z 50) (= Z 60) (= Z 70) (= Z 80) (= Z 90)))
; opposite
(assert (not (= Z (* 4 K))))
(check-sat)
(get-value (X Y Z K J))
