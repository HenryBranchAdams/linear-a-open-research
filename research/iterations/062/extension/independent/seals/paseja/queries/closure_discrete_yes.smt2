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
; J_proper
(assert (and (> J 0) (< J 1)))
; E_proper
(assert (and (> E 0) (< E 1)))
; F_proper
(assert (and (> F 0) (< F 1)))
; H_proper
(assert (and (> H 0) (< H 1)))
; recto
(assert (= U (+ 159 (* 4 J) E F H)))
; verso
(assert (= V (+ 165 H)))
; difference
(assert (= R (- V U)))
; J_half
(assert (= J (/ 1 2)))
; E_quarter
(assert (= E (/ 1 4)))
; F_eighth
(assert (= F (/ 1 8)))
; test
(assert (= R (/ 29 8)))
(check-sat)
(get-value (Q J A B R D S U V E F H D2 U2 V2))
