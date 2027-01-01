(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const X Real)
(declare-const Y Real)
(declare-const Z Real)
(declare-const K Real)
(declare-const J Real)
; first_grain
(assert (= K 14))
; WA
(assert (= (* 4 K) 70))
; last_grain
(assert (= (* 4 K) 40))
(check-sat)
