(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const j Real)
(declare-const e Real)
(declare-const c Real)
(declare-const x Real)
(declare-const y Real)
(declare-const t Real)
(declare-const q Real)
(declare-const f Real)
(declare-const l Real)
(declare-const a Real)
(declare-const d Real)
(declare-const r Real)
(declare-const z Real)
(declare-const m Real)
(declare-const n Real)
(declare-const h Real)
(declare-const u Real)
(declare-const v Real)
(declare-const w Real)
; J
(assert (and (> j 0) (< j 1)))
; E
(assert (and (> e 0) (< e 1)))
; JE
(assert (and (> c 0) (< c 1)))
; add_JE
(assert (= c (+ j e)))
; x
(assert (and (> x 0) (< x 1)))
; y
(assert (and (> y 0) (< y 1)))
; t
(assert (and (> t 0) (< t 1)))
; q
(assert (or (= q 0) (= q 1) (= q 2) (= q 3)))
; F
(assert (and (> f 0) (< f 1)))
; L2
(assert (and (> l 0) (< l 1)))
; A
(assert (and (> a 0) (< a 1)))
; a9_extra
(assert (and (>= d 0) (<= d 1)))
; b6_extra
(assert (and (>= r 0) (< r 1)))
; b3
(assert (or (= z 0) (= z 10)))
; b_gap
(assert (>= m 0))
; b1_tail
(assert (or (= n 0) (= n (+ j e))))
; H
(assert (and (> h 0) (< h 1)))
; other_goods
(assert (>= w 0))
; front_error
(assert (= u (- (+ 6 d) (+ 1 x q y c c))))
; back_error
(assert (= v (- (+ 11 1 n 4 1 z j l a e f m) (+ 20 5 r))))
; HT104
(assert (= (+ 45 j 20 j 29) 95))
; E_value
(assert (= e (/ 1 4)))
; point
(assert (= z 10))
; reverse
(assert (= n (+ j e)))
; copied
(assert (and (= x y) (= y t)))
; goods_EJ
(assert (= (+ 8 e 8 e j 4 t 4 e w) (+ 25 h)))
; no_extra_goods
(assert (= w 0))
; no_extra_b
(assert (= m 0))
; F_value
(assert (= f (/ 1 8)))
; AL
(assert (= (+ a l) (/ 1 8)))
; same_closing
(assert (= r h))
; HT93
(assert (<= (+ j h) 1))
; rule
(assert (= u 0))
; predicted
(assert (and (= q 3) (= d 0) (= x (/ 1 4)) (= h (/ 1 2))))
(check-sat)
(get-value (j e c x y t q f l a d r z m n h u v w))
