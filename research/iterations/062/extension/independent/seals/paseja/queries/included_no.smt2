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
; composition
(assert (= Q (+ R (ite (= D 1) (+ A B) 0))))
; membership
(assert (or (= D 0) (= D 1)))
; other
(assert (>= R 0))
; Wc3001
(assert (= A (+ 2 J)))
; Wc3002
(assert (= B 2))
; opposite
(assert (not (= D 1)))
(check-sat)
(get-value (Q J A B R D S U V E F H D2 U2 V2))
