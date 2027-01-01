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
; source_oil
(assert (= A (+ 3 T)))
; source_olive
(assert (= B (+ 1 E)))
; target_oil
(assert (= U J))
; target_olive
(assert (= V 3))
; opposite
(assert (not (=> (> A B) (> U V))))
(check-sat)
(get-value (G A B T J E K P R D X Y U V))
