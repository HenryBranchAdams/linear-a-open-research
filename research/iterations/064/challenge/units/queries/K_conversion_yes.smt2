(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const u Real)
(declare-const v Real)
(declare-const m Real)
(declare-const a Real)
(declare-const x Real)
(declare-const k Real)
(declare-const c Real)
; positive_ordered
(assert (and (> u 0) (< u v)))
; twofold
(assert (<= v (* 2 u)))
; X_D10
(assert (or (= (+ (* 10 u) (* 0 v)) (/ 1 2)) (= (+ (* 9 u) (* 1 v)) (/ 1 2)) (= (+ (* 8 u) (* 2 v)) (/ 1 2)) (= (+ (* 7 u) (* 3 v)) (/ 1 2)) (= (+ (* 6 u) (* 4 v)) (/ 1 2)) (= (+ (* 5 u) (* 5 v)) (/ 1 2)) (= (+ (* 4 u) (* 6 v)) (/ 1 2)) (= (+ (* 3 u) (* 7 v)) (/ 1 2)) (= (+ (* 2 u) (* 8 v)) (/ 1 2)) (= (+ (* 1 u) (* 9 v)) (/ 1 2)) (= (+ (* 0 u) (* 10 v)) (/ 1 2))))
; T_K14
(assert (or (= (+ (* 14 u) (* 0 v)) (* 2 a)) (= (+ (* 13 u) (* 1 v)) (* 2 a)) (= (+ (* 12 u) (* 2 v)) (* 2 a)) (= (+ (* 11 u) (* 3 v)) (* 2 a)) (= (+ (* 10 u) (* 4 v)) (* 2 a)) (= (+ (* 9 u) (* 5 v)) (* 2 a)) (= (+ (* 8 u) (* 6 v)) (* 2 a)) (= (+ (* 7 u) (* 7 v)) (* 2 a)) (= (+ (* 6 u) (* 8 v)) (* 2 a)) (= (+ (* 5 u) (* 9 v)) (* 2 a)) (= (+ (* 4 u) (* 10 v)) (* 2 a)) (= (+ (* 3 u) (* 11 v)) (* 2 a)) (= (+ (* 2 u) (* 12 v)) (* 2 a)) (= (+ (* 1 u) (* 13 v)) (* 2 a)) (= (+ (* 0 u) (* 14 v)) (* 2 a))))
; proposition
(assert (and (>= (* 40 a) 7) (<= (* 10 a) 7)))
(check-sat)
(get-value (u v m a x k c))
