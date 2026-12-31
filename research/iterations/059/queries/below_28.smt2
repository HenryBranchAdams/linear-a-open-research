(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const u Real)
(declare-const v Real)
(declare-const k Real)
(declare-const l Real)
(declare-const b Real)
(declare-const c Real)
(declare-const t Real)
; positive ordered
(assert (and (> u 0) (< u v)))
; ratio
(assert (<= v (* 2 u)))
; ten
(assert (or (= (+ (* 10 u) (* 0 v)) (/ 1 2)) (= (+ (* 9 u) (* 1 v)) (/ 1 2)) (= (+ (* 8 u) (* 2 v)) (/ 1 2)) (= (+ (* 7 u) (* 3 v)) (/ 1 2)) (= (+ (* 6 u) (* 4 v)) (/ 1 2)) (= (+ (* 5 u) (* 5 v)) (/ 1 2)) (= (+ (* 4 u) (* 6 v)) (/ 1 2)) (= (+ (* 3 u) (* 7 v)) (/ 1 2)) (= (+ (* 2 u) (* 8 v)) (/ 1 2)) (= (+ (* 1 u) (* 9 v)) (/ 1 2)) (= (+ (* 0 u) (* 10 v)) (/ 1 2))))
; surviving amount
(assert (> (* 28 v) (/ 7 4)))
; seven floor
(assert (>= t (* 7 u)))
; below cut
(assert (< t (/ 7 30)))
(check-sat)
