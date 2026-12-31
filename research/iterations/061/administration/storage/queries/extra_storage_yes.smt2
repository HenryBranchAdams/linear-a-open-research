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
; imported
(assert (= u 96))
; half
(assert (= (* 2 j) u))
; extra
(assert (>= overflow 0))
; full
(assert (<= (+ (* 93 u) j) (+ c overflow)))
; extra_storage
(assert (>= overflow 5376))
(check-sat)
(get-value (u j c overflow p h k))
