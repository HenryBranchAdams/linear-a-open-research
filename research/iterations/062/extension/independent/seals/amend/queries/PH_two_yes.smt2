(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const N Real)
(declare-const F Real)
(declare-const W Real)
(declare-const H Real)
(declare-const L Real)
(declare-const M Real)
(declare-const D Real)
(declare-const K Real)
(declare-const X Real)
(declare-const U Real)
(declare-const T Real)
; one
(assert (= W 1))
; alternative_stamps
(assert (or (= F 1) (= F 2) (= F 4)))
; proper_fraction
(assert (and (> X 0) (< X 1)))
; ceiling
(assert (and (< (- F 1) (+ W X)) (<= (+ W X) F)))
; test
(assert (= F 2))
(check-sat)
(get-value (N F W H L M D K X U T))
