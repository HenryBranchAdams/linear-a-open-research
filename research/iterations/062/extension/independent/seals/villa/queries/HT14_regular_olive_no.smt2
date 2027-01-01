(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const G Real)
(declare-const A Real)
(declare-const B Real)
(declare-const T Real)
(declare-const J Real)
(declare-const E Real)
(declare-const K Real)
(declare-const P Real)
(declare-const R Real)
(declare-const D Real)
(declare-const X Real)
(declare-const Y Real)
(declare-const U Real)
(declare-const V Real)
; T_proper
(assert (and (> T 0) (< T 1)))
; J_proper
(assert (and (> J 0) (< J 1)))
; E_proper
(assert (and (> E 0) (< E 1)))
; scale
(assert (> K 0))
; no_missing_units
(assert (= (* 3 K) J))
; target_at_least
(assert (>= (* 9 K) (+ 1 J)))
; one_whole_with_proper_tail
(assert (< (* 9 K) 2))
; opposite
(assert (not (= (* 13 K) 3)))
(check-sat)
(get-value (G A B T J E K P R D X Y U V))
