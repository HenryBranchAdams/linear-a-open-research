(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const u Real)
(declare-const v Real)
(declare-const m Real)
(declare-const a Real)
(declare-const x Real)
(declare-const k Real)
(declare-const c Real)
; D_times_J
(assert (= x (/ 1 10)))
; E_times_KL
(assert (= m (/ 5 192)))
; K_times_two
(assert (= a (/ 1 8)))
; positive_ordered
(assert (and (> u 0) (< u v)))
; X_D10
(assert (or (= (+ (* 10 u) (* 0 v)) x) (= (+ (* 9 u) (* 1 v)) x) (= (+ (* 8 u) (* 2 v)) x) (= (+ (* 7 u) (* 3 v)) x) (= (+ (* 6 u) (* 4 v)) x) (= (+ (* 5 u) (* 5 v)) x) (= (+ (* 4 u) (* 6 v)) x) (= (+ (* 3 u) (* 7 v)) x) (= (+ (* 2 u) (* 8 v)) x) (= (+ (* 1 u) (* 9 v)) x) (= (+ (* 0 u) (* 10 v)) x)))
; S_E3
(assert (or (= (+ (* 3 u) (* 0 v)) m) (= (+ (* 2 u) (* 1 v)) m) (= (+ (* 1 u) (* 2 v)) m) (= (+ (* 0 u) (* 3 v)) m)))
; opposite
(assert (not (or (= (+ (* 14 u) (* 0 v)) a) (= (+ (* 13 u) (* 1 v)) a) (= (+ (* 12 u) (* 2 v)) a) (= (+ (* 11 u) (* 3 v)) a) (= (+ (* 10 u) (* 4 v)) a) (= (+ (* 9 u) (* 5 v)) a) (= (+ (* 8 u) (* 6 v)) a) (= (+ (* 7 u) (* 7 v)) a) (= (+ (* 6 u) (* 8 v)) a) (= (+ (* 5 u) (* 9 v)) a) (= (+ (* 4 u) (* 10 v)) a) (= (+ (* 3 u) (* 11 v)) a) (= (+ (* 2 u) (* 12 v)) a) (= (+ (* 1 u) (* 13 v)) a) (= (+ (* 0 u) (* 14 v)) a))))
(check-sat)
(get-value (u v m a x k c))
