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
; L_less_K_less_F
(assert (and (> k (/ 1 20)) (< k (/ 1 8))))
; X_D10_J
(assert (or (= (+ (* 10 u) (* 0 v)) (/ 1 12)) (= (+ (* 9 u) (* 1 v)) (/ 1 12)) (= (+ (* 8 u) (* 2 v)) (/ 1 12)) (= (+ (* 7 u) (* 3 v)) (/ 1 12)) (= (+ (* 6 u) (* 4 v)) (/ 1 12)) (= (+ (* 5 u) (* 5 v)) (/ 1 12)) (= (+ (* 4 u) (* 6 v)) (/ 1 12)) (= (+ (* 3 u) (* 7 v)) (/ 1 12)) (= (+ (* 2 u) (* 8 v)) (/ 1 12)) (= (+ (* 1 u) (* 9 v)) (/ 1 12)) (= (+ (* 0 u) (* 10 v)) (/ 1 12))))
; Y_D4_B
(assert (or (= (+ (* 4 u) (* 0 v)) (/ 1 30)) (= (+ (* 3 u) (* 1 v)) (/ 1 30)) (= (+ (* 2 u) (* 2 v)) (/ 1 30)) (= (+ (* 1 u) (* 3 v)) (/ 1 30)) (= (+ (* 0 u) (* 4 v)) (/ 1 30))))
; S_E3_KL
(assert (or (= (+ (* 3 u) (* 0 v)) (* (/ 1 4) (+ k (/ 1 20)))) (= (+ (* 2 u) (* 1 v)) (* (/ 1 4) (+ k (/ 1 20)))) (= (+ (* 1 u) (* 2 v)) (* (/ 1 4) (+ k (/ 1 20)))) (= (+ (* 0 u) (* 3 v)) (* (/ 1 4) (+ k (/ 1 20))))))
; T_K14_two
(assert (or (= (+ (* 14 u) (* 0 v)) (* 2 k)) (= (+ (* 13 u) (* 1 v)) (* 2 k)) (= (+ (* 12 u) (* 2 v)) (* 2 k)) (= (+ (* 11 u) (* 3 v)) (* 2 k)) (= (+ (* 10 u) (* 4 v)) (* 2 k)) (= (+ (* 9 u) (* 5 v)) (* 2 k)) (= (+ (* 8 u) (* 6 v)) (* 2 k)) (= (+ (* 7 u) (* 7 v)) (* 2 k)) (= (+ (* 6 u) (* 8 v)) (* 2 k)) (= (+ (* 5 u) (* 9 v)) (* 2 k)) (= (+ (* 4 u) (* 10 v)) (* 2 k)) (= (+ (* 3 u) (* 11 v)) (* 2 k)) (= (+ (* 2 u) (* 12 v)) (* 2 k)) (= (+ (* 1 u) (* 13 v)) (* 2 k)) (= (+ (* 0 u) (* 14 v)) (* 2 k))))
; opposite
(assert (not (or (= (+ (* 4 u) (* 0 v)) (/ 1 5)) (= (+ (* 3 u) (* 1 v)) (/ 1 5)) (= (+ (* 2 u) (* 2 v)) (/ 1 5)) (= (+ (* 1 u) (* 3 v)) (/ 1 5)) (= (+ (* 0 u) (* 4 v)) (/ 1 5)))))
(check-sat)
(get-value (u v m a x k c))
