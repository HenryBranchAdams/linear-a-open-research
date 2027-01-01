(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const g Real)
(declare-const u Real)
(declare-const k Real)
(declare-const m Real)
(declare-const h Real)
(declare-const v Real)
(declare-const n Real)
(declare-const w Real)
(declare-const j Real)
(declare-const a Real)
(declare-const e Real)
(declare-const d Real)
(declare-const x Real)
(declare-const y Real)
(declare-const z Real)
(declare-const t Real)
(declare-const r Real)
(declare-const q Real)
; grain_28
(assert (= g 5))
; U_28
(assert (= u 2))
; KI_28
(assert (= k j))
; MI_28
(assert (= m 1))
; grain_101
(assert (= h 40))
; U_101
(assert (= v 8))
; KI_101
(assert (= n 2))
; MI_101
(assert (= w 8))
; J_proper
(assert (and (> j 0) (< j 1)))
; J_half
(assert (= (* 2 j) 1))
; denial
(assert (not (and (= g (* 5 m)) (= h (* 5 w)) (= u (* 4 k)) (= v (* 4 n)))))
(check-sat)
