(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const u Real)
(declare-const v Real)
(declare-const s Real)
(declare-const t Real)
(declare-const d Real)
(declare-const h Real)
(declare-const z Real)
; B_0_to_quarter
(assert (or (and (<= 0 s) (<= s (/ u 4))) (and (<= (/ u 4) s) (<= s 0))))
; wine89_lower
(assert (or (and (> v 0) (>= t (* 6 v))) (and (< v 0) (<= t (* 6 v))) (and (= v 0) (= t 0))))
; D_0_to_quarter
(assert (and (>= d 0) (<= d (/ 1 4))))
; H_0_to_one
(assert (and (>= h 0) (<= h 1)))
; A303
(assert (= (- (* (/ 11 4) v) (* (/ 39 4) u) s) (- (/ 21 4) (* (/ 1875 1516) (+ 5 (* 0 d))))))
; AB30
(assert (= (- (* (/ 5 2) v) (* 10 u) s) (- (+ 2 (* 2 d)) (* (/ 1875 1516) (+ 3 h (* 0 d))))))
; AB131
(assert (= (- t (* 7 u)) (- (/ 5 2) (* (/ 1875 1516) z))))
; wine94
(assert (>= z 0))
(check-sat)
(get-value (u v s t d h z))
