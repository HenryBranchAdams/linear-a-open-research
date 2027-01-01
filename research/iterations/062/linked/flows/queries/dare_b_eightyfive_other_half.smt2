(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const B Real)
(declare-const Z Real)
(declare-const J Real)
(declare-const C Real)
(declare-const E Real)
(declare-const F Real)
(declare-const X Real)
; B_unit
(assert (> B 0))
; Z_unit
(assert (> Z 0))
; J_pos
(assert (> J 0))
; J_upper
(assert (< J 1))
; half
(assert (= (* 2 J) 1))
; DA_RE
(assert (= (* 4 B) (+ 2 (* 2 Z) 0)))
; DA_RI_DA
(assert (= (* 12 B) (+ 8 Z 0)))
; other
(assert (not (and (= (* 10 B) 7) (= (* 5 Z) 2))))
(check-sat)
