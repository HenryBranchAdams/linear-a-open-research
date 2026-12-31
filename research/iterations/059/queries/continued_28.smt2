(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const u Real)
(declare-const v Real)
(declare-const k Real)
(declare-const l Real)
(declare-const b Real)
(declare-const c Real)
(declare-const t Real)
; rates
(assert (and (> u 0) (< u v)))
; fraction signs
(assert (and (> l 0) (< l k) (< k (/ 1 8)) (> b 0) (< b (/ 1 4))))
; last tail
(assert (>= c 0))
; KH7a ten
(assert (or (= (+ (* 10 u) (* 0 v)) (/ 1 2)) (= (+ (* 9 u) (* 1 v)) (/ 1 2)) (= (+ (* 8 u) (* 2 v)) (/ 1 2)) (= (+ (* 7 u) (* 3 v)) (/ 1 2)) (= (+ (* 6 u) (* 4 v)) (/ 1 2)) (= (+ (* 5 u) (* 5 v)) (/ 1 2)) (= (+ (* 4 u) (* 6 v)) (/ 1 2)) (= (+ (* 3 u) (* 7 v)) (/ 1 2)) (= (+ (* 2 u) (* 8 v)) (/ 1 2)) (= (+ (* 1 u) (* 9 v)) (/ 1 2)) (= (+ (* 0 u) (* 10 v)) (/ 1 2))))
; KH7a four
(assert (or (= (+ (* 4 u) (* 0 v)) b) (= (+ (* 3 u) (* 1 v)) b) (= (+ (* 2 u) (* 2 v)) b) (= (+ (* 1 u) (* 3 v)) b) (= (+ (* 0 u) (* 4 v)) b)))
; KH11 three
(assert (or (= (+ (* 3 u) (* 0 v)) (+ k l)) (= (+ (* 2 u) (* 1 v)) (+ k l)) (= (+ (* 1 u) (* 2 v)) (+ k l)) (= (+ (* 0 u) (* 3 v)) (+ k l))))
; KH22 seven hypothetical
(assert (or (= (+ (* 7 u) (* 0 v)) t) (= (+ (* 6 u) (* 1 v)) t) (= (+ (* 5 u) (* 2 v)) t) (= (+ (* 4 u) (* 3 v)) t) (= (+ (* 3 u) (* 4 v)) t) (= (+ (* 2 u) (* 5 v)) t) (= (+ (* 1 u) (* 6 v)) t) (= (+ (* 0 u) (* 7 v)) t)))
; rates equal signs
(assert (and (= u l) (= v k)))
; KH7a candidate 28
(assert (or (= (+ (* 28 u) (* 0 v)) (+ (/ 7 4) l c)) (= (+ (* 27 u) (* 1 v)) (+ (/ 7 4) l c)) (= (+ (* 26 u) (* 2 v)) (+ (/ 7 4) l c)) (= (+ (* 25 u) (* 3 v)) (+ (/ 7 4) l c)) (= (+ (* 24 u) (* 4 v)) (+ (/ 7 4) l c)) (= (+ (* 23 u) (* 5 v)) (+ (/ 7 4) l c)) (= (+ (* 22 u) (* 6 v)) (+ (/ 7 4) l c)) (= (+ (* 21 u) (* 7 v)) (+ (/ 7 4) l c)) (= (+ (* 20 u) (* 8 v)) (+ (/ 7 4) l c)) (= (+ (* 19 u) (* 9 v)) (+ (/ 7 4) l c)) (= (+ (* 18 u) (* 10 v)) (+ (/ 7 4) l c)) (= (+ (* 17 u) (* 11 v)) (+ (/ 7 4) l c)) (= (+ (* 16 u) (* 12 v)) (+ (/ 7 4) l c)) (= (+ (* 15 u) (* 13 v)) (+ (/ 7 4) l c)) (= (+ (* 14 u) (* 14 v)) (+ (/ 7 4) l c)) (= (+ (* 13 u) (* 15 v)) (+ (/ 7 4) l c)) (= (+ (* 12 u) (* 16 v)) (+ (/ 7 4) l c)) (= (+ (* 11 u) (* 17 v)) (+ (/ 7 4) l c)) (= (+ (* 10 u) (* 18 v)) (+ (/ 7 4) l c)) (= (+ (* 9 u) (* 19 v)) (+ (/ 7 4) l c)) (= (+ (* 8 u) (* 20 v)) (+ (/ 7 4) l c)) (= (+ (* 7 u) (* 21 v)) (+ (/ 7 4) l c)) (= (+ (* 6 u) (* 22 v)) (+ (/ 7 4) l c)) (= (+ (* 5 u) (* 23 v)) (+ (/ 7 4) l c)) (= (+ (* 4 u) (* 24 v)) (+ (/ 7 4) l c)) (= (+ (* 3 u) (* 25 v)) (+ (/ 7 4) l c)) (= (+ (* 2 u) (* 26 v)) (+ (/ 7 4) l c)) (= (+ (* 1 u) (* 27 v)) (+ (/ 7 4) l c)) (= (+ (* 0 u) (* 28 v)) (+ (/ 7 4) l c))))
; synthetic half tail
(assert (= (* 2 c) l))
; T
(assert (= t (/ 7 30)))
; B fifth
(assert (= b (/ 1 5)))
(check-sat)
(get-value (u v k l b c t))
