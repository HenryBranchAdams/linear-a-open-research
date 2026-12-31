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
(assert (= (+ 31 (* (/ 33 4) m) n (ite (= n 0) 0 (ite (> n 0) u (- u)))) (+ (/ 63 2) (* (/ 33 4) m) (ite (= n 0) 0 (ite (> n 0) v (- v))))))
; last pair
(assert (= (+ 16 (* 4 m) (ite (= m 0) 0 (ite (> m 0) t (- t))) (* (/ 3 4) n)) (+ 15 (* (/ 17 4) m) (* (/ 3 4) n))))
; goods closure
(assert (and (> (+ t (* (/ 3 4) (ite (= m 0) 1 (ite (> m 0) m (- m)))) (- (ite (= m 0) 1 (ite (> m 0) m (- m))))) 0) (< (+ t (* (/ 3 4) (ite (= m 0) 1 (ite (> m 0) m (- m)))) (- (ite (= m 0) 1 (ite (> m 0) m (- m))))) (ite (= m 0) 1 (ite (> m 0) m (- m))))))
; visible KI-RO at least six
(assert (>= (+ u v) (* (/ 7 2) (ite (= n 0) 1 (ite (> n 0) n (- n))))))
; Y is two plus X
(assert (= v (+ (* 2 (ite (= n 0) 1 (ite (> n 0) n (- n)))) u)))
; positive quotas
(assert (and (> (+ 31 (* (/ 33 4) m) n (ite (= n 0) 0 (ite (> n 0) u (- u)))) 0) (> (+ 15 (* (/ 17 4) m) (* (/ 3 4) n)) 0)))
; ratio floor
(assert (>= (+ 31 (* (/ 33 4) m) n (ite (= n 0) 0 (ite (> n 0) u (- u)))) (* (/ 477 241) (+ 15 (* (/ 17 4) m) (* (/ 3 4) n)))))
; ratio ceiling
(assert (<= (+ 31 (* (/ 33 4) m) n (ite (= n 0) 0 (ite (> n 0) u (- u)))) (* (/ 456 215) (+ 15 (* (/ 17 4) m) (* (/ 3 4) n)))))
(check-sat)
