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
; low
(assert (= c 3000))
; intact
(assert (or (and (= p 1111) (<= (+ (* 31 u) (+ (* 31 u) j) (* 16 u) (* 15 u)) c)) (and (= p 1112) (<= (+ (* 31 u) (+ (* 31 u) j) (* 16 u)) c) (<= (* 15 u) c)) (and (= p 1121) (<= (+ (* 31 u) (+ (* 31 u) j) (* 15 u)) c) (<= (* 16 u) c)) (and (= p 1122) (<= (+ (* 31 u) (+ (* 31 u) j)) c) (<= (+ (* 16 u) (* 15 u)) c)) (and (= p 1123) (<= (+ (* 31 u) (+ (* 31 u) j)) c) (<= (* 16 u) c) (<= (* 15 u) c)) (and (= p 1211) (<= (+ (* 31 u) (* 16 u) (* 15 u)) c) (<= (+ (* 31 u) j) c)) (and (= p 1212) (<= (+ (* 31 u) (* 16 u)) c) (<= (+ (+ (* 31 u) j) (* 15 u)) c)) (and (= p 1213) (<= (+ (* 31 u) (* 16 u)) c) (<= (+ (* 31 u) j) c) (<= (* 15 u) c)) (and (= p 1221) (<= (+ (* 31 u) (* 15 u)) c) (<= (+ (+ (* 31 u) j) (* 16 u)) c)) (and (= p 1222) (<= (* 31 u) c) (<= (+ (+ (* 31 u) j) (* 16 u) (* 15 u)) c)) (and (= p 1223) (<= (* 31 u) c) (<= (+ (+ (* 31 u) j) (* 16 u)) c) (<= (* 15 u) c)) (and (= p 1231) (<= (+ (* 31 u) (* 15 u)) c) (<= (+ (* 31 u) j) c) (<= (* 16 u) c)) (and (= p 1232) (<= (* 31 u) c) (<= (+ (+ (* 31 u) j) (* 15 u)) c) (<= (* 16 u) c)) (and (= p 1233) (<= (* 31 u) c) (<= (+ (* 31 u) j) c) (<= (+ (* 16 u) (* 15 u)) c))))
; intact_at_low_limit
(assert (<= j 24))
(check-sat)
(get-value (u j c overflow p h k))
