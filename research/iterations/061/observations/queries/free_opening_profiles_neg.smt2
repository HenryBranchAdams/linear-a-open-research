(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const q Real)
(declare-const x Real)
(declare-const y Real)
(declare-const t Real)
(declare-const H Real)
(declare-const u Real)
(declare-const K Real)
(declare-const r Real)
(declare-const d Real)
(declare-const z Real)
; count
(assert (or (= q 0) (= q 1) (= q 2) (= q 3)))
; first
(assert (and (< 0 x) (< x 1)))
; second
(assert (and (< 0 y) (< y 1)))
; third
(assert (and (< 0 t) (< t 1)))
; goods
(assert (and (= H (+ (/ 1 4) t)) (> H 0) (< H 1)))
; sum
(assert (= K (+ (/ 5 2) q x y)))
; a9
(assert (and (>= d 0) (< d 1)))
; b6
(assert (and (>= r 0) (< r 1)))
; point
(assert (or (= z 0) (= z 1)))
; rule
(assert (and (> u 0) (= (+ u K) (+ 6 d))))
; denial
(assert (not (or (and (= q 0) (= d 0) (= r 0) (= z 0)) (and (= q 0) (= d 0) (= r 0) (= z 1)) (and (= q 0) (= d 0) (> r 0) (= z 0)) (and (= q 0) (= d 0) (> r 0) (= z 1)) (and (= q 0) (> d 0) (= r 0) (= z 0)) (and (= q 0) (> d 0) (= r 0) (= z 1)) (and (= q 0) (> d 0) (> r 0) (= z 0)) (and (= q 0) (> d 0) (> r 0) (= z 1)) (and (= q 1) (= d 0) (= r 0) (= z 0)) (and (= q 1) (= d 0) (= r 0) (= z 1)) (and (= q 1) (= d 0) (> r 0) (= z 0)) (and (= q 1) (= d 0) (> r 0) (= z 1)) (and (= q 1) (> d 0) (= r 0) (= z 0)) (and (= q 1) (> d 0) (= r 0) (= z 1)) (and (= q 1) (> d 0) (> r 0) (= z 0)) (and (= q 1) (> d 0) (> r 0) (= z 1)) (and (= q 2) (= d 0) (= r 0) (= z 0)) (and (= q 2) (= d 0) (= r 0) (= z 1)) (and (= q 2) (= d 0) (> r 0) (= z 0)) (and (= q 2) (= d 0) (> r 0) (= z 1)) (and (= q 2) (> d 0) (= r 0) (= z 0)) (and (= q 2) (> d 0) (= r 0) (= z 1)) (and (= q 2) (> d 0) (> r 0) (= z 0)) (and (= q 2) (> d 0) (> r 0) (= z 1)) (and (= q 3) (= d 0) (= r 0) (= z 0)) (and (= q 3) (= d 0) (= r 0) (= z 1)) (and (= q 3) (= d 0) (> r 0) (= z 0)) (and (= q 3) (= d 0) (> r 0) (= z 1)) (and (= q 3) (> d 0) (= r 0) (= z 0)) (and (= q 3) (> d 0) (= r 0) (= z 1)) (and (= q 3) (> d 0) (> r 0) (= z 0)) (and (= q 3) (> d 0) (> r 0) (= z 1)))))
(check-sat)
