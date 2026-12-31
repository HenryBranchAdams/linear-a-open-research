(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const j Real)
(declare-const e Real)
(declare-const c Real)
(declare-const x Real)
(declare-const y Real)
(declare-const q Real)
(declare-const u Real)
(declare-const t Real)
(declare-const m Real)
(declare-const h Real)
(declare-const k Real)
(declare-const r Real)
; J
(assert (and (> j 0) (< j 1)))
; E
(assert (and (> e 0) (< e 1)))
; C
(assert (and (> c 0) (< c 1)))
; first tail
(assert (and (> x 0) (< x 1)))
; second tail
(assert (and (> y 0) (< y 1)))
; third goods tail
(assert (and (> t 0) (< t 1)))
; H
(assert (and (> h 0) (< h 1)))
; continuation
(assert (>= m 0))
; extra after E
(assert (>= u 0))
; count
(assert (or (= q 0) (= q 1) (= q 2)))
; goods
(assert (= (+ 24 (* 3 e) u t m) (+ 25 h)))
; visible
(assert (= k (+ 1 x q y (* 2 c))))
; additive
(assert (= c (+ j e)))
; ht104
(assert (= (+ 45 j 20 j 29) 95))
; residual
(assert (= r (- (* 4 (+ 25 h)) (+ 93 j k))))
; reading
(assert (or (<= q 1) (or (<= x t) (<= y t))))
; terminal
(assert (and (>= (+ k r) 6) (< (+ k r) 7)))
(check-sat)
(get-value (j e c x y q u t m h k r))
