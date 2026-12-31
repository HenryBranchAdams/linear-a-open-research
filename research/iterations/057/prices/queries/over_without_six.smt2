(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const a Real)
(declare-const z Real)
(declare-const e Real)
(declare-const u Real)
(declare-const b Real)
(declare-const d Real)
(declare-const d1 Real)
(declare-const d2 Real)
(declare-const p Real)
; positive slope
(assert (and (> a 0) (> z 0) (< z a)))
; E
(assert (> e 0))
; increment
(assert (and (>= u 0) (< u 1)))
; price
(assert (> b 0))
; first amount
(assert (and (>= d1 b) (< d1 (* 2 b))))
; proper C
(assert (and (> d 0) (< d b)))
; scope
(assert (> (+ d1 d2 (* 2 d)) 0))
; first
(assert (= (+ (* 31 a) p) (- (+ 8 e) d1)))
; second
(assert (= (+ (* 31 a) z p) (- (+ 8 e u) d2)))
; fourth
(assert (= (+ (* 15 a) p) (- (+ 4 e) d)))
; origin
(assert (= p 0))
; low price
(assert (=> (<= b (/ 1 2)) (<= (* 2 d) (+ b e))))
; high price
(assert (=> (> b (/ 1 2)) (>= (* 2 (- b d)) (- (/ 1 2) e))))
(check-sat)
(get-value (a z e u b d d1 d2 p))
