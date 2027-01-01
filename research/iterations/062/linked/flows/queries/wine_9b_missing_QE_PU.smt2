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
; half
(assert (= (* 2 J) 1))
; PA_DE
(assert (= (* 3 B) (+ (+ 5 C) Z 0)))
; DI_RA
(assert (= (* 2 B) (+ (+ 2 J) Z 0)))
; TU
(assert (= (* 8 B) (+ 10 X 0)))
; QE_PU
(assert (= (* 2 B) (+ 2 E)))
; unknown
(assert (> E 0))
(check-sat)
(get-value (B Z J C E F X))
