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
(assert (= (+ (* 254 e) (* 8 x)) 33))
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
; verification
(assert (and (= x 0) (= n 0) (= y (* 8 e)) (= (* 41 z) (* 14 (+ 1 e)))))
(check-sat)
(get-value (e x y z n k h j a f))
