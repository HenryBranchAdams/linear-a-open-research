(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const u Real)
(declare-const j Real)
(declare-const c Real)
(declare-const overflow Real)
(declare-const p Real)
(declare-const h Real)
(declare-const k Real)
; physical
(assert (> u 0))
; tail
(assert (and (>= j 0) (< j u)))
; capacity
(assert (and (> c 0) (<= c 3600)))
; half
(assert (= (* 2 j) u))
; small
(assert (= u (/ 144 5)))
; htail
(assert (and (> h 0) (< h 1)))
; short
(assert (and (>= k 0) (< k 1)))
; full
(assert (<= (+ (+ (* 93 u) j) (* (/ 144 5) (+ 25 h 6 k))) c))
; three_tail
(assert (<= (+ h k) (/ 1 2)))
(check-sat)
(get-value (u j c overflow p h k))
