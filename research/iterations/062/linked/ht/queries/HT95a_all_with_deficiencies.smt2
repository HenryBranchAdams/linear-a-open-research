(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const B Real)
(declare-const U Real)
(declare-const L Real)
(declare-const V Real)
(declare-const J Real)
(declare-const X Real)
(declare-const R Real)
(declare-const Y Real)
(declare-const W Real)
(declare-const Z Real)
(declare-const P Real)
(declare-const T Real)
(declare-const E Real)
; unit_b
(assert (> B 0))
; upper_86
(assert (> U 0))
; lower_86
(assert (> L 0))
; b1
(assert (> V 0))
; b_same
(assert (= B 1))
; upper_same
(assert (= U 1))
; lower_same
(assert (= L 1))
; b1_same
(assert (= V 1))
; KU_NI_SU
(assert (>= 10 (+ (* 20 U) (* 10 B))))
; DI_DE_RU
(assert (>= 10 (+ (* 20 U) (* 10 B))))
; DA_ME
(assert (>= 10 (+ (* 20 L) (* 10 B))))
; MI_NU_TE
(assert (>= 10 (+ (* 20 L) (* 10 B))))
; SA_RU
(assert (>= 20 (+ (* 20 U) (* 10 V))))
(check-sat)
