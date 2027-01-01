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
; dots
(assert (or (= n 0) (= n 1) (= n 2)))
; carry102
(assert (or (and (>= e 0) (>= y 0) (<= y (* 28 e))) (and (< e 0) (<= y 0))))
; no_tens
(assert (=> (and (> e 0) (= n 0)) (<= y (* 8 e))))
; trace
(assert (and (>= z 0) (< z (+ 1 e))))
; close102
(assert (= (+ (* 10 n) (* 66 e) y z) 10))
; size
(assert (> e (- 1)))
(check-sat)
(get-value (e x y z n k h j a f))
