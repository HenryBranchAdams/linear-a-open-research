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
; Wc3001_reading
(assert (= A (+ 3 J)))
; Wc3002_reading
(assert (= B 3))
; extra_nonnegative
(assert (>= R 0))
; post
(assert (= Q (+ A B R)))
; test
(assert (> R 13))
(check-sat)
(get-value (Q J A B R D S U V E F H D2 U2 V2))
