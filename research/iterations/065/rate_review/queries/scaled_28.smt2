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
(assert (or (and (= h 0) (= (+ (* 28 u) (* 0 v)) (+ (/ 7 4) l c))) (and (= h 1) (= (+ (* 27 u) (* 1 v)) (+ (/ 7 4) l c))) (and (= h 2) (= (+ (* 26 u) (* 2 v)) (+ (/ 7 4) l c))) (and (= h 3) (= (+ (* 25 u) (* 3 v)) (+ (/ 7 4) l c))) (and (= h 4) (= (+ (* 24 u) (* 4 v)) (+ (/ 7 4) l c))) (and (= h 5) (= (+ (* 23 u) (* 5 v)) (+ (/ 7 4) l c))) (and (= h 6) (= (+ (* 22 u) (* 6 v)) (+ (/ 7 4) l c))) (and (= h 7) (= (+ (* 21 u) (* 7 v)) (+ (/ 7 4) l c))) (and (= h 8) (= (+ (* 20 u) (* 8 v)) (+ (/ 7 4) l c))) (and (= h 9) (= (+ (* 19 u) (* 9 v)) (+ (/ 7 4) l c))) (and (= h 10) (= (+ (* 18 u) (* 10 v)) (+ (/ 7 4) l c))) (and (= h 11) (= (+ (* 17 u) (* 11 v)) (+ (/ 7 4) l c))) (and (= h 12) (= (+ (* 16 u) (* 12 v)) (+ (/ 7 4) l c))) (and (= h 13) (= (+ (* 15 u) (* 13 v)) (+ (/ 7 4) l c))) (and (= h 14) (= (+ (* 14 u) (* 14 v)) (+ (/ 7 4) l c))) (and (= h 15) (= (+ (* 13 u) (* 15 v)) (+ (/ 7 4) l c))) (and (= h 16) (= (+ (* 12 u) (* 16 v)) (+ (/ 7 4) l c))) (and (= h 17) (= (+ (* 11 u) (* 17 v)) (+ (/ 7 4) l c))) (and (= h 18) (= (+ (* 10 u) (* 18 v)) (+ (/ 7 4) l c))) (and (= h 19) (= (+ (* 9 u) (* 19 v)) (+ (/ 7 4) l c))) (and (= h 20) (= (+ (* 8 u) (* 20 v)) (+ (/ 7 4) l c))) (and (= h 21) (= (+ (* 7 u) (* 21 v)) (+ (/ 7 4) l c))) (and (= h 22) (= (+ (* 6 u) (* 22 v)) (+ (/ 7 4) l c))) (and (= h 23) (= (+ (* 5 u) (* 23 v)) (+ (/ 7 4) l c))) (and (= h 24) (= (+ (* 4 u) (* 24 v)) (+ (/ 7 4) l c))) (and (= h 25) (= (+ (* 3 u) (* 25 v)) (+ (/ 7 4) l c))) (and (= h 26) (= (+ (* 2 u) (* 26 v)) (+ (/ 7 4) l c))) (and (= h 27) (= (+ (* 1 u) (* 27 v)) (+ (/ 7 4) l c))) (and (= h 28) (= (+ (* 0 u) (* 28 v)) (+ (/ 7 4) l c)))))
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
; reverse
(assert (or (and (= z 0) (= (+ (* 14 u) (* 0 v)) 2)) (and (= z 1) (= (+ (* 13 u) (* 1 v)) 2)) (and (= z 2) (= (+ (* 12 u) (* 2 v)) 2)) (and (= z 3) (= (+ (* 11 u) (* 3 v)) 2)) (and (= z 4) (= (+ (* 10 u) (* 4 v)) 2)) (and (= z 5) (= (+ (* 9 u) (* 5 v)) 2)) (and (= z 6) (= (+ (* 8 u) (* 6 v)) 2)) (and (= z 7) (= (+ (* 7 u) (* 7 v)) 2)) (and (= z 8) (= (+ (* 6 u) (* 8 v)) 2)) (and (= z 9) (= (+ (* 5 u) (* 9 v)) 2)) (and (= z 10) (= (+ (* 4 u) (* 10 v)) 2)) (and (= z 11) (= (+ (* 3 u) (* 11 v)) 2)) (and (= z 12) (= (+ (* 2 u) (* 12 v)) 2)) (and (= z 13) (= (+ (* 1 u) (* 13 v)) 2)) (and (= z 14) (= (+ (* 0 u) (* 14 v)) 2))))
(check-sat)
(get-value (a b k l c u v p q r h t T z))
