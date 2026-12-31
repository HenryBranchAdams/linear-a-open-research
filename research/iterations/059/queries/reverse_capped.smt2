(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const u Real)
(declare-const v Real)
(declare-const k Real)
(declare-const l Real)
(declare-const b Real)
(declare-const c Real)
(declare-const t Real)
; KH7b SI14
(assert (or (= (+ (* 14 u) (* 0 v)) 2) (= (+ (* 13 u) (* 1 v)) 2) (= (+ (* 12 u) (* 2 v)) 2) (= (+ (* 11 u) (* 3 v)) 2) (= (+ (* 10 u) (* 4 v)) 2) (= (+ (* 9 u) (* 5 v)) 2) (= (+ (* 8 u) (* 6 v)) 2) (= (+ (* 7 u) (* 7 v)) 2) (= (+ (* 6 u) (* 8 v)) 2) (= (+ (* 5 u) (* 9 v)) 2) (= (+ (* 4 u) (* 10 v)) 2) (= (+ (* 3 u) (* 11 v)) 2) (= (+ (* 2 u) (* 12 v)) 2) (= (+ (* 1 u) (* 13 v)) 2) (= (+ (* 0 u) (* 14 v)) 2)))
; ordered
(assert (and (> u 0) (< u v)))
; ten
(assert (or (= (+ (* 10 u) (* 0 v)) (/ 1 2)) (= (+ (* 9 u) (* 1 v)) (/ 1 2)) (= (+ (* 8 u) (* 2 v)) (/ 1 2)) (= (+ (* 7 u) (* 3 v)) (/ 1 2)) (= (+ (* 6 u) (* 4 v)) (/ 1 2)) (= (+ (* 5 u) (* 5 v)) (/ 1 2)) (= (+ (* 4 u) (* 6 v)) (/ 1 2)) (= (+ (* 3 u) (* 7 v)) (/ 1 2)) (= (+ (* 2 u) (* 8 v)) (/ 1 2)) (= (+ (* 1 u) (* 9 v)) (/ 1 2)) (= (+ (* 0 u) (* 10 v)) (/ 1 2))))
; ratio
(assert (<= v (* 2 u)))
(check-sat)
