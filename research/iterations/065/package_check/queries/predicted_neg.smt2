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
; J_half
(assert (= (* 2 j) 1))
; D_sixth
(assert (= (* 6 d) 1))
; MI
(assert (= z (+ 1 j)))
; KI
(assert (= y (+ 1 d)))
; U_from_KI
(assert (= x (* 4 y)))
; G_from_MI
(assert (= t (* 5 z)))
; denial
(assert (not (and (= (* 3 x) 14) (= (* 2 t) 15))))
(check-sat)
