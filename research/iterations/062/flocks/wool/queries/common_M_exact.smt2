(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const p Real)
(declare-const q Real)
(declare-const h Real)
(declare-const x Real)
(declare-const y Real)
; proper_subunit
(assert (and (> h 0) (< h 1)))
; Dk1065
(assert (= 4 (* 12 h)))
; Dk1071
(assert (= 2 (* 4 h)))
; Dk1072
(assert (= 4 (* 12 h)))
(check-sat)
