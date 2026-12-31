(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const d Real)
(declare-const k Real)
(declare-const m Real)
(declare-const u Real)
(declare-const x Real)
(declare-const t Real)
(declare-const a Real)
(declare-const b Real)
(declare-const r Real)
(declare-const h Real)
; d_pos
(assert (> d 0))
; k_pos
(assert (> k 0))
; m_pos
(assert (> m 0))
; u_pos
(assert (> u 0))
; x_pos
(assert (> x 0))
; d_cap
(assert (<= d t))
; k_cap
(assert (<= k t))
; m_cap
(assert (<= m t))
; u_cap
(assert (<= u t))
; x_cap
(assert (<= x t))
; A
(assert (= a 10))
; B
(assert (= b 17))
; unit
(assert (= t 1))
; no_other116
(assert (= r 0))
; no_lost101
(assert (= h 0))
; KU_RO
(assert (= (+ (* 5 d) k (* 7 m) (* 5 x) r) b))
; summary
(assert (= (+ (* 8 u) (* 8 m) (* 2 k)) (+ a h)))
; same
(assert (= x k))
; limit
(assert (= (* 7 u) 1))
(check-sat)
(get-value (d k m u x t a b r h))
