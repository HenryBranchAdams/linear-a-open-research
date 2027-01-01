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
; scaled_proper_JE
(assert (and (> z 0) (< z r)))
; nom_J
(assert (= (* 24 J) 12))
; nom_F
(assert (= (* 24 F) 3))
; nom_W
(assert (= (* 24 z) (* 18 r)))
; plain
(assert (= g 0))
; same_unit
(assert (= r 1))
; net
(assert (= (+ 128 (* 3 J) F (- 31) (- z) a) 65))
; denial
(assert (not (= (* 8 a) (- 263))))
(check-sat)
