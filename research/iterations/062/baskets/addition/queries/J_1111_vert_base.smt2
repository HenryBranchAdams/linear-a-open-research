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
(declare-const p Real)
(declare-const r Real)
(declare-const s Real)
; W89
(assert (>= w 6))
; B27
(assert (= j (* (/ 1 5) (+ a b))))
; D100
(assert (= d (* (/ 1 6) b)))
; H94
(assert (or (and (= b 0) (= h 0)) (and (< (* 0 b) h) (< h (* 1 b))) (and (< (* 1 b) h) (< h (* 0 b)))))
; T27
(assert (= (+ (* (/ 39 4) a) (* 10 b) j (* 1 c)) 0))
; T89
(assert (= (+ (* (/ 11 4) a) (* (/ 5 2) b) (* 1 c)) 0))
; T100
(assert (= (+ (* (/ 21 4) a) (* 2 b) (* 2 d) (* 1 c)) 0))
; T94
(assert (= (+ (* 5 a) (* 3 b) h (* 1 c)) 0))
; nonzero
(assert (or (not (= a 0)) (not (= b 0))))
; nonnegative94
(assert (>= q 0))
; displacement
(assert (= c (- 0 p r)))
; nonnegativeW
(assert (>= s 0))
; W27_fit
(assert (<= (* 1 s) 7))
; p27_fit
(assert (or (and (<= 0 (* 1 p)) (<= (* 1 p) (* (/ 199 20) a))) (and (<= (* (/ 199 20) a) (* 1 p)) (<= (* 1 p) 0))))
; r27_fit
(assert (or (and (<= 0 (* 1 r)) (<= (* 1 r) (* (/ 51 5) b))) (and (<= (* (/ 51 5) b) (* 1 r)) (<= (* 1 r) 0))))
; W89_fit
(assert (<= (* 1 s) w))
; p89_fit
(assert (or (and (<= 0 (* 1 p)) (<= (* 1 p) (* (/ 11 4) a))) (and (<= (* (/ 11 4) a) (* 1 p)) (<= (* 1 p) 0))))
; r89_fit
(assert (or (and (<= 0 (* 1 r)) (<= (* 1 r) (* (/ 5 2) b))) (and (<= (* (/ 5 2) b) (* 1 r)) (<= (* 1 r) 0))))
; W100_fit
(assert (<= (* 1 s) (/ 5 2)))
; p100_fit
(assert (or (and (<= 0 (* 1 p)) (<= (* 1 p) (* (/ 21 4) a))) (and (<= (* (/ 21 4) a) (* 1 p)) (<= (* 1 p) 0))))
; r100_fit
(assert (or (and (<= 0 (* 1 r)) (<= (* 1 r) (+ (* 2 b) (* 2 d)))) (and (<= (+ (* 2 b) (* 2 d)) (* 1 r)) (<= (* 1 r) 0))))
; W94_fit
(assert (<= (* 1 s) q))
; p94_fit
(assert (or (and (<= 0 (* 1 p)) (<= (* 1 p) (* 5 a))) (and (<= (* 5 a) (* 1 p)) (<= (* 1 p) 0))))
; r94_fit
(assert (or (and (<= 0 (* 1 r)) (<= (* 1 r) (+ (* 3 b) h))) (and (<= (+ (* 3 b) h) (* 1 r)) (<= (* 1 r) 0))))
(check-sat)
