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
; J_half
(assert (= J (/ 1 2)))
; reciprocal_tail
(assert (<= A (/ 1 3)))
; order
(assert (>= K L))
; first
(assert (= (- 74 (* 74 (+ K L))) (+ 62 J A)))
; denial
(assert (not (and (> K (/ 1 14)) (< K (/ 1 6)) (=> (<= K (/ 1 7)) (> L (/ 1 125))))))
(check-sat)
