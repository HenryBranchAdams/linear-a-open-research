(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const r Real)
(declare-const J Real)
(declare-const F Real)
(declare-const H Real)
(declare-const z Real)
(declare-const a Real)
(declare-const b Real)
(declare-const p Real)
(declare-const g Real)
(declare-const w Real)
; positive_rate
(assert (> r 0))
; proper_J
(assert (and (> J 0) (< J 1)))
; proper_F
(assert (and (> F 0) (< F 1)))
; proper_H
(assert (and (> H 0) (< H 1)))
; unit
(assert (= r 1))
; additive
(assert (and (> w 0) (< w 1) (= z (+ J w))))
; no_loss
(assert (= a 0))
; common
(assert (= g 0))
; denial
(assert (not (= (+ 128 (* 3 J) F (* 31 r) z a g) 165)))
(check-sat)
