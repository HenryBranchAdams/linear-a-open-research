(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const R Real)
(declare-const Y Real)
(declare-const Z Real)
(declare-const D Real)
(declare-const W Real)
(declare-const T Real)
(declare-const F Real)
(declare-const X Real)
(declare-const J Real)
; greater
(assert (> R 0))
; proper
(assert (and (> X 0) (< (* 2 X) (+ R 1))))
; last
(assert (and (> F 0) (< F 1)))
; more
(assert (>= Y 0))
; front
(assert (= (+ (* 63 R) (* 2 X) (* 2 F) (* 2 Y)) 8))
; upper
(assert (>= (* 63 R) 8))
(check-sat)
