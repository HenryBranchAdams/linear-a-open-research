(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const u Real)
(declare-const v Real)
(declare-const k Real)
(declare-const l Real)
(declare-const b Real)
(declare-const c Real)
(declare-const t Real)
; ordered
(assert (and (> u 0) (< u v)))
; KH11
(assert (or (= (+ (* 3 u) (* 0 v)) (+ k l)) (= (+ (* 2 u) (* 1 v)) (+ k l)) (= (+ (* 1 u) (* 2 v)) (+ k l)) (= (+ (* 0 u) (* 3 v)) (+ k l))))
; KH22
(assert (or (= (+ (* 7 u) (* 0 v)) t) (= (+ (* 6 u) (* 1 v)) t) (= (+ (* 5 u) (* 2 v)) t) (= (+ (* 4 u) (* 3 v)) t) (= (+ (* 3 u) (* 4 v)) t) (= (+ (* 2 u) (* 5 v)) t) (= (+ (* 1 u) (* 6 v)) t) (= (+ (* 0 u) (* 7 v)) t)))
; cap
(assert (<= (* 3 v) (* 7 u)))
; copy
(assert (= t (+ k l)))
; signs
(assert (and (> l 0) (< l k) (< k (/ 1 8))))
(check-sat)
(get-value (u v k l b c t))
