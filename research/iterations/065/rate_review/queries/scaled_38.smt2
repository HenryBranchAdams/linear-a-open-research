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
; KH_11_SU
(assert (or (and (= r 0) (= (+ (* 3 u) (* 0 v)) (* (/ 222 229) (+ k l)))) (and (= r 1) (= (+ (* 2 u) (* 1 v)) (* (/ 222 229) (+ k l)))) (and (= r 2) (= (+ (* 1 u) (* 2 v)) (* (/ 222 229) (+ k l)))) (and (= r 3) (= (+ (* 0 u) (* 3 v)) (* (/ 222 229) (+ k l))))))
; KH_7a_last
(assert (or (and (= h 0) (= (+ (* 38 u) (* 0 v)) (+ (/ 7 4) l c))) (and (= h 1) (= (+ (* 37 u) (* 1 v)) (+ (/ 7 4) l c))) (and (= h 2) (= (+ (* 36 u) (* 2 v)) (+ (/ 7 4) l c))) (and (= h 3) (= (+ (* 35 u) (* 3 v)) (+ (/ 7 4) l c))) (and (= h 4) (= (+ (* 34 u) (* 4 v)) (+ (/ 7 4) l c))) (and (= h 5) (= (+ (* 33 u) (* 5 v)) (+ (/ 7 4) l c))) (and (= h 6) (= (+ (* 32 u) (* 6 v)) (+ (/ 7 4) l c))) (and (= h 7) (= (+ (* 31 u) (* 7 v)) (+ (/ 7 4) l c))) (and (= h 8) (= (+ (* 30 u) (* 8 v)) (+ (/ 7 4) l c))) (and (= h 9) (= (+ (* 29 u) (* 9 v)) (+ (/ 7 4) l c))) (and (= h 10) (= (+ (* 28 u) (* 10 v)) (+ (/ 7 4) l c))) (and (= h 11) (= (+ (* 27 u) (* 11 v)) (+ (/ 7 4) l c))) (and (= h 12) (= (+ (* 26 u) (* 12 v)) (+ (/ 7 4) l c))) (and (= h 13) (= (+ (* 25 u) (* 13 v)) (+ (/ 7 4) l c))) (and (= h 14) (= (+ (* 24 u) (* 14 v)) (+ (/ 7 4) l c))) (and (= h 15) (= (+ (* 23 u) (* 15 v)) (+ (/ 7 4) l c))) (and (= h 16) (= (+ (* 22 u) (* 16 v)) (+ (/ 7 4) l c))) (and (= h 17) (= (+ (* 21 u) (* 17 v)) (+ (/ 7 4) l c))) (and (= h 18) (= (+ (* 20 u) (* 18 v)) (+ (/ 7 4) l c))) (and (= h 19) (= (+ (* 19 u) (* 19 v)) (+ (/ 7 4) l c))) (and (= h 20) (= (+ (* 18 u) (* 20 v)) (+ (/ 7 4) l c))) (and (= h 21) (= (+ (* 17 u) (* 21 v)) (+ (/ 7 4) l c))) (and (= h 22) (= (+ (* 16 u) (* 22 v)) (+ (/ 7 4) l c))) (and (= h 23) (= (+ (* 15 u) (* 23 v)) (+ (/ 7 4) l c))) (and (= h 24) (= (+ (* 14 u) (* 24 v)) (+ (/ 7 4) l c))) (and (= h 25) (= (+ (* 13 u) (* 25 v)) (+ (/ 7 4) l c))) (and (= h 26) (= (+ (* 12 u) (* 26 v)) (+ (/ 7 4) l c))) (and (= h 27) (= (+ (* 11 u) (* 27 v)) (+ (/ 7 4) l c))) (and (= h 28) (= (+ (* 10 u) (* 28 v)) (+ (/ 7 4) l c))) (and (= h 29) (= (+ (* 9 u) (* 29 v)) (+ (/ 7 4) l c))) (and (= h 30) (= (+ (* 8 u) (* 30 v)) (+ (/ 7 4) l c))) (and (= h 31) (= (+ (* 7 u) (* 31 v)) (+ (/ 7 4) l c))) (and (= h 32) (= (+ (* 6 u) (* 32 v)) (+ (/ 7 4) l c))) (and (= h 33) (= (+ (* 5 u) (* 33 v)) (+ (/ 7 4) l c))) (and (= h 34) (= (+ (* 4 u) (* 34 v)) (+ (/ 7 4) l c))) (and (= h 35) (= (+ (* 3 u) (* 35 v)) (+ (/ 7 4) l c))) (and (= h 36) (= (+ (* 2 u) (* 36 v)) (+ (/ 7 4) l c))) (and (= h 37) (= (+ (* 1 u) (* 37 v)) (+ (/ 7 4) l c))) (and (= h 38) (= (+ (* 0 u) (* 38 v)) (+ (/ 7 4) l c)))))
; continuation
(assert (= c 0))
; KH_22_SU
(assert (or (and (= t 0) (= (+ (* 7 u) (* 0 v)) (* (/ 222 229) T))) (and (= t 1) (= (+ (* 6 u) (* 1 v)) (* (/ 222 229) T))) (and (= t 2) (= (+ (* 5 u) (* 2 v)) (* (/ 222 229) T))) (and (= t 3) (= (+ (* 4 u) (* 3 v)) (* (/ 222 229) T))) (and (= t 4) (= (+ (* 3 u) (* 4 v)) (* (/ 222 229) T))) (and (= t 5) (= (+ (* 2 u) (* 5 v)) (* (/ 222 229) T))) (and (= t 6) (= (+ (* 1 u) (* 6 v)) (* (/ 222 229) T))) (and (= t 7) (= (+ (* 0 u) (* 7 v)) (* (/ 222 229) T)))))
; trial_A
(assert (= (* 20 a) 1))
; trial_L
(assert (= (* 20 l) 1))
; same_mean
(assert (= (* 3 T) (* 7 (+ k l))))
(check-sat)
(get-value (a b k l c u v p q r h t T z))
