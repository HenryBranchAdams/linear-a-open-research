(set-logic QF_NRA)
(set-option :timeout 30000)
(declare-const D Real)
(declare-const x Real)
(declare-const v Real)
(declare-const a Real)
(declare-const k Real)
(declare-const l Real)
(declare-const c Real)
(declare-const s Real)
(declare-const p Real)
(declare-const q Real)
(declare-const r Real)
(declare-const h Real)
(declare-const z Real)
(declare-const w Real)
; rates
(assert (and (> x 0) (> v x)))
; size
(assert (and (> D 0) (<= D 1)))
; HT120
(assert (and (> a 0) (< (* 5 a) 2) (= (* 74 (- 1 s)) (+ 62 (/ 1 2) a))))
; parts
(assert (and (= s (+ k l)) (> l 0) (> k l) (< (* 8 k) 1)))
; KH_7a_J
(assert (or (and (= p 0) (= (+ (* 10 x) (* 0 v)) (/ D 2))) (and (= p 1) (= (+ (* 9 x) (* 1 v)) (/ D 2))) (and (= p 2) (= (+ (* 8 x) (* 2 v)) (/ D 2))) (and (= p 3) (= (+ (* 7 x) (* 3 v)) (/ D 2))) (and (= p 4) (= (+ (* 6 x) (* 4 v)) (/ D 2))) (and (= p 5) (= (+ (* 5 x) (* 5 v)) (/ D 2))) (and (= p 6) (= (+ (* 4 x) (* 6 v)) (/ D 2))) (and (= p 7) (= (+ (* 3 x) (* 7 v)) (/ D 2))) (and (= p 8) (= (+ (* 2 x) (* 8 v)) (/ D 2))) (and (= p 9) (= (+ (* 1 x) (* 9 v)) (/ D 2))) (and (= p 10) (= (+ (* 0 x) (* 10 v)) (/ D 2)))))
; KH_7a_B
(assert (or (and (= q 0) (= (+ (* 4 x) (* 0 v)) (/ D 5))) (and (= q 1) (= (+ (* 3 x) (* 1 v)) (/ D 5))) (and (= q 2) (= (+ (* 2 x) (* 2 v)) (/ D 5))) (and (= q 3) (= (+ (* 1 x) (* 3 v)) (/ D 5))) (and (= q 4) (= (+ (* 0 x) (* 4 v)) (/ D 5)))))
; KH_11_SU
(assert (or (and (= r 0) (= (+ (* 3 x) (* 0 v)) (/ s 4))) (and (= r 1) (= (+ (* 2 x) (* 1 v)) (/ s 4))) (and (= r 2) (= (+ (* 1 x) (* 2 v)) (/ s 4))) (and (= r 3) (= (+ (* 0 x) (* 3 v)) (/ s 4)))))
; KH_11_plain
(assert (or (and (= w 0) (= (+ (* 4 x) (* 0 v)) (/ 1 5))) (and (= w 1) (= (+ (* 3 x) (* 1 v)) (/ 1 5))) (and (= w 2) (= (+ (* 2 x) (* 2 v)) (/ 1 5))) (and (= w 3) (= (+ (* 1 x) (* 3 v)) (/ 1 5))) (and (= w 4) (= (+ (* 0 x) (* 4 v)) (/ 1 5)))))
; KH_7b_SI
(assert (or (and (= z 0) (= (+ (* 14 x) (* 0 v)) (* 2 k))) (and (= z 1) (= (+ (* 13 x) (* 1 v)) (* 2 k))) (and (= z 2) (= (+ (* 12 x) (* 2 v)) (* 2 k))) (and (= z 3) (= (+ (* 11 x) (* 3 v)) (* 2 k))) (and (= z 4) (= (+ (* 10 x) (* 4 v)) (* 2 k))) (and (= z 5) (= (+ (* 9 x) (* 5 v)) (* 2 k))) (and (= z 6) (= (+ (* 8 x) (* 6 v)) (* 2 k))) (and (= z 7) (= (+ (* 7 x) (* 7 v)) (* 2 k))) (and (= z 8) (= (+ (* 6 x) (* 8 v)) (* 2 k))) (and (= z 9) (= (+ (* 5 x) (* 9 v)) (* 2 k))) (and (= z 10) (= (+ (* 4 x) (* 10 v)) (* 2 k))) (and (= z 11) (= (+ (* 3 x) (* 11 v)) (* 2 k))) (and (= z 12) (= (+ (* 2 x) (* 12 v)) (* 2 k))) (and (= z 13) (= (+ (* 1 x) (* 13 v)) (* 2 k))) (and (= z 14) (= (+ (* 0 x) (* 14 v)) (* 2 k)))))
; KH_7a_last
(assert (or (and (= h 0) (= (+ (* 28 x) (* 0 v)) (* D (+ (/ 7 4) l c)))) (and (= h 1) (= (+ (* 27 x) (* 1 v)) (* D (+ (/ 7 4) l c)))) (and (= h 2) (= (+ (* 26 x) (* 2 v)) (* D (+ (/ 7 4) l c)))) (and (= h 3) (= (+ (* 25 x) (* 3 v)) (* D (+ (/ 7 4) l c)))) (and (= h 4) (= (+ (* 24 x) (* 4 v)) (* D (+ (/ 7 4) l c)))) (and (= h 5) (= (+ (* 23 x) (* 5 v)) (* D (+ (/ 7 4) l c)))) (and (= h 6) (= (+ (* 22 x) (* 6 v)) (* D (+ (/ 7 4) l c)))) (and (= h 7) (= (+ (* 21 x) (* 7 v)) (* D (+ (/ 7 4) l c)))) (and (= h 8) (= (+ (* 20 x) (* 8 v)) (* D (+ (/ 7 4) l c)))) (and (= h 9) (= (+ (* 19 x) (* 9 v)) (* D (+ (/ 7 4) l c)))) (and (= h 10) (= (+ (* 18 x) (* 10 v)) (* D (+ (/ 7 4) l c)))) (and (= h 11) (= (+ (* 17 x) (* 11 v)) (* D (+ (/ 7 4) l c)))) (and (= h 12) (= (+ (* 16 x) (* 12 v)) (* D (+ (/ 7 4) l c)))) (and (= h 13) (= (+ (* 15 x) (* 13 v)) (* D (+ (/ 7 4) l c)))) (and (= h 14) (= (+ (* 14 x) (* 14 v)) (* D (+ (/ 7 4) l c)))) (and (= h 15) (= (+ (* 13 x) (* 15 v)) (* D (+ (/ 7 4) l c)))) (and (= h 16) (= (+ (* 12 x) (* 16 v)) (* D (+ (/ 7 4) l c)))) (and (= h 17) (= (+ (* 11 x) (* 17 v)) (* D (+ (/ 7 4) l c)))) (and (= h 18) (= (+ (* 10 x) (* 18 v)) (* D (+ (/ 7 4) l c)))) (and (= h 19) (= (+ (* 9 x) (* 19 v)) (* D (+ (/ 7 4) l c)))) (and (= h 20) (= (+ (* 8 x) (* 20 v)) (* D (+ (/ 7 4) l c)))) (and (= h 21) (= (+ (* 7 x) (* 21 v)) (* D (+ (/ 7 4) l c)))) (and (= h 22) (= (+ (* 6 x) (* 22 v)) (* D (+ (/ 7 4) l c)))) (and (= h 23) (= (+ (* 5 x) (* 23 v)) (* D (+ (/ 7 4) l c)))) (and (= h 24) (= (+ (* 4 x) (* 24 v)) (* D (+ (/ 7 4) l c)))) (and (= h 25) (= (+ (* 3 x) (* 25 v)) (* D (+ (/ 7 4) l c)))) (and (= h 26) (= (+ (* 2 x) (* 26 v)) (* D (+ (/ 7 4) l c)))) (and (= h 27) (= (+ (* 1 x) (* 27 v)) (* D (+ (/ 7 4) l c)))) (and (= h 28) (= (+ (* 0 x) (* 28 v)) (* D (+ (/ 7 4) l c))))))
; tail
(assert (= c 0))
; outside
(assert (not (or (and (= p 0) (= q 0) (= r 0) (= w 3) (= z 1) (= h 2) (= (+ (* 425 s s) (* 405 s)) 72)) (and (= p 5) (= q 2) (= r 0) (= w 4) (= z 0) (= h 21) (= (+ (* 125 s s) (* 390 s)) 63)))))
(check-sat)
