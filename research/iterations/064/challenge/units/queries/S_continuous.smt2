(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const u Real)
(declare-const v Real)
(declare-const m Real)
(declare-const a Real)
(declare-const x Real)
(declare-const k Real)
(declare-const c Real)
; D_times_J
(assert (= x (/ 1 10)))
; E_times_KL
(assert (= m (/ 5 192)))
; K_times_two
(assert (= a (/ 1 8)))
; positive_ordered
(assert (and (> u 0) (< u v)))
; twofold
(assert (<= v (* 2 u)))
; X_D10
(assert (and (<= (* 10 u) x) (<= x (* 10 v))))
; S_E3
(assert (and (<= (* 3 u) m) (<= m (* 3 v))))
; T_K14
(assert (and (<= (* 14 u) a) (<= a (* 14 v))))
(check-sat)
(get-value (u v m a x k c))
