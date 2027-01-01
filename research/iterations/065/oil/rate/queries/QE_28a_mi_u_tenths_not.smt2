(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const G Real)
(declare-const M Real)
(declare-const D Real)
(declare-const J Real)
(declare-const L Real)
(declare-const K Real)
(declare-const U Real)
(declare-const X Real)
(declare-const A Real)
(declare-const Q Real)
(declare-const R Real)
(declare-const H Real)
(declare-const S Real)
; G
(assert (= G 5))
; M
(assert (= M 1))
; U
(assert (= U 2))
; KI
(assert (= K J))
; J_proper
(assert (and (> J 0) (< J 1)))
; TU_proper
(assert (and (> L 0) (< L 1)))
; other
(assert (not (and (= G (* 10 M)) (= G (* 10 U)))))
(check-sat)
(get-value (G M D J L K U X A Q R H S))
