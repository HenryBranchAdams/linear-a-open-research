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
; low
(assert (= c 3000))
; intact_at_low
(assert (not (or (and (<= (+ (* 31 u) (+ (* 31 u) j) (* 16 u) (* 15 u)) c)) (and (<= (+ (* 31 u) (+ (* 31 u) j) (* 16 u)) c) (<= (* 15 u) c)) (and (<= (+ (* 31 u) (+ (* 31 u) j) (* 15 u)) c) (<= (* 16 u) c)) (and (<= (+ (* 31 u) (+ (* 31 u) j)) c) (<= (+ (* 16 u) (* 15 u)) c)) (and (<= (+ (* 31 u) (+ (* 31 u) j)) c) (<= (* 16 u) c) (<= (* 15 u) c)) (and (<= (+ (* 31 u) (* 16 u) (* 15 u)) c) (<= (+ (* 31 u) j) c)) (and (<= (+ (* 31 u) (* 16 u)) c) (<= (+ (+ (* 31 u) j) (* 15 u)) c)) (and (<= (+ (* 31 u) (* 16 u)) c) (<= (+ (* 31 u) j) c) (<= (* 15 u) c)) (and (<= (+ (* 31 u) (* 15 u)) c) (<= (+ (+ (* 31 u) j) (* 16 u)) c)) (and (<= (* 31 u) c) (<= (+ (+ (* 31 u) j) (* 16 u) (* 15 u)) c)) (and (<= (* 31 u) c) (<= (+ (+ (* 31 u) j) (* 16 u)) c) (<= (* 15 u) c)) (and (<= (+ (* 31 u) (* 15 u)) c) (<= (+ (* 31 u) j) c) (<= (* 16 u) c)) (and (<= (* 31 u) c) (<= (+ (+ (* 31 u) j) (* 15 u)) c) (<= (* 16 u) c)) (and (<= (* 31 u) c) (<= (+ (* 31 u) j) c) (<= (+ (* 16 u) (* 15 u)) c)))))
(check-sat)
(get-value (u j c overflow p h k))
