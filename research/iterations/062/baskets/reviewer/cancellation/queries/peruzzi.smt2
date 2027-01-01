(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const k Real)
(declare-const m Real)
(declare-const z Real)
(declare-const d Real)
(declare-const h Real)
(declare-const x Real)
(declare-const t Real)
(declare-const u Real)
(declare-const s Real)
(declare-const r Real)
(declare-const j Real)
(declare-const e Real)
; b5_KU
(assert (or (= k 72) (= k 82)))
; b5_compound
(assert (= m 16))
; b6_erased
(assert (or (= z 0) (= z 14)))
; b6_retained
(assert (= d 11))
; outside
(assert (= h 3))
; b4_scope
(assert (or (= x 0) (= x 156)))
; subtotal
(assert (= t (+ x k 24 m d z h)))
; b7
(assert (= t 292))
; earlier
(assert (= k 82))
; excluded
(assert (= z 0))
(check-sat)
(get-value (k m z d h x t u s r j e))
