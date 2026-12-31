(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const a Real)
(declare-const b Real)
(declare-const c Real)
(declare-const q Real)
(declare-const w Real)
(declare-const j Real)
(declare-const d Real)
(declare-const h Real)
; W89
(assert (>= w 6))
; B27
(assert (= j (* (/ 1 5) (+ a b))))
; D100
(assert (= d (* (/ 1 6) b)))
; H94
(assert (or (and (= b 0) (= h 0)) (and (< (* 0 b) h) (< h (* 1 b))) (and (< (* 1 b) h) (< h (* 0 b)))))
; T27
(assert (= (+ (* (/ 39 4) a) (* 10 b) j (* 1 c)) 7))
; T89
(assert (= (+ (* (/ 11 4) a) (* (/ 5 2) b) (* 0 c)) w))
; T100
(assert (= (+ (* (/ 21 4) a) (* 2 b) (* 2 d) (* 0 c)) (/ 5 2)))
; T94
(assert (= (+ (* 5 a) (* 3 b) h (* 0 c)) q))
; 27Y
(assert (or (and (= (- b) 0) (= c 0)) (and (<= (* 0 (- b)) c) (<= c (* (/ 51 5) (- b)))) (and (<= (* (/ 51 5) (- b)) c) (<= c (* 0 (- b))))))
; nonnegative
(assert (>= q 0))
(check-sat)
