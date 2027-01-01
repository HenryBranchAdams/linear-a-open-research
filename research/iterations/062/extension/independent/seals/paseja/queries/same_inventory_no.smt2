(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const Q Real)
(declare-const J Real)
(declare-const A Real)
(declare-const B Real)
(declare-const R Real)
(declare-const D Real)
(declare-const S Real)
(declare-const U Real)
(declare-const V Real)
(declare-const E Real)
(declare-const F Real)
(declare-const H Real)
(declare-const D2 Real)
(declare-const U2 Real)
(declare-const V2 Real)
; HT93a8
(assert (= Q 20))
; J_proper
(assert (and (> J 0) (< J 1)))
; Wc3001_rim
(assert (= A (+ 2 J)))
; half
(assert (= J (/ 1 2)))
; Wc3002
(assert (= B 2))
; other
(assert (>= R 0))
; sum
(assert (= Q (+ A B R)))
; flow
(assert (or (= D 1) (= D (- 1))))
; start
(assert (= S 30))
; store_after
(assert (= U (+ S (ite (= D 1) Q (- Q)))))
; party_after
(assert (= V (- S (ite (= D 1) Q (- Q)))))
; solvent
(assert (and (>= U 0) (>= V 0)))
; opposite_flow
(assert (= D2 (- D)))
; mirror_store
(assert (= U2 (+ S (ite (= D2 1) Q (- Q)))))
; mirror_party
(assert (= V2 (- S (ite (= D2 1) Q (- Q)))))
; mirror_solvent
(assert (and (>= U2 0) (>= V2 0)))
; opposite
(assert (not (= U U2)))
(check-sat)
(get-value (Q J A B R D S U V E F H D2 U2 V2))
