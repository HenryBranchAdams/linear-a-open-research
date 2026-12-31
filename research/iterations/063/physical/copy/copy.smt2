; eo160_base
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const role Real)
(declare-const p1 Real)
(declare-const p2 Real)
(declare-const p3 Real)
; D0
(assert (or (= role 1) (= role 2)))
; D1
(assert (and (or (= p1 1) (= p1 2) (= p1 3)) (or (= p2 1) (= p2 2) (= p2 3)) (or (= p3 1) (= p3 2) (= p3 3))))
; D2
(assert (and (not (= p1 p2)) (not (= p1 p3)) (not (= p2 p3))))
(check-sat)
(get-value (role p1 p2 p3))
(reset)
; eo160_name0
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const role Real)
(declare-const p1 Real)
(declare-const p2 Real)
(declare-const p3 Real)
; D0
(assert (or (= role 1) (= role 2)))
; D1
(assert (and (or (= p1 1) (= p1 2) (= p1 3)) (or (= p2 1) (= p2 2) (= p2 3)) (or (= p3 1) (= p3 2) (= p3 3))))
; D2
(assert (and (not (= p1 p2)) (not (= p1 p3)) (not (= p2 p3))))
; L0_1
(assert (or (and (= role 1) (= p1 1)) (and (= role 2) (= 0 1))))
; L0_2
(assert (or (and (= role 1) (= p2 2)) (and (= role 2) (= 0 1))))
; L0_3
(assert (or (and (= role 1) (= p3 3)) (and (= role 2) (= 0 1))))
(check-sat)
(get-value (role p1 p2 p3))
(reset)
; eo160_name0_role1
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const role Real)
(declare-const p1 Real)
(declare-const p2 Real)
(declare-const p3 Real)
; D0
(assert (or (= role 1) (= role 2)))
; D1
(assert (and (or (= p1 1) (= p1 2) (= p1 3)) (or (= p2 1) (= p2 2) (= p2 3)) (or (= p3 1) (= p3 2) (= p3 3))))
; D2
(assert (and (not (= p1 p2)) (not (= p1 p3)) (not (= p2 p3))))
; L0_1
(assert (or (and (= role 1) (= p1 1)) (and (= role 2) (= 0 1))))
; L0_2
(assert (or (and (= role 1) (= p2 2)) (and (= role 2) (= 0 1))))
; L0_3
(assert (or (and (= role 1) (= p3 3)) (and (= role 2) (= 0 1))))
; R
(assert (= role 1))
(check-sat)
(get-value (role p1 p2 p3))
(reset)
; eo160_name0_role2
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const role Real)
(declare-const p1 Real)
(declare-const p2 Real)
(declare-const p3 Real)
; D0
(assert (or (= role 1) (= role 2)))
; D1
(assert (and (or (= p1 1) (= p1 2) (= p1 3)) (or (= p2 1) (= p2 2) (= p2 3)) (or (= p3 1) (= p3 2) (= p3 3))))
; D2
(assert (and (not (= p1 p2)) (not (= p1 p3)) (not (= p2 p3))))
; L0_1
(assert (or (and (= role 1) (= p1 1)) (and (= role 2) (= 0 1))))
; L0_2
(assert (or (and (= role 1) (= p2 2)) (and (= role 2) (= 0 1))))
; L0_3
(assert (or (and (= role 1) (= p3 3)) (and (= role 2) (= 0 1))))
; R
(assert (= role 2))
(check-sat)
(reset)
; eo160_name0_blocked1
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const role Real)
(declare-const p1 Real)
(declare-const p2 Real)
(declare-const p3 Real)
; D0
(assert (or (= role 1) (= role 2)))
; D1
(assert (and (or (= p1 1) (= p1 2) (= p1 3)) (or (= p2 1) (= p2 2) (= p2 3)) (or (= p3 1) (= p3 2) (= p3 3))))
; D2
(assert (and (not (= p1 p2)) (not (= p1 p3)) (not (= p2 p3))))
; L0_1
(assert (or (and (= role 1) (= p1 1)) (and (= role 2) (= 0 1))))
; L0_2
(assert (or (and (= role 1) (= p2 2)) (and (= role 2) (= 0 1))))
; L0_3
(assert (or (and (= role 1) (= p3 3)) (and (= role 2) (= 0 1))))
; B1
(assert (not (and (= role 1) (= p1 1) (= p2 2) (= p3 3))))
(check-sat)
(reset)
; eo160_name0_qty
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const role Real)
(declare-const p1 Real)
(declare-const p2 Real)
(declare-const p3 Real)
; D0
(assert (or (= role 1) (= role 2)))
; D1
(assert (and (or (= p1 1) (= p1 2) (= p1 3)) (or (= p2 1) (= p2 2) (= p2 3)) (or (= p3 1) (= p3 2) (= p3 3))))
; D2
(assert (and (not (= p1 p2)) (not (= p1 p3)) (not (= p2 p3))))
; L0_1
(assert (or (and (= role 1) (= p1 1)) (and (= role 2) (= 0 1))))
; L0_2
(assert (or (and (= role 1) (= p2 2)) (and (= role 2) (= 0 1))))
; L0_3
(assert (or (and (= role 1) (= p3 3)) (and (= role 2) (= 0 1))))
; Q
(assert (and (= p1 1) (= p2 2) (= p3 3)))
(check-sat)
(get-value (role p1 p2 p3))
(reset)
; eo160_name0_qty_miss
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const role Real)
(declare-const p1 Real)
(declare-const p2 Real)
(declare-const p3 Real)
; D0
(assert (or (= role 1) (= role 2)))
; D1
(assert (and (or (= p1 1) (= p1 2) (= p1 3)) (or (= p2 1) (= p2 2) (= p2 3)) (or (= p3 1) (= p3 2) (= p3 3))))
; D2
(assert (and (not (= p1 p2)) (not (= p1 p3)) (not (= p2 p3))))
; L0_1
(assert (or (and (= role 1) (= p1 1)) (and (= role 2) (= 0 1))))
; L0_2
(assert (or (and (= role 1) (= p2 2)) (and (= role 2) (= 0 1))))
; L0_3
(assert (or (and (= role 1) (= p3 3)) (and (= role 2) (= 0 1))))
; Q
(assert (not (and (= p1 1) (= p2 2) (= p3 3))))
(check-sat)
(reset)
; eo160_name0_ordered
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const role Real)
(declare-const p1 Real)
(declare-const p2 Real)
(declare-const p3 Real)
; D0
(assert (or (= role 1) (= role 2)))
; D1
(assert (and (or (= p1 1) (= p1 2) (= p1 3)) (or (= p2 1) (= p2 2) (= p2 3)) (or (= p3 1) (= p3 2) (= p3 3))))
; D2
(assert (and (not (= p1 p2)) (not (= p1 p3)) (not (= p2 p3))))
; L0_1
(assert (or (and (= role 1) (= p1 1)) (and (= role 2) (= 0 1))))
; L0_2
(assert (or (and (= role 1) (= p2 2)) (and (= role 2) (= 0 1))))
; L0_3
(assert (or (and (= role 1) (= p3 3)) (and (= role 2) (= 0 1))))
; O
(assert (and (= p1 1) (= p2 2) (= p3 3)))
(check-sat)
(get-value (role p1 p2 p3))
(reset)
; eo160_name0_reordered
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const role Real)
(declare-const p1 Real)
(declare-const p2 Real)
(declare-const p3 Real)
; D0
(assert (or (= role 1) (= role 2)))
; D1
(assert (and (or (= p1 1) (= p1 2) (= p1 3)) (or (= p2 1) (= p2 2) (= p2 3)) (or (= p3 1) (= p3 2) (= p3 3))))
; D2
(assert (and (not (= p1 p2)) (not (= p1 p3)) (not (= p2 p3))))
; L0_1
(assert (or (and (= role 1) (= p1 1)) (and (= role 2) (= 0 1))))
; L0_2
(assert (or (and (= role 1) (= p2 2)) (and (= role 2) (= 0 1))))
; L0_3
(assert (or (and (= role 1) (= p3 3)) (and (= role 2) (= 0 1))))
; O
(assert (not (and (= p1 1) (= p2 2) (= p3 3))))
(check-sat)
(reset)
; eo160_name1
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const role Real)
(declare-const p1 Real)
(declare-const p2 Real)
(declare-const p3 Real)
; D0
(assert (or (= role 1) (= role 2)))
; D1
(assert (and (or (= p1 1) (= p1 2) (= p1 3)) (or (= p2 1) (= p2 2) (= p2 3)) (or (= p3 1) (= p3 2) (= p3 3))))
; D2
(assert (and (not (= p1 p2)) (not (= p1 p3)) (not (= p2 p3))))
; L1_1
(assert (or (and (= role 1) (= p1 1)) (and (= role 2) (= 0 1))))
; L1_2
(assert (or (and (= role 1) (= p2 2)) (and (= role 2) (= 0 1))))
; L1_3
(assert (or (and (= role 1) (= p3 3)) (and (= role 2) (= 0 1))))
(check-sat)
(get-value (role p1 p2 p3))
(reset)
; eo160_name1_role1
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const role Real)
(declare-const p1 Real)
(declare-const p2 Real)
(declare-const p3 Real)
; D0
(assert (or (= role 1) (= role 2)))
; D1
(assert (and (or (= p1 1) (= p1 2) (= p1 3)) (or (= p2 1) (= p2 2) (= p2 3)) (or (= p3 1) (= p3 2) (= p3 3))))
; D2
(assert (and (not (= p1 p2)) (not (= p1 p3)) (not (= p2 p3))))
; L1_1
(assert (or (and (= role 1) (= p1 1)) (and (= role 2) (= 0 1))))
; L1_2
(assert (or (and (= role 1) (= p2 2)) (and (= role 2) (= 0 1))))
; L1_3
(assert (or (and (= role 1) (= p3 3)) (and (= role 2) (= 0 1))))
; R
(assert (= role 1))
(check-sat)
(get-value (role p1 p2 p3))
(reset)
; eo160_name1_role2
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const role Real)
(declare-const p1 Real)
(declare-const p2 Real)
(declare-const p3 Real)
; D0
(assert (or (= role 1) (= role 2)))
; D1
(assert (and (or (= p1 1) (= p1 2) (= p1 3)) (or (= p2 1) (= p2 2) (= p2 3)) (or (= p3 1) (= p3 2) (= p3 3))))
; D2
(assert (and (not (= p1 p2)) (not (= p1 p3)) (not (= p2 p3))))
; L1_1
(assert (or (and (= role 1) (= p1 1)) (and (= role 2) (= 0 1))))
; L1_2
(assert (or (and (= role 1) (= p2 2)) (and (= role 2) (= 0 1))))
; L1_3
(assert (or (and (= role 1) (= p3 3)) (and (= role 2) (= 0 1))))
; R
(assert (= role 2))
(check-sat)
(reset)
; eo160_name1_blocked1
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const role Real)
(declare-const p1 Real)
(declare-const p2 Real)
(declare-const p3 Real)
; D0
(assert (or (= role 1) (= role 2)))
; D1
(assert (and (or (= p1 1) (= p1 2) (= p1 3)) (or (= p2 1) (= p2 2) (= p2 3)) (or (= p3 1) (= p3 2) (= p3 3))))
; D2
(assert (and (not (= p1 p2)) (not (= p1 p3)) (not (= p2 p3))))
; L1_1
(assert (or (and (= role 1) (= p1 1)) (and (= role 2) (= 0 1))))
; L1_2
(assert (or (and (= role 1) (= p2 2)) (and (= role 2) (= 0 1))))
; L1_3
(assert (or (and (= role 1) (= p3 3)) (and (= role 2) (= 0 1))))
; B1
(assert (not (and (= role 1) (= p1 1) (= p2 2) (= p3 3))))
(check-sat)
(reset)
; eo160_name1_qty
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const role Real)
(declare-const p1 Real)
(declare-const p2 Real)
(declare-const p3 Real)
; D0
(assert (or (= role 1) (= role 2)))
; D1
(assert (and (or (= p1 1) (= p1 2) (= p1 3)) (or (= p2 1) (= p2 2) (= p2 3)) (or (= p3 1) (= p3 2) (= p3 3))))
; D2
(assert (and (not (= p1 p2)) (not (= p1 p3)) (not (= p2 p3))))
; L1_1
(assert (or (and (= role 1) (= p1 1)) (and (= role 2) (= 0 1))))
; L1_2
(assert (or (and (= role 1) (= p2 2)) (and (= role 2) (= 0 1))))
; L1_3
(assert (or (and (= role 1) (= p3 3)) (and (= role 2) (= 0 1))))
; Q
(assert (and (= p1 1) (= p2 2) (= p3 3)))
(check-sat)
(get-value (role p1 p2 p3))
(reset)
; eo160_name1_qty_miss
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const role Real)
(declare-const p1 Real)
(declare-const p2 Real)
(declare-const p3 Real)
; D0
(assert (or (= role 1) (= role 2)))
; D1
(assert (and (or (= p1 1) (= p1 2) (= p1 3)) (or (= p2 1) (= p2 2) (= p2 3)) (or (= p3 1) (= p3 2) (= p3 3))))
; D2
(assert (and (not (= p1 p2)) (not (= p1 p3)) (not (= p2 p3))))
; L1_1
(assert (or (and (= role 1) (= p1 1)) (and (= role 2) (= 0 1))))
; L1_2
(assert (or (and (= role 1) (= p2 2)) (and (= role 2) (= 0 1))))
; L1_3
(assert (or (and (= role 1) (= p3 3)) (and (= role 2) (= 0 1))))
; Q
(assert (not (and (= p1 1) (= p2 2) (= p3 3))))
(check-sat)
(reset)
; eo160_name1_ordered
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const role Real)
(declare-const p1 Real)
(declare-const p2 Real)
(declare-const p3 Real)
; D0
(assert (or (= role 1) (= role 2)))
; D1
(assert (and (or (= p1 1) (= p1 2) (= p1 3)) (or (= p2 1) (= p2 2) (= p2 3)) (or (= p3 1) (= p3 2) (= p3 3))))
; D2
(assert (and (not (= p1 p2)) (not (= p1 p3)) (not (= p2 p3))))
; L1_1
(assert (or (and (= role 1) (= p1 1)) (and (= role 2) (= 0 1))))
; L1_2
(assert (or (and (= role 1) (= p2 2)) (and (= role 2) (= 0 1))))
; L1_3
(assert (or (and (= role 1) (= p3 3)) (and (= role 2) (= 0 1))))
; O
(assert (and (= p1 1) (= p2 2) (= p3 3)))
(check-sat)
(get-value (role p1 p2 p3))
(reset)
; eo160_name1_reordered
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const role Real)
(declare-const p1 Real)
(declare-const p2 Real)
(declare-const p3 Real)
; D0
(assert (or (= role 1) (= role 2)))
; D1
(assert (and (or (= p1 1) (= p1 2) (= p1 3)) (or (= p2 1) (= p2 2) (= p2 3)) (or (= p3 1) (= p3 2) (= p3 3))))
; D2
(assert (and (not (= p1 p2)) (not (= p1 p3)) (not (= p2 p3))))
; L1_1
(assert (or (and (= role 1) (= p1 1)) (and (= role 2) (= 0 1))))
; L1_2
(assert (or (and (= role 1) (= p2 2)) (and (= role 2) (= 0 1))))
; L1_3
(assert (or (and (= role 1) (= p3 3)) (and (= role 2) (= 0 1))))
; O
(assert (not (and (= p1 1) (= p2 2) (= p3 3))))
(check-sat)
(reset)
; eo247_base
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const role Real)
(declare-const p1 Real)
(declare-const p2 Real)
(declare-const p3 Real)
(declare-const p4 Real)
(declare-const p5 Real)
(declare-const p6 Real)
; D0
(assert (or (= role 1) (= role 2)))
; D1
(assert (and (or (= p1 1) (= p1 2) (= p1 3) (= p1 4) (= p1 5) (= p1 6)) (or (= p2 1) (= p2 2) (= p2 3) (= p2 4) (= p2 5) (= p2 6)) (or (= p3 1) (= p3 2) (= p3 3) (= p3 4) (= p3 5) (= p3 6)) (or (= p4 1) (= p4 2) (= p4 3) (= p4 4) (= p4 5) (= p4 6)) (or (= p5 1) (= p5 2) (= p5 3) (= p5 4) (= p5 5) (= p5 6)) (or (= p6 1) (= p6 2) (= p6 3) (= p6 4) (= p6 5) (= p6 6))))
; D2
(assert (and (not (= p1 p2)) (not (= p1 p3)) (not (= p1 p4)) (not (= p1 p5)) (not (= p1 p6)) (not (= p2 p3)) (not (= p2 p4)) (not (= p2 p5)) (not (= p2 p6)) (not (= p3 p4)) (not (= p3 p5)) (not (= p3 p6)) (not (= p4 p5)) (not (= p4 p6)) (not (= p5 p6))))
(check-sat)
(get-value (role p1 p2 p3 p4 p5 p6))
(reset)
; eo247_name0
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const role Real)
(declare-const p1 Real)
(declare-const p2 Real)
(declare-const p3 Real)
(declare-const p4 Real)
(declare-const p5 Real)
(declare-const p6 Real)
; D0
(assert (or (= role 1) (= role 2)))
; D1
(assert (and (or (= p1 1) (= p1 2) (= p1 3) (= p1 4) (= p1 5) (= p1 6)) (or (= p2 1) (= p2 2) (= p2 3) (= p2 4) (= p2 5) (= p2 6)) (or (= p3 1) (= p3 2) (= p3 3) (= p3 4) (= p3 5) (= p3 6)) (or (= p4 1) (= p4 2) (= p4 3) (= p4 4) (= p4 5) (= p4 6)) (or (= p5 1) (= p5 2) (= p5 3) (= p5 4) (= p5 5) (= p5 6)) (or (= p6 1) (= p6 2) (= p6 3) (= p6 4) (= p6 5) (= p6 6))))
; D2
(assert (and (not (= p1 p2)) (not (= p1 p3)) (not (= p1 p4)) (not (= p1 p5)) (not (= p1 p6)) (not (= p2 p3)) (not (= p2 p4)) (not (= p2 p5)) (not (= p2 p6)) (not (= p3 p4)) (not (= p3 p5)) (not (= p3 p6)) (not (= p4 p5)) (not (= p4 p6)) (not (= p5 p6))))
; L0_1
(assert (or (and (= role 1) (= p1 5)) (and (= role 2) (= 0 1))))
; L0_2
(assert (or (and (= role 1) (= p2 6)) (and (= role 2) (= 0 1))))
; L0_3
(assert (or (and (= role 1) (= 0 1)) (and (= role 2) (= 0 1))))
; L0_4
(assert (or (and (= role 1) (= p4 2)) (and (= role 2) (= 0 1))))
; L0_5
(assert (or (and (= role 1) (= 0 1)) (and (= role 2) (= 0 1))))
; L0_6
(assert (or (and (= role 1) (= p6 4)) (and (= role 2) (= 0 1))))
(check-sat)
(reset)
; eo247_name1
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const role Real)
(declare-const p1 Real)
(declare-const p2 Real)
(declare-const p3 Real)
(declare-const p4 Real)
(declare-const p5 Real)
(declare-const p6 Real)
; D0
(assert (or (= role 1) (= role 2)))
; D1
(assert (and (or (= p1 1) (= p1 2) (= p1 3) (= p1 4) (= p1 5) (= p1 6)) (or (= p2 1) (= p2 2) (= p2 3) (= p2 4) (= p2 5) (= p2 6)) (or (= p3 1) (= p3 2) (= p3 3) (= p3 4) (= p3 5) (= p3 6)) (or (= p4 1) (= p4 2) (= p4 3) (= p4 4) (= p4 5) (= p4 6)) (or (= p5 1) (= p5 2) (= p5 3) (= p5 4) (= p5 5) (= p5 6)) (or (= p6 1) (= p6 2) (= p6 3) (= p6 4) (= p6 5) (= p6 6))))
; D2
(assert (and (not (= p1 p2)) (not (= p1 p3)) (not (= p1 p4)) (not (= p1 p5)) (not (= p1 p6)) (not (= p2 p3)) (not (= p2 p4)) (not (= p2 p5)) (not (= p2 p6)) (not (= p3 p4)) (not (= p3 p5)) (not (= p3 p6)) (not (= p4 p5)) (not (= p4 p6)) (not (= p5 p6))))
; L1_1
(assert (or (and (= role 1) (= p1 5)) (and (= role 2) (= 0 1))))
; L1_2
(assert (or (and (= role 1) (= p2 6)) (and (= role 2) (= 0 1))))
; L1_3
(assert (or (and (= role 1) (= p3 1)) (and (= role 2) (= 0 1))))
; L1_4
(assert (or (and (= role 1) (= p4 2)) (and (= role 2) (= 0 1))))
; L1_5
(assert (or (and (= role 1) (= p5 3)) (and (= role 2) (= 0 1))))
; L1_6
(assert (or (and (= role 1) (= p6 4)) (and (= role 2) (= 0 1))))
(check-sat)
(get-value (role p1 p2 p3 p4 p5 p6))
(reset)
; eo247_name1_role1
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const role Real)
(declare-const p1 Real)
(declare-const p2 Real)
(declare-const p3 Real)
(declare-const p4 Real)
(declare-const p5 Real)
(declare-const p6 Real)
; D0
(assert (or (= role 1) (= role 2)))
; D1
(assert (and (or (= p1 1) (= p1 2) (= p1 3) (= p1 4) (= p1 5) (= p1 6)) (or (= p2 1) (= p2 2) (= p2 3) (= p2 4) (= p2 5) (= p2 6)) (or (= p3 1) (= p3 2) (= p3 3) (= p3 4) (= p3 5) (= p3 6)) (or (= p4 1) (= p4 2) (= p4 3) (= p4 4) (= p4 5) (= p4 6)) (or (= p5 1) (= p5 2) (= p5 3) (= p5 4) (= p5 5) (= p5 6)) (or (= p6 1) (= p6 2) (= p6 3) (= p6 4) (= p6 5) (= p6 6))))
; D2
(assert (and (not (= p1 p2)) (not (= p1 p3)) (not (= p1 p4)) (not (= p1 p5)) (not (= p1 p6)) (not (= p2 p3)) (not (= p2 p4)) (not (= p2 p5)) (not (= p2 p6)) (not (= p3 p4)) (not (= p3 p5)) (not (= p3 p6)) (not (= p4 p5)) (not (= p4 p6)) (not (= p5 p6))))
; L1_1
(assert (or (and (= role 1) (= p1 5)) (and (= role 2) (= 0 1))))
; L1_2
(assert (or (and (= role 1) (= p2 6)) (and (= role 2) (= 0 1))))
; L1_3
(assert (or (and (= role 1) (= p3 1)) (and (= role 2) (= 0 1))))
; L1_4
(assert (or (and (= role 1) (= p4 2)) (and (= role 2) (= 0 1))))
; L1_5
(assert (or (and (= role 1) (= p5 3)) (and (= role 2) (= 0 1))))
; L1_6
(assert (or (and (= role 1) (= p6 4)) (and (= role 2) (= 0 1))))
; R
(assert (= role 1))
(check-sat)
(get-value (role p1 p2 p3 p4 p5 p6))
(reset)
; eo247_name1_role2
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const role Real)
(declare-const p1 Real)
(declare-const p2 Real)
(declare-const p3 Real)
(declare-const p4 Real)
(declare-const p5 Real)
(declare-const p6 Real)
; D0
(assert (or (= role 1) (= role 2)))
; D1
(assert (and (or (= p1 1) (= p1 2) (= p1 3) (= p1 4) (= p1 5) (= p1 6)) (or (= p2 1) (= p2 2) (= p2 3) (= p2 4) (= p2 5) (= p2 6)) (or (= p3 1) (= p3 2) (= p3 3) (= p3 4) (= p3 5) (= p3 6)) (or (= p4 1) (= p4 2) (= p4 3) (= p4 4) (= p4 5) (= p4 6)) (or (= p5 1) (= p5 2) (= p5 3) (= p5 4) (= p5 5) (= p5 6)) (or (= p6 1) (= p6 2) (= p6 3) (= p6 4) (= p6 5) (= p6 6))))
; D2
(assert (and (not (= p1 p2)) (not (= p1 p3)) (not (= p1 p4)) (not (= p1 p5)) (not (= p1 p6)) (not (= p2 p3)) (not (= p2 p4)) (not (= p2 p5)) (not (= p2 p6)) (not (= p3 p4)) (not (= p3 p5)) (not (= p3 p6)) (not (= p4 p5)) (not (= p4 p6)) (not (= p5 p6))))
; L1_1
(assert (or (and (= role 1) (= p1 5)) (and (= role 2) (= 0 1))))
; L1_2
(assert (or (and (= role 1) (= p2 6)) (and (= role 2) (= 0 1))))
; L1_3
(assert (or (and (= role 1) (= p3 1)) (and (= role 2) (= 0 1))))
; L1_4
(assert (or (and (= role 1) (= p4 2)) (and (= role 2) (= 0 1))))
; L1_5
(assert (or (and (= role 1) (= p5 3)) (and (= role 2) (= 0 1))))
; L1_6
(assert (or (and (= role 1) (= p6 4)) (and (= role 2) (= 0 1))))
; R
(assert (= role 2))
(check-sat)
(reset)
; eo247_name1_blocked1
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const role Real)
(declare-const p1 Real)
(declare-const p2 Real)
(declare-const p3 Real)
(declare-const p4 Real)
(declare-const p5 Real)
(declare-const p6 Real)
; D0
(assert (or (= role 1) (= role 2)))
; D1
(assert (and (or (= p1 1) (= p1 2) (= p1 3) (= p1 4) (= p1 5) (= p1 6)) (or (= p2 1) (= p2 2) (= p2 3) (= p2 4) (= p2 5) (= p2 6)) (or (= p3 1) (= p3 2) (= p3 3) (= p3 4) (= p3 5) (= p3 6)) (or (= p4 1) (= p4 2) (= p4 3) (= p4 4) (= p4 5) (= p4 6)) (or (= p5 1) (= p5 2) (= p5 3) (= p5 4) (= p5 5) (= p5 6)) (or (= p6 1) (= p6 2) (= p6 3) (= p6 4) (= p6 5) (= p6 6))))
; D2
(assert (and (not (= p1 p2)) (not (= p1 p3)) (not (= p1 p4)) (not (= p1 p5)) (not (= p1 p6)) (not (= p2 p3)) (not (= p2 p4)) (not (= p2 p5)) (not (= p2 p6)) (not (= p3 p4)) (not (= p3 p5)) (not (= p3 p6)) (not (= p4 p5)) (not (= p4 p6)) (not (= p5 p6))))
; L1_1
(assert (or (and (= role 1) (= p1 5)) (and (= role 2) (= 0 1))))
; L1_2
(assert (or (and (= role 1) (= p2 6)) (and (= role 2) (= 0 1))))
; L1_3
(assert (or (and (= role 1) (= p3 1)) (and (= role 2) (= 0 1))))
; L1_4
(assert (or (and (= role 1) (= p4 2)) (and (= role 2) (= 0 1))))
; L1_5
(assert (or (and (= role 1) (= p5 3)) (and (= role 2) (= 0 1))))
; L1_6
(assert (or (and (= role 1) (= p6 4)) (and (= role 2) (= 0 1))))
; B1
(assert (not (and (= role 1) (= p1 5) (= p2 6) (= p3 1) (= p4 2) (= p5 3) (= p6 4))))
(check-sat)
(reset)
; eo247_name1_qty
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const role Real)
(declare-const p1 Real)
(declare-const p2 Real)
(declare-const p3 Real)
(declare-const p4 Real)
(declare-const p5 Real)
(declare-const p6 Real)
; D0
(assert (or (= role 1) (= role 2)))
; D1
(assert (and (or (= p1 1) (= p1 2) (= p1 3) (= p1 4) (= p1 5) (= p1 6)) (or (= p2 1) (= p2 2) (= p2 3) (= p2 4) (= p2 5) (= p2 6)) (or (= p3 1) (= p3 2) (= p3 3) (= p3 4) (= p3 5) (= p3 6)) (or (= p4 1) (= p4 2) (= p4 3) (= p4 4) (= p4 5) (= p4 6)) (or (= p5 1) (= p5 2) (= p5 3) (= p5 4) (= p5 5) (= p5 6)) (or (= p6 1) (= p6 2) (= p6 3) (= p6 4) (= p6 5) (= p6 6))))
; D2
(assert (and (not (= p1 p2)) (not (= p1 p3)) (not (= p1 p4)) (not (= p1 p5)) (not (= p1 p6)) (not (= p2 p3)) (not (= p2 p4)) (not (= p2 p5)) (not (= p2 p6)) (not (= p3 p4)) (not (= p3 p5)) (not (= p3 p6)) (not (= p4 p5)) (not (= p4 p6)) (not (= p5 p6))))
; L1_1
(assert (or (and (= role 1) (= p1 5)) (and (= role 2) (= 0 1))))
; L1_2
(assert (or (and (= role 1) (= p2 6)) (and (= role 2) (= 0 1))))
; L1_3
(assert (or (and (= role 1) (= p3 1)) (and (= role 2) (= 0 1))))
; L1_4
(assert (or (and (= role 1) (= p4 2)) (and (= role 2) (= 0 1))))
; L1_5
(assert (or (and (= role 1) (= p5 3)) (and (= role 2) (= 0 1))))
; L1_6
(assert (or (and (= role 1) (= p6 4)) (and (= role 2) (= 0 1))))
; Q
(assert (and (or (= p1 2) (= p1 3) (= p1 5)) (or (= p2 4) (= p2 6)) (= p3 1) (or (= p4 2) (= p4 3) (= p4 5)) (or (= p5 2) (= p5 3) (= p5 5)) (or (= p6 4) (= p6 6))))
(check-sat)
(get-value (role p1 p2 p3 p4 p5 p6))
(reset)
; eo247_name1_qty_miss
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const role Real)
(declare-const p1 Real)
(declare-const p2 Real)
(declare-const p3 Real)
(declare-const p4 Real)
(declare-const p5 Real)
(declare-const p6 Real)
; D0
(assert (or (= role 1) (= role 2)))
; D1
(assert (and (or (= p1 1) (= p1 2) (= p1 3) (= p1 4) (= p1 5) (= p1 6)) (or (= p2 1) (= p2 2) (= p2 3) (= p2 4) (= p2 5) (= p2 6)) (or (= p3 1) (= p3 2) (= p3 3) (= p3 4) (= p3 5) (= p3 6)) (or (= p4 1) (= p4 2) (= p4 3) (= p4 4) (= p4 5) (= p4 6)) (or (= p5 1) (= p5 2) (= p5 3) (= p5 4) (= p5 5) (= p5 6)) (or (= p6 1) (= p6 2) (= p6 3) (= p6 4) (= p6 5) (= p6 6))))
; D2
(assert (and (not (= p1 p2)) (not (= p1 p3)) (not (= p1 p4)) (not (= p1 p5)) (not (= p1 p6)) (not (= p2 p3)) (not (= p2 p4)) (not (= p2 p5)) (not (= p2 p6)) (not (= p3 p4)) (not (= p3 p5)) (not (= p3 p6)) (not (= p4 p5)) (not (= p4 p6)) (not (= p5 p6))))
; L1_1
(assert (or (and (= role 1) (= p1 5)) (and (= role 2) (= 0 1))))
; L1_2
(assert (or (and (= role 1) (= p2 6)) (and (= role 2) (= 0 1))))
; L1_3
(assert (or (and (= role 1) (= p3 1)) (and (= role 2) (= 0 1))))
; L1_4
(assert (or (and (= role 1) (= p4 2)) (and (= role 2) (= 0 1))))
; L1_5
(assert (or (and (= role 1) (= p5 3)) (and (= role 2) (= 0 1))))
; L1_6
(assert (or (and (= role 1) (= p6 4)) (and (= role 2) (= 0 1))))
; Q
(assert (not (and (or (= p1 2) (= p1 3) (= p1 5)) (or (= p2 4) (= p2 6)) (= p3 1) (or (= p4 2) (= p4 3) (= p4 5)) (or (= p5 2) (= p5 3) (= p5 5)) (or (= p6 4) (= p6 6)))))
(check-sat)
(reset)
; eo247_name1_ordered
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const role Real)
(declare-const p1 Real)
(declare-const p2 Real)
(declare-const p3 Real)
(declare-const p4 Real)
(declare-const p5 Real)
(declare-const p6 Real)
; D0
(assert (or (= role 1) (= role 2)))
; D1
(assert (and (or (= p1 1) (= p1 2) (= p1 3) (= p1 4) (= p1 5) (= p1 6)) (or (= p2 1) (= p2 2) (= p2 3) (= p2 4) (= p2 5) (= p2 6)) (or (= p3 1) (= p3 2) (= p3 3) (= p3 4) (= p3 5) (= p3 6)) (or (= p4 1) (= p4 2) (= p4 3) (= p4 4) (= p4 5) (= p4 6)) (or (= p5 1) (= p5 2) (= p5 3) (= p5 4) (= p5 5) (= p5 6)) (or (= p6 1) (= p6 2) (= p6 3) (= p6 4) (= p6 5) (= p6 6))))
; D2
(assert (and (not (= p1 p2)) (not (= p1 p3)) (not (= p1 p4)) (not (= p1 p5)) (not (= p1 p6)) (not (= p2 p3)) (not (= p2 p4)) (not (= p2 p5)) (not (= p2 p6)) (not (= p3 p4)) (not (= p3 p5)) (not (= p3 p6)) (not (= p4 p5)) (not (= p4 p6)) (not (= p5 p6))))
; L1_1
(assert (or (and (= role 1) (= p1 5)) (and (= role 2) (= 0 1))))
; L1_2
(assert (or (and (= role 1) (= p2 6)) (and (= role 2) (= 0 1))))
; L1_3
(assert (or (and (= role 1) (= p3 1)) (and (= role 2) (= 0 1))))
; L1_4
(assert (or (and (= role 1) (= p4 2)) (and (= role 2) (= 0 1))))
; L1_5
(assert (or (and (= role 1) (= p5 3)) (and (= role 2) (= 0 1))))
; L1_6
(assert (or (and (= role 1) (= p6 4)) (and (= role 2) (= 0 1))))
; O
(assert (and (= p1 1) (= p2 2) (= p3 3) (= p4 4) (= p5 5) (= p6 6)))
(check-sat)
(reset)
; eo247_name1_reordered
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const role Real)
(declare-const p1 Real)
(declare-const p2 Real)
(declare-const p3 Real)
(declare-const p4 Real)
(declare-const p5 Real)
(declare-const p6 Real)
; D0
(assert (or (= role 1) (= role 2)))
; D1
(assert (and (or (= p1 1) (= p1 2) (= p1 3) (= p1 4) (= p1 5) (= p1 6)) (or (= p2 1) (= p2 2) (= p2 3) (= p2 4) (= p2 5) (= p2 6)) (or (= p3 1) (= p3 2) (= p3 3) (= p3 4) (= p3 5) (= p3 6)) (or (= p4 1) (= p4 2) (= p4 3) (= p4 4) (= p4 5) (= p4 6)) (or (= p5 1) (= p5 2) (= p5 3) (= p5 4) (= p5 5) (= p5 6)) (or (= p6 1) (= p6 2) (= p6 3) (= p6 4) (= p6 5) (= p6 6))))
; D2
(assert (and (not (= p1 p2)) (not (= p1 p3)) (not (= p1 p4)) (not (= p1 p5)) (not (= p1 p6)) (not (= p2 p3)) (not (= p2 p4)) (not (= p2 p5)) (not (= p2 p6)) (not (= p3 p4)) (not (= p3 p5)) (not (= p3 p6)) (not (= p4 p5)) (not (= p4 p6)) (not (= p5 p6))))
; L1_1
(assert (or (and (= role 1) (= p1 5)) (and (= role 2) (= 0 1))))
; L1_2
(assert (or (and (= role 1) (= p2 6)) (and (= role 2) (= 0 1))))
; L1_3
(assert (or (and (= role 1) (= p3 1)) (and (= role 2) (= 0 1))))
; L1_4
(assert (or (and (= role 1) (= p4 2)) (and (= role 2) (= 0 1))))
; L1_5
(assert (or (and (= role 1) (= p5 3)) (and (= role 2) (= 0 1))))
; L1_6
(assert (or (and (= role 1) (= p6 4)) (and (= role 2) (= 0 1))))
; O
(assert (not (and (= p1 1) (= p2 2) (= p3 3) (= p4 4) (= p5 5) (= p6 6))))
(check-sat)
(get-value (role p1 p2 p3 p4 p5 p6))
(reset)
; eo276_base
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const role Real)
(declare-const p1 Real)
(declare-const p2 Real)
(declare-const p3 Real)
(declare-const p4 Real)
(declare-const p5 Real)
(declare-const p6 Real)
(declare-const p7 Real)
; D0
(assert (or (= role 1) (= role 2)))
; D1
(assert (and (or (= p1 1) (= p1 2) (= p1 3) (= p1 4) (= p1 5) (= p1 6) (= p1 7)) (or (= p2 1) (= p2 2) (= p2 3) (= p2 4) (= p2 5) (= p2 6) (= p2 7)) (or (= p3 1) (= p3 2) (= p3 3) (= p3 4) (= p3 5) (= p3 6) (= p3 7)) (or (= p4 1) (= p4 2) (= p4 3) (= p4 4) (= p4 5) (= p4 6) (= p4 7)) (or (= p5 1) (= p5 2) (= p5 3) (= p5 4) (= p5 5) (= p5 6) (= p5 7)) (or (= p6 1) (= p6 2) (= p6 3) (= p6 4) (= p6 5) (= p6 6) (= p6 7)) (or (= p7 1) (= p7 2) (= p7 3) (= p7 4) (= p7 5) (= p7 6) (= p7 7))))
; D2
(assert (and (not (= p1 p2)) (not (= p1 p3)) (not (= p1 p4)) (not (= p1 p5)) (not (= p1 p6)) (not (= p1 p7)) (not (= p2 p3)) (not (= p2 p4)) (not (= p2 p5)) (not (= p2 p6)) (not (= p2 p7)) (not (= p3 p4)) (not (= p3 p5)) (not (= p3 p6)) (not (= p3 p7)) (not (= p4 p5)) (not (= p4 p6)) (not (= p4 p7)) (not (= p5 p6)) (not (= p5 p7)) (not (= p6 p7))))
(check-sat)
(get-value (role p1 p2 p3 p4 p5 p6 p7))
(reset)
; eo276_name0
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const role Real)
(declare-const p1 Real)
(declare-const p2 Real)
(declare-const p3 Real)
(declare-const p4 Real)
(declare-const p5 Real)
(declare-const p6 Real)
(declare-const p7 Real)
; D0
(assert (or (= role 1) (= role 2)))
; D1
(assert (and (or (= p1 1) (= p1 2) (= p1 3) (= p1 4) (= p1 5) (= p1 6) (= p1 7)) (or (= p2 1) (= p2 2) (= p2 3) (= p2 4) (= p2 5) (= p2 6) (= p2 7)) (or (= p3 1) (= p3 2) (= p3 3) (= p3 4) (= p3 5) (= p3 6) (= p3 7)) (or (= p4 1) (= p4 2) (= p4 3) (= p4 4) (= p4 5) (= p4 6) (= p4 7)) (or (= p5 1) (= p5 2) (= p5 3) (= p5 4) (= p5 5) (= p5 6) (= p5 7)) (or (= p6 1) (= p6 2) (= p6 3) (= p6 4) (= p6 5) (= p6 6) (= p6 7)) (or (= p7 1) (= p7 2) (= p7 3) (= p7 4) (= p7 5) (= p7 6) (= p7 7))))
; D2
(assert (and (not (= p1 p2)) (not (= p1 p3)) (not (= p1 p4)) (not (= p1 p5)) (not (= p1 p6)) (not (= p1 p7)) (not (= p2 p3)) (not (= p2 p4)) (not (= p2 p5)) (not (= p2 p6)) (not (= p2 p7)) (not (= p3 p4)) (not (= p3 p5)) (not (= p3 p6)) (not (= p3 p7)) (not (= p4 p5)) (not (= p4 p6)) (not (= p4 p7)) (not (= p5 p6)) (not (= p5 p7)) (not (= p6 p7))))
; L0_1
(assert (or (and (= role 1) (= p1 1)) (and (= role 2) (= 0 1))))
; L0_2
(assert (or (and (= role 1) (= p2 2)) (and (= role 2) (= 0 1))))
; L0_3
(assert (or (and (= role 1) (= p3 3)) (and (= role 2) (= 0 1))))
; L0_4
(assert (or (and (= role 1) (= p4 4)) (and (= role 2) (= 0 1))))
; L0_5
(assert (or (and (= role 1) (= p5 5)) (and (= role 2) (= 0 1))))
; L0_6
(assert (or (and (= role 1) (= p6 6)) (and (= role 2) (= 0 1))))
; L0_7
(assert (or (and (= role 1) (= p7 7)) (and (= role 2) (= 0 1))))
(check-sat)
(get-value (role p1 p2 p3 p4 p5 p6 p7))
(reset)
; eo276_name0_role1
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const role Real)
(declare-const p1 Real)
(declare-const p2 Real)
(declare-const p3 Real)
(declare-const p4 Real)
(declare-const p5 Real)
(declare-const p6 Real)
(declare-const p7 Real)
; D0
(assert (or (= role 1) (= role 2)))
; D1
(assert (and (or (= p1 1) (= p1 2) (= p1 3) (= p1 4) (= p1 5) (= p1 6) (= p1 7)) (or (= p2 1) (= p2 2) (= p2 3) (= p2 4) (= p2 5) (= p2 6) (= p2 7)) (or (= p3 1) (= p3 2) (= p3 3) (= p3 4) (= p3 5) (= p3 6) (= p3 7)) (or (= p4 1) (= p4 2) (= p4 3) (= p4 4) (= p4 5) (= p4 6) (= p4 7)) (or (= p5 1) (= p5 2) (= p5 3) (= p5 4) (= p5 5) (= p5 6) (= p5 7)) (or (= p6 1) (= p6 2) (= p6 3) (= p6 4) (= p6 5) (= p6 6) (= p6 7)) (or (= p7 1) (= p7 2) (= p7 3) (= p7 4) (= p7 5) (= p7 6) (= p7 7))))
; D2
(assert (and (not (= p1 p2)) (not (= p1 p3)) (not (= p1 p4)) (not (= p1 p5)) (not (= p1 p6)) (not (= p1 p7)) (not (= p2 p3)) (not (= p2 p4)) (not (= p2 p5)) (not (= p2 p6)) (not (= p2 p7)) (not (= p3 p4)) (not (= p3 p5)) (not (= p3 p6)) (not (= p3 p7)) (not (= p4 p5)) (not (= p4 p6)) (not (= p4 p7)) (not (= p5 p6)) (not (= p5 p7)) (not (= p6 p7))))
; L0_1
(assert (or (and (= role 1) (= p1 1)) (and (= role 2) (= 0 1))))
; L0_2
(assert (or (and (= role 1) (= p2 2)) (and (= role 2) (= 0 1))))
; L0_3
(assert (or (and (= role 1) (= p3 3)) (and (= role 2) (= 0 1))))
; L0_4
(assert (or (and (= role 1) (= p4 4)) (and (= role 2) (= 0 1))))
; L0_5
(assert (or (and (= role 1) (= p5 5)) (and (= role 2) (= 0 1))))
; L0_6
(assert (or (and (= role 1) (= p6 6)) (and (= role 2) (= 0 1))))
; L0_7
(assert (or (and (= role 1) (= p7 7)) (and (= role 2) (= 0 1))))
; R
(assert (= role 1))
(check-sat)
(get-value (role p1 p2 p3 p4 p5 p6 p7))
(reset)
; eo276_name0_role2
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const role Real)
(declare-const p1 Real)
(declare-const p2 Real)
(declare-const p3 Real)
(declare-const p4 Real)
(declare-const p5 Real)
(declare-const p6 Real)
(declare-const p7 Real)
; D0
(assert (or (= role 1) (= role 2)))
; D1
(assert (and (or (= p1 1) (= p1 2) (= p1 3) (= p1 4) (= p1 5) (= p1 6) (= p1 7)) (or (= p2 1) (= p2 2) (= p2 3) (= p2 4) (= p2 5) (= p2 6) (= p2 7)) (or (= p3 1) (= p3 2) (= p3 3) (= p3 4) (= p3 5) (= p3 6) (= p3 7)) (or (= p4 1) (= p4 2) (= p4 3) (= p4 4) (= p4 5) (= p4 6) (= p4 7)) (or (= p5 1) (= p5 2) (= p5 3) (= p5 4) (= p5 5) (= p5 6) (= p5 7)) (or (= p6 1) (= p6 2) (= p6 3) (= p6 4) (= p6 5) (= p6 6) (= p6 7)) (or (= p7 1) (= p7 2) (= p7 3) (= p7 4) (= p7 5) (= p7 6) (= p7 7))))
; D2
(assert (and (not (= p1 p2)) (not (= p1 p3)) (not (= p1 p4)) (not (= p1 p5)) (not (= p1 p6)) (not (= p1 p7)) (not (= p2 p3)) (not (= p2 p4)) (not (= p2 p5)) (not (= p2 p6)) (not (= p2 p7)) (not (= p3 p4)) (not (= p3 p5)) (not (= p3 p6)) (not (= p3 p7)) (not (= p4 p5)) (not (= p4 p6)) (not (= p4 p7)) (not (= p5 p6)) (not (= p5 p7)) (not (= p6 p7))))
; L0_1
(assert (or (and (= role 1) (= p1 1)) (and (= role 2) (= 0 1))))
; L0_2
(assert (or (and (= role 1) (= p2 2)) (and (= role 2) (= 0 1))))
; L0_3
(assert (or (and (= role 1) (= p3 3)) (and (= role 2) (= 0 1))))
; L0_4
(assert (or (and (= role 1) (= p4 4)) (and (= role 2) (= 0 1))))
; L0_5
(assert (or (and (= role 1) (= p5 5)) (and (= role 2) (= 0 1))))
; L0_6
(assert (or (and (= role 1) (= p6 6)) (and (= role 2) (= 0 1))))
; L0_7
(assert (or (and (= role 1) (= p7 7)) (and (= role 2) (= 0 1))))
; R
(assert (= role 2))
(check-sat)
(reset)
; eo276_name0_blocked1
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const role Real)
(declare-const p1 Real)
(declare-const p2 Real)
(declare-const p3 Real)
(declare-const p4 Real)
(declare-const p5 Real)
(declare-const p6 Real)
(declare-const p7 Real)
; D0
(assert (or (= role 1) (= role 2)))
; D1
(assert (and (or (= p1 1) (= p1 2) (= p1 3) (= p1 4) (= p1 5) (= p1 6) (= p1 7)) (or (= p2 1) (= p2 2) (= p2 3) (= p2 4) (= p2 5) (= p2 6) (= p2 7)) (or (= p3 1) (= p3 2) (= p3 3) (= p3 4) (= p3 5) (= p3 6) (= p3 7)) (or (= p4 1) (= p4 2) (= p4 3) (= p4 4) (= p4 5) (= p4 6) (= p4 7)) (or (= p5 1) (= p5 2) (= p5 3) (= p5 4) (= p5 5) (= p5 6) (= p5 7)) (or (= p6 1) (= p6 2) (= p6 3) (= p6 4) (= p6 5) (= p6 6) (= p6 7)) (or (= p7 1) (= p7 2) (= p7 3) (= p7 4) (= p7 5) (= p7 6) (= p7 7))))
; D2
(assert (and (not (= p1 p2)) (not (= p1 p3)) (not (= p1 p4)) (not (= p1 p5)) (not (= p1 p6)) (not (= p1 p7)) (not (= p2 p3)) (not (= p2 p4)) (not (= p2 p5)) (not (= p2 p6)) (not (= p2 p7)) (not (= p3 p4)) (not (= p3 p5)) (not (= p3 p6)) (not (= p3 p7)) (not (= p4 p5)) (not (= p4 p6)) (not (= p4 p7)) (not (= p5 p6)) (not (= p5 p7)) (not (= p6 p7))))
; L0_1
(assert (or (and (= role 1) (= p1 1)) (and (= role 2) (= 0 1))))
; L0_2
(assert (or (and (= role 1) (= p2 2)) (and (= role 2) (= 0 1))))
; L0_3
(assert (or (and (= role 1) (= p3 3)) (and (= role 2) (= 0 1))))
; L0_4
(assert (or (and (= role 1) (= p4 4)) (and (= role 2) (= 0 1))))
; L0_5
(assert (or (and (= role 1) (= p5 5)) (and (= role 2) (= 0 1))))
; L0_6
(assert (or (and (= role 1) (= p6 6)) (and (= role 2) (= 0 1))))
; L0_7
(assert (or (and (= role 1) (= p7 7)) (and (= role 2) (= 0 1))))
; B1
(assert (not (and (= role 1) (= p1 1) (= p2 2) (= p3 3) (= p4 4) (= p5 5) (= p6 6) (= p7 7))))
(check-sat)
(reset)
; eo276_name0_qty
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const role Real)
(declare-const p1 Real)
(declare-const p2 Real)
(declare-const p3 Real)
(declare-const p4 Real)
(declare-const p5 Real)
(declare-const p6 Real)
(declare-const p7 Real)
; D0
(assert (or (= role 1) (= role 2)))
; D1
(assert (and (or (= p1 1) (= p1 2) (= p1 3) (= p1 4) (= p1 5) (= p1 6) (= p1 7)) (or (= p2 1) (= p2 2) (= p2 3) (= p2 4) (= p2 5) (= p2 6) (= p2 7)) (or (= p3 1) (= p3 2) (= p3 3) (= p3 4) (= p3 5) (= p3 6) (= p3 7)) (or (= p4 1) (= p4 2) (= p4 3) (= p4 4) (= p4 5) (= p4 6) (= p4 7)) (or (= p5 1) (= p5 2) (= p5 3) (= p5 4) (= p5 5) (= p5 6) (= p5 7)) (or (= p6 1) (= p6 2) (= p6 3) (= p6 4) (= p6 5) (= p6 6) (= p6 7)) (or (= p7 1) (= p7 2) (= p7 3) (= p7 4) (= p7 5) (= p7 6) (= p7 7))))
; D2
(assert (and (not (= p1 p2)) (not (= p1 p3)) (not (= p1 p4)) (not (= p1 p5)) (not (= p1 p6)) (not (= p1 p7)) (not (= p2 p3)) (not (= p2 p4)) (not (= p2 p5)) (not (= p2 p6)) (not (= p2 p7)) (not (= p3 p4)) (not (= p3 p5)) (not (= p3 p6)) (not (= p3 p7)) (not (= p4 p5)) (not (= p4 p6)) (not (= p4 p7)) (not (= p5 p6)) (not (= p5 p7)) (not (= p6 p7))))
; L0_1
(assert (or (and (= role 1) (= p1 1)) (and (= role 2) (= 0 1))))
; L0_2
(assert (or (and (= role 1) (= p2 2)) (and (= role 2) (= 0 1))))
; L0_3
(assert (or (and (= role 1) (= p3 3)) (and (= role 2) (= 0 1))))
; L0_4
(assert (or (and (= role 1) (= p4 4)) (and (= role 2) (= 0 1))))
; L0_5
(assert (or (and (= role 1) (= p5 5)) (and (= role 2) (= 0 1))))
; L0_6
(assert (or (and (= role 1) (= p6 6)) (and (= role 2) (= 0 1))))
; L0_7
(assert (or (and (= role 1) (= p7 7)) (and (= role 2) (= 0 1))))
; Q
(assert (and (or (= p1 1) (= p1 2) (= p1 4)) (or (= p2 1) (= p2 2) (= p2 4)) (= p3 3) (or (= p4 1) (= p4 2) (= p4 4)) (or (= p5 5) (= p5 6)) (or (= p6 5) (= p6 6)) (= p7 7)))
(check-sat)
(get-value (role p1 p2 p3 p4 p5 p6 p7))
(reset)
; eo276_name0_qty_miss
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const role Real)
(declare-const p1 Real)
(declare-const p2 Real)
(declare-const p3 Real)
(declare-const p4 Real)
(declare-const p5 Real)
(declare-const p6 Real)
(declare-const p7 Real)
; D0
(assert (or (= role 1) (= role 2)))
; D1
(assert (and (or (= p1 1) (= p1 2) (= p1 3) (= p1 4) (= p1 5) (= p1 6) (= p1 7)) (or (= p2 1) (= p2 2) (= p2 3) (= p2 4) (= p2 5) (= p2 6) (= p2 7)) (or (= p3 1) (= p3 2) (= p3 3) (= p3 4) (= p3 5) (= p3 6) (= p3 7)) (or (= p4 1) (= p4 2) (= p4 3) (= p4 4) (= p4 5) (= p4 6) (= p4 7)) (or (= p5 1) (= p5 2) (= p5 3) (= p5 4) (= p5 5) (= p5 6) (= p5 7)) (or (= p6 1) (= p6 2) (= p6 3) (= p6 4) (= p6 5) (= p6 6) (= p6 7)) (or (= p7 1) (= p7 2) (= p7 3) (= p7 4) (= p7 5) (= p7 6) (= p7 7))))
; D2
(assert (and (not (= p1 p2)) (not (= p1 p3)) (not (= p1 p4)) (not (= p1 p5)) (not (= p1 p6)) (not (= p1 p7)) (not (= p2 p3)) (not (= p2 p4)) (not (= p2 p5)) (not (= p2 p6)) (not (= p2 p7)) (not (= p3 p4)) (not (= p3 p5)) (not (= p3 p6)) (not (= p3 p7)) (not (= p4 p5)) (not (= p4 p6)) (not (= p4 p7)) (not (= p5 p6)) (not (= p5 p7)) (not (= p6 p7))))
; L0_1
(assert (or (and (= role 1) (= p1 1)) (and (= role 2) (= 0 1))))
; L0_2
(assert (or (and (= role 1) (= p2 2)) (and (= role 2) (= 0 1))))
; L0_3
(assert (or (and (= role 1) (= p3 3)) (and (= role 2) (= 0 1))))
; L0_4
(assert (or (and (= role 1) (= p4 4)) (and (= role 2) (= 0 1))))
; L0_5
(assert (or (and (= role 1) (= p5 5)) (and (= role 2) (= 0 1))))
; L0_6
(assert (or (and (= role 1) (= p6 6)) (and (= role 2) (= 0 1))))
; L0_7
(assert (or (and (= role 1) (= p7 7)) (and (= role 2) (= 0 1))))
; Q
(assert (not (and (or (= p1 1) (= p1 2) (= p1 4)) (or (= p2 1) (= p2 2) (= p2 4)) (= p3 3) (or (= p4 1) (= p4 2) (= p4 4)) (or (= p5 5) (= p5 6)) (or (= p6 5) (= p6 6)) (= p7 7))))
(check-sat)
(reset)
; eo276_name0_ordered
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const role Real)
(declare-const p1 Real)
(declare-const p2 Real)
(declare-const p3 Real)
(declare-const p4 Real)
(declare-const p5 Real)
(declare-const p6 Real)
(declare-const p7 Real)
; D0
(assert (or (= role 1) (= role 2)))
; D1
(assert (and (or (= p1 1) (= p1 2) (= p1 3) (= p1 4) (= p1 5) (= p1 6) (= p1 7)) (or (= p2 1) (= p2 2) (= p2 3) (= p2 4) (= p2 5) (= p2 6) (= p2 7)) (or (= p3 1) (= p3 2) (= p3 3) (= p3 4) (= p3 5) (= p3 6) (= p3 7)) (or (= p4 1) (= p4 2) (= p4 3) (= p4 4) (= p4 5) (= p4 6) (= p4 7)) (or (= p5 1) (= p5 2) (= p5 3) (= p5 4) (= p5 5) (= p5 6) (= p5 7)) (or (= p6 1) (= p6 2) (= p6 3) (= p6 4) (= p6 5) (= p6 6) (= p6 7)) (or (= p7 1) (= p7 2) (= p7 3) (= p7 4) (= p7 5) (= p7 6) (= p7 7))))
; D2
(assert (and (not (= p1 p2)) (not (= p1 p3)) (not (= p1 p4)) (not (= p1 p5)) (not (= p1 p6)) (not (= p1 p7)) (not (= p2 p3)) (not (= p2 p4)) (not (= p2 p5)) (not (= p2 p6)) (not (= p2 p7)) (not (= p3 p4)) (not (= p3 p5)) (not (= p3 p6)) (not (= p3 p7)) (not (= p4 p5)) (not (= p4 p6)) (not (= p4 p7)) (not (= p5 p6)) (not (= p5 p7)) (not (= p6 p7))))
; L0_1
(assert (or (and (= role 1) (= p1 1)) (and (= role 2) (= 0 1))))
; L0_2
(assert (or (and (= role 1) (= p2 2)) (and (= role 2) (= 0 1))))
; L0_3
(assert (or (and (= role 1) (= p3 3)) (and (= role 2) (= 0 1))))
; L0_4
(assert (or (and (= role 1) (= p4 4)) (and (= role 2) (= 0 1))))
; L0_5
(assert (or (and (= role 1) (= p5 5)) (and (= role 2) (= 0 1))))
; L0_6
(assert (or (and (= role 1) (= p6 6)) (and (= role 2) (= 0 1))))
; L0_7
(assert (or (and (= role 1) (= p7 7)) (and (= role 2) (= 0 1))))
; O
(assert (and (= p1 1) (= p2 2) (= p3 3) (= p4 4) (= p5 5) (= p6 6) (= p7 7)))
(check-sat)
(get-value (role p1 p2 p3 p4 p5 p6 p7))
(reset)
; eo276_name0_reordered
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const role Real)
(declare-const p1 Real)
(declare-const p2 Real)
(declare-const p3 Real)
(declare-const p4 Real)
(declare-const p5 Real)
(declare-const p6 Real)
(declare-const p7 Real)
; D0
(assert (or (= role 1) (= role 2)))
; D1
(assert (and (or (= p1 1) (= p1 2) (= p1 3) (= p1 4) (= p1 5) (= p1 6) (= p1 7)) (or (= p2 1) (= p2 2) (= p2 3) (= p2 4) (= p2 5) (= p2 6) (= p2 7)) (or (= p3 1) (= p3 2) (= p3 3) (= p3 4) (= p3 5) (= p3 6) (= p3 7)) (or (= p4 1) (= p4 2) (= p4 3) (= p4 4) (= p4 5) (= p4 6) (= p4 7)) (or (= p5 1) (= p5 2) (= p5 3) (= p5 4) (= p5 5) (= p5 6) (= p5 7)) (or (= p6 1) (= p6 2) (= p6 3) (= p6 4) (= p6 5) (= p6 6) (= p6 7)) (or (= p7 1) (= p7 2) (= p7 3) (= p7 4) (= p7 5) (= p7 6) (= p7 7))))
; D2
(assert (and (not (= p1 p2)) (not (= p1 p3)) (not (= p1 p4)) (not (= p1 p5)) (not (= p1 p6)) (not (= p1 p7)) (not (= p2 p3)) (not (= p2 p4)) (not (= p2 p5)) (not (= p2 p6)) (not (= p2 p7)) (not (= p3 p4)) (not (= p3 p5)) (not (= p3 p6)) (not (= p3 p7)) (not (= p4 p5)) (not (= p4 p6)) (not (= p4 p7)) (not (= p5 p6)) (not (= p5 p7)) (not (= p6 p7))))
; L0_1
(assert (or (and (= role 1) (= p1 1)) (and (= role 2) (= 0 1))))
; L0_2
(assert (or (and (= role 1) (= p2 2)) (and (= role 2) (= 0 1))))
; L0_3
(assert (or (and (= role 1) (= p3 3)) (and (= role 2) (= 0 1))))
; L0_4
(assert (or (and (= role 1) (= p4 4)) (and (= role 2) (= 0 1))))
; L0_5
(assert (or (and (= role 1) (= p5 5)) (and (= role 2) (= 0 1))))
; L0_6
(assert (or (and (= role 1) (= p6 6)) (and (= role 2) (= 0 1))))
; L0_7
(assert (or (and (= role 1) (= p7 7)) (and (= role 2) (= 0 1))))
; O
(assert (not (and (= p1 1) (= p2 2) (= p3 3) (= p4 4) (= p5 5) (= p6 6) (= p7 7))))
(check-sat)
(reset)
; eo276_name1
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const role Real)
(declare-const p1 Real)
(declare-const p2 Real)
(declare-const p3 Real)
(declare-const p4 Real)
(declare-const p5 Real)
(declare-const p6 Real)
(declare-const p7 Real)
; D0
(assert (or (= role 1) (= role 2)))
; D1
(assert (and (or (= p1 1) (= p1 2) (= p1 3) (= p1 4) (= p1 5) (= p1 6) (= p1 7)) (or (= p2 1) (= p2 2) (= p2 3) (= p2 4) (= p2 5) (= p2 6) (= p2 7)) (or (= p3 1) (= p3 2) (= p3 3) (= p3 4) (= p3 5) (= p3 6) (= p3 7)) (or (= p4 1) (= p4 2) (= p4 3) (= p4 4) (= p4 5) (= p4 6) (= p4 7)) (or (= p5 1) (= p5 2) (= p5 3) (= p5 4) (= p5 5) (= p5 6) (= p5 7)) (or (= p6 1) (= p6 2) (= p6 3) (= p6 4) (= p6 5) (= p6 6) (= p6 7)) (or (= p7 1) (= p7 2) (= p7 3) (= p7 4) (= p7 5) (= p7 6) (= p7 7))))
; D2
(assert (and (not (= p1 p2)) (not (= p1 p3)) (not (= p1 p4)) (not (= p1 p5)) (not (= p1 p6)) (not (= p1 p7)) (not (= p2 p3)) (not (= p2 p4)) (not (= p2 p5)) (not (= p2 p6)) (not (= p2 p7)) (not (= p3 p4)) (not (= p3 p5)) (not (= p3 p6)) (not (= p3 p7)) (not (= p4 p5)) (not (= p4 p6)) (not (= p4 p7)) (not (= p5 p6)) (not (= p5 p7)) (not (= p6 p7))))
; L1_1
(assert (or (and (= role 1) (= p1 1)) (and (= role 2) (= 0 1))))
; L1_2
(assert (or (and (= role 1) (= p2 2)) (and (= role 2) (= 0 1))))
; L1_3
(assert (or (and (= role 1) (= p3 3)) (and (= role 2) (= 0 1))))
; L1_4
(assert (or (and (= role 1) (= p4 4)) (and (= role 2) (= 0 1))))
; L1_5
(assert (or (and (= role 1) (or (= p5 5) (= p5 7))) (and (= role 2) (= 0 1))))
; L1_6
(assert (or (and (= role 1) (= p6 6)) (and (= role 2) (= 0 1))))
; L1_7
(assert (or (and (= role 1) (or (= p7 5) (= p7 7))) (and (= role 2) (= 0 1))))
(check-sat)
(get-value (role p1 p2 p3 p4 p5 p6 p7))
(reset)
; eo276_name1_role1
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const role Real)
(declare-const p1 Real)
(declare-const p2 Real)
(declare-const p3 Real)
(declare-const p4 Real)
(declare-const p5 Real)
(declare-const p6 Real)
(declare-const p7 Real)
; D0
(assert (or (= role 1) (= role 2)))
; D1
(assert (and (or (= p1 1) (= p1 2) (= p1 3) (= p1 4) (= p1 5) (= p1 6) (= p1 7)) (or (= p2 1) (= p2 2) (= p2 3) (= p2 4) (= p2 5) (= p2 6) (= p2 7)) (or (= p3 1) (= p3 2) (= p3 3) (= p3 4) (= p3 5) (= p3 6) (= p3 7)) (or (= p4 1) (= p4 2) (= p4 3) (= p4 4) (= p4 5) (= p4 6) (= p4 7)) (or (= p5 1) (= p5 2) (= p5 3) (= p5 4) (= p5 5) (= p5 6) (= p5 7)) (or (= p6 1) (= p6 2) (= p6 3) (= p6 4) (= p6 5) (= p6 6) (= p6 7)) (or (= p7 1) (= p7 2) (= p7 3) (= p7 4) (= p7 5) (= p7 6) (= p7 7))))
; D2
(assert (and (not (= p1 p2)) (not (= p1 p3)) (not (= p1 p4)) (not (= p1 p5)) (not (= p1 p6)) (not (= p1 p7)) (not (= p2 p3)) (not (= p2 p4)) (not (= p2 p5)) (not (= p2 p6)) (not (= p2 p7)) (not (= p3 p4)) (not (= p3 p5)) (not (= p3 p6)) (not (= p3 p7)) (not (= p4 p5)) (not (= p4 p6)) (not (= p4 p7)) (not (= p5 p6)) (not (= p5 p7)) (not (= p6 p7))))
; L1_1
(assert (or (and (= role 1) (= p1 1)) (and (= role 2) (= 0 1))))
; L1_2
(assert (or (and (= role 1) (= p2 2)) (and (= role 2) (= 0 1))))
; L1_3
(assert (or (and (= role 1) (= p3 3)) (and (= role 2) (= 0 1))))
; L1_4
(assert (or (and (= role 1) (= p4 4)) (and (= role 2) (= 0 1))))
; L1_5
(assert (or (and (= role 1) (or (= p5 5) (= p5 7))) (and (= role 2) (= 0 1))))
; L1_6
(assert (or (and (= role 1) (= p6 6)) (and (= role 2) (= 0 1))))
; L1_7
(assert (or (and (= role 1) (or (= p7 5) (= p7 7))) (and (= role 2) (= 0 1))))
; R
(assert (= role 1))
(check-sat)
(get-value (role p1 p2 p3 p4 p5 p6 p7))
(reset)
; eo276_name1_role2
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const role Real)
(declare-const p1 Real)
(declare-const p2 Real)
(declare-const p3 Real)
(declare-const p4 Real)
(declare-const p5 Real)
(declare-const p6 Real)
(declare-const p7 Real)
; D0
(assert (or (= role 1) (= role 2)))
; D1
(assert (and (or (= p1 1) (= p1 2) (= p1 3) (= p1 4) (= p1 5) (= p1 6) (= p1 7)) (or (= p2 1) (= p2 2) (= p2 3) (= p2 4) (= p2 5) (= p2 6) (= p2 7)) (or (= p3 1) (= p3 2) (= p3 3) (= p3 4) (= p3 5) (= p3 6) (= p3 7)) (or (= p4 1) (= p4 2) (= p4 3) (= p4 4) (= p4 5) (= p4 6) (= p4 7)) (or (= p5 1) (= p5 2) (= p5 3) (= p5 4) (= p5 5) (= p5 6) (= p5 7)) (or (= p6 1) (= p6 2) (= p6 3) (= p6 4) (= p6 5) (= p6 6) (= p6 7)) (or (= p7 1) (= p7 2) (= p7 3) (= p7 4) (= p7 5) (= p7 6) (= p7 7))))
; D2
(assert (and (not (= p1 p2)) (not (= p1 p3)) (not (= p1 p4)) (not (= p1 p5)) (not (= p1 p6)) (not (= p1 p7)) (not (= p2 p3)) (not (= p2 p4)) (not (= p2 p5)) (not (= p2 p6)) (not (= p2 p7)) (not (= p3 p4)) (not (= p3 p5)) (not (= p3 p6)) (not (= p3 p7)) (not (= p4 p5)) (not (= p4 p6)) (not (= p4 p7)) (not (= p5 p6)) (not (= p5 p7)) (not (= p6 p7))))
; L1_1
(assert (or (and (= role 1) (= p1 1)) (and (= role 2) (= 0 1))))
; L1_2
(assert (or (and (= role 1) (= p2 2)) (and (= role 2) (= 0 1))))
; L1_3
(assert (or (and (= role 1) (= p3 3)) (and (= role 2) (= 0 1))))
; L1_4
(assert (or (and (= role 1) (= p4 4)) (and (= role 2) (= 0 1))))
; L1_5
(assert (or (and (= role 1) (or (= p5 5) (= p5 7))) (and (= role 2) (= 0 1))))
; L1_6
(assert (or (and (= role 1) (= p6 6)) (and (= role 2) (= 0 1))))
; L1_7
(assert (or (and (= role 1) (or (= p7 5) (= p7 7))) (and (= role 2) (= 0 1))))
; R
(assert (= role 2))
(check-sat)
(reset)
; eo276_name1_blocked1
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const role Real)
(declare-const p1 Real)
(declare-const p2 Real)
(declare-const p3 Real)
(declare-const p4 Real)
(declare-const p5 Real)
(declare-const p6 Real)
(declare-const p7 Real)
; D0
(assert (or (= role 1) (= role 2)))
; D1
(assert (and (or (= p1 1) (= p1 2) (= p1 3) (= p1 4) (= p1 5) (= p1 6) (= p1 7)) (or (= p2 1) (= p2 2) (= p2 3) (= p2 4) (= p2 5) (= p2 6) (= p2 7)) (or (= p3 1) (= p3 2) (= p3 3) (= p3 4) (= p3 5) (= p3 6) (= p3 7)) (or (= p4 1) (= p4 2) (= p4 3) (= p4 4) (= p4 5) (= p4 6) (= p4 7)) (or (= p5 1) (= p5 2) (= p5 3) (= p5 4) (= p5 5) (= p5 6) (= p5 7)) (or (= p6 1) (= p6 2) (= p6 3) (= p6 4) (= p6 5) (= p6 6) (= p6 7)) (or (= p7 1) (= p7 2) (= p7 3) (= p7 4) (= p7 5) (= p7 6) (= p7 7))))
; D2
(assert (and (not (= p1 p2)) (not (= p1 p3)) (not (= p1 p4)) (not (= p1 p5)) (not (= p1 p6)) (not (= p1 p7)) (not (= p2 p3)) (not (= p2 p4)) (not (= p2 p5)) (not (= p2 p6)) (not (= p2 p7)) (not (= p3 p4)) (not (= p3 p5)) (not (= p3 p6)) (not (= p3 p7)) (not (= p4 p5)) (not (= p4 p6)) (not (= p4 p7)) (not (= p5 p6)) (not (= p5 p7)) (not (= p6 p7))))
; L1_1
(assert (or (and (= role 1) (= p1 1)) (and (= role 2) (= 0 1))))
; L1_2
(assert (or (and (= role 1) (= p2 2)) (and (= role 2) (= 0 1))))
; L1_3
(assert (or (and (= role 1) (= p3 3)) (and (= role 2) (= 0 1))))
; L1_4
(assert (or (and (= role 1) (= p4 4)) (and (= role 2) (= 0 1))))
; L1_5
(assert (or (and (= role 1) (or (= p5 5) (= p5 7))) (and (= role 2) (= 0 1))))
; L1_6
(assert (or (and (= role 1) (= p6 6)) (and (= role 2) (= 0 1))))
; L1_7
(assert (or (and (= role 1) (or (= p7 5) (= p7 7))) (and (= role 2) (= 0 1))))
; B1
(assert (not (and (= role 1) (= p1 1) (= p2 2) (= p3 3) (= p4 4) (= p5 5) (= p6 6) (= p7 7))))
(check-sat)
(get-value (role p1 p2 p3 p4 p5 p6 p7))
(reset)
; eo276_name1_blocked2
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const role Real)
(declare-const p1 Real)
(declare-const p2 Real)
(declare-const p3 Real)
(declare-const p4 Real)
(declare-const p5 Real)
(declare-const p6 Real)
(declare-const p7 Real)
; D0
(assert (or (= role 1) (= role 2)))
; D1
(assert (and (or (= p1 1) (= p1 2) (= p1 3) (= p1 4) (= p1 5) (= p1 6) (= p1 7)) (or (= p2 1) (= p2 2) (= p2 3) (= p2 4) (= p2 5) (= p2 6) (= p2 7)) (or (= p3 1) (= p3 2) (= p3 3) (= p3 4) (= p3 5) (= p3 6) (= p3 7)) (or (= p4 1) (= p4 2) (= p4 3) (= p4 4) (= p4 5) (= p4 6) (= p4 7)) (or (= p5 1) (= p5 2) (= p5 3) (= p5 4) (= p5 5) (= p5 6) (= p5 7)) (or (= p6 1) (= p6 2) (= p6 3) (= p6 4) (= p6 5) (= p6 6) (= p6 7)) (or (= p7 1) (= p7 2) (= p7 3) (= p7 4) (= p7 5) (= p7 6) (= p7 7))))
; D2
(assert (and (not (= p1 p2)) (not (= p1 p3)) (not (= p1 p4)) (not (= p1 p5)) (not (= p1 p6)) (not (= p1 p7)) (not (= p2 p3)) (not (= p2 p4)) (not (= p2 p5)) (not (= p2 p6)) (not (= p2 p7)) (not (= p3 p4)) (not (= p3 p5)) (not (= p3 p6)) (not (= p3 p7)) (not (= p4 p5)) (not (= p4 p6)) (not (= p4 p7)) (not (= p5 p6)) (not (= p5 p7)) (not (= p6 p7))))
; L1_1
(assert (or (and (= role 1) (= p1 1)) (and (= role 2) (= 0 1))))
; L1_2
(assert (or (and (= role 1) (= p2 2)) (and (= role 2) (= 0 1))))
; L1_3
(assert (or (and (= role 1) (= p3 3)) (and (= role 2) (= 0 1))))
; L1_4
(assert (or (and (= role 1) (= p4 4)) (and (= role 2) (= 0 1))))
; L1_5
(assert (or (and (= role 1) (or (= p5 5) (= p5 7))) (and (= role 2) (= 0 1))))
; L1_6
(assert (or (and (= role 1) (= p6 6)) (and (= role 2) (= 0 1))))
; L1_7
(assert (or (and (= role 1) (or (= p7 5) (= p7 7))) (and (= role 2) (= 0 1))))
; B1
(assert (not (and (= role 1) (= p1 1) (= p2 2) (= p3 3) (= p4 4) (= p5 5) (= p6 6) (= p7 7))))
; B2
(assert (not (and (= role 1) (= p1 1) (= p2 2) (= p3 3) (= p4 4) (= p5 7) (= p6 6) (= p7 5))))
(check-sat)
(reset)
; eo276_name1_qty
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const role Real)
(declare-const p1 Real)
(declare-const p2 Real)
(declare-const p3 Real)
(declare-const p4 Real)
(declare-const p5 Real)
(declare-const p6 Real)
(declare-const p7 Real)
; D0
(assert (or (= role 1) (= role 2)))
; D1
(assert (and (or (= p1 1) (= p1 2) (= p1 3) (= p1 4) (= p1 5) (= p1 6) (= p1 7)) (or (= p2 1) (= p2 2) (= p2 3) (= p2 4) (= p2 5) (= p2 6) (= p2 7)) (or (= p3 1) (= p3 2) (= p3 3) (= p3 4) (= p3 5) (= p3 6) (= p3 7)) (or (= p4 1) (= p4 2) (= p4 3) (= p4 4) (= p4 5) (= p4 6) (= p4 7)) (or (= p5 1) (= p5 2) (= p5 3) (= p5 4) (= p5 5) (= p5 6) (= p5 7)) (or (= p6 1) (= p6 2) (= p6 3) (= p6 4) (= p6 5) (= p6 6) (= p6 7)) (or (= p7 1) (= p7 2) (= p7 3) (= p7 4) (= p7 5) (= p7 6) (= p7 7))))
; D2
(assert (and (not (= p1 p2)) (not (= p1 p3)) (not (= p1 p4)) (not (= p1 p5)) (not (= p1 p6)) (not (= p1 p7)) (not (= p2 p3)) (not (= p2 p4)) (not (= p2 p5)) (not (= p2 p6)) (not (= p2 p7)) (not (= p3 p4)) (not (= p3 p5)) (not (= p3 p6)) (not (= p3 p7)) (not (= p4 p5)) (not (= p4 p6)) (not (= p4 p7)) (not (= p5 p6)) (not (= p5 p7)) (not (= p6 p7))))
; L1_1
(assert (or (and (= role 1) (= p1 1)) (and (= role 2) (= 0 1))))
; L1_2
(assert (or (and (= role 1) (= p2 2)) (and (= role 2) (= 0 1))))
; L1_3
(assert (or (and (= role 1) (= p3 3)) (and (= role 2) (= 0 1))))
; L1_4
(assert (or (and (= role 1) (= p4 4)) (and (= role 2) (= 0 1))))
; L1_5
(assert (or (and (= role 1) (or (= p5 5) (= p5 7))) (and (= role 2) (= 0 1))))
; L1_6
(assert (or (and (= role 1) (= p6 6)) (and (= role 2) (= 0 1))))
; L1_7
(assert (or (and (= role 1) (or (= p7 5) (= p7 7))) (and (= role 2) (= 0 1))))
; Q
(assert (and (or (= p1 1) (= p1 2) (= p1 4)) (or (= p2 1) (= p2 2) (= p2 4)) (= p3 3) (or (= p4 1) (= p4 2) (= p4 4)) (or (= p5 5) (= p5 6)) (or (= p6 5) (= p6 6)) (= p7 7)))
(check-sat)
(get-value (role p1 p2 p3 p4 p5 p6 p7))
(reset)
; eo276_name1_qty_miss
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const role Real)
(declare-const p1 Real)
(declare-const p2 Real)
(declare-const p3 Real)
(declare-const p4 Real)
(declare-const p5 Real)
(declare-const p6 Real)
(declare-const p7 Real)
; D0
(assert (or (= role 1) (= role 2)))
; D1
(assert (and (or (= p1 1) (= p1 2) (= p1 3) (= p1 4) (= p1 5) (= p1 6) (= p1 7)) (or (= p2 1) (= p2 2) (= p2 3) (= p2 4) (= p2 5) (= p2 6) (= p2 7)) (or (= p3 1) (= p3 2) (= p3 3) (= p3 4) (= p3 5) (= p3 6) (= p3 7)) (or (= p4 1) (= p4 2) (= p4 3) (= p4 4) (= p4 5) (= p4 6) (= p4 7)) (or (= p5 1) (= p5 2) (= p5 3) (= p5 4) (= p5 5) (= p5 6) (= p5 7)) (or (= p6 1) (= p6 2) (= p6 3) (= p6 4) (= p6 5) (= p6 6) (= p6 7)) (or (= p7 1) (= p7 2) (= p7 3) (= p7 4) (= p7 5) (= p7 6) (= p7 7))))
; D2
(assert (and (not (= p1 p2)) (not (= p1 p3)) (not (= p1 p4)) (not (= p1 p5)) (not (= p1 p6)) (not (= p1 p7)) (not (= p2 p3)) (not (= p2 p4)) (not (= p2 p5)) (not (= p2 p6)) (not (= p2 p7)) (not (= p3 p4)) (not (= p3 p5)) (not (= p3 p6)) (not (= p3 p7)) (not (= p4 p5)) (not (= p4 p6)) (not (= p4 p7)) (not (= p5 p6)) (not (= p5 p7)) (not (= p6 p7))))
; L1_1
(assert (or (and (= role 1) (= p1 1)) (and (= role 2) (= 0 1))))
; L1_2
(assert (or (and (= role 1) (= p2 2)) (and (= role 2) (= 0 1))))
; L1_3
(assert (or (and (= role 1) (= p3 3)) (and (= role 2) (= 0 1))))
; L1_4
(assert (or (and (= role 1) (= p4 4)) (and (= role 2) (= 0 1))))
; L1_5
(assert (or (and (= role 1) (or (= p5 5) (= p5 7))) (and (= role 2) (= 0 1))))
; L1_6
(assert (or (and (= role 1) (= p6 6)) (and (= role 2) (= 0 1))))
; L1_7
(assert (or (and (= role 1) (or (= p7 5) (= p7 7))) (and (= role 2) (= 0 1))))
; Q
(assert (not (and (or (= p1 1) (= p1 2) (= p1 4)) (or (= p2 1) (= p2 2) (= p2 4)) (= p3 3) (or (= p4 1) (= p4 2) (= p4 4)) (or (= p5 5) (= p5 6)) (or (= p6 5) (= p6 6)) (= p7 7))))
(check-sat)
(get-value (role p1 p2 p3 p4 p5 p6 p7))
(reset)
; eo276_name1_ordered
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const role Real)
(declare-const p1 Real)
(declare-const p2 Real)
(declare-const p3 Real)
(declare-const p4 Real)
(declare-const p5 Real)
(declare-const p6 Real)
(declare-const p7 Real)
; D0
(assert (or (= role 1) (= role 2)))
; D1
(assert (and (or (= p1 1) (= p1 2) (= p1 3) (= p1 4) (= p1 5) (= p1 6) (= p1 7)) (or (= p2 1) (= p2 2) (= p2 3) (= p2 4) (= p2 5) (= p2 6) (= p2 7)) (or (= p3 1) (= p3 2) (= p3 3) (= p3 4) (= p3 5) (= p3 6) (= p3 7)) (or (= p4 1) (= p4 2) (= p4 3) (= p4 4) (= p4 5) (= p4 6) (= p4 7)) (or (= p5 1) (= p5 2) (= p5 3) (= p5 4) (= p5 5) (= p5 6) (= p5 7)) (or (= p6 1) (= p6 2) (= p6 3) (= p6 4) (= p6 5) (= p6 6) (= p6 7)) (or (= p7 1) (= p7 2) (= p7 3) (= p7 4) (= p7 5) (= p7 6) (= p7 7))))
; D2
(assert (and (not (= p1 p2)) (not (= p1 p3)) (not (= p1 p4)) (not (= p1 p5)) (not (= p1 p6)) (not (= p1 p7)) (not (= p2 p3)) (not (= p2 p4)) (not (= p2 p5)) (not (= p2 p6)) (not (= p2 p7)) (not (= p3 p4)) (not (= p3 p5)) (not (= p3 p6)) (not (= p3 p7)) (not (= p4 p5)) (not (= p4 p6)) (not (= p4 p7)) (not (= p5 p6)) (not (= p5 p7)) (not (= p6 p7))))
; L1_1
(assert (or (and (= role 1) (= p1 1)) (and (= role 2) (= 0 1))))
; L1_2
(assert (or (and (= role 1) (= p2 2)) (and (= role 2) (= 0 1))))
; L1_3
(assert (or (and (= role 1) (= p3 3)) (and (= role 2) (= 0 1))))
; L1_4
(assert (or (and (= role 1) (= p4 4)) (and (= role 2) (= 0 1))))
; L1_5
(assert (or (and (= role 1) (or (= p5 5) (= p5 7))) (and (= role 2) (= 0 1))))
; L1_6
(assert (or (and (= role 1) (= p6 6)) (and (= role 2) (= 0 1))))
; L1_7
(assert (or (and (= role 1) (or (= p7 5) (= p7 7))) (and (= role 2) (= 0 1))))
; O
(assert (and (= p1 1) (= p2 2) (= p3 3) (= p4 4) (= p5 5) (= p6 6) (= p7 7)))
(check-sat)
(get-value (role p1 p2 p3 p4 p5 p6 p7))
(reset)
; eo276_name1_reordered
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const role Real)
(declare-const p1 Real)
(declare-const p2 Real)
(declare-const p3 Real)
(declare-const p4 Real)
(declare-const p5 Real)
(declare-const p6 Real)
(declare-const p7 Real)
; D0
(assert (or (= role 1) (= role 2)))
; D1
(assert (and (or (= p1 1) (= p1 2) (= p1 3) (= p1 4) (= p1 5) (= p1 6) (= p1 7)) (or (= p2 1) (= p2 2) (= p2 3) (= p2 4) (= p2 5) (= p2 6) (= p2 7)) (or (= p3 1) (= p3 2) (= p3 3) (= p3 4) (= p3 5) (= p3 6) (= p3 7)) (or (= p4 1) (= p4 2) (= p4 3) (= p4 4) (= p4 5) (= p4 6) (= p4 7)) (or (= p5 1) (= p5 2) (= p5 3) (= p5 4) (= p5 5) (= p5 6) (= p5 7)) (or (= p6 1) (= p6 2) (= p6 3) (= p6 4) (= p6 5) (= p6 6) (= p6 7)) (or (= p7 1) (= p7 2) (= p7 3) (= p7 4) (= p7 5) (= p7 6) (= p7 7))))
; D2
(assert (and (not (= p1 p2)) (not (= p1 p3)) (not (= p1 p4)) (not (= p1 p5)) (not (= p1 p6)) (not (= p1 p7)) (not (= p2 p3)) (not (= p2 p4)) (not (= p2 p5)) (not (= p2 p6)) (not (= p2 p7)) (not (= p3 p4)) (not (= p3 p5)) (not (= p3 p6)) (not (= p3 p7)) (not (= p4 p5)) (not (= p4 p6)) (not (= p4 p7)) (not (= p5 p6)) (not (= p5 p7)) (not (= p6 p7))))
; L1_1
(assert (or (and (= role 1) (= p1 1)) (and (= role 2) (= 0 1))))
; L1_2
(assert (or (and (= role 1) (= p2 2)) (and (= role 2) (= 0 1))))
; L1_3
(assert (or (and (= role 1) (= p3 3)) (and (= role 2) (= 0 1))))
; L1_4
(assert (or (and (= role 1) (= p4 4)) (and (= role 2) (= 0 1))))
; L1_5
(assert (or (and (= role 1) (or (= p5 5) (= p5 7))) (and (= role 2) (= 0 1))))
; L1_6
(assert (or (and (= role 1) (= p6 6)) (and (= role 2) (= 0 1))))
; L1_7
(assert (or (and (= role 1) (or (= p7 5) (= p7 7))) (and (= role 2) (= 0 1))))
; O
(assert (not (and (= p1 1) (= p2 2) (= p3 3) (= p4 4) (= p5 5) (= p6 6) (= p7 7))))
(check-sat)
(get-value (role p1 p2 p3 p4 p5 p6 p7))
(reset)
; time_base
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const edit5 Real)
(declare-const edit6 Real)
(declare-const copy Real)
; T0
(assert (and (or (= edit5 1) (= edit5 2) (= edit5 3)) (or (= edit6 1) (= edit6 2) (= edit6 3)) (or (= copy 1) (= copy 2) (= copy 3))))
; T1
(assert (and (not (= edit5 edit6)) (not (= edit5 copy)) (not (= edit6 copy))))
(check-sat)
(get-value (edit5 edit6 copy))
(reset)
; time_S
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const edit5 Real)
(declare-const edit6 Real)
(declare-const copy Real)
; T0
(assert (and (or (= edit5 1) (= edit5 2) (= edit5 3)) (or (= edit6 1) (= edit6 2) (= edit6 3)) (or (= copy 1) (= copy 2) (= copy 3))))
; T1
(assert (and (not (= edit5 edit6)) (not (= edit5 copy)) (not (= edit6 copy))))
; S
(assert (< copy edit5))
(check-sat)
(get-value (edit5 edit6 copy))
(reset)
; time_V
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const edit5 Real)
(declare-const edit6 Real)
(declare-const copy Real)
; T0
(assert (and (or (= edit5 1) (= edit5 2) (= edit5 3)) (or (= edit6 1) (= edit6 2) (= edit6 3)) (or (= copy 1) (= copy 2) (= copy 3))))
; T1
(assert (and (not (= edit5 edit6)) (not (= edit5 copy)) (not (= edit6 copy))))
; V
(assert (< edit6 copy))
(check-sat)
(get-value (edit5 edit6 copy))
(reset)
; time_S_V
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const edit5 Real)
(declare-const edit6 Real)
(declare-const copy Real)
; T0
(assert (and (or (= edit5 1) (= edit5 2) (= edit5 3)) (or (= edit6 1) (= edit6 2) (= edit6 3)) (or (= copy 1) (= copy 2) (= copy 3))))
; T1
(assert (and (not (= edit5 edit6)) (not (= edit5 copy)) (not (= edit6 copy))))
; S
(assert (< copy edit5))
; V
(assert (< edit6 copy))
(check-sat)
(get-value (edit5 edit6 copy))
(reset)
; time_S_V_up
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const edit5 Real)
(declare-const edit6 Real)
(declare-const copy Real)
; T0
(assert (and (or (= edit5 1) (= edit5 2) (= edit5 3)) (or (= edit6 1) (= edit6 2) (= edit6 3)) (or (= copy 1) (= copy 2) (= copy 3))))
; T1
(assert (and (not (= edit5 edit6)) (not (= edit5 copy)) (not (= edit6 copy))))
; S
(assert (< copy edit5))
; V
(assert (< edit6 copy))
; up
(assert (< edit6 edit5))
(check-sat)
(get-value (edit5 edit6 copy))
(reset)
; time_S_V_down
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const edit5 Real)
(declare-const edit6 Real)
(declare-const copy Real)
; T0
(assert (and (or (= edit5 1) (= edit5 2) (= edit5 3)) (or (= edit6 1) (= edit6 2) (= edit6 3)) (or (= copy 1) (= copy 2) (= copy 3))))
; T1
(assert (and (not (= edit5 edit6)) (not (= edit5 copy)) (not (= edit6 copy))))
; S
(assert (< copy edit5))
; V
(assert (< edit6 copy))
; down
(assert (< edit5 edit6))
(check-sat)
(reset)
; time_S_V_late
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const edit5 Real)
(declare-const edit6 Real)
(declare-const copy Real)
; T0
(assert (and (or (= edit5 1) (= edit5 2) (= edit5 3)) (or (= edit6 1) (= edit6 2) (= edit6 3)) (or (= copy 1) (= copy 2) (= copy 3))))
; T1
(assert (and (not (= edit5 edit6)) (not (= edit5 copy)) (not (= edit6 copy))))
; S
(assert (< copy edit5))
; V
(assert (< edit6 copy))
; late
(assert (and (< edit5 copy) (< edit6 copy)))
(check-sat)
(reset)
; time_S_V_early
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const edit5 Real)
(declare-const edit6 Real)
(declare-const copy Real)
; T0
(assert (and (or (= edit5 1) (= edit5 2) (= edit5 3)) (or (= edit6 1) (= edit6 2) (= edit6 3)) (or (= copy 1) (= copy 2) (= copy 3))))
; T1
(assert (and (not (= edit5 edit6)) (not (= edit5 copy)) (not (= edit6 copy))))
; S
(assert (< copy edit5))
; V
(assert (< edit6 copy))
; early
(assert (and (< copy edit5) (< copy edit6)))
(check-sat)
(reset)
; time_S_early
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const edit5 Real)
(declare-const edit6 Real)
(declare-const copy Real)
; T0
(assert (and (or (= edit5 1) (= edit5 2) (= edit5 3)) (or (= edit6 1) (= edit6 2) (= edit6 3)) (or (= copy 1) (= copy 2) (= copy 3))))
; T1
(assert (and (not (= edit5 edit6)) (not (= edit5 copy)) (not (= edit6 copy))))
; S
(assert (< copy edit5))
; early
(assert (and (< copy edit5) (< copy edit6)))
(check-sat)
(get-value (edit5 edit6 copy))
(reset)
; time_V_late
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const edit5 Real)
(declare-const edit6 Real)
(declare-const copy Real)
; T0
(assert (and (or (= edit5 1) (= edit5 2) (= edit5 3)) (or (= edit6 1) (= edit6 2) (= edit6 3)) (or (= copy 1) (= copy 2) (= copy 3))))
; T1
(assert (and (not (= edit5 edit6)) (not (= edit5 copy)) (not (= edit6 copy))))
; V
(assert (< edit6 copy))
; late
(assert (and (< edit5 copy) (< edit6 copy)))
(check-sat)
(get-value (edit5 edit6 copy))
(reset)
; time_S_down
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const edit5 Real)
(declare-const edit6 Real)
(declare-const copy Real)
; T0
(assert (and (or (= edit5 1) (= edit5 2) (= edit5 3)) (or (= edit6 1) (= edit6 2) (= edit6 3)) (or (= copy 1) (= copy 2) (= copy 3))))
; T1
(assert (and (not (= edit5 edit6)) (not (= edit5 copy)) (not (= edit6 copy))))
; S
(assert (< copy edit5))
; down
(assert (< edit5 edit6))
(check-sat)
(get-value (edit5 edit6 copy))
(reset)
; time_V_down
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const edit5 Real)
(declare-const edit6 Real)
(declare-const copy Real)
; T0
(assert (and (or (= edit5 1) (= edit5 2) (= edit5 3)) (or (= edit6 1) (= edit6 2) (= edit6 3)) (or (= copy 1) (= copy 2) (= copy 3))))
; T1
(assert (and (not (= edit5 edit6)) (not (= edit5 copy)) (not (= edit6 copy))))
; V
(assert (< edit6 copy))
; down
(assert (< edit5 edit6))
(check-sat)
(get-value (edit5 edit6 copy))
(reset)
