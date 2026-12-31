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
(assert (= c 0))
; KH7a ten
(assert (and (<= (* 10 u) (/ 1 2)) (<= (/ 1 2) (* 10 v))))
; KH7a four
(assert (and (<= (* 4 u) b) (<= b (* 4 v))))
; KH11 three
(assert (and (<= (* 3 u) (+ k l)) (<= (+ k l) (* 3 v))))
; KH22 seven hypothetical
(assert (and (<= (* 7 u) t) (<= t (* 7 v))))
; bounded ratio
(assert (<= v (* 2 u)))
; KH7a candidate 28
(assert (and (<= (* 28 u) (+ (/ 7 4) l c)) (<= (+ (/ 7 4) l c) (* 28 v))))
; just above
(assert (< t (+ (/ 7 32) (/ 1 100000))))
(check-sat)
(get-value (u v k l b c t))
