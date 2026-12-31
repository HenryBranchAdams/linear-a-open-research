(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const m Real)
(declare-const n Real)
(declare-const t Real)
(declare-const u Real)
(declare-const v Real)
; proper third goods tail
(assert (and (> t 0) (< t (ite (= m 0) 1 (ite (> m 0) m (- m))))))
; proper first KI-RO tail
(assert (and (> u 0) (< u (ite (= n 0) 1 (ite (> n 0) n (- n))))))
; positive second KI-RO
(assert (> v 0))
; first pair
(assert (= (+ 31 (* (/ 33 4) m) n (ite (= n 0) 0 (ite (> n 0) u (- u)))) (+ (/ 63 2) (* (/ 35 4) m) (ite (= n 0) 0 (ite (> n 0) v (- v))))))
; last pair
(assert (= (+ 16 (* 4 m) (ite (= m 0) 0 (ite (> m 0) t (- t))) (* (/ 3 4) n)) (+ 15 (* (/ 17 4) m) (* (/ 3 4) n))))
; two to one
(assert (= (+ 31 (* (/ 33 4) m) n (ite (= n 0) 0 (ite (> n 0) u (- u)))) (* 2 (+ 15 (* (/ 17 4) m) (* (/ 3 4) n)))))
; Y is two plus X
(assert (= v (+ (* 2 (ite (= n 0) 1 (ite (> n 0) n (- n)))) u)))
; goods closure
(assert (and (> (+ t (* (/ 5 4) (ite (= m 0) 1 (ite (> m 0) m (- m)))) (- (ite (= m 0) 1 (ite (> m 0) m (- m))))) 0) (< (+ t (* (/ 5 4) (ite (= m 0) 1 (ite (> m 0) m (- m)))) (- (ite (= m 0) 1 (ite (> m 0) m (- m))))) (ite (= m 0) 1 (ite (> m 0) m (- m))))))
; at least 5.499
(assert (>= (+ u v) (* (/ 2999 1000) (ite (= n 0) 1 (ite (> n 0) n (- n))))))
(check-sat)
(get-value (m n t u v))
