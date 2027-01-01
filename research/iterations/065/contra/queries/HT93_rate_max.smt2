(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const e Real)
(declare-const x Real)
(declare-const y Real)
(declare-const z Real)
(declare-const n Real)
(declare-const k Real)
(declare-const h Real)
(declare-const j Real)
(declare-const a Real)
(declare-const f Real)
; size
(assert (> e (- 1)))
; carry93
(assert (or (and (> e 0) (>= x 0)) (and (<= e 0) (<= x 0))))
; close93
(assert (= (+ (* 254 e) (* 8 x)) 29))
; exact
(assert (= (* 254 e) 29))
(check-sat)
(get-value (e x y z n k h j a f))
