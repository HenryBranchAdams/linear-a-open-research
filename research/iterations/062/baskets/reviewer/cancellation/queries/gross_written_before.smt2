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
(assert (= m 15))
; b6_erased
(assert (or (= z 0) (= z 14)))
; b6_retained
(assert (= d 11))
; outside
(assert (= h 0))
; b4_scope
(assert (or (= x 0) (= x 156)))
; subtotal
(assert (= t (+ x k 24 m d z h)))
; b7
(assert (= t 292))
; reuse
(assert (< u s))
; deletion
(assert (< u r))
; distinct
(assert (not (= r s)))
; early
(assert (< s r))
(check-sat)
(get-value (k m z d h x t u s r j e))
