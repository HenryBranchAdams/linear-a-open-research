(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const K Real)
(declare-const L Real)
(declare-const B Real)
(declare-const A Real)
(declare-const J Real)
(declare-const H Real)
(declare-const U Real)
(declare-const V Real)
(declare-const R Real)
; K_proper
(assert (and (> K 0) (< K 1)))
; L_proper
(assert (and (> L 0) (< L 1)))
; B_proper
(assert (and (> B 0) (< B 1)))
; A_proper
(assert (and (> A 0) (< A 1)))
; J_proper
(assert (and (> J 0) (< J 1)))
; additive
(assert (< (+ J A) 1))
; marked
(assert (< (+ K L) 1))
; K_domain
(assert (or (= K (/ 5 6)) (= K (/ 2 3)) (= K (/ 3 20)) (= K (/ 1 3)) (= K (/ 1 5)) (= K (/ 1 6)) (= K (/ 1 7)) (= K (/ 1 9)) (= K (/ 1 10)) (= K (/ 1 12)) (= K (/ 1 15)) (= K (/ 1 16)) (= K (/ 1 20)) (= K (/ 1 24)) (= K (/ 1 30)) (= K (/ 1 32)) (= K (/ 1 36)) (= K (/ 1 40)) (= K (/ 1 48)) (= K (/ 1 50)) (= K (/ 1 60)) (= K (/ 1 64)) (= K (/ 1 70)) (= K (/ 1 72)) (= K (/ 1 80)) (= K (/ 1 84)) (= K (/ 1 90)) (= K (/ 1 96)) (= K (/ 1 108)) (= K (/ 1 100)) (= K (/ 1 120)) (= K (/ 1 160)) (= K (/ 1 200)) (= K (/ 1 240)) (= K (/ 1 300)) (= K (/ 1 320))))
; L_domain
(assert (or (= L (/ 5 6)) (= L (/ 2 3)) (= L (/ 3 20)) (= L (/ 1 3)) (= L (/ 1 5)) (= L (/ 1 6)) (= L (/ 1 7)) (= L (/ 1 9)) (= L (/ 1 10)) (= L (/ 1 12)) (= L (/ 1 15)) (= L (/ 1 16)) (= L (/ 1 20)) (= L (/ 1 24)) (= L (/ 1 30)) (= L (/ 1 32)) (= L (/ 1 36)) (= L (/ 1 40)) (= L (/ 1 48)) (= L (/ 1 50)) (= L (/ 1 60)) (= L (/ 1 64)) (= L (/ 1 70)) (= L (/ 1 72)) (= L (/ 1 80)) (= L (/ 1 84)) (= L (/ 1 90)) (= L (/ 1 96)) (= L (/ 1 108)) (= L (/ 1 100)) (= L (/ 1 120)) (= L (/ 1 160)) (= L (/ 1 200)) (= L (/ 1 240)) (= L (/ 1 300)) (= L (/ 1 320))))
; A_domain
(assert (or (= A (/ 5 6)) (= A (/ 2 3)) (= A (/ 3 20)) (= A (/ 1 3)) (= A (/ 1 5)) (= A (/ 1 6)) (= A (/ 1 7)) (= A (/ 1 9)) (= A (/ 1 10)) (= A (/ 1 12)) (= A (/ 1 15)) (= A (/ 1 16)) (= A (/ 1 20)) (= A (/ 1 24)) (= A (/ 1 30)) (= A (/ 1 32)) (= A (/ 1 36)) (= A (/ 1 40)) (= A (/ 1 48)) (= A (/ 1 50)) (= A (/ 1 60)) (= A (/ 1 64)) (= A (/ 1 70)) (= A (/ 1 72)) (= A (/ 1 80)) (= A (/ 1 84)) (= A (/ 1 90)) (= A (/ 1 96)) (= A (/ 1 108)) (= A (/ 1 100)) (= A (/ 1 120)) (= A (/ 1 160)) (= A (/ 1 200)) (= A (/ 1 240)) (= A (/ 1 300)) (= A (/ 1 320))))
; J_value
(assert (= J (/ 1 3)))
; denial
(assert (not (= (- 74 (* 74 (+ K L))) (+ 62 J A))))
(check-sat)
