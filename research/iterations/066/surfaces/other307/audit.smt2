; front_matrix_base
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const x Real)
(declare-const y Real)
(declare-const z Real)
(declare-const w Real)
; W1021_in
(assert (= x 1))
; W1021_out
(assert (= y 107))
; W3020_in
(assert (= z 1))
; W3020_out
(assert (= w 15))
(check-sat)
(get-value (x y z w))
(reset)
; front_matrix_function
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const x Real)
(declare-const y Real)
(declare-const z Real)
(declare-const w Real)
; W1021_in
(assert (= x 1))
; W1021_out
(assert (= y 107))
; W3020_in
(assert (= z 1))
; W3020_out
(assert (= w 15))
; one_to_one_way
(assert (=> (= x z) (= y w)))
(check-sat)
(reset)
; front_matrix_violation
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const x Real)
(declare-const y Real)
(declare-const z Real)
(declare-const w Real)
; W1021_in
(assert (= x 1))
; W1021_out
(assert (= y 107))
; W3020_in
(assert (= z 1))
; W3020_out
(assert (= w 15))
; counter
(assert (not (=> (= x z) (= y w))))
(check-sat)
(get-value (x y z w))
(reset)
; matrix_front_base
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const x Real)
(declare-const y Real)
(declare-const z Real)
(declare-const w Real)
; W3016_in
(assert (= x 112))
; W3016_out
(assert (= y 2))
; W3017_in
(assert (= z 112))
; W3017_out
(assert (= w 3))
(check-sat)
(get-value (x y z w))
(reset)
; matrix_front_function
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const x Real)
(declare-const y Real)
(declare-const z Real)
(declare-const w Real)
; W3016_in
(assert (= x 112))
; W3016_out
(assert (= y 2))
; W3017_in
(assert (= z 112))
; W3017_out
(assert (= w 3))
; one_to_one_way
(assert (=> (= x z) (= y w)))
(check-sat)
(reset)
; matrix_front_violation
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const x Real)
(declare-const y Real)
(declare-const z Real)
(declare-const w Real)
; W3016_in
(assert (= x 112))
; W3016_out
(assert (= y 2))
; W3017_in
(assert (= z 112))
; W3017_out
(assert (= w 3))
; counter
(assert (not (=> (= x z) (= y w))))
(check-sat)
(get-value (x y z w))
(reset)
; back_matrix_base
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const x Real)
(declare-const y Real)
(declare-const z Real)
(declare-const w Real)
; W3020_in
(assert (= x 1))
; W3020_out
(assert (= y 15))
; W3016_in
(assert (= z 1))
; W3016_out
(assert (= w 112))
(check-sat)
(get-value (x y z w))
(reset)
; back_matrix_function
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const x Real)
(declare-const y Real)
(declare-const z Real)
(declare-const w Real)
; W3020_in
(assert (= x 1))
; W3020_out
(assert (= y 15))
; W3016_in
(assert (= z 1))
; W3016_out
(assert (= w 112))
; one_to_one_way
(assert (=> (= x z) (= y w)))
(check-sat)
(reset)
; back_matrix_violation
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const x Real)
(declare-const y Real)
(declare-const z Real)
(declare-const w Real)
; W3020_in
(assert (= x 1))
; W3020_out
(assert (= y 15))
; W3016_in
(assert (= z 1))
; W3016_out
(assert (= w 112))
; counter
(assert (not (=> (= x z) (= y w))))
(check-sat)
(get-value (x y z w))
(reset)
; matrix_order_base
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const x Real)
(declare-const y Real)
(declare-const z Real)
(declare-const w Real)
; W3016_in
(assert (= x 112))
; W3016_out
(assert (= y 1))
; W3017_in
(assert (= z 112))
; W3017_out
(assert (= w 2))
(check-sat)
(get-value (x y z w))
(reset)
; matrix_order_function
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const x Real)
(declare-const y Real)
(declare-const z Real)
(declare-const w Real)
; W3016_in
(assert (= x 112))
; W3016_out
(assert (= y 1))
; W3017_in
(assert (= z 112))
; W3017_out
(assert (= w 2))
; one_to_one_way
(assert (=> (= x z) (= y w)))
(check-sat)
(reset)
; matrix_order_violation
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const x Real)
(declare-const y Real)
(declare-const z Real)
(declare-const w Real)
; W3016_in
(assert (= x 112))
; W3016_out
(assert (= y 1))
; W3017_in
(assert (= z 112))
; W3017_out
(assert (= w 2))
; counter
(assert (not (=> (= x z) (= y w))))
(check-sat)
(get-value (x y z w))
(reset)
; back_count_base
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const x Real)
(declare-const y Real)
(declare-const z Real)
(declare-const w Real)
; W3020_in
(assert (= x 1))
; W3020_out
(assert (= y 1))
; W3016_in
(assert (= z 1))
; W3016_out
(assert (= w 2))
(check-sat)
(get-value (x y z w))
(reset)
; back_count_function
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const x Real)
(declare-const y Real)
(declare-const z Real)
(declare-const w Real)
; W3020_in
(assert (= x 1))
; W3020_out
(assert (= y 1))
; W3016_in
(assert (= z 1))
; W3016_out
(assert (= w 2))
; one_to_one_way
(assert (=> (= x z) (= y w)))
(check-sat)
(reset)
; back_count_violation
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const x Real)
(declare-const y Real)
(declare-const z Real)
(declare-const w Real)
; W3020_in
(assert (= x 1))
; W3020_out
(assert (= y 1))
; W3016_in
(assert (= z 1))
; W3016_out
(assert (= w 2))
; counter
(assert (not (=> (= x z) (= y w))))
(check-sat)
(get-value (x y z w))
(reset)
; matrix_count_base
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const x Real)
(declare-const y Real)
(declare-const z Real)
(declare-const w Real)
; W3016_in
(assert (= x 112))
; W3016_out
(assert (= y 2))
; W3017_in
(assert (= z 112))
; W3017_out
(assert (= w 1))
(check-sat)
(get-value (x y z w))
(reset)
; matrix_count_function
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const x Real)
(declare-const y Real)
(declare-const z Real)
(declare-const w Real)
; W3016_in
(assert (= x 112))
; W3016_out
(assert (= y 2))
; W3017_in
(assert (= z 112))
; W3017_out
(assert (= w 1))
; one_to_one_way
(assert (=> (= x z) (= y w)))
(check-sat)
(reset)
; matrix_count_violation
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const x Real)
(declare-const y Real)
(declare-const z Real)
(declare-const w Real)
; W3016_in
(assert (= x 112))
; W3016_out
(assert (= y 2))
; W3017_in
(assert (= z 112))
; W3017_out
(assert (= w 1))
; counter
(assert (not (=> (= x z) (= y w))))
(check-sat)
(get-value (x y z w))
(reset)
; matrix_count_table_base
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const x Real)
(declare-const y Real)
(declare-const z Real)
(declare-const w Real)
; W3016_in
(assert (= x 112))
; W3016_out
(assert (= y 2))
; W3017_tbl_in
(assert (= z 112))
; W3017_tbl_out
(assert (= w 4))
(check-sat)
(get-value (x y z w))
(reset)
; matrix_count_table_function
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const x Real)
(declare-const y Real)
(declare-const z Real)
(declare-const w Real)
; W3016_in
(assert (= x 112))
; W3016_out
(assert (= y 2))
; W3017_tbl_in
(assert (= z 112))
; W3017_tbl_out
(assert (= w 4))
; one_to_one_way
(assert (=> (= x z) (= y w)))
(check-sat)
(reset)
; matrix_count_table_violation
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const x Real)
(declare-const y Real)
(declare-const z Real)
(declare-const w Real)
; W3016_in
(assert (= x 112))
; W3016_out
(assert (= y 2))
; W3017_tbl_in
(assert (= z 112))
; W3017_tbl_out
(assert (= w 4))
; counter
(assert (not (=> (= x z) (= y w))))
(check-sat)
(get-value (x y z w))
(reset)
; matrix_count_levi_base
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const x Real)
(declare-const y Real)
(declare-const z Real)
(declare-const w Real)
; W3016_in
(assert (= x 112))
; W3016_out
(assert (= y 2))
; W3017_levi_in
(assert (= z 112))
; W3017_levi_out
(assert (= w 5))
(check-sat)
(get-value (x y z w))
(reset)
; matrix_count_levi_function
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const x Real)
(declare-const y Real)
(declare-const z Real)
(declare-const w Real)
; W3016_in
(assert (= x 112))
; W3016_out
(assert (= y 2))
; W3017_levi_in
(assert (= z 112))
; W3017_levi_out
(assert (= w 5))
; one_to_one_way
(assert (=> (= x z) (= y w)))
(check-sat)
(reset)
; matrix_count_levi_violation
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const x Real)
(declare-const y Real)
(declare-const z Real)
(declare-const w Real)
; W3016_in
(assert (= x 112))
; W3016_out
(assert (= y 2))
; W3017_levi_in
(assert (= z 112))
; W3017_levi_out
(assert (= w 5))
; counter
(assert (not (=> (= x z) (= y w))))
(check-sat)
(get-value (x y z w))
(reset)
; front_back_base
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const x Real)
(declare-const y Real)
(declare-const z Real)
(declare-const w Real)
; W1021_in
(assert (= x 1))
; W1021_out
(assert (= y 3))
; W3020_in
(assert (= z 1))
; W3020_out
(assert (= w 1))
(check-sat)
(get-value (x y z w))
(reset)
; front_back_function
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const x Real)
(declare-const y Real)
(declare-const z Real)
(declare-const w Real)
; W1021_in
(assert (= x 1))
; W1021_out
(assert (= y 3))
; W3020_in
(assert (= z 1))
; W3020_out
(assert (= w 1))
; one_to_one_way
(assert (=> (= x z) (= y w)))
(check-sat)
(reset)
; front_back_violation
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const x Real)
(declare-const y Real)
(declare-const z Real)
(declare-const w Real)
; W1021_in
(assert (= x 1))
; W1021_out
(assert (= y 3))
; W3020_in
(assert (= z 1))
; W3020_out
(assert (= w 1))
; counter
(assert (not (=> (= x z) (= y w))))
(check-sat)
(get-value (x y z w))
(reset)
; owners
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const m1 Real)
(declare-const m2 Real)
(declare-const owner1 Real)
(declare-const owner2 Real)
; W1021
(assert (= m1 107))
; W3020
(assert (= m2 15))
; people
(assert (and (= owner1 1) (or (= owner2 1) (= owner2 2))))
(check-sat)
(get-value (m1 m2 owner1 owner2))
(reset)
; same_owner
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const m1 Real)
(declare-const m2 Real)
(declare-const owner1 Real)
(declare-const owner2 Real)
; W1021
(assert (= m1 107))
; W3020
(assert (= m2 15))
; people
(assert (and (= owner1 1) (or (= owner2 1) (= owner2 2))))
; same_person
(assert (= owner1 owner2))
(check-sat)
(get-value (m1 m2 owner1 owner2))
(reset)
; different_owner
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const m1 Real)
(declare-const m2 Real)
(declare-const owner1 Real)
(declare-const owner2 Real)
; W1021
(assert (= m1 107))
; W3020
(assert (= m2 15))
; people
(assert (and (= owner1 1) (or (= owner2 1) (= owner2 2))))
; other_person
(assert (not (= owner1 owner2)))
(check-sat)
(get-value (m1 m2 owner1 owner2))
(reset)
; one_seal_owner
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const m1 Real)
(declare-const m2 Real)
(declare-const owner1 Real)
(declare-const owner2 Real)
; W1021
(assert (= m1 107))
; W3020
(assert (= m2 15))
; people
(assert (and (= owner1 1) (or (= owner2 1) (= owner2 2))))
; same_person
(assert (= owner1 owner2))
; one_matrix_each
(assert (=> (= owner1 owner2) (= m1 m2)))
(check-sat)
(reset)
; zakros
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const stamps Real)
(declare-const rows Real)
(declare-const copies Real)
(declare-const reads_two Real)
(declare-const erase73 Real)
; Perna_stamps
(assert (= stamps 2))
; GORILA_lines
(assert (= rows 2))
; layout
(assert (= copies 1))
; editorial_alternatives
(assert (or (= reads_two 0) (= reads_two 1)))
; parses
(assert (= erase73 (- 1 reads_two)))
(check-sat)
(get-value (stamps rows copies reads_two erase73))
(reset)
; zakros_copy_each_line
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const stamps Real)
(declare-const rows Real)
(declare-const copies Real)
(declare-const reads_two Real)
(declare-const erase73 Real)
; Perna_stamps
(assert (= stamps 2))
; GORILA_lines
(assert (= rows 2))
; layout
(assert (= copies 1))
; editorial_alternatives
(assert (or (= reads_two 0) (= reads_two 1)))
; parses
(assert (= erase73 (- 1 reads_two)))
; copy_each_line
(assert (= copies rows))
(check-sat)
(reset)
; zakros_copy_each_stamp
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const stamps Real)
(declare-const rows Real)
(declare-const copies Real)
(declare-const reads_two Real)
(declare-const erase73 Real)
; Perna_stamps
(assert (= stamps 2))
; GORILA_lines
(assert (= rows 2))
; layout
(assert (= copies 1))
; editorial_alternatives
(assert (or (= reads_two 0) (= reads_two 1)))
; parses
(assert (= erase73 (- 1 reads_two)))
; copy_each_stamp
(assert (= copies stamps))
(check-sat)
(reset)
; zakros_one_posting
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const stamps Real)
(declare-const rows Real)
(declare-const copies Real)
(declare-const reads_two Real)
(declare-const erase73 Real)
; Perna_stamps
(assert (= stamps 2))
; GORILA_lines
(assert (= rows 2))
; layout
(assert (= copies 1))
; editorial_alternatives
(assert (or (= reads_two 0) (= reads_two 1)))
; parses
(assert (= erase73 (- 1 reads_two)))
; one_posting
(assert (not (= copies stamps)))
(check-sat)
(get-value (stamps rows copies reads_two erase73))
(reset)
; zakros_two_strokes
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const stamps Real)
(declare-const rows Real)
(declare-const copies Real)
(declare-const reads_two Real)
(declare-const erase73 Real)
; Perna_stamps
(assert (= stamps 2))
; GORILA_lines
(assert (= rows 2))
; layout
(assert (= copies 1))
; editorial_alternatives
(assert (or (= reads_two 0) (= reads_two 1)))
; parses
(assert (= erase73 (- 1 reads_two)))
; two_strokes
(assert (= reads_two 1))
(check-sat)
(get-value (stamps rows copies reads_two erase73))
(reset)
; zakros_erasure
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const stamps Real)
(declare-const rows Real)
(declare-const copies Real)
(declare-const reads_two Real)
(declare-const erase73 Real)
; Perna_stamps
(assert (= stamps 2))
; GORILA_lines
(assert (= rows 2))
; layout
(assert (= copies 1))
; editorial_alternatives
(assert (or (= reads_two 0) (= reads_two 1)))
; parses
(assert (= erase73 (- 1 reads_two)))
; erasure
(assert (= erase73 1))
(check-sat)
(get-value (stamps rows copies reads_two erase73))
(reset)
; kn32_117_za32_single_attain
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const u Real)
(declare-const e Real)
; error
(assert (and (>= e 0) (<= e 1)))
; positive
(assert (> u 0))
; KN27_low
(assert (>= (* 117 u) (* 32 (- 1 e))))
; KN27_high
(assert (<= (* 117 u) (* 32 (+ 1 e))))
; ZA3_low
(assert (>= (* 32 u) (* 556 (- 1 e))))
; ZA3_high
(assert (<= (* 32 u) (* 556 (+ 1 e))))
; test
(assert (= e (/ 16007 16519)))
(check-sat)
(get-value (u e))
(reset)
; kn32_117_za32_single_better
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const u Real)
(declare-const e Real)
; error
(assert (and (>= e 0) (<= e 1)))
; positive
(assert (> u 0))
; KN27_low
(assert (>= (* 117 u) (* 32 (- 1 e))))
; KN27_high
(assert (<= (* 117 u) (* 32 (+ 1 e))))
; ZA3_low
(assert (>= (* 32 u) (* 556 (- 1 e))))
; ZA3_high
(assert (<= (* 32 u) (* 556 (+ 1 e))))
; test
(assert (< e (/ 16007 16519)))
(check-sat)
(reset)
; kn32_117_za32_single_exact
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const u Real)
(declare-const e Real)
; error
(assert (and (>= e 0) (<= e 1)))
; positive
(assert (> u 0))
; KN27_low
(assert (>= (* 117 u) (* 32 (- 1 e))))
; KN27_high
(assert (<= (* 117 u) (* 32 (+ 1 e))))
; ZA3_low
(assert (>= (* 32 u) (* 556 (- 1 e))))
; ZA3_high
(assert (<= (* 32 u) (* 556 (+ 1 e))))
; test
(assert (= e 0))
(check-sat)
(reset)
; kn32_117_za32_single_block
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const u Real)
(declare-const e Real)
; error
(assert (and (>= e 0) (<= e 1)))
; positive
(assert (> u 0))
; KN27_low
(assert (>= (* 117 u) (* 32 (- 1 e))))
; KN27_high
(assert (<= (* 117 u) (* 32 (+ 1 e))))
; ZA3_low
(assert (>= (* 32 u) (* 556 (- 1 e))))
; ZA3_high
(assert (<= (* 32 u) (* 556 (+ 1 e))))
; test
(assert (and (= e (/ 16007 16519)) (not (= u (/ 8896 16519)))))
(check-sat)
(reset)
; kn32_117_za32_m64_n0_attain
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const u Real)
(declare-const e Real)
; error
(assert (and (>= e 0) (<= e 1)))
; positive
(assert (> u 0))
; KN27_low
(assert (>= (* 117 u) (* 32 (- 1 e))))
; KN27_high
(assert (<= (* 117 u) (* 32 (+ 1 e))))
; ZA3_low
(assert (>= (* 2048 u) (* 556 (- 1 e))))
; ZA3_high
(assert (<= (* 2048 u) (* 556 (+ 1 e))))
; test
(assert (= e (/ 121 32647)))
(check-sat)
(get-value (u e))
(reset)
; kn32_117_za32_m64_n0_better
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const u Real)
(declare-const e Real)
; error
(assert (and (>= e 0) (<= e 1)))
; positive
(assert (> u 0))
; KN27_low
(assert (>= (* 117 u) (* 32 (- 1 e))))
; KN27_high
(assert (<= (* 117 u) (* 32 (+ 1 e))))
; ZA3_low
(assert (>= (* 2048 u) (* 556 (- 1 e))))
; ZA3_high
(assert (<= (* 2048 u) (* 556 (+ 1 e))))
; test
(assert (< e (/ 121 32647)))
(check-sat)
(reset)
; kn32_117_za32_m64_n0_exact
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const u Real)
(declare-const e Real)
; error
(assert (and (>= e 0) (<= e 1)))
; positive
(assert (> u 0))
; KN27_low
(assert (>= (* 117 u) (* 32 (- 1 e))))
; KN27_high
(assert (<= (* 117 u) (* 32 (+ 1 e))))
; ZA3_low
(assert (>= (* 2048 u) (* 556 (- 1 e))))
; ZA3_high
(assert (<= (* 2048 u) (* 556 (+ 1 e))))
; test
(assert (= e 0))
(check-sat)
(reset)
; kn32_117_za32_m64_n0_block
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const u Real)
(declare-const e Real)
; error
(assert (and (>= e 0) (<= e 1)))
; positive
(assert (> u 0))
; KN27_low
(assert (>= (* 117 u) (* 32 (- 1 e))))
; KN27_high
(assert (<= (* 117 u) (* 32 (+ 1 e))))
; ZA3_low
(assert (>= (* 2048 u) (* 556 (- 1 e))))
; ZA3_high
(assert (<= (* 2048 u) (* 556 (+ 1 e))))
; test
(assert (and (= e (/ 121 32647)) (not (= u (/ 8896 32647)))))
(check-sat)
(reset)
; kn32_117_za32_m63_n0_attain
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const u Real)
(declare-const e Real)
; error
(assert (and (>= e 0) (<= e 1)))
; positive
(assert (> u 0))
; KN27_low
(assert (>= (* 117 u) (* 32 (- 1 e))))
; KN27_high
(assert (<= (* 117 u) (* 32 (+ 1 e))))
; ZA3_low
(assert (>= (* 2016 u) (* 556 (- 1 e))))
; ZA3_high
(assert (<= (* 2016 u) (* 556 (+ 1 e))))
; test
(assert (= e (/ 15 3599)))
(check-sat)
(get-value (u e))
(reset)
; kn32_117_za32_m63_n0_better
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const u Real)
(declare-const e Real)
; error
(assert (and (>= e 0) (<= e 1)))
; positive
(assert (> u 0))
; KN27_low
(assert (>= (* 117 u) (* 32 (- 1 e))))
; KN27_high
(assert (<= (* 117 u) (* 32 (+ 1 e))))
; ZA3_low
(assert (>= (* 2016 u) (* 556 (- 1 e))))
; ZA3_high
(assert (<= (* 2016 u) (* 556 (+ 1 e))))
; test
(assert (< e (/ 15 3599)))
(check-sat)
(reset)
; kn32_117_za32_m63_n0_exact
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const u Real)
(declare-const e Real)
; error
(assert (and (>= e 0) (<= e 1)))
; positive
(assert (> u 0))
; KN27_low
(assert (>= (* 117 u) (* 32 (- 1 e))))
; KN27_high
(assert (<= (* 117 u) (* 32 (+ 1 e))))
; ZA3_low
(assert (>= (* 2016 u) (* 556 (- 1 e))))
; ZA3_high
(assert (<= (* 2016 u) (* 556 (+ 1 e))))
; test
(assert (= e 0))
(check-sat)
(reset)
; kn32_117_za32_m63_n0_block
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const u Real)
(declare-const e Real)
; error
(assert (and (>= e 0) (<= e 1)))
; positive
(assert (> u 0))
; KN27_low
(assert (>= (* 117 u) (* 32 (- 1 e))))
; KN27_high
(assert (<= (* 117 u) (* 32 (+ 1 e))))
; ZA3_low
(assert (>= (* 2016 u) (* 556 (- 1 e))))
; ZA3_high
(assert (<= (* 2016 u) (* 556 (+ 1 e))))
; test
(assert (and (= e (/ 15 3599)) (not (= u (/ 8896 32391)))))
(check-sat)
(reset)
; kn32_117_za32_m60_n0_attain
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const u Real)
(declare-const e Real)
; error
(assert (and (>= e 0) (<= e 1)))
; positive
(assert (> u 0))
; KN27_low
(assert (>= (* 117 u) (* 32 (- 1 e))))
; KN27_high
(assert (<= (* 117 u) (* 32 (+ 1 e))))
; ZA3_low
(assert (>= (* 1920 u) (* 556 (- 1 e))))
; ZA3_high
(assert (<= (* 1920 u) (* 556 (+ 1 e))))
; test
(assert (= e (/ 301 10541)))
(check-sat)
(get-value (u e))
(reset)
; kn32_117_za32_m60_n0_better
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const u Real)
(declare-const e Real)
; error
(assert (and (>= e 0) (<= e 1)))
; positive
(assert (> u 0))
; KN27_low
(assert (>= (* 117 u) (* 32 (- 1 e))))
; KN27_high
(assert (<= (* 117 u) (* 32 (+ 1 e))))
; ZA3_low
(assert (>= (* 1920 u) (* 556 (- 1 e))))
; ZA3_high
(assert (<= (* 1920 u) (* 556 (+ 1 e))))
; test
(assert (< e (/ 301 10541)))
(check-sat)
(reset)
; kn32_117_za32_m60_n0_exact
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const u Real)
(declare-const e Real)
; error
(assert (and (>= e 0) (<= e 1)))
; positive
(assert (> u 0))
; KN27_low
(assert (>= (* 117 u) (* 32 (- 1 e))))
; KN27_high
(assert (<= (* 117 u) (* 32 (+ 1 e))))
; ZA3_low
(assert (>= (* 1920 u) (* 556 (- 1 e))))
; ZA3_high
(assert (<= (* 1920 u) (* 556 (+ 1 e))))
; test
(assert (= e 0))
(check-sat)
(reset)
; kn32_117_za32_m60_n0_block
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const u Real)
(declare-const e Real)
; error
(assert (and (>= e 0) (<= e 1)))
; positive
(assert (> u 0))
; KN27_low
(assert (>= (* 117 u) (* 32 (- 1 e))))
; KN27_high
(assert (<= (* 117 u) (* 32 (+ 1 e))))
; ZA3_low
(assert (>= (* 1920 u) (* 556 (- 1 e))))
; ZA3_high
(assert (<= (* 1920 u) (* 556 (+ 1 e))))
; test
(assert (and (= e (/ 301 10541)) (not (= u (/ 8896 31623)))))
(check-sat)
(reset)
; kn32_117_za32_m64_n19_attain
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const u Real)
(declare-const e Real)
; error
(assert (and (>= e 0) (<= e 1)))
; positive
(assert (> u 0))
; KN27_low
(assert (>= (* 117 u) (* 32 (- 1 e))))
; KN27_high
(assert (<= (* 117 u) (* 32 (+ 1 e))))
; ZA3_low
(assert (>= (* 2048 u) (* 556 (- 1 e))))
; ZA3_high
(assert (<= (* 2048 u) (* 556 (+ 1 e))))
; KN35_low
(assert (>= (* 1900 u) (* 516 (- 1 e))))
; KN35_high
(assert (<= (* 1900 u) (* 516 (+ 1 e))))
; test
(assert (= e (/ 121 32647)))
(check-sat)
(get-value (u e))
(reset)
; kn32_117_za32_m64_n19_better
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const u Real)
(declare-const e Real)
; error
(assert (and (>= e 0) (<= e 1)))
; positive
(assert (> u 0))
; KN27_low
(assert (>= (* 117 u) (* 32 (- 1 e))))
; KN27_high
(assert (<= (* 117 u) (* 32 (+ 1 e))))
; ZA3_low
(assert (>= (* 2048 u) (* 556 (- 1 e))))
; ZA3_high
(assert (<= (* 2048 u) (* 556 (+ 1 e))))
; KN35_low
(assert (>= (* 1900 u) (* 516 (- 1 e))))
; KN35_high
(assert (<= (* 1900 u) (* 516 (+ 1 e))))
; test
(assert (< e (/ 121 32647)))
(check-sat)
(reset)
; kn32_117_za32_m64_n19_exact
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const u Real)
(declare-const e Real)
; error
(assert (and (>= e 0) (<= e 1)))
; positive
(assert (> u 0))
; KN27_low
(assert (>= (* 117 u) (* 32 (- 1 e))))
; KN27_high
(assert (<= (* 117 u) (* 32 (+ 1 e))))
; ZA3_low
(assert (>= (* 2048 u) (* 556 (- 1 e))))
; ZA3_high
(assert (<= (* 2048 u) (* 556 (+ 1 e))))
; KN35_low
(assert (>= (* 1900 u) (* 516 (- 1 e))))
; KN35_high
(assert (<= (* 1900 u) (* 516 (+ 1 e))))
; test
(assert (= e 0))
(check-sat)
(reset)
; kn32_117_za32_m64_n19_block
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const u Real)
(declare-const e Real)
; error
(assert (and (>= e 0) (<= e 1)))
; positive
(assert (> u 0))
; KN27_low
(assert (>= (* 117 u) (* 32 (- 1 e))))
; KN27_high
(assert (<= (* 117 u) (* 32 (+ 1 e))))
; ZA3_low
(assert (>= (* 2048 u) (* 556 (- 1 e))))
; ZA3_high
(assert (<= (* 2048 u) (* 556 (+ 1 e))))
; KN35_low
(assert (>= (* 1900 u) (* 516 (- 1 e))))
; KN35_high
(assert (<= (* 1900 u) (* 516 (+ 1 e))))
; test
(assert (and (= e (/ 121 32647)) (not (= u (/ 8896 32647)))))
(check-sat)
(reset)
; kn32_117_za32_m63_n19_attain
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const u Real)
(declare-const e Real)
; error
(assert (and (>= e 0) (<= e 1)))
; positive
(assert (> u 0))
; KN27_low
(assert (>= (* 117 u) (* 32 (- 1 e))))
; KN27_high
(assert (<= (* 117 u) (* 32 (+ 1 e))))
; ZA3_low
(assert (>= (* 2016 u) (* 556 (- 1 e))))
; ZA3_high
(assert (<= (* 2016 u) (* 556 (+ 1 e))))
; KN35_low
(assert (>= (* 1900 u) (* 516 (- 1 e))))
; KN35_high
(assert (<= (* 1900 u) (* 516 (+ 1 e))))
; test
(assert (= e (/ 1009 131041)))
(check-sat)
(get-value (u e))
(reset)
; kn32_117_za32_m63_n19_better
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const u Real)
(declare-const e Real)
; error
(assert (and (>= e 0) (<= e 1)))
; positive
(assert (> u 0))
; KN27_low
(assert (>= (* 117 u) (* 32 (- 1 e))))
; KN27_high
(assert (<= (* 117 u) (* 32 (+ 1 e))))
; ZA3_low
(assert (>= (* 2016 u) (* 556 (- 1 e))))
; ZA3_high
(assert (<= (* 2016 u) (* 556 (+ 1 e))))
; KN35_low
(assert (>= (* 1900 u) (* 516 (- 1 e))))
; KN35_high
(assert (<= (* 1900 u) (* 516 (+ 1 e))))
; test
(assert (< e (/ 1009 131041)))
(check-sat)
(reset)
; kn32_117_za32_m63_n19_exact
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const u Real)
(declare-const e Real)
; error
(assert (and (>= e 0) (<= e 1)))
; positive
(assert (> u 0))
; KN27_low
(assert (>= (* 117 u) (* 32 (- 1 e))))
; KN27_high
(assert (<= (* 117 u) (* 32 (+ 1 e))))
; ZA3_low
(assert (>= (* 2016 u) (* 556 (- 1 e))))
; ZA3_high
(assert (<= (* 2016 u) (* 556 (+ 1 e))))
; KN35_low
(assert (>= (* 1900 u) (* 516 (- 1 e))))
; KN35_high
(assert (<= (* 1900 u) (* 516 (+ 1 e))))
; test
(assert (= e 0))
(check-sat)
(reset)
; kn32_117_za32_m63_n19_block
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const u Real)
(declare-const e Real)
; error
(assert (and (>= e 0) (<= e 1)))
; positive
(assert (> u 0))
; KN27_low
(assert (>= (* 117 u) (* 32 (- 1 e))))
; KN27_high
(assert (<= (* 117 u) (* 32 (+ 1 e))))
; ZA3_low
(assert (>= (* 2016 u) (* 556 (- 1 e))))
; ZA3_high
(assert (<= (* 2016 u) (* 556 (+ 1 e))))
; KN35_low
(assert (>= (* 1900 u) (* 516 (- 1 e))))
; KN35_high
(assert (<= (* 1900 u) (* 516 (+ 1 e))))
; test
(assert (and (= e (/ 1009 131041)) (not (= u (/ 35862 131041)))))
(check-sat)
(reset)
; kn32_117_za32_m60_n18_attain
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const u Real)
(declare-const e Real)
; error
(assert (and (>= e 0) (<= e 1)))
; positive
(assert (> u 0))
; KN27_low
(assert (>= (* 117 u) (* 32 (- 1 e))))
; KN27_high
(assert (<= (* 117 u) (* 32 (+ 1 e))))
; ZA3_low
(assert (>= (* 1920 u) (* 556 (- 1 e))))
; ZA3_high
(assert (<= (* 1920 u) (* 556 (+ 1 e))))
; KN35_low
(assert (>= (* 1800 u) (* 516 (- 1 e))))
; KN35_high
(assert (<= (* 1800 u) (* 516 (+ 1 e))))
; test
(assert (= e (/ 301 10541)))
(check-sat)
(get-value (u e))
(reset)
; kn32_117_za32_m60_n18_better
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const u Real)
(declare-const e Real)
; error
(assert (and (>= e 0) (<= e 1)))
; positive
(assert (> u 0))
; KN27_low
(assert (>= (* 117 u) (* 32 (- 1 e))))
; KN27_high
(assert (<= (* 117 u) (* 32 (+ 1 e))))
; ZA3_low
(assert (>= (* 1920 u) (* 556 (- 1 e))))
; ZA3_high
(assert (<= (* 1920 u) (* 556 (+ 1 e))))
; KN35_low
(assert (>= (* 1800 u) (* 516 (- 1 e))))
; KN35_high
(assert (<= (* 1800 u) (* 516 (+ 1 e))))
; test
(assert (< e (/ 301 10541)))
(check-sat)
(reset)
; kn32_117_za32_m60_n18_exact
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const u Real)
(declare-const e Real)
; error
(assert (and (>= e 0) (<= e 1)))
; positive
(assert (> u 0))
; KN27_low
(assert (>= (* 117 u) (* 32 (- 1 e))))
; KN27_high
(assert (<= (* 117 u) (* 32 (+ 1 e))))
; ZA3_low
(assert (>= (* 1920 u) (* 556 (- 1 e))))
; ZA3_high
(assert (<= (* 1920 u) (* 556 (+ 1 e))))
; KN35_low
(assert (>= (* 1800 u) (* 516 (- 1 e))))
; KN35_high
(assert (<= (* 1800 u) (* 516 (+ 1 e))))
; test
(assert (= e 0))
(check-sat)
(reset)
; kn32_117_za32_m60_n18_block
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const u Real)
(declare-const e Real)
; error
(assert (and (>= e 0) (<= e 1)))
; positive
(assert (> u 0))
; KN27_low
(assert (>= (* 117 u) (* 32 (- 1 e))))
; KN27_high
(assert (<= (* 117 u) (* 32 (+ 1 e))))
; ZA3_low
(assert (>= (* 1920 u) (* 556 (- 1 e))))
; ZA3_high
(assert (<= (* 1920 u) (* 556 (+ 1 e))))
; KN35_low
(assert (>= (* 1800 u) (* 516 (- 1 e))))
; KN35_high
(assert (<= (* 1800 u) (* 516 (+ 1 e))))
; test
(assert (and (= e (/ 301 10541)) (not (= u (/ 8896 31623)))))
(check-sat)
(reset)
; kn32_117_za22_single_attain
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const u Real)
(declare-const e Real)
; error
(assert (and (>= e 0) (<= e 1)))
; positive
(assert (> u 0))
; KN27_low
(assert (>= (* 117 u) (* 32 (- 1 e))))
; KN27_high
(assert (<= (* 117 u) (* 32 (+ 1 e))))
; ZA3_low
(assert (>= (* 22 u) (* 556 (- 1 e))))
; ZA3_high
(assert (<= (* 22 u) (* 556 (+ 1 e))))
; test
(assert (= e (/ 16087 16439)))
(check-sat)
(get-value (u e))
(reset)
; kn32_117_za22_single_better
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const u Real)
(declare-const e Real)
; error
(assert (and (>= e 0) (<= e 1)))
; positive
(assert (> u 0))
; KN27_low
(assert (>= (* 117 u) (* 32 (- 1 e))))
; KN27_high
(assert (<= (* 117 u) (* 32 (+ 1 e))))
; ZA3_low
(assert (>= (* 22 u) (* 556 (- 1 e))))
; ZA3_high
(assert (<= (* 22 u) (* 556 (+ 1 e))))
; test
(assert (< e (/ 16087 16439)))
(check-sat)
(reset)
; kn32_117_za22_single_exact
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const u Real)
(declare-const e Real)
; error
(assert (and (>= e 0) (<= e 1)))
; positive
(assert (> u 0))
; KN27_low
(assert (>= (* 117 u) (* 32 (- 1 e))))
; KN27_high
(assert (<= (* 117 u) (* 32 (+ 1 e))))
; ZA3_low
(assert (>= (* 22 u) (* 556 (- 1 e))))
; ZA3_high
(assert (<= (* 22 u) (* 556 (+ 1 e))))
; test
(assert (= e 0))
(check-sat)
(reset)
; kn32_117_za22_single_block
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const u Real)
(declare-const e Real)
; error
(assert (and (>= e 0) (<= e 1)))
; positive
(assert (> u 0))
; KN27_low
(assert (>= (* 117 u) (* 32 (- 1 e))))
; KN27_high
(assert (<= (* 117 u) (* 32 (+ 1 e))))
; ZA3_low
(assert (>= (* 22 u) (* 556 (- 1 e))))
; ZA3_high
(assert (<= (* 22 u) (* 556 (+ 1 e))))
; test
(assert (and (= e (/ 16087 16439)) (not (= u (/ 8896 16439)))))
(check-sat)
(reset)
; kn32_117_za21_single_attain
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const u Real)
(declare-const e Real)
; error
(assert (and (>= e 0) (<= e 1)))
; positive
(assert (> u 0))
; KN27_low
(assert (>= (* 117 u) (* 32 (- 1 e))))
; KN27_high
(assert (<= (* 117 u) (* 32 (+ 1 e))))
; ZA3_low
(assert (>= (* 21 u) (* 556 (- 1 e))))
; ZA3_high
(assert (<= (* 21 u) (* 556 (+ 1 e))))
; test
(assert (= e (/ 5365 5477)))
(check-sat)
(get-value (u e))
(reset)
; kn32_117_za21_single_better
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const u Real)
(declare-const e Real)
; error
(assert (and (>= e 0) (<= e 1)))
; positive
(assert (> u 0))
; KN27_low
(assert (>= (* 117 u) (* 32 (- 1 e))))
; KN27_high
(assert (<= (* 117 u) (* 32 (+ 1 e))))
; ZA3_low
(assert (>= (* 21 u) (* 556 (- 1 e))))
; ZA3_high
(assert (<= (* 21 u) (* 556 (+ 1 e))))
; test
(assert (< e (/ 5365 5477)))
(check-sat)
(reset)
; kn32_117_za21_single_exact
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const u Real)
(declare-const e Real)
; error
(assert (and (>= e 0) (<= e 1)))
; positive
(assert (> u 0))
; KN27_low
(assert (>= (* 117 u) (* 32 (- 1 e))))
; KN27_high
(assert (<= (* 117 u) (* 32 (+ 1 e))))
; ZA3_low
(assert (>= (* 21 u) (* 556 (- 1 e))))
; ZA3_high
(assert (<= (* 21 u) (* 556 (+ 1 e))))
; test
(assert (= e 0))
(check-sat)
(reset)
; kn32_117_za21_single_block
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const u Real)
(declare-const e Real)
; error
(assert (and (>= e 0) (<= e 1)))
; positive
(assert (> u 0))
; KN27_low
(assert (>= (* 117 u) (* 32 (- 1 e))))
; KN27_high
(assert (<= (* 117 u) (* 32 (+ 1 e))))
; ZA3_low
(assert (>= (* 21 u) (* 556 (- 1 e))))
; ZA3_high
(assert (<= (* 21 u) (* 556 (+ 1 e))))
; test
(assert (and (= e (/ 5365 5477)) (not (= u (/ 8896 16431)))))
(check-sat)
(reset)
; kn32_17_za32_single_attain
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const u Real)
(declare-const e Real)
; error
(assert (and (>= e 0) (<= e 1)))
; positive
(assert (> u 0))
; KN27_low
(assert (>= (* 17 u) (* 32 (- 1 e))))
; KN27_high
(assert (<= (* 17 u) (* 32 (+ 1 e))))
; ZA3_low
(assert (>= (* 32 u) (* 556 (- 1 e))))
; ZA3_high
(assert (<= (* 32 u) (* 556 (+ 1 e))))
; test
(assert (= e (/ 2107 2619)))
(check-sat)
(get-value (u e))
(reset)
; kn32_17_za32_single_better
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const u Real)
(declare-const e Real)
; error
(assert (and (>= e 0) (<= e 1)))
; positive
(assert (> u 0))
; KN27_low
(assert (>= (* 17 u) (* 32 (- 1 e))))
; KN27_high
(assert (<= (* 17 u) (* 32 (+ 1 e))))
; ZA3_low
(assert (>= (* 32 u) (* 556 (- 1 e))))
; ZA3_high
(assert (<= (* 32 u) (* 556 (+ 1 e))))
; test
(assert (< e (/ 2107 2619)))
(check-sat)
(reset)
; kn32_17_za32_single_exact
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const u Real)
(declare-const e Real)
; error
(assert (and (>= e 0) (<= e 1)))
; positive
(assert (> u 0))
; KN27_low
(assert (>= (* 17 u) (* 32 (- 1 e))))
; KN27_high
(assert (<= (* 17 u) (* 32 (+ 1 e))))
; ZA3_low
(assert (>= (* 32 u) (* 556 (- 1 e))))
; ZA3_high
(assert (<= (* 32 u) (* 556 (+ 1 e))))
; test
(assert (= e 0))
(check-sat)
(reset)
; kn32_17_za32_single_block
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const u Real)
(declare-const e Real)
; error
(assert (and (>= e 0) (<= e 1)))
; positive
(assert (> u 0))
; KN27_low
(assert (>= (* 17 u) (* 32 (- 1 e))))
; KN27_high
(assert (<= (* 17 u) (* 32 (+ 1 e))))
; ZA3_low
(assert (>= (* 32 u) (* 556 (- 1 e))))
; ZA3_high
(assert (<= (* 32 u) (* 556 (+ 1 e))))
; test
(assert (and (= e (/ 2107 2619)) (not (= u (/ 8896 2619)))))
(check-sat)
(reset)
; kn32_17_za22_single_attain
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const u Real)
(declare-const e Real)
; error
(assert (and (>= e 0) (<= e 1)))
; positive
(assert (> u 0))
; KN27_low
(assert (>= (* 17 u) (* 32 (- 1 e))))
; KN27_high
(assert (<= (* 17 u) (* 32 (+ 1 e))))
; ZA3_low
(assert (>= (* 22 u) (* 556 (- 1 e))))
; ZA3_high
(assert (<= (* 22 u) (* 556 (+ 1 e))))
; test
(assert (= e (/ 2187 2539)))
(check-sat)
(get-value (u e))
(reset)
; kn32_17_za22_single_better
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const u Real)
(declare-const e Real)
; error
(assert (and (>= e 0) (<= e 1)))
; positive
(assert (> u 0))
; KN27_low
(assert (>= (* 17 u) (* 32 (- 1 e))))
; KN27_high
(assert (<= (* 17 u) (* 32 (+ 1 e))))
; ZA3_low
(assert (>= (* 22 u) (* 556 (- 1 e))))
; ZA3_high
(assert (<= (* 22 u) (* 556 (+ 1 e))))
; test
(assert (< e (/ 2187 2539)))
(check-sat)
(reset)
; kn32_17_za22_single_exact
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const u Real)
(declare-const e Real)
; error
(assert (and (>= e 0) (<= e 1)))
; positive
(assert (> u 0))
; KN27_low
(assert (>= (* 17 u) (* 32 (- 1 e))))
; KN27_high
(assert (<= (* 17 u) (* 32 (+ 1 e))))
; ZA3_low
(assert (>= (* 22 u) (* 556 (- 1 e))))
; ZA3_high
(assert (<= (* 22 u) (* 556 (+ 1 e))))
; test
(assert (= e 0))
(check-sat)
(reset)
; kn32_17_za22_single_block
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const u Real)
(declare-const e Real)
; error
(assert (and (>= e 0) (<= e 1)))
; positive
(assert (> u 0))
; KN27_low
(assert (>= (* 17 u) (* 32 (- 1 e))))
; KN27_high
(assert (<= (* 17 u) (* 32 (+ 1 e))))
; ZA3_low
(assert (>= (* 22 u) (* 556 (- 1 e))))
; ZA3_high
(assert (<= (* 22 u) (* 556 (+ 1 e))))
; test
(assert (and (= e (/ 2187 2539)) (not (= u (/ 8896 2539)))))
(check-sat)
(reset)
; kn32_17_za21_single_attain
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const u Real)
(declare-const e Real)
; error
(assert (and (>= e 0) (<= e 1)))
; positive
(assert (> u 0))
; KN27_low
(assert (>= (* 17 u) (* 32 (- 1 e))))
; KN27_high
(assert (<= (* 17 u) (* 32 (+ 1 e))))
; ZA3_low
(assert (>= (* 21 u) (* 556 (- 1 e))))
; ZA3_high
(assert (<= (* 21 u) (* 556 (+ 1 e))))
; test
(assert (= e (/ 2195 2531)))
(check-sat)
(get-value (u e))
(reset)
; kn32_17_za21_single_better
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const u Real)
(declare-const e Real)
; error
(assert (and (>= e 0) (<= e 1)))
; positive
(assert (> u 0))
; KN27_low
(assert (>= (* 17 u) (* 32 (- 1 e))))
; KN27_high
(assert (<= (* 17 u) (* 32 (+ 1 e))))
; ZA3_low
(assert (>= (* 21 u) (* 556 (- 1 e))))
; ZA3_high
(assert (<= (* 21 u) (* 556 (+ 1 e))))
; test
(assert (< e (/ 2195 2531)))
(check-sat)
(reset)
; kn32_17_za21_single_exact
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const u Real)
(declare-const e Real)
; error
(assert (and (>= e 0) (<= e 1)))
; positive
(assert (> u 0))
; KN27_low
(assert (>= (* 17 u) (* 32 (- 1 e))))
; KN27_high
(assert (<= (* 17 u) (* 32 (+ 1 e))))
; ZA3_low
(assert (>= (* 21 u) (* 556 (- 1 e))))
; ZA3_high
(assert (<= (* 21 u) (* 556 (+ 1 e))))
; test
(assert (= e 0))
(check-sat)
(reset)
; kn32_17_za21_single_block
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const u Real)
(declare-const e Real)
; error
(assert (and (>= e 0) (<= e 1)))
; positive
(assert (> u 0))
; KN27_low
(assert (>= (* 17 u) (* 32 (- 1 e))))
; KN27_high
(assert (<= (* 17 u) (* 32 (+ 1 e))))
; ZA3_low
(assert (>= (* 21 u) (* 556 (- 1 e))))
; ZA3_high
(assert (<= (* 21 u) (* 556 (+ 1 e))))
; test
(assert (and (= e (/ 2195 2531)) (not (= u (/ 8896 2531)))))
(check-sat)
(reset)
; kn34_117_za32_single_attain
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const u Real)
(declare-const e Real)
; error
(assert (and (>= e 0) (<= e 1)))
; positive
(assert (> u 0))
; KN27_low
(assert (>= (* 117 u) (* 34 (- 1 e))))
; KN27_high
(assert (<= (* 117 u) (* 34 (+ 1 e))))
; ZA3_low
(assert (>= (* 32 u) (* 556 (- 1 e))))
; ZA3_high
(assert (<= (* 32 u) (* 556 (+ 1 e))))
; test
(assert (= e (/ 15991 16535)))
(check-sat)
(get-value (u e))
(reset)
; kn34_117_za32_single_better
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const u Real)
(declare-const e Real)
; error
(assert (and (>= e 0) (<= e 1)))
; positive
(assert (> u 0))
; KN27_low
(assert (>= (* 117 u) (* 34 (- 1 e))))
; KN27_high
(assert (<= (* 117 u) (* 34 (+ 1 e))))
; ZA3_low
(assert (>= (* 32 u) (* 556 (- 1 e))))
; ZA3_high
(assert (<= (* 32 u) (* 556 (+ 1 e))))
; test
(assert (< e (/ 15991 16535)))
(check-sat)
(reset)
; kn34_117_za32_single_exact
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const u Real)
(declare-const e Real)
; error
(assert (and (>= e 0) (<= e 1)))
; positive
(assert (> u 0))
; KN27_low
(assert (>= (* 117 u) (* 34 (- 1 e))))
; KN27_high
(assert (<= (* 117 u) (* 34 (+ 1 e))))
; ZA3_low
(assert (>= (* 32 u) (* 556 (- 1 e))))
; ZA3_high
(assert (<= (* 32 u) (* 556 (+ 1 e))))
; test
(assert (= e 0))
(check-sat)
(reset)
; kn34_117_za32_single_block
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const u Real)
(declare-const e Real)
; error
(assert (and (>= e 0) (<= e 1)))
; positive
(assert (> u 0))
; KN27_low
(assert (>= (* 117 u) (* 34 (- 1 e))))
; KN27_high
(assert (<= (* 117 u) (* 34 (+ 1 e))))
; ZA3_low
(assert (>= (* 32 u) (* 556 (- 1 e))))
; ZA3_high
(assert (<= (* 32 u) (* 556 (+ 1 e))))
; test
(assert (and (= e (/ 15991 16535)) (not (= u (/ 9452 16535)))))
(check-sat)
(reset)
; kn34_117_za32_m60_n0_attain
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const u Real)
(declare-const e Real)
; error
(assert (and (>= e 0) (<= e 1)))
; positive
(assert (> u 0))
; KN27_low
(assert (>= (* 117 u) (* 34 (- 1 e))))
; KN27_high
(assert (<= (* 117 u) (* 34 (+ 1 e))))
; ZA3_low
(assert (>= (* 1920 u) (* 556 (- 1 e))))
; ZA3_high
(assert (<= (* 1920 u) (* 556 (+ 1 e))))
; test
(assert (= e (/ 19 10861)))
(check-sat)
(get-value (u e))
(reset)
; kn34_117_za32_m60_n0_better
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const u Real)
(declare-const e Real)
; error
(assert (and (>= e 0) (<= e 1)))
; positive
(assert (> u 0))
; KN27_low
(assert (>= (* 117 u) (* 34 (- 1 e))))
; KN27_high
(assert (<= (* 117 u) (* 34 (+ 1 e))))
; ZA3_low
(assert (>= (* 1920 u) (* 556 (- 1 e))))
; ZA3_high
(assert (<= (* 1920 u) (* 556 (+ 1 e))))
; test
(assert (< e (/ 19 10861)))
(check-sat)
(reset)
; kn34_117_za32_m60_n0_exact
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const u Real)
(declare-const e Real)
; error
(assert (and (>= e 0) (<= e 1)))
; positive
(assert (> u 0))
; KN27_low
(assert (>= (* 117 u) (* 34 (- 1 e))))
; KN27_high
(assert (<= (* 117 u) (* 34 (+ 1 e))))
; ZA3_low
(assert (>= (* 1920 u) (* 556 (- 1 e))))
; ZA3_high
(assert (<= (* 1920 u) (* 556 (+ 1 e))))
; test
(assert (= e 0))
(check-sat)
(reset)
; kn34_117_za32_m60_n0_block
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const u Real)
(declare-const e Real)
; error
(assert (and (>= e 0) (<= e 1)))
; positive
(assert (> u 0))
; KN27_low
(assert (>= (* 117 u) (* 34 (- 1 e))))
; KN27_high
(assert (<= (* 117 u) (* 34 (+ 1 e))))
; ZA3_low
(assert (>= (* 1920 u) (* 556 (- 1 e))))
; ZA3_high
(assert (<= (* 1920 u) (* 556 (+ 1 e))))
; test
(assert (and (= e (/ 19 10861)) (not (= u (/ 9452 32583)))))
(check-sat)
(reset)
; kn34_117_za32_m59_n0_attain
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const u Real)
(declare-const e Real)
; error
(assert (and (>= e 0) (<= e 1)))
; positive
(assert (> u 0))
; KN27_low
(assert (>= (* 117 u) (* 34 (- 1 e))))
; KN27_high
(assert (<= (* 117 u) (* 34 (+ 1 e))))
; ZA3_low
(assert (>= (* 1888 u) (* 556 (- 1 e))))
; ZA3_high
(assert (<= (* 1888 u) (* 556 (+ 1 e))))
; test
(assert (= e (/ 215 32311)))
(check-sat)
(get-value (u e))
(reset)
; kn34_117_za32_m59_n0_better
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const u Real)
(declare-const e Real)
; error
(assert (and (>= e 0) (<= e 1)))
; positive
(assert (> u 0))
; KN27_low
(assert (>= (* 117 u) (* 34 (- 1 e))))
; KN27_high
(assert (<= (* 117 u) (* 34 (+ 1 e))))
; ZA3_low
(assert (>= (* 1888 u) (* 556 (- 1 e))))
; ZA3_high
(assert (<= (* 1888 u) (* 556 (+ 1 e))))
; test
(assert (< e (/ 215 32311)))
(check-sat)
(reset)
; kn34_117_za32_m59_n0_exact
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const u Real)
(declare-const e Real)
; error
(assert (and (>= e 0) (<= e 1)))
; positive
(assert (> u 0))
; KN27_low
(assert (>= (* 117 u) (* 34 (- 1 e))))
; KN27_high
(assert (<= (* 117 u) (* 34 (+ 1 e))))
; ZA3_low
(assert (>= (* 1888 u) (* 556 (- 1 e))))
; ZA3_high
(assert (<= (* 1888 u) (* 556 (+ 1 e))))
; test
(assert (= e 0))
(check-sat)
(reset)
; kn34_117_za32_m59_n0_block
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const u Real)
(declare-const e Real)
; error
(assert (and (>= e 0) (<= e 1)))
; positive
(assert (> u 0))
; KN27_low
(assert (>= (* 117 u) (* 34 (- 1 e))))
; KN27_high
(assert (<= (* 117 u) (* 34 (+ 1 e))))
; ZA3_low
(assert (>= (* 1888 u) (* 556 (- 1 e))))
; ZA3_high
(assert (<= (* 1888 u) (* 556 (+ 1 e))))
; test
(assert (and (= e (/ 215 32311)) (not (= u (/ 9452 32311)))))
(check-sat)
(reset)
; kn34_117_za32_m60_n18_attain
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const u Real)
(declare-const e Real)
; error
(assert (and (>= e 0) (<= e 1)))
; positive
(assert (> u 0))
; KN27_low
(assert (>= (* 117 u) (* 34 (- 1 e))))
; KN27_high
(assert (<= (* 117 u) (* 34 (+ 1 e))))
; ZA3_low
(assert (>= (* 1920 u) (* 556 (- 1 e))))
; ZA3_high
(assert (<= (* 1920 u) (* 556 (+ 1 e))))
; KN35_low
(assert (>= (* 1800 u) (* 516 (- 1 e))))
; KN35_high
(assert (<= (* 1800 u) (* 516 (+ 1 e))))
; test
(assert (= e (/ 23 3377)))
(check-sat)
(get-value (u e))
(reset)
; kn34_117_za32_m60_n18_better
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const u Real)
(declare-const e Real)
; error
(assert (and (>= e 0) (<= e 1)))
; positive
(assert (> u 0))
; KN27_low
(assert (>= (* 117 u) (* 34 (- 1 e))))
; KN27_high
(assert (<= (* 117 u) (* 34 (+ 1 e))))
; ZA3_low
(assert (>= (* 1920 u) (* 556 (- 1 e))))
; ZA3_high
(assert (<= (* 1920 u) (* 556 (+ 1 e))))
; KN35_low
(assert (>= (* 1800 u) (* 516 (- 1 e))))
; KN35_high
(assert (<= (* 1800 u) (* 516 (+ 1 e))))
; test
(assert (< e (/ 23 3377)))
(check-sat)
(reset)
; kn34_117_za32_m60_n18_exact
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const u Real)
(declare-const e Real)
; error
(assert (and (>= e 0) (<= e 1)))
; positive
(assert (> u 0))
; KN27_low
(assert (>= (* 117 u) (* 34 (- 1 e))))
; KN27_high
(assert (<= (* 117 u) (* 34 (+ 1 e))))
; ZA3_low
(assert (>= (* 1920 u) (* 556 (- 1 e))))
; ZA3_high
(assert (<= (* 1920 u) (* 556 (+ 1 e))))
; KN35_low
(assert (>= (* 1800 u) (* 516 (- 1 e))))
; KN35_high
(assert (<= (* 1800 u) (* 516 (+ 1 e))))
; test
(assert (= e 0))
(check-sat)
(reset)
; kn34_117_za32_m60_n18_block
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const u Real)
(declare-const e Real)
; error
(assert (and (>= e 0) (<= e 1)))
; positive
(assert (> u 0))
; KN27_low
(assert (>= (* 117 u) (* 34 (- 1 e))))
; KN27_high
(assert (<= (* 117 u) (* 34 (+ 1 e))))
; ZA3_low
(assert (>= (* 1920 u) (* 556 (- 1 e))))
; ZA3_high
(assert (<= (* 1920 u) (* 556 (+ 1 e))))
; KN35_low
(assert (>= (* 1800 u) (* 516 (- 1 e))))
; KN35_high
(assert (<= (* 1800 u) (* 516 (+ 1 e))))
; test
(assert (and (= e (/ 23 3377)) (not (= u (/ 2924 10131)))))
(check-sat)
(reset)
; kn34_117_za32_m61_n18_attain
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const u Real)
(declare-const e Real)
; error
(assert (and (>= e 0) (<= e 1)))
; positive
(assert (> u 0))
; KN27_low
(assert (>= (* 117 u) (* 34 (- 1 e))))
; KN27_high
(assert (<= (* 117 u) (* 34 (+ 1 e))))
; ZA3_low
(assert (>= (* 1952 u) (* 556 (- 1 e))))
; ZA3_high
(assert (<= (* 1952 u) (* 556 (+ 1 e))))
; KN35_low
(assert (>= (* 1800 u) (* 516 (- 1 e))))
; KN35_high
(assert (<= (* 1800 u) (* 516 (+ 1 e))))
; test
(assert (= e (/ 329 32855)))
(check-sat)
(get-value (u e))
(reset)
; kn34_117_za32_m61_n18_better
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const u Real)
(declare-const e Real)
; error
(assert (and (>= e 0) (<= e 1)))
; positive
(assert (> u 0))
; KN27_low
(assert (>= (* 117 u) (* 34 (- 1 e))))
; KN27_high
(assert (<= (* 117 u) (* 34 (+ 1 e))))
; ZA3_low
(assert (>= (* 1952 u) (* 556 (- 1 e))))
; ZA3_high
(assert (<= (* 1952 u) (* 556 (+ 1 e))))
; KN35_low
(assert (>= (* 1800 u) (* 516 (- 1 e))))
; KN35_high
(assert (<= (* 1800 u) (* 516 (+ 1 e))))
; test
(assert (< e (/ 329 32855)))
(check-sat)
(reset)
; kn34_117_za32_m61_n18_exact
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const u Real)
(declare-const e Real)
; error
(assert (and (>= e 0) (<= e 1)))
; positive
(assert (> u 0))
; KN27_low
(assert (>= (* 117 u) (* 34 (- 1 e))))
; KN27_high
(assert (<= (* 117 u) (* 34 (+ 1 e))))
; ZA3_low
(assert (>= (* 1952 u) (* 556 (- 1 e))))
; ZA3_high
(assert (<= (* 1952 u) (* 556 (+ 1 e))))
; KN35_low
(assert (>= (* 1800 u) (* 516 (- 1 e))))
; KN35_high
(assert (<= (* 1800 u) (* 516 (+ 1 e))))
; test
(assert (= e 0))
(check-sat)
(reset)
; kn34_117_za32_m61_n18_block
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const u Real)
(declare-const e Real)
; error
(assert (and (>= e 0) (<= e 1)))
; positive
(assert (> u 0))
; KN27_low
(assert (>= (* 117 u) (* 34 (- 1 e))))
; KN27_high
(assert (<= (* 117 u) (* 34 (+ 1 e))))
; ZA3_low
(assert (>= (* 1952 u) (* 556 (- 1 e))))
; ZA3_high
(assert (<= (* 1952 u) (* 556 (+ 1 e))))
; KN35_low
(assert (>= (* 1800 u) (* 516 (- 1 e))))
; KN35_high
(assert (<= (* 1800 u) (* 516 (+ 1 e))))
; test
(assert (and (= e (/ 329 32855)) (not (= u (/ 9452 32855)))))
(check-sat)
(reset)
; kn34_117_za22_single_attain
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const u Real)
(declare-const e Real)
; error
(assert (and (>= e 0) (<= e 1)))
; positive
(assert (> u 0))
; KN27_low
(assert (>= (* 117 u) (* 34 (- 1 e))))
; KN27_high
(assert (<= (* 117 u) (* 34 (+ 1 e))))
; ZA3_low
(assert (>= (* 22 u) (* 556 (- 1 e))))
; ZA3_high
(assert (<= (* 22 u) (* 556 (+ 1 e))))
; test
(assert (= e (/ 8038 8225)))
(check-sat)
(get-value (u e))
(reset)
; kn34_117_za22_single_better
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const u Real)
(declare-const e Real)
; error
(assert (and (>= e 0) (<= e 1)))
; positive
(assert (> u 0))
; KN27_low
(assert (>= (* 117 u) (* 34 (- 1 e))))
; KN27_high
(assert (<= (* 117 u) (* 34 (+ 1 e))))
; ZA3_low
(assert (>= (* 22 u) (* 556 (- 1 e))))
; ZA3_high
(assert (<= (* 22 u) (* 556 (+ 1 e))))
; test
(assert (< e (/ 8038 8225)))
(check-sat)
(reset)
; kn34_117_za22_single_exact
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const u Real)
(declare-const e Real)
; error
(assert (and (>= e 0) (<= e 1)))
; positive
(assert (> u 0))
; KN27_low
(assert (>= (* 117 u) (* 34 (- 1 e))))
; KN27_high
(assert (<= (* 117 u) (* 34 (+ 1 e))))
; ZA3_low
(assert (>= (* 22 u) (* 556 (- 1 e))))
; ZA3_high
(assert (<= (* 22 u) (* 556 (+ 1 e))))
; test
(assert (= e 0))
(check-sat)
(reset)
; kn34_117_za22_single_block
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const u Real)
(declare-const e Real)
; error
(assert (and (>= e 0) (<= e 1)))
; positive
(assert (> u 0))
; KN27_low
(assert (>= (* 117 u) (* 34 (- 1 e))))
; KN27_high
(assert (<= (* 117 u) (* 34 (+ 1 e))))
; ZA3_low
(assert (>= (* 22 u) (* 556 (- 1 e))))
; ZA3_high
(assert (<= (* 22 u) (* 556 (+ 1 e))))
; test
(assert (and (= e (/ 8038 8225)) (not (= u (/ 4726 8225)))))
(check-sat)
(reset)
; kn34_117_za21_single_attain
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const u Real)
(declare-const e Real)
; error
(assert (and (>= e 0) (<= e 1)))
; positive
(assert (> u 0))
; KN27_low
(assert (>= (* 117 u) (* 34 (- 1 e))))
; KN27_high
(assert (<= (* 117 u) (* 34 (+ 1 e))))
; ZA3_low
(assert (>= (* 21 u) (* 556 (- 1 e))))
; ZA3_high
(assert (<= (* 21 u) (* 556 (+ 1 e))))
; test
(assert (= e (/ 10723 10961)))
(check-sat)
(get-value (u e))
(reset)
; kn34_117_za21_single_better
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const u Real)
(declare-const e Real)
; error
(assert (and (>= e 0) (<= e 1)))
; positive
(assert (> u 0))
; KN27_low
(assert (>= (* 117 u) (* 34 (- 1 e))))
; KN27_high
(assert (<= (* 117 u) (* 34 (+ 1 e))))
; ZA3_low
(assert (>= (* 21 u) (* 556 (- 1 e))))
; ZA3_high
(assert (<= (* 21 u) (* 556 (+ 1 e))))
; test
(assert (< e (/ 10723 10961)))
(check-sat)
(reset)
; kn34_117_za21_single_exact
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const u Real)
(declare-const e Real)
; error
(assert (and (>= e 0) (<= e 1)))
; positive
(assert (> u 0))
; KN27_low
(assert (>= (* 117 u) (* 34 (- 1 e))))
; KN27_high
(assert (<= (* 117 u) (* 34 (+ 1 e))))
; ZA3_low
(assert (>= (* 21 u) (* 556 (- 1 e))))
; ZA3_high
(assert (<= (* 21 u) (* 556 (+ 1 e))))
; test
(assert (= e 0))
(check-sat)
(reset)
; kn34_117_za21_single_block
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const u Real)
(declare-const e Real)
; error
(assert (and (>= e 0) (<= e 1)))
; positive
(assert (> u 0))
; KN27_low
(assert (>= (* 117 u) (* 34 (- 1 e))))
; KN27_high
(assert (<= (* 117 u) (* 34 (+ 1 e))))
; ZA3_low
(assert (>= (* 21 u) (* 556 (- 1 e))))
; ZA3_high
(assert (<= (* 21 u) (* 556 (+ 1 e))))
; test
(assert (and (= e (/ 10723 10961)) (not (= u (/ 18904 32883)))))
(check-sat)
(reset)
; kn34_17_za32_single_attain
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const u Real)
(declare-const e Real)
; error
(assert (and (>= e 0) (<= e 1)))
; positive
(assert (> u 0))
; KN27_low
(assert (>= (* 17 u) (* 34 (- 1 e))))
; KN27_high
(assert (<= (* 17 u) (* 34 (+ 1 e))))
; ZA3_low
(assert (>= (* 32 u) (* 556 (- 1 e))))
; ZA3_high
(assert (<= (* 32 u) (* 556 (+ 1 e))))
; test
(assert (= e (/ 123 155)))
(check-sat)
(get-value (u e))
(reset)
; kn34_17_za32_single_better
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const u Real)
(declare-const e Real)
; error
(assert (and (>= e 0) (<= e 1)))
; positive
(assert (> u 0))
; KN27_low
(assert (>= (* 17 u) (* 34 (- 1 e))))
; KN27_high
(assert (<= (* 17 u) (* 34 (+ 1 e))))
; ZA3_low
(assert (>= (* 32 u) (* 556 (- 1 e))))
; ZA3_high
(assert (<= (* 32 u) (* 556 (+ 1 e))))
; test
(assert (< e (/ 123 155)))
(check-sat)
(reset)
; kn34_17_za32_single_exact
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const u Real)
(declare-const e Real)
; error
(assert (and (>= e 0) (<= e 1)))
; positive
(assert (> u 0))
; KN27_low
(assert (>= (* 17 u) (* 34 (- 1 e))))
; KN27_high
(assert (<= (* 17 u) (* 34 (+ 1 e))))
; ZA3_low
(assert (>= (* 32 u) (* 556 (- 1 e))))
; ZA3_high
(assert (<= (* 32 u) (* 556 (+ 1 e))))
; test
(assert (= e 0))
(check-sat)
(reset)
; kn34_17_za32_single_block
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const u Real)
(declare-const e Real)
; error
(assert (and (>= e 0) (<= e 1)))
; positive
(assert (> u 0))
; KN27_low
(assert (>= (* 17 u) (* 34 (- 1 e))))
; KN27_high
(assert (<= (* 17 u) (* 34 (+ 1 e))))
; ZA3_low
(assert (>= (* 32 u) (* 556 (- 1 e))))
; ZA3_high
(assert (<= (* 32 u) (* 556 (+ 1 e))))
; test
(assert (and (= e (/ 123 155)) (not (= u (/ 556 155)))))
(check-sat)
(reset)
; kn34_17_za22_single_attain
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const u Real)
(declare-const e Real)
; error
(assert (and (>= e 0) (<= e 1)))
; positive
(assert (> u 0))
; KN27_low
(assert (>= (* 17 u) (* 34 (- 1 e))))
; KN27_high
(assert (<= (* 17 u) (* 34 (+ 1 e))))
; ZA3_low
(assert (>= (* 22 u) (* 556 (- 1 e))))
; ZA3_high
(assert (<= (* 22 u) (* 556 (+ 1 e))))
; test
(assert (= e (/ 64 75)))
(check-sat)
(get-value (u e))
(reset)
; kn34_17_za22_single_better
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const u Real)
(declare-const e Real)
; error
(assert (and (>= e 0) (<= e 1)))
; positive
(assert (> u 0))
; KN27_low
(assert (>= (* 17 u) (* 34 (- 1 e))))
; KN27_high
(assert (<= (* 17 u) (* 34 (+ 1 e))))
; ZA3_low
(assert (>= (* 22 u) (* 556 (- 1 e))))
; ZA3_high
(assert (<= (* 22 u) (* 556 (+ 1 e))))
; test
(assert (< e (/ 64 75)))
(check-sat)
(reset)
; kn34_17_za22_single_exact
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const u Real)
(declare-const e Real)
; error
(assert (and (>= e 0) (<= e 1)))
; positive
(assert (> u 0))
; KN27_low
(assert (>= (* 17 u) (* 34 (- 1 e))))
; KN27_high
(assert (<= (* 17 u) (* 34 (+ 1 e))))
; ZA3_low
(assert (>= (* 22 u) (* 556 (- 1 e))))
; ZA3_high
(assert (<= (* 22 u) (* 556 (+ 1 e))))
; test
(assert (= e 0))
(check-sat)
(reset)
; kn34_17_za22_single_block
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const u Real)
(declare-const e Real)
; error
(assert (and (>= e 0) (<= e 1)))
; positive
(assert (> u 0))
; KN27_low
(assert (>= (* 17 u) (* 34 (- 1 e))))
; KN27_high
(assert (<= (* 17 u) (* 34 (+ 1 e))))
; ZA3_low
(assert (>= (* 22 u) (* 556 (- 1 e))))
; ZA3_high
(assert (<= (* 22 u) (* 556 (+ 1 e))))
; test
(assert (and (= e (/ 64 75)) (not (= u (/ 278 75)))))
(check-sat)
(reset)
; kn34_17_za21_single_attain
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const u Real)
(declare-const e Real)
; error
(assert (and (>= e 0) (<= e 1)))
; positive
(assert (> u 0))
; KN27_low
(assert (>= (* 17 u) (* 34 (- 1 e))))
; KN27_high
(assert (<= (* 17 u) (* 34 (+ 1 e))))
; ZA3_low
(assert (>= (* 21 u) (* 556 (- 1 e))))
; ZA3_high
(assert (<= (* 21 u) (* 556 (+ 1 e))))
; test
(assert (= e (/ 257 299)))
(check-sat)
(get-value (u e))
(reset)
; kn34_17_za21_single_better
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const u Real)
(declare-const e Real)
; error
(assert (and (>= e 0) (<= e 1)))
; positive
(assert (> u 0))
; KN27_low
(assert (>= (* 17 u) (* 34 (- 1 e))))
; KN27_high
(assert (<= (* 17 u) (* 34 (+ 1 e))))
; ZA3_low
(assert (>= (* 21 u) (* 556 (- 1 e))))
; ZA3_high
(assert (<= (* 21 u) (* 556 (+ 1 e))))
; test
(assert (< e (/ 257 299)))
(check-sat)
(reset)
; kn34_17_za21_single_exact
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const u Real)
(declare-const e Real)
; error
(assert (and (>= e 0) (<= e 1)))
; positive
(assert (> u 0))
; KN27_low
(assert (>= (* 17 u) (* 34 (- 1 e))))
; KN27_high
(assert (<= (* 17 u) (* 34 (+ 1 e))))
; ZA3_low
(assert (>= (* 21 u) (* 556 (- 1 e))))
; ZA3_high
(assert (<= (* 21 u) (* 556 (+ 1 e))))
; test
(assert (= e 0))
(check-sat)
(reset)
; kn34_17_za21_single_block
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const u Real)
(declare-const e Real)
; error
(assert (and (>= e 0) (<= e 1)))
; positive
(assert (> u 0))
; KN27_low
(assert (>= (* 17 u) (* 34 (- 1 e))))
; KN27_high
(assert (<= (* 17 u) (* 34 (+ 1 e))))
; ZA3_low
(assert (>= (* 21 u) (* 556 (- 1 e))))
; ZA3_high
(assert (<= (* 21 u) (* 556 (+ 1 e))))
; test
(assert (and (= e (/ 257 299)) (not (= u (/ 1112 299)))))
(check-sat)
(reset)
