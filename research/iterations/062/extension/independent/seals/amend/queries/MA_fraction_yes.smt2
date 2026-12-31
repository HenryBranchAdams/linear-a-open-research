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
; written_four
(assert (= W 4))
; stamps
(assert (or (= F 1) (= F 2)))
; fraction
(assert (and (> X 0) (< X 1)))
; group_formula
(assert (= (* 4 X) F))
; test
(assert (or (= X (/ 1 4)) (= X (/ 1 2))))
(check-sat)
(get-value (N F W H L M D K X U T))
