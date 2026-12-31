(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const x Real)
(declare-const y Real)
(declare-const z Real)
(declare-const h Real)
; Da5234
(assert (>= x 80))
; Dd1376
(assert (>= y 70))
; De1381
(assert (>= z 192))
; Dn1096_capacity
(assert (<= (+ x y z) 330))
(check-sat)
