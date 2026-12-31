(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const i Real)
(declare-const j Real)
(declare-const k Real)
(declare-const l Real)
(declare-const q Real)
(declare-const x Real)
(declare-const y Real)
(declare-const C Real)
(declare-const E Real)
(declare-const J Real)
(declare-const V Real)
(declare-const H Real)
(declare-const t Real)
(declare-const w Real)
(declare-const d Real)
(declare-const n Real)
(declare-const T Real)
; orientation
(assert (and (or (= i (- 1)) (= i 0) (= i 1)) (or (= j (- 1)) (= j 0) (= j 1)) (or (= k (- 1)) (= k 0) (= k 1)) (or (= l (- 1)) (= l 0) (= l 1))))
; count
(assert (or (= q 0) (= q 1) (= q 2) (= q 3)))
; first_X
(assert (and (> x 0) (< x 1)))
; second_remainder
(assert (and (> y 0) (< y 1)))
; equal_JE
(assert (and (> C 0) (< C 1)))
; scope
(assert (= T (+ w (+ (ite (= i 1) (+ 1 x) (ite (= i 0) 0 (- (+ 1 x)))) (ite (= j 1) (+ q y) (ite (= j 0) 0 (- (+ q y)))) (ite (= k 1) C (ite (= k 0) 0 (- C))) (ite (= l 1) C (ite (= l 0) 0 (- C)))))))
; no_opening
(assert (= w 0))
; J
(assert (and (> J 0) (< J 1)))
; E
(assert (and (> E 0) (< E 1)))
; V
(assert (and (>= V 0) (< V 1)))
; third
(assert (and (> t 0) (< t 1)))
; H
(assert (and (> H 0) (< H 1)))
; olive
(assert (= (+ 93 J) (+ (+ (ite (= i 1) 31 (ite (= i 0) 0 (- 31))) (ite (= j 1) (+ 31 J) (ite (= j 0) 0 (- (+ 31 J)))) (ite (= k 1) 16 (ite (= k 0) 0 (- 16))) (ite (= l 1) 15 (ite (= l 0) 0 (- 15)))) n)))
; goods
(assert (= (+ 25 H) (+ (+ (ite (= i 1) (+ 8 E) (ite (= i 0) 0 (- (+ 8 E)))) (ite (= j 1) (+ 8 V) (ite (= j 0) 0 (- (+ 8 V)))) (ite (= k 1) (+ 4 t) (ite (= k 0) 0 (- (+ 4 t)))) (ite (= l 1) (+ 4 E) (ite (= l 0) 0 (- (+ 4 E))))) d)))
; no_lost_olive
(assert (= n 0))
; no_lost_goods
(assert (= d 0))
; half
(assert (= (* 2 J) 1))
; quarter
(assert (= (* 4 E) 1))
; additive
(assert (= C (+ J E)))
; goods_tail
(assert (= V C))
; closing
(assert (>= T 6))
; two
(assert (= q 2))
; ceiling
(assert (<= (+ J H) 1))
; denial
(assert (not (and (> x (+ t (/ 1 4))) (> y (+ t (/ 1 4))))))
(check-sat)
