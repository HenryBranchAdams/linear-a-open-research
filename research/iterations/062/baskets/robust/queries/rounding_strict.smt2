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
(assert (or (and (= a 0) (= x0 0)) (or (and (< (* (/ 121 14) a) x0) (< x0 (* (/ 159 14) a))) (and (< (* (/ 159 14) a) x0) (< x0 (* (/ 121 14) a))))))
; 27Y
(assert (or (and (= b 0) (= y0 0)) (or (and (< (* (/ 135 14) b) y0) (< y0 (* (/ 159 14) b))) (and (< (* (/ 159 14) b) y0) (< y0 (* (/ 135 14) b))))))
; 27W
(assert (and (< (/ 93 14) (+ x0 y0)) (< (+ x0 y0) (/ 103 14))))
; 89X
(assert (or (and (= a 0) (= x1 0)) (or (and (< (* (/ 23 14) a) x1) (< x1 (* (/ 47 14) a))) (and (< (* (/ 47 14) a) x1) (< x1 (* (/ 23 14) a))))))
; 89Y
(assert (or (and (= b 0) (= y1 0)) (or (and (< (* (/ 23 14) b) y1) (< y1 (* (/ 47 14) b))) (and (< (* (/ 47 14) b) y1) (< y1 (* (/ 23 14) b))))))
; 89W
(assert (< (/ 79 14) (+ x1 y1)))
; 100X
(assert (or (and (= a 0) (= x2 0)) (or (and (< (* (/ 65 14) a) x2) (< x2 (* (/ 89 14) a))) (and (< (* (/ 89 14) a) x2) (< x2 (* (/ 65 14) a))))))
; 100Y
(assert (or (and (= b 0) (= y2 0)) (or (and (< (* (/ 23 14) b) y2) (< y2 (* (/ 47 14) b))) (and (< (* (/ 47 14) b) y2) (< y2 (* (/ 23 14) b))))))
; 100W
(assert (and (< (/ 23 14) (+ x2 y2)) (< (+ x2 y2) (/ 47 14))))
(check-sat)
