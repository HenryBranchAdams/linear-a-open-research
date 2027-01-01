(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const G Real)
(declare-const A Real)
(declare-const B Real)
(declare-const T Real)
(declare-const J Real)
(declare-const E Real)
(declare-const K Real)
(declare-const P Real)
(declare-const R Real)
(declare-const D Real)
(declare-const X Real)
(declare-const Y Real)
(declare-const U Real)
(declare-const V Real)
; T_proper
(assert (and (> T 0) (< T 1)))
; J_proper
(assert (and (> J 0) (< J 1)))
; E_proper
(assert (and (> E 0) (< E 1)))
; villa_room59_21
(assert (= P 59))
; villa_room72_50
(assert (= R 72))
; heading_21
(assert (= X (+ 3 T)))
; heading_50
(assert (= Y J))
; flow
(assert (or (= D 1) (= D 0)))
; start_59
(assert (= A 8))
; start_72
(assert (= B 8))
; end_59
(assert (= U (+ A (ite (= D 1) (- X Y) (- Y X)))))
; end_72
(assert (= V (+ B (ite (= D 1) Y (- Y)))))
; viable
(assert (and (>= U 0) (>= V 0)))
; new_observation
(assert (> V B))
; test
(assert (= D 1))
(check-sat)
(get-value (G A B T J E K P R D X Y U V))
