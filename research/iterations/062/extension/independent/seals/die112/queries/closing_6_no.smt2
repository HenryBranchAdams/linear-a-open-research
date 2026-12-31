(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const A Real)
(declare-const B Real)
(declare-const C Real)
(declare-const D Real)
(declare-const E Real)
(declare-const F Real)
(declare-const G Real)
(declare-const X Real)
(declare-const Y Real)
(declare-const Z Real)
(declare-const J Real)
(declare-const K Real)
(declare-const L Real)
(declare-const H Real)
(declare-const Q Real)
(declare-const N Real)
(declare-const V Real)
(declare-const W Real)
(declare-const U Real)
; actor_A
(assert (or (= A 1) (= A 2) (= A 3) (= A 4)))
; actor_B
(assert (or (= B 1) (= B 2) (= B 3) (= B 4)))
; actor_C
(assert (or (= C 1) (= C 2) (= C 3) (= C 4)))
; actor_D
(assert (or (= D 1) (= D 2) (= D 3) (= D 4)))
; same_handlers
(assert (or (and (= A C) (= B D)) (and (= A D) (= B C))))
; input_1
(assert (= E 1))
; input_2
(assert (= F 2))
; rollup
(assert (= G (+ E F)))
; stock_before
(assert (= X 3))
; physical_control
(assert (= V 3))
; concordant
(assert (= G V))
; one_way
(assert (or (= W 0) (= W G) (= W (- G))))
; change
(assert (= U (+ X W)))
; opposite
(assert (not (= U 6)))
(check-sat)
(get-value (A B C D E F G X Y Z J K L H Q N V W U))
