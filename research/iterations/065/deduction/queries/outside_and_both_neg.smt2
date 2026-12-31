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
; K_tenth
(assert (= K (/ 1 10)))
; series_half
(assert (= (* 2 L) K))
; B_fifth
(assert (= B (/ 1 5)))
; closure
(assert (= H (+ (/ 1 4) A)))
; JH_proper
(assert (< (+ J H) 1))
; denial
(assert (not (and (= (- 74 (* 74 (+ K L))) (+ 62 J A)) (= (- 60 (* 60 B)) 48))))
(check-sat)
