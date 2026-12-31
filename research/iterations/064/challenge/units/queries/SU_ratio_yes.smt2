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
; S_E3
(assert (or (= (+ (* 3 u) (* 0 v)) 1) (= (+ (* 2 u) (* 1 v)) 1) (= (+ (* 1 u) (* 2 v)) 1) (= (+ (* 0 u) (* 3 v)) 1)))
; U_E7
(assert (or (= (+ (* 7 u) (* 0 v)) x) (= (+ (* 6 u) (* 1 v)) x) (= (+ (* 5 u) (* 2 v)) x) (= (+ (* 4 u) (* 3 v)) x) (= (+ (* 3 u) (* 4 v)) x) (= (+ (* 2 u) (* 5 v)) x) (= (+ (* 1 u) (* 6 v)) x) (= (+ (* 0 u) (* 7 v)) x)))
; twofold
(assert (<= v (* 2 u)))
; proposition
(assert (and (>= (* 6 x) 7) (<= (* 3 x) 14)))
(check-sat)
(get-value (u v m a x k c))
