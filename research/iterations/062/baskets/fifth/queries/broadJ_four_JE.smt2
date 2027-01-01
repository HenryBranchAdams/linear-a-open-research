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
(assert (or (and (= (+ a b) 0) (= j 0)) (and (< (* 0 (+ a b)) j) (< j (* (/ 1 4) (+ a b)))) (and (< (* (/ 1 4) (+ a b)) j) (< j (* 0 (+ a b))))))
; D100
(assert (or (and (= b 0) (= d 0)) (and (< (* 0 b) d) (< d (* (/ 1 4) b))) (and (< (* (/ 1 4) b) d) (< d (* 0 b)))))
; H94
(assert (or (and (= b 0) (= h 0)) (and (< (* 0 b) h) (< h (* 1 b))) (and (< (* 1 b) h) (< h (* 0 b)))))
; T27
(assert (= (+ (* (/ 39 4) a) (* 10 b) j (* 1 c)) 7))
; T89
(assert (= (+ (* (/ 11 4) a) (* (/ 5 2) b) (* 1 c)) w))
; T100
(assert (= (+ (* (/ 21 4) a) (* 2 b) (* 2 d) (* 0 c)) (/ 5 2)))
; T94
(assert (= (+ (* 5 a) (* 3 b) h (* 0 c)) q))
; nonnegative94
(assert (>= q 0))
; displacement
(assert (= c (- s p r)))
; nonnegativeW
(assert (>= s 0))
; W27_fit
(assert (<= (* 1 s) 7))
; W89_fit
(assert (<= (* 1 s) w))
; p89_fit
(assert (or (and (<= 0 (* 1 p)) (<= (* 1 p) (* (/ 11 4) a))) (and (<= (* (/ 11 4) a) (* 1 p)) (<= (* 1 p) 0))))
; r89_fit
(assert (or (and (<= 0 (* 1 r)) (<= (* 1 r) (* (/ 5 2) b))) (and (<= (* (/ 5 2) b) (* 1 r)) (<= (* 1 r) 0))))
; q2
(assert (>= q 2))
; top
(assert (<= (+ (* (/ 19 4) a) (* 4 b)) (/ 52 49)))
; above
(assert (> (+ (* (/ 19 4) a) (* 4 b)) 1))
(check-sat)
