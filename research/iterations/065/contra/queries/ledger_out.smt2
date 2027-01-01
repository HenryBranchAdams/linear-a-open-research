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
; amount
(assert (= (+ 976 33 33 3 5 (* 10 h) (* 10 j)) 1060))
; ten_or_stop
(assert (and (or (= h 0) (= h 1)) (or (= j 0) (= j 1))))
; reversal
(assert (or (= y 1) (= y (- 1))))
; store
(assert (= k 1060))
; move
(assert (= x (+ k (* y 1060))))
; other
(assert (and (>= x 0) (<= x 2120)))
; direction
(assert (= y (- 1)))
; D
(assert (= h 0))
(check-sat)
(get-value (e x y z n k h j a f))
