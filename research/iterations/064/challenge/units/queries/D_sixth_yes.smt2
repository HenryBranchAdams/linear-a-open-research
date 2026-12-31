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
; Y_D4
(assert (or (= (+ (* 4 u) (* 0 v)) m) (= (+ (* 3 u) (* 1 v)) m) (= (+ (* 2 u) (* 2 v)) m) (= (+ (* 1 u) (* 3 v)) m) (= (+ (* 0 u) (* 4 v)) m)))
; P_plain4
(assert (or (= (+ (* 4 u) (* 0 v)) 1) (= (+ (* 3 u) (* 1 v)) 1) (= (+ (* 2 u) (* 2 v)) 1) (= (+ (* 1 u) (* 3 v)) 1) (= (+ (* 0 u) (* 4 v)) 1)))
; D_literal
(assert (= (* 6 m) 1))
; proposition
(assert (>= v (* 6 u)))
(check-sat)
(get-value (u v m a x k c))
