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
; greater
(assert (> R 0))
; proper
(assert (and (> X 0) (< (* 2 X) (+ R 1))))
; last
(assert (and (> F 0) (< F 1)))
; more
(assert (>= Y 0))
; front
(assert (= (+ (* 63 R) (* 2 X) (* 2 F) (* 2 Y)) 8))
; dots
(assert (and (or (= D 0) (= D 1)) (or (= W 0) (= W 1))))
; bound
(assert (and (>= Z 0) (<= Z (* 28 R))))
; neither
(assert (=> (= (+ D W) 0) (<= Z (* 8 R))))
; only_one
(assert (=> (= (+ D W) 1) (<= Z (* 18 R))))
; total
(assert (or (and (>= T 1060) (< T 1061)) (and (>= T 1070) (< T 1071))))
; second
(assert (= (+ 1050 (* 10 D) (* 10 W) (* 66 R) Z) T))
; budget
(assert (<= Y (* 132 R)))
; t
(assert (= (* 3 T) 3211))
; allmarked
(assert (= Z (* 18 R)))
; none
(assert (= Y 0))
; force
(assert (= (* 2 F) X))
(check-sat)
(get-value (R Y Z D W T F X J))
