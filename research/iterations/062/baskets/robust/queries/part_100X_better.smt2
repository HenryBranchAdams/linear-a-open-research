(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const a Real)
(declare-const b Real)
(declare-const x0 Real)
(declare-const y0 Real)
(declare-const x1 Real)
(declare-const y1 Real)
(declare-const x2 Real)
(declare-const y2 Real)
; 27X
(assert (or (and (<= (* 9 a) x0) (<= x0 (* 11 a))) (and (<= (* 11 a) x0) (<= x0 (* 9 a)))))
; 27Y
(assert (or (and (<= (* 10 b) y0) (<= y0 (* 11 b))) (and (<= (* 11 b) y0) (<= y0 (* 10 b)))))
; 27W
(assert (and (<= 7 (+ x0 y0)) (<= (+ x0 y0) 7)))
; 89X
(assert (or (and (<= (* 2 a) x1) (<= x1 (* 3 a))) (and (<= (* 3 a) x1) (<= x1 (* 2 a)))))
; 89Y
(assert (or (and (<= (* 2 b) y1) (<= y1 (* 3 b))) (and (<= (* 3 b) y1) (<= y1 (* 2 b)))))
; 89W
(assert (<= 6 (+ x1 y1)))
; 100X
(assert (or (and (<= (* (/ 159 46) a) x2) (<= x2 (* 6 a))) (and (<= (* 6 a) x2) (<= x2 (* (/ 159 46) a)))))
; 100Y
(assert (or (and (<= (* 2 b) y2) (<= y2 (* 3 b))) (and (<= (* 3 b) y2) (<= y2 (* 2 b)))))
; 100W
(assert (and (<= 2 (+ x2 y2)) (<= (+ x2 y2) 3)))
; strict_or_zero
(assert (or (= a 0) (not (= x2 (* (/ 159 46) a)))))
(check-sat)
