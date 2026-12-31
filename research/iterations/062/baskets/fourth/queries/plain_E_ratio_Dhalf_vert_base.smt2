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
(assert (or (and (= (+ a b) 0) (= j 0)) (and (<= (* 0 (+ a b)) j) (<= j (* (/ 1 4) (+ a b)))) (and (<= (* (/ 1 4) (+ a b)) j) (<= j (* 0 (+ a b))))))
; D100
(assert (or (and (= b 0) (= d 0)) (and (<= (* 0 b) d) (<= d (* (/ 1 2) b))) (and (<= (* (/ 1 2) b) d) (<= d (* 0 b)))))
; H94
(assert (or (and (= b 0) (= h 0)) (and (<= (* 0 b) h) (<= h (* 1 b))) (and (<= (* 1 b) h) (<= h (* 0 b)))))
; T27
(assert (= (+ (* (/ 39 4) a) (* 10 b) j (* 0 c)) 0))
; T89
(assert (= (+ (* (/ 11 4) a) (* (/ 9 4) b) (* 0 c)) 0))
; T100
(assert (= (+ (* (/ 21 4) a) (* 2 b) (* 2 d) (* 1 c)) 0))
; T94
(assert (= (+ (* 5 a) (* 3 b) h (* (/ 20 21) c)) 0))
; nonzero
(assert (or (not (= a 0)) (not (= b 0))))
(check-sat)
