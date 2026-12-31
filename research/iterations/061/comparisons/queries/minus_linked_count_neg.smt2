(set-option :produce-models true)
(set-logic QF_NRA)
(declare-const k1 Real)
(declare-const k2 Real)
(declare-const C Real)
(declare-const J Real)
(declare-const E Real)
(declare-const t Real)
(declare-const V Real)
(declare-const H Real)
(declare-const a Real)
(declare-const b Real)
(declare-const p Real)
(declare-const w Real)
; rates
(assert (and (> a 0) (> b 0)))
; linear
(assert (= p 0))
; J_proper
(assert (and (> J 0) (< J 1)))
; J_half
(assert (= (* 2 J) 1))
; E_proper
(assert (and (> E 0) (< E 1)))
; V_proper
(assert (and (>= V 0) (< V 1)))
; C_proper
(assert (and (> C 0) (< C 1)))
; third_tail
(assert (> t 0))
; H_proper
(assert (and (> H 0) (< H 1)))
; first_count
(assert (and (>= k1 1) (< k1 2)))
; second_positive
(assert (> k2 0))
; second_tail
(assert (and (>= V E) (<= V (+ E J))))
; last_two
(assert (= C (+ J E)))
; no_unwritten_goods
(assert (= w 0))
; goods_closure
(assert (= (+ (* 2 E) V t w) (+ 1 H)))
; row1
(assert (= (+ (* a 31) p) (- (+ 8 E) (* b k1))))
; row2
(assert (= (+ (* a (+ 31 J)) p) (- (+ 8 V) (* b k2))))
; row3
(assert (= (+ (* a 16) p) (- (+ 4 t) (* b C))))
; row4
(assert (= (+ (* a 15) p) (- (+ 4 E) (* b C))))
; early_match
(assert (or (= t (- k1 1)) (and (< t 1) (or (= t k2) (= t (- k2 1)) (= t (- k2 2)) (= t (- k2 3)))) (and (> k1 1) (or (= k2 (- k1 1)) (= k2 k1) (= k2 (+ k1 1)) (= k2 (+ k1 2))))))
; denial
(assert (not (and (> k2 1) (< k2 2))))
(check-sat)
