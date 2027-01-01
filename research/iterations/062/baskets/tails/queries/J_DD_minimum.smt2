(set-option :produce-models true)
(set-logic QF_NRA)
(declare-const a Real)
(declare-const t Real)
; slope
(assert (> t 0))
; positive
(assert (> a t))
; Dpositive
(assert (> (- (* (/ 21 4) a) (/ 5 2)) (* 2 t)))
; Dupper
(assert (< (- (* (/ 21 4) a) (/ 5 2)) (* (/ 5 2) t)))
; Hlow
(assert (> (- (* a (+ (* 2 t) (- (* (/ 21 4) a) (/ 5 2)))) t (* 4 t t)) 0))
; Hhigh
(assert (< (- (* a (+ (* 2 t) (- (* (/ 21 4) a) (/ 5 2)))) t (* 4 t t)) t))
; wine94
(assert (>= (- (* 5 a) (* 3 t) (- (* a (+ (* 2 t) (- (* (/ 21 4) a) (/ 5 2)))) t (* 4 t t))) 2))
; min89
(assert (< (- (* 7 a) (* (/ 15 2) t)) 1))
(check-sat)
