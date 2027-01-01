(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const a Real)
(declare-const b Real)
(declare-const k Real)
(declare-const l Real)
(declare-const c Real)
(declare-const u Real)
(declare-const v Real)
(declare-const p Real)
(declare-const q Real)
(declare-const r Real)
(declare-const h Real)
(declare-const t Real)
(declare-const T Real)
(declare-const z Real)
; HT_120_74
(assert (= (* 74 (- 1 k l)) (+ 62 (/ 1 2) a)))
; HT_120_60
(assert (= (* 60 (- 1 b)) 48))
; A_open
(assert (and (> a 0) (< (* 5 a) 2)))
; KL_order
(assert (and (> l 0) (< l k) (< (* 8 k) 1)))
; rates
(assert (and (> u 0) (< u v)))
; KH_7a_10
(assert (or (and (= p 0) (= (+ (* 10 u) (* 0 v)) (/ 1 2))) (and (= p 1) (= (+ (* 9 u) (* 1 v)) (/ 1 2))) (and (= p 2) (= (+ (* 8 u) (* 2 v)) (/ 1 2))) (and (= p 3) (= (+ (* 7 u) (* 3 v)) (/ 1 2))) (and (= p 4) (= (+ (* 6 u) (* 4 v)) (/ 1 2))) (and (= p 5) (= (+ (* 5 u) (* 5 v)) (/ 1 2))) (and (= p 6) (= (+ (* 4 u) (* 6 v)) (/ 1 2))) (and (= p 7) (= (+ (* 3 u) (* 7 v)) (/ 1 2))) (and (= p 8) (= (+ (* 2 u) (* 8 v)) (/ 1 2))) (and (= p 9) (= (+ (* 1 u) (* 9 v)) (/ 1 2))) (and (= p 10) (= (+ (* 0 u) (* 10 v)) (/ 1 2)))))
; KH_7a_4
(assert (or (and (= q 0) (= (+ (* 4 u) (* 0 v)) b)) (and (= q 1) (= (+ (* 3 u) (* 1 v)) b)) (and (= q 2) (= (+ (* 2 u) (* 2 v)) b)) (and (= q 3) (= (+ (* 1 u) (* 3 v)) b)) (and (= q 4) (= (+ (* 0 u) (* 4 v)) b))))
; KH_6_single
(assert (or (and (= z 0) (= (+ (* 1 u) (* 0 v)) (/ 1 2))) (and (= z 1) (= (+ (* 0 u) (* 1 v)) (/ 1 2)))))
; KH_7a_start
(assert (or (and (= r 0) (= (+ (* 4 u) (* 0 v)) T)) (and (= r 1) (= (+ (* 3 u) (* 1 v)) T)) (and (= r 2) (= (+ (* 2 u) (* 2 v)) T)) (and (= r 3) (= (+ (* 1 u) (* 3 v)) T)) (and (= r 4) (= (+ (* 0 u) (* 4 v)) T))))
; outside
(assert (and (>= T 1) (not (or (= (* 10 T) 11) (= (* 20 T) 31) (= T 2)))))
(check-sat)
