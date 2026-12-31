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
; closing
(assert (= T 5))
; denial
(assert (not (or (and (= q 1) (= i 1) (= j 1) (= k 1) (= l 1)) (and (= q 2) (= i 1) (= j 1) (= k 0) (= l 1)) (and (= q 2) (= i 1) (= j 1) (= k 1) (= l 0)) (and (= q 2) (= i 1) (= j 1) (= k 1) (= l 1)) (and (= q 3) (= i 0) (= j 1) (= k 1) (= l 1)) (and (= q 3) (= i 1) (= j 1) (= k (- 1)) (= l (- 1))) (and (= q 3) (= i 1) (= j 1) (= k (- 1)) (= l 0)) (and (= q 3) (= i 1) (= j 1) (= k (- 1)) (= l 1)) (and (= q 3) (= i 1) (= j 1) (= k 0) (= l (- 1))) (and (= q 3) (= i 1) (= j 1) (= k 0) (= l 0)) (and (= q 3) (= i 1) (= j 1) (= k 0) (= l 1)) (and (= q 3) (= i 1) (= j 1) (= k 1) (= l (- 1))) (and (= q 3) (= i 1) (= j 1) (= k 1) (= l 0)) (and (= q 3) (= i 1) (= j 1) (= k 1) (= l 1)))))
(check-sat)
