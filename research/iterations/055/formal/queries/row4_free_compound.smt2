(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const j Real)
(declare-const e Real)
(declare-const x Real)
(declare-const y Real)
(declare-const t Real)
(declare-const h Real)
(declare-const m Real)
(declare-const q Real)
; E
(assert (> e 0))
; compound
(assert (< x 1))
; rule
(assert (= (+ 15 x) (* 4 (+ 4 e))))
(check-sat)
