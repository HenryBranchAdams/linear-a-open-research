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
; observed_written
(assert (= W 20))
; initial
(assert (= N 2))
; visible
(assert (= F 2))
; opposite
(assert (not (= F W)))
(check-sat)
(get-value (N F W H L M D K X U T))
