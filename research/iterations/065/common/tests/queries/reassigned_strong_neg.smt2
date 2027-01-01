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
; all_visible
(assert (= a 0))
; high_aggregate
(assert (= (+ 128 (* 3 J) F (* 31 r) z a g) 165))
; nom_j
(assert (= (* 2 J) 1))
; nom_f
(assert (= (* 8 F) 1))
; nom_W
(assert (= (* 4 z) (* 3 r)))
; reclass_others
(assert (= (* 8 g) (* 805 (- r 1))))
; denial
(assert (not (> (* 32 r) 33)))
(check-sat)
