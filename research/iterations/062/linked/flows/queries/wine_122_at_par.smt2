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
; C_pos
(assert (> C 0))
; C_less
(assert (< C 1))
; at_least_one
(assert (>= X Z))
; equal_B
(assert (= B 1))
; equal_Z
(assert (= Z 1))
; PA_DE
(assert (= Z (+ (+ 5 C) (* 3 B) 0)))
; DI_RA
(assert (= Z (+ (+ 2 J) (* 2 B) 0)))
; TU
(assert (= X (+ 10 (* 8 B) 0)))
(check-sat)
