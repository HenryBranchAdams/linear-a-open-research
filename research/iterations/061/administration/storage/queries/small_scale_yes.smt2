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
; low
(assert (= c 3000))
; small
(assert (= u (/ 144 5)))
; small_scale
(assert (<= (+ (* 93 u) j) c))
(check-sat)
(get-value (u j c overflow p h k))
