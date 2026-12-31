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
; binary_Q
(assert (or (= Q 0) (= Q 1)))
; binary_N
(assert (or (= N 0) (= N 1)))
; binary_Y
(assert (or (= Y 0) (= Y 1)))
; binary_Z
(assert (or (= Z 0) (= Z 1)))
; stamp_single
(assert (= E 1))
; stamp_double
(assert (= F 2))
; stamp_bar
(assert (= G 3))
; pair_writes_count_at_two
(assert (= (* 2 Y) F))
; bar_writes_if_merged
(assert (=> (= Q 1) (= (* 3 Z) G)))
; reversed_stamp_count
(assert (= U 5))
; reversed_no_count
(assert (= V 0))
; reversed_in_scope
(assert (=> (= N 1) (= V U)))
; test
(assert (=> (= Q 1) (= Z 1)))
(check-sat)
(get-value (A B C D E F G X Y Z J K L H Q N V W U))
