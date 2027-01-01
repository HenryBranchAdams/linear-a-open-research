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
; equal_B
(assert (= B 1))
; equal_Z
(assert (= Z 1))
; DA_RE
(assert (= (* 2 Z) (+ (+ 16 J) (* 4 B) E)))
; DA_RI_DA
(assert (= Z (+ 8 (* 12 B) F)))
; nonneg1
(assert (>= E 0))
; nonneg2
(assert (>= F 0))
(check-sat)
