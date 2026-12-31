(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const B Real)
(declare-const O Real)
(declare-const E Real)
(declare-const L Real)
(declare-const F Real)
(declare-const M Real)
(declare-const D Real)
; phase_B
(assert (or (= B (- 1)) (= B 1)))
; phase_O
(assert (or (= O (- 1)) (= O 1)))
; phase_E
(assert (or (= E (- 1)) (= E 1)))
; phase_L
(assert (or (= L (- 1)) (= L 1)))
; phase_F
(assert (or (= F (- 1)) (= F 1)))
; phase_M
(assert (or (= M (- 1)) (= M 1)))
; first_last_2035
(assert (<= E L))
; first_last_2002
(assert (<= F M))
; flow_direction
(assert (or (= D (- 1)) (= D 1)))
; p126_2035_below
(assert (= B (- 1)))
; T6_2002_over
(assert (= O 1))
; contact_2035_from_stamping
(assert (and (<= E B) (<= B L)))
; contact_2002_from_stamping
(assert (and (<= F O) (<= O M)))
; block_0
(assert (not (and (= E (- 1)) (= L (- 1)) (= F (- 1)) (= M 1))))
; block_1
(assert (not (and (= E (- 1)) (= L (- 1)) (= F 1) (= M 1))))
; block_2
(assert (not (and (= E (- 1)) (= L 1) (= F (- 1)) (= M 1))))
; block_3
(assert (not (and (= E (- 1)) (= L 1) (= F 1) (= M 1))))
(check-sat)
