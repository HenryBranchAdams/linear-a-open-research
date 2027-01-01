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
; dots
(assert (and (or (= D 0) (= D 1)) (or (= W 0) (= W 1))))
; bound
(assert (and (>= Z 0) (<= Z (* 28 R))))
; neither
(assert (=> (= (+ D W) 0) (<= Z (* 8 R))))
; only_one
(assert (=> (= (+ D W) 1) (<= Z (* 18 R))))
; total
(assert (or (= T 1060) (= T 1070)))
; second
(assert (= (+ 1050 (* 10 D) (* 10 W) (* 66 R) Z) T))
(check-sat)
(get-value (R Y Z D W T F X J))
