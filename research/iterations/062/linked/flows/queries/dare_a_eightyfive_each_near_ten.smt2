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
; loB
(assert (>= (* 2 B) 1))
; hiB
(assert (<= B 2))
; loZ
(assert (>= (* 2 Z) 1))
; hiZ
(assert (<= Z 2))
; DA_RE
(assert (= (* 4 B) (+ (+ 16 J) (* 2 Z) 0)))
; DA_RI_DA
(assert (= (* 12 B) (+ 8 Z 0)))
(check-sat)
