; n12_base
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const b1 Real)
(declare-const b2 Real)
(declare-const c Real)
(declare-const q1 Real)
(declare-const q2 Real)
; bar_domain
(assert (and (or (= b1 0) (= b1 1) (= b1 2) (= b1 3) (= b1 4) (= b1 5) (= b1 6) (= b1 7) (= b1 8) (= b1 9) (= b1 10) (= b1 11) (= b1 12)) (or (= b2 0) (= b2 1) (= b2 2) (= b2 3) (= b2 4) (= b2 5) (= b2 6) (= b2 7) (= b2 8) (= b2 9) (= b2 10) (= b2 11) (= b2 12))))
; use_once
(assert (<= (+ b1 b2) 12))
; one_enclosure
(assert (or (= c 1) (= c 2) (= c 3) (= c 4) (= c 5)))
; value_first
(assert (= q1 (+ (* 10 b1) (ite (= c 3) 100 0))))
; value_second
(assert (= q2 (+ (* 10 b2) (ite (= c 4) 100 0))))
(check-sat)
(get-value (b1 b2 c q1 q2))
(reset)
; n12_duplicate
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const b1 Real)
(declare-const b2 Real)
(declare-const c Real)
(declare-const q1 Real)
(declare-const q2 Real)
; bar_domain
(assert (and (or (= b1 0) (= b1 1) (= b1 2) (= b1 3) (= b1 4) (= b1 5) (= b1 6) (= b1 7) (= b1 8) (= b1 9) (= b1 10) (= b1 11) (= b1 12)) (or (= b2 0) (= b2 1) (= b2 2) (= b2 3) (= b2 4) (= b2 5) (= b2 6) (= b2 7) (= b2 8) (= b2 9) (= b2 10) (= b2 11) (= b2 12))))
; use_once
(assert (<= (+ b1 b2) 12))
; one_enclosure
(assert (or (= c 1) (= c 2) (= c 3) (= c 4) (= c 5)))
; value_first
(assert (= q1 (+ (* 10 b1) (ite (= c 3) 100 0))))
; value_second
(assert (= q2 (+ (* 10 b2) (ite (= c 4) 100 0))))
; query
(assert (and (= q1 120) (= q2 120)))
(check-sat)
(reset)
; n12_without_duplicate
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const b1 Real)
(declare-const b2 Real)
(declare-const c Real)
(declare-const q1 Real)
(declare-const q2 Real)
; bar_domain
(assert (and (or (= b1 0) (= b1 1) (= b1 2) (= b1 3) (= b1 4) (= b1 5) (= b1 6) (= b1 7) (= b1 8) (= b1 9) (= b1 10) (= b1 11) (= b1 12)) (or (= b2 0) (= b2 1) (= b2 2) (= b2 3) (= b2 4) (= b2 5) (= b2 6) (= b2 7) (= b2 8) (= b2 9) (= b2 10) (= b2 11) (= b2 12))))
; use_once
(assert (<= (+ b1 b2) 12))
; one_enclosure
(assert (or (= c 1) (= c 2) (= c 3) (= c 4) (= c 5)))
; value_first
(assert (= q1 (+ (* 10 b1) (ite (= c 3) 100 0))))
; value_second
(assert (= q2 (+ (* 10 b2) (ite (= c 4) 100 0))))
; query
(assert (not (and (= q1 120) (= q2 120))))
(check-sat)
(get-value (b1 b2 c q1 q2))
(reset)
; n12_one120
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const b1 Real)
(declare-const b2 Real)
(declare-const c Real)
(declare-const q1 Real)
(declare-const q2 Real)
; bar_domain
(assert (and (or (= b1 0) (= b1 1) (= b1 2) (= b1 3) (= b1 4) (= b1 5) (= b1 6) (= b1 7) (= b1 8) (= b1 9) (= b1 10) (= b1 11) (= b1 12)) (or (= b2 0) (= b2 1) (= b2 2) (= b2 3) (= b2 4) (= b2 5) (= b2 6) (= b2 7) (= b2 8) (= b2 9) (= b2 10) (= b2 11) (= b2 12))))
; use_once
(assert (<= (+ b1 b2) 12))
; one_enclosure
(assert (or (= c 1) (= c 2) (= c 3) (= c 4) (= c 5)))
; value_first
(assert (= q1 (+ (* 10 b1) (ite (= c 3) 100 0))))
; value_second
(assert (= q2 (+ (* 10 b2) (ite (= c 4) 100 0))))
; query
(assert (and (= q1 120) (= q2 0)))
(check-sat)
(get-value (b1 b2 c q1 q2))
(reset)
; n12_without_one120
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const b1 Real)
(declare-const b2 Real)
(declare-const c Real)
(declare-const q1 Real)
(declare-const q2 Real)
; bar_domain
(assert (and (or (= b1 0) (= b1 1) (= b1 2) (= b1 3) (= b1 4) (= b1 5) (= b1 6) (= b1 7) (= b1 8) (= b1 9) (= b1 10) (= b1 11) (= b1 12)) (or (= b2 0) (= b2 1) (= b2 2) (= b2 3) (= b2 4) (= b2 5) (= b2 6) (= b2 7) (= b2 8) (= b2 9) (= b2 10) (= b2 11) (= b2 12))))
; use_once
(assert (<= (+ b1 b2) 12))
; one_enclosure
(assert (or (= c 1) (= c 2) (= c 3) (= c 4) (= c 5)))
; value_first
(assert (= q1 (+ (* 10 b1) (ite (= c 3) 100 0))))
; value_second
(assert (= q2 (+ (* 10 b2) (ite (= c 4) 100 0))))
; query
(assert (not (and (= q1 120) (= q2 0))))
(check-sat)
(get-value (b1 b2 c q1 q2))
(reset)
; n12_block_one120
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const b1 Real)
(declare-const b2 Real)
(declare-const c Real)
(declare-const q1 Real)
(declare-const q2 Real)
; bar_domain
(assert (and (or (= b1 0) (= b1 1) (= b1 2) (= b1 3) (= b1 4) (= b1 5) (= b1 6) (= b1 7) (= b1 8) (= b1 9) (= b1 10) (= b1 11) (= b1 12)) (or (= b2 0) (= b2 1) (= b2 2) (= b2 3) (= b2 4) (= b2 5) (= b2 6) (= b2 7) (= b2 8) (= b2 9) (= b2 10) (= b2 11) (= b2 12))))
; use_once
(assert (<= (+ b1 b2) 12))
; one_enclosure
(assert (or (= c 1) (= c 2) (= c 3) (= c 4) (= c 5)))
; value_first
(assert (= q1 (+ (* 10 b1) (ite (= c 3) 100 0))))
; value_second
(assert (= q2 (+ (* 10 b2) (ite (= c 4) 100 0))))
; query
(assert (and (= q1 120) (= q2 0)))
; block0
(assert (not (and (= b1 2) (= b2 0) (= c 3) (= q1 120) (= q2 0))))
; block1
(assert (not (and (= b1 12) (= b2 0) (= c 1) (= q1 120) (= q2 0))))
; block2
(assert (not (and (= b1 12) (= b2 0) (= c 2) (= q1 120) (= q2 0))))
; block3
(assert (not (and (= b1 12) (= b2 0) (= c 5) (= q1 120) (= q2 0))))
(check-sat)
(reset)
; n12_one100
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const b1 Real)
(declare-const b2 Real)
(declare-const c Real)
(declare-const q1 Real)
(declare-const q2 Real)
; bar_domain
(assert (and (or (= b1 0) (= b1 1) (= b1 2) (= b1 3) (= b1 4) (= b1 5) (= b1 6) (= b1 7) (= b1 8) (= b1 9) (= b1 10) (= b1 11) (= b1 12)) (or (= b2 0) (= b2 1) (= b2 2) (= b2 3) (= b2 4) (= b2 5) (= b2 6) (= b2 7) (= b2 8) (= b2 9) (= b2 10) (= b2 11) (= b2 12))))
; use_once
(assert (<= (+ b1 b2) 12))
; one_enclosure
(assert (or (= c 1) (= c 2) (= c 3) (= c 4) (= c 5)))
; value_first
(assert (= q1 (+ (* 10 b1) (ite (= c 3) 100 0))))
; value_second
(assert (= q2 (+ (* 10 b2) (ite (= c 4) 100 0))))
; query
(assert (and (= q1 100) (= q2 0)))
(check-sat)
(get-value (b1 b2 c q1 q2))
(reset)
; n12_without_one100
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const b1 Real)
(declare-const b2 Real)
(declare-const c Real)
(declare-const q1 Real)
(declare-const q2 Real)
; bar_domain
(assert (and (or (= b1 0) (= b1 1) (= b1 2) (= b1 3) (= b1 4) (= b1 5) (= b1 6) (= b1 7) (= b1 8) (= b1 9) (= b1 10) (= b1 11) (= b1 12)) (or (= b2 0) (= b2 1) (= b2 2) (= b2 3) (= b2 4) (= b2 5) (= b2 6) (= b2 7) (= b2 8) (= b2 9) (= b2 10) (= b2 11) (= b2 12))))
; use_once
(assert (<= (+ b1 b2) 12))
; one_enclosure
(assert (or (= c 1) (= c 2) (= c 3) (= c 4) (= c 5)))
; value_first
(assert (= q1 (+ (* 10 b1) (ite (= c 3) 100 0))))
; value_second
(assert (= q2 (+ (* 10 b2) (ite (= c 4) 100 0))))
; query
(assert (not (and (= q1 100) (= q2 0))))
(check-sat)
(get-value (b1 b2 c q1 q2))
(reset)
; n12_block_one100
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const b1 Real)
(declare-const b2 Real)
(declare-const c Real)
(declare-const q1 Real)
(declare-const q2 Real)
; bar_domain
(assert (and (or (= b1 0) (= b1 1) (= b1 2) (= b1 3) (= b1 4) (= b1 5) (= b1 6) (= b1 7) (= b1 8) (= b1 9) (= b1 10) (= b1 11) (= b1 12)) (or (= b2 0) (= b2 1) (= b2 2) (= b2 3) (= b2 4) (= b2 5) (= b2 6) (= b2 7) (= b2 8) (= b2 9) (= b2 10) (= b2 11) (= b2 12))))
; use_once
(assert (<= (+ b1 b2) 12))
; one_enclosure
(assert (or (= c 1) (= c 2) (= c 3) (= c 4) (= c 5)))
; value_first
(assert (= q1 (+ (* 10 b1) (ite (= c 3) 100 0))))
; value_second
(assert (= q2 (+ (* 10 b2) (ite (= c 4) 100 0))))
; query
(assert (and (= q1 100) (= q2 0)))
; block0
(assert (not (and (= b1 0) (= b2 0) (= c 3) (= q1 100) (= q2 0))))
; block1
(assert (not (and (= b1 10) (= b2 0) (= c 1) (= q1 100) (= q2 0))))
; block2
(assert (not (and (= b1 10) (= b2 0) (= c 2) (= q1 100) (= q2 0))))
; block3
(assert (not (and (= b1 10) (= b2 0) (= c 5) (= q1 100) (= q2 0))))
(check-sat)
(reset)
; n12_two_positive
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const b1 Real)
(declare-const b2 Real)
(declare-const c Real)
(declare-const q1 Real)
(declare-const q2 Real)
; bar_domain
(assert (and (or (= b1 0) (= b1 1) (= b1 2) (= b1 3) (= b1 4) (= b1 5) (= b1 6) (= b1 7) (= b1 8) (= b1 9) (= b1 10) (= b1 11) (= b1 12)) (or (= b2 0) (= b2 1) (= b2 2) (= b2 3) (= b2 4) (= b2 5) (= b2 6) (= b2 7) (= b2 8) (= b2 9) (= b2 10) (= b2 11) (= b2 12))))
; use_once
(assert (<= (+ b1 b2) 12))
; one_enclosure
(assert (or (= c 1) (= c 2) (= c 3) (= c 4) (= c 5)))
; value_first
(assert (= q1 (+ (* 10 b1) (ite (= c 3) 100 0))))
; value_second
(assert (= q2 (+ (* 10 b2) (ite (= c 4) 100 0))))
; query
(assert (and (> q1 0) (> q2 0)))
(check-sat)
(get-value (b1 b2 c q1 q2))
(reset)
; n12_without_two_positive
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const b1 Real)
(declare-const b2 Real)
(declare-const c Real)
(declare-const q1 Real)
(declare-const q2 Real)
; bar_domain
(assert (and (or (= b1 0) (= b1 1) (= b1 2) (= b1 3) (= b1 4) (= b1 5) (= b1 6) (= b1 7) (= b1 8) (= b1 9) (= b1 10) (= b1 11) (= b1 12)) (or (= b2 0) (= b2 1) (= b2 2) (= b2 3) (= b2 4) (= b2 5) (= b2 6) (= b2 7) (= b2 8) (= b2 9) (= b2 10) (= b2 11) (= b2 12))))
; use_once
(assert (<= (+ b1 b2) 12))
; one_enclosure
(assert (or (= c 1) (= c 2) (= c 3) (= c 4) (= c 5)))
; value_first
(assert (= q1 (+ (* 10 b1) (ite (= c 3) 100 0))))
; value_second
(assert (= q2 (+ (* 10 b2) (ite (= c 4) 100 0))))
; query
(assert (not (and (> q1 0) (> q2 0))))
(check-sat)
(get-value (b1 b2 c q1 q2))
(reset)
; n12_sum220
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const b1 Real)
(declare-const b2 Real)
(declare-const c Real)
(declare-const q1 Real)
(declare-const q2 Real)
; bar_domain
(assert (and (or (= b1 0) (= b1 1) (= b1 2) (= b1 3) (= b1 4) (= b1 5) (= b1 6) (= b1 7) (= b1 8) (= b1 9) (= b1 10) (= b1 11) (= b1 12)) (or (= b2 0) (= b2 1) (= b2 2) (= b2 3) (= b2 4) (= b2 5) (= b2 6) (= b2 7) (= b2 8) (= b2 9) (= b2 10) (= b2 11) (= b2 12))))
; use_once
(assert (<= (+ b1 b2) 12))
; one_enclosure
(assert (or (= c 1) (= c 2) (= c 3) (= c 4) (= c 5)))
; value_first
(assert (= q1 (+ (* 10 b1) (ite (= c 3) 100 0))))
; value_second
(assert (= q2 (+ (* 10 b2) (ite (= c 4) 100 0))))
; query
(assert (= (+ q1 q2) 220))
(check-sat)
(get-value (b1 b2 c q1 q2))
(reset)
; n12_without_sum220
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const b1 Real)
(declare-const b2 Real)
(declare-const c Real)
(declare-const q1 Real)
(declare-const q2 Real)
; bar_domain
(assert (and (or (= b1 0) (= b1 1) (= b1 2) (= b1 3) (= b1 4) (= b1 5) (= b1 6) (= b1 7) (= b1 8) (= b1 9) (= b1 10) (= b1 11) (= b1 12)) (or (= b2 0) (= b2 1) (= b2 2) (= b2 3) (= b2 4) (= b2 5) (= b2 6) (= b2 7) (= b2 8) (= b2 9) (= b2 10) (= b2 11) (= b2 12))))
; use_once
(assert (<= (+ b1 b2) 12))
; one_enclosure
(assert (or (= c 1) (= c 2) (= c 3) (= c 4) (= c 5)))
; value_first
(assert (= q1 (+ (* 10 b1) (ite (= c 3) 100 0))))
; value_second
(assert (= q2 (+ (* 10 b2) (ite (= c 4) 100 0))))
; query
(assert (not (= (+ q1 q2) 220)))
(check-sat)
(get-value (b1 b2 c q1 q2))
(reset)
; n12_sum_over220
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const b1 Real)
(declare-const b2 Real)
(declare-const c Real)
(declare-const q1 Real)
(declare-const q2 Real)
; bar_domain
(assert (and (or (= b1 0) (= b1 1) (= b1 2) (= b1 3) (= b1 4) (= b1 5) (= b1 6) (= b1 7) (= b1 8) (= b1 9) (= b1 10) (= b1 11) (= b1 12)) (or (= b2 0) (= b2 1) (= b2 2) (= b2 3) (= b2 4) (= b2 5) (= b2 6) (= b2 7) (= b2 8) (= b2 9) (= b2 10) (= b2 11) (= b2 12))))
; use_once
(assert (<= (+ b1 b2) 12))
; one_enclosure
(assert (or (= c 1) (= c 2) (= c 3) (= c 4) (= c 5)))
; value_first
(assert (= q1 (+ (* 10 b1) (ite (= c 3) 100 0))))
; value_second
(assert (= q2 (+ (* 10 b2) (ite (= c 4) 100 0))))
; query
(assert (> (+ q1 q2) 220))
(check-sat)
(reset)
; n12_without_sum_over220
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const b1 Real)
(declare-const b2 Real)
(declare-const c Real)
(declare-const q1 Real)
(declare-const q2 Real)
; bar_domain
(assert (and (or (= b1 0) (= b1 1) (= b1 2) (= b1 3) (= b1 4) (= b1 5) (= b1 6) (= b1 7) (= b1 8) (= b1 9) (= b1 10) (= b1 11) (= b1 12)) (or (= b2 0) (= b2 1) (= b2 2) (= b2 3) (= b2 4) (= b2 5) (= b2 6) (= b2 7) (= b2 8) (= b2 9) (= b2 10) (= b2 11) (= b2 12))))
; use_once
(assert (<= (+ b1 b2) 12))
; one_enclosure
(assert (or (= c 1) (= c 2) (= c 3) (= c 4) (= c 5)))
; value_first
(assert (= q1 (+ (* 10 b1) (ite (= c 3) 100 0))))
; value_second
(assert (= q2 (+ (* 10 b2) (ite (= c 4) 100 0))))
; query
(assert (not (> (+ q1 q2) 220)))
(check-sat)
(get-value (b1 b2 c q1 q2))
(reset)
; n12_replacing100
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const b1 Real)
(declare-const b2 Real)
(declare-const c Real)
(declare-const q1 Real)
(declare-const q2 Real)
; bar_domain
(assert (and (or (= b1 0) (= b1 1) (= b1 2) (= b1 3) (= b1 4) (= b1 5) (= b1 6) (= b1 7) (= b1 8) (= b1 9) (= b1 10) (= b1 11) (= b1 12)) (or (= b2 0) (= b2 1) (= b2 2) (= b2 3) (= b2 4) (= b2 5) (= b2 6) (= b2 7) (= b2 8) (= b2 9) (= b2 10) (= b2 11) (= b2 12))))
; use_once
(assert (<= (+ b1 b2) 12))
; one_enclosure
(assert (or (= c 1) (= c 2) (= c 3) (= c 4) (= c 5)))
; value_first
(assert (= q1 (+ (* 10 b1) (ite (= c 3) 100 0))))
; value_second
(assert (= q2 (+ (* 10 b2) (ite (= c 4) 100 0))))
; query
(assert (and (= c 3) (= q1 100) (= q2 0)))
(check-sat)
(get-value (b1 b2 c q1 q2))
(reset)
; n12_without_replacing100
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const b1 Real)
(declare-const b2 Real)
(declare-const c Real)
(declare-const q1 Real)
(declare-const q2 Real)
; bar_domain
(assert (and (or (= b1 0) (= b1 1) (= b1 2) (= b1 3) (= b1 4) (= b1 5) (= b1 6) (= b1 7) (= b1 8) (= b1 9) (= b1 10) (= b1 11) (= b1 12)) (or (= b2 0) (= b2 1) (= b2 2) (= b2 3) (= b2 4) (= b2 5) (= b2 6) (= b2 7) (= b2 8) (= b2 9) (= b2 10) (= b2 11) (= b2 12))))
; use_once
(assert (<= (+ b1 b2) 12))
; one_enclosure
(assert (or (= c 1) (= c 2) (= c 3) (= c 4) (= c 5)))
; value_first
(assert (= q1 (+ (* 10 b1) (ite (= c 3) 100 0))))
; value_second
(assert (= q2 (+ (* 10 b2) (ite (= c 4) 100 0))))
; query
(assert (not (and (= c 3) (= q1 100) (= q2 0))))
(check-sat)
(get-value (b1 b2 c q1 q2))
(reset)
; n12_block_replacing100
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const b1 Real)
(declare-const b2 Real)
(declare-const c Real)
(declare-const q1 Real)
(declare-const q2 Real)
; bar_domain
(assert (and (or (= b1 0) (= b1 1) (= b1 2) (= b1 3) (= b1 4) (= b1 5) (= b1 6) (= b1 7) (= b1 8) (= b1 9) (= b1 10) (= b1 11) (= b1 12)) (or (= b2 0) (= b2 1) (= b2 2) (= b2 3) (= b2 4) (= b2 5) (= b2 6) (= b2 7) (= b2 8) (= b2 9) (= b2 10) (= b2 11) (= b2 12))))
; use_once
(assert (<= (+ b1 b2) 12))
; one_enclosure
(assert (or (= c 1) (= c 2) (= c 3) (= c 4) (= c 5)))
; value_first
(assert (= q1 (+ (* 10 b1) (ite (= c 3) 100 0))))
; value_second
(assert (= q2 (+ (* 10 b2) (ite (= c 4) 100 0))))
; query
(assert (and (= c 3) (= q1 100) (= q2 0)))
; block0
(assert (not (and (= b1 0) (= b2 0) (= c 3) (= q1 100) (= q2 0))))
(check-sat)
(reset)
; n13_base
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const b1 Real)
(declare-const b2 Real)
(declare-const c Real)
(declare-const q1 Real)
(declare-const q2 Real)
; bar_domain
(assert (and (or (= b1 0) (= b1 1) (= b1 2) (= b1 3) (= b1 4) (= b1 5) (= b1 6) (= b1 7) (= b1 8) (= b1 9) (= b1 10) (= b1 11) (= b1 12) (= b1 13)) (or (= b2 0) (= b2 1) (= b2 2) (= b2 3) (= b2 4) (= b2 5) (= b2 6) (= b2 7) (= b2 8) (= b2 9) (= b2 10) (= b2 11) (= b2 12) (= b2 13))))
; use_once
(assert (<= (+ b1 b2) 13))
; one_enclosure
(assert (or (= c 1) (= c 2) (= c 3) (= c 4) (= c 5)))
; value_first
(assert (= q1 (+ (* 10 b1) (ite (= c 3) 100 0))))
; value_second
(assert (= q2 (+ (* 10 b2) (ite (= c 4) 100 0))))
(check-sat)
(get-value (b1 b2 c q1 q2))
(reset)
; n13_duplicate
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const b1 Real)
(declare-const b2 Real)
(declare-const c Real)
(declare-const q1 Real)
(declare-const q2 Real)
; bar_domain
(assert (and (or (= b1 0) (= b1 1) (= b1 2) (= b1 3) (= b1 4) (= b1 5) (= b1 6) (= b1 7) (= b1 8) (= b1 9) (= b1 10) (= b1 11) (= b1 12) (= b1 13)) (or (= b2 0) (= b2 1) (= b2 2) (= b2 3) (= b2 4) (= b2 5) (= b2 6) (= b2 7) (= b2 8) (= b2 9) (= b2 10) (= b2 11) (= b2 12) (= b2 13))))
; use_once
(assert (<= (+ b1 b2) 13))
; one_enclosure
(assert (or (= c 1) (= c 2) (= c 3) (= c 4) (= c 5)))
; value_first
(assert (= q1 (+ (* 10 b1) (ite (= c 3) 100 0))))
; value_second
(assert (= q2 (+ (* 10 b2) (ite (= c 4) 100 0))))
; query
(assert (and (= q1 120) (= q2 120)))
(check-sat)
(reset)
; n13_without_duplicate
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const b1 Real)
(declare-const b2 Real)
(declare-const c Real)
(declare-const q1 Real)
(declare-const q2 Real)
; bar_domain
(assert (and (or (= b1 0) (= b1 1) (= b1 2) (= b1 3) (= b1 4) (= b1 5) (= b1 6) (= b1 7) (= b1 8) (= b1 9) (= b1 10) (= b1 11) (= b1 12) (= b1 13)) (or (= b2 0) (= b2 1) (= b2 2) (= b2 3) (= b2 4) (= b2 5) (= b2 6) (= b2 7) (= b2 8) (= b2 9) (= b2 10) (= b2 11) (= b2 12) (= b2 13))))
; use_once
(assert (<= (+ b1 b2) 13))
; one_enclosure
(assert (or (= c 1) (= c 2) (= c 3) (= c 4) (= c 5)))
; value_first
(assert (= q1 (+ (* 10 b1) (ite (= c 3) 100 0))))
; value_second
(assert (= q2 (+ (* 10 b2) (ite (= c 4) 100 0))))
; query
(assert (not (and (= q1 120) (= q2 120))))
(check-sat)
(get-value (b1 b2 c q1 q2))
(reset)
; n13_no_hundred
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const b1 Real)
(declare-const b2 Real)
(declare-const c Real)
(declare-const q1 Real)
(declare-const q2 Real)
; bar_domain
(assert (and (or (= b1 0) (= b1 1) (= b1 2) (= b1 3) (= b1 4) (= b1 5) (= b1 6) (= b1 7) (= b1 8) (= b1 9) (= b1 10) (= b1 11) (= b1 12) (= b1 13)) (or (= b2 0) (= b2 1) (= b2 2) (= b2 3) (= b2 4) (= b2 5) (= b2 6) (= b2 7) (= b2 8) (= b2 9) (= b2 10) (= b2 11) (= b2 12) (= b2 13))))
; use_once
(assert (<= (+ b1 b2) 13))
; one_enclosure
(assert (or (= c 1) (= c 2) (= c 3) (= c 4) (= c 5)))
; value_first
(assert (= q1 (+ (* 10 b1) (ite (= c 3) 100 0))))
; value_second
(assert (= q2 (+ (* 10 b2) (ite (= c 4) 100 0))))
; independent
(assert (or (= c 1) (= c 2) (= c 5)))
(check-sat)
(get-value (b1 b2 c q1 q2))
(reset)
; n13_no_hundred_duplicate
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const b1 Real)
(declare-const b2 Real)
(declare-const c Real)
(declare-const q1 Real)
(declare-const q2 Real)
; bar_domain
(assert (and (or (= b1 0) (= b1 1) (= b1 2) (= b1 3) (= b1 4) (= b1 5) (= b1 6) (= b1 7) (= b1 8) (= b1 9) (= b1 10) (= b1 11) (= b1 12) (= b1 13)) (or (= b2 0) (= b2 1) (= b2 2) (= b2 3) (= b2 4) (= b2 5) (= b2 6) (= b2 7) (= b2 8) (= b2 9) (= b2 10) (= b2 11) (= b2 12) (= b2 13))))
; use_once
(assert (<= (+ b1 b2) 13))
; one_enclosure
(assert (or (= c 1) (= c 2) (= c 3) (= c 4) (= c 5)))
; value_first
(assert (= q1 (+ (* 10 b1) (ite (= c 3) 100 0))))
; value_second
(assert (= q2 (+ (* 10 b2) (ite (= c 4) 100 0))))
; independent
(assert (or (= c 1) (= c 2) (= c 5)))
; query
(assert (and (= q1 120) (= q2 120)))
(check-sat)
(reset)
; n13_no_hundred_free
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const b1 Real)
(declare-const b2 Real)
(declare-const c Real)
(declare-const q1 Real)
(declare-const q2 Real)
; bar_domain
(assert (and (or (= b1 0) (= b1 1) (= b1 2) (= b1 3) (= b1 4) (= b1 5) (= b1 6) (= b1 7) (= b1 8) (= b1 9) (= b1 10) (= b1 11) (= b1 12) (= b1 13)) (or (= b2 0) (= b2 1) (= b2 2) (= b2 3) (= b2 4) (= b2 5) (= b2 6) (= b2 7) (= b2 8) (= b2 9) (= b2 10) (= b2 11) (= b2 12) (= b2 13))))
; use_once
(assert (<= (+ b1 b2) 13))
; one_enclosure
(assert (or (= c 1) (= c 2) (= c 3) (= c 4) (= c 5)))
; value_first
(assert (= q1 (+ (* 10 b1) (ite (= c 3) 100 0))))
; value_second
(assert (= q2 (+ (* 10 b2) (ite (= c 4) 100 0))))
; independent
(assert (or (= c 1) (= c 2) (= c 5)))
; query
(assert (not (and (= q1 120) (= q2 120))))
(check-sat)
(get-value (b1 b2 c q1 q2))
(reset)
; n14_base
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const b1 Real)
(declare-const b2 Real)
(declare-const c Real)
(declare-const q1 Real)
(declare-const q2 Real)
; bar_domain
(assert (and (or (= b1 0) (= b1 1) (= b1 2) (= b1 3) (= b1 4) (= b1 5) (= b1 6) (= b1 7) (= b1 8) (= b1 9) (= b1 10) (= b1 11) (= b1 12) (= b1 13) (= b1 14)) (or (= b2 0) (= b2 1) (= b2 2) (= b2 3) (= b2 4) (= b2 5) (= b2 6) (= b2 7) (= b2 8) (= b2 9) (= b2 10) (= b2 11) (= b2 12) (= b2 13) (= b2 14))))
; use_once
(assert (<= (+ b1 b2) 14))
; one_enclosure
(assert (or (= c 1) (= c 2) (= c 3) (= c 4) (= c 5)))
; value_first
(assert (= q1 (+ (* 10 b1) (ite (= c 3) 100 0))))
; value_second
(assert (= q2 (+ (* 10 b2) (ite (= c 4) 100 0))))
(check-sat)
(get-value (b1 b2 c q1 q2))
(reset)
; n14_duplicate
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const b1 Real)
(declare-const b2 Real)
(declare-const c Real)
(declare-const q1 Real)
(declare-const q2 Real)
; bar_domain
(assert (and (or (= b1 0) (= b1 1) (= b1 2) (= b1 3) (= b1 4) (= b1 5) (= b1 6) (= b1 7) (= b1 8) (= b1 9) (= b1 10) (= b1 11) (= b1 12) (= b1 13) (= b1 14)) (or (= b2 0) (= b2 1) (= b2 2) (= b2 3) (= b2 4) (= b2 5) (= b2 6) (= b2 7) (= b2 8) (= b2 9) (= b2 10) (= b2 11) (= b2 12) (= b2 13) (= b2 14))))
; use_once
(assert (<= (+ b1 b2) 14))
; one_enclosure
(assert (or (= c 1) (= c 2) (= c 3) (= c 4) (= c 5)))
; value_first
(assert (= q1 (+ (* 10 b1) (ite (= c 3) 100 0))))
; value_second
(assert (= q2 (+ (* 10 b2) (ite (= c 4) 100 0))))
; query
(assert (and (= q1 120) (= q2 120)))
(check-sat)
(get-value (b1 b2 c q1 q2))
(reset)
; n14_without_duplicate
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const b1 Real)
(declare-const b2 Real)
(declare-const c Real)
(declare-const q1 Real)
(declare-const q2 Real)
; bar_domain
(assert (and (or (= b1 0) (= b1 1) (= b1 2) (= b1 3) (= b1 4) (= b1 5) (= b1 6) (= b1 7) (= b1 8) (= b1 9) (= b1 10) (= b1 11) (= b1 12) (= b1 13) (= b1 14)) (or (= b2 0) (= b2 1) (= b2 2) (= b2 3) (= b2 4) (= b2 5) (= b2 6) (= b2 7) (= b2 8) (= b2 9) (= b2 10) (= b2 11) (= b2 12) (= b2 13) (= b2 14))))
; use_once
(assert (<= (+ b1 b2) 14))
; one_enclosure
(assert (or (= c 1) (= c 2) (= c 3) (= c 4) (= c 5)))
; value_first
(assert (= q1 (+ (* 10 b1) (ite (= c 3) 100 0))))
; value_second
(assert (= q2 (+ (* 10 b2) (ite (= c 4) 100 0))))
; query
(assert (not (and (= q1 120) (= q2 120))))
(check-sat)
(get-value (b1 b2 c q1 q2))
(reset)
; n14_block_duplicate
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const b1 Real)
(declare-const b2 Real)
(declare-const c Real)
(declare-const q1 Real)
(declare-const q2 Real)
; bar_domain
(assert (and (or (= b1 0) (= b1 1) (= b1 2) (= b1 3) (= b1 4) (= b1 5) (= b1 6) (= b1 7) (= b1 8) (= b1 9) (= b1 10) (= b1 11) (= b1 12) (= b1 13) (= b1 14)) (or (= b2 0) (= b2 1) (= b2 2) (= b2 3) (= b2 4) (= b2 5) (= b2 6) (= b2 7) (= b2 8) (= b2 9) (= b2 10) (= b2 11) (= b2 12) (= b2 13) (= b2 14))))
; use_once
(assert (<= (+ b1 b2) 14))
; one_enclosure
(assert (or (= c 1) (= c 2) (= c 3) (= c 4) (= c 5)))
; value_first
(assert (= q1 (+ (* 10 b1) (ite (= c 3) 100 0))))
; value_second
(assert (= q2 (+ (* 10 b2) (ite (= c 4) 100 0))))
; query
(assert (and (= q1 120) (= q2 120)))
; block0
(assert (not (and (= b1 2) (= b2 12) (= c 3) (= q1 120) (= q2 120))))
; block1
(assert (not (and (= b1 12) (= b2 2) (= c 4) (= q1 120) (= q2 120))))
(check-sat)
(reset)
; n14_no_hundred
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const b1 Real)
(declare-const b2 Real)
(declare-const c Real)
(declare-const q1 Real)
(declare-const q2 Real)
; bar_domain
(assert (and (or (= b1 0) (= b1 1) (= b1 2) (= b1 3) (= b1 4) (= b1 5) (= b1 6) (= b1 7) (= b1 8) (= b1 9) (= b1 10) (= b1 11) (= b1 12) (= b1 13) (= b1 14)) (or (= b2 0) (= b2 1) (= b2 2) (= b2 3) (= b2 4) (= b2 5) (= b2 6) (= b2 7) (= b2 8) (= b2 9) (= b2 10) (= b2 11) (= b2 12) (= b2 13) (= b2 14))))
; use_once
(assert (<= (+ b1 b2) 14))
; one_enclosure
(assert (or (= c 1) (= c 2) (= c 3) (= c 4) (= c 5)))
; value_first
(assert (= q1 (+ (* 10 b1) (ite (= c 3) 100 0))))
; value_second
(assert (= q2 (+ (* 10 b2) (ite (= c 4) 100 0))))
; independent
(assert (or (= c 1) (= c 2) (= c 5)))
(check-sat)
(get-value (b1 b2 c q1 q2))
(reset)
; n14_no_hundred_duplicate
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const b1 Real)
(declare-const b2 Real)
(declare-const c Real)
(declare-const q1 Real)
(declare-const q2 Real)
; bar_domain
(assert (and (or (= b1 0) (= b1 1) (= b1 2) (= b1 3) (= b1 4) (= b1 5) (= b1 6) (= b1 7) (= b1 8) (= b1 9) (= b1 10) (= b1 11) (= b1 12) (= b1 13) (= b1 14)) (or (= b2 0) (= b2 1) (= b2 2) (= b2 3) (= b2 4) (= b2 5) (= b2 6) (= b2 7) (= b2 8) (= b2 9) (= b2 10) (= b2 11) (= b2 12) (= b2 13) (= b2 14))))
; use_once
(assert (<= (+ b1 b2) 14))
; one_enclosure
(assert (or (= c 1) (= c 2) (= c 3) (= c 4) (= c 5)))
; value_first
(assert (= q1 (+ (* 10 b1) (ite (= c 3) 100 0))))
; value_second
(assert (= q2 (+ (* 10 b2) (ite (= c 4) 100 0))))
; independent
(assert (or (= c 1) (= c 2) (= c 5)))
; query
(assert (and (= q1 120) (= q2 120)))
(check-sat)
(reset)
; n14_no_hundred_free
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const b1 Real)
(declare-const b2 Real)
(declare-const c Real)
(declare-const q1 Real)
(declare-const q2 Real)
; bar_domain
(assert (and (or (= b1 0) (= b1 1) (= b1 2) (= b1 3) (= b1 4) (= b1 5) (= b1 6) (= b1 7) (= b1 8) (= b1 9) (= b1 10) (= b1 11) (= b1 12) (= b1 13) (= b1 14)) (or (= b2 0) (= b2 1) (= b2 2) (= b2 3) (= b2 4) (= b2 5) (= b2 6) (= b2 7) (= b2 8) (= b2 9) (= b2 10) (= b2 11) (= b2 12) (= b2 13) (= b2 14))))
; use_once
(assert (<= (+ b1 b2) 14))
; one_enclosure
(assert (or (= c 1) (= c 2) (= c 3) (= c 4) (= c 5)))
; value_first
(assert (= q1 (+ (* 10 b1) (ite (= c 3) 100 0))))
; value_second
(assert (= q2 (+ (* 10 b2) (ite (= c 4) 100 0))))
; independent
(assert (or (= c 1) (= c 2) (= c 5)))
; query
(assert (not (and (= q1 120) (= q2 120))))
(check-sat)
(get-value (b1 b2 c q1 q2))
(reset)
; n23_base
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const b1 Real)
(declare-const b2 Real)
(declare-const c Real)
(declare-const q1 Real)
(declare-const q2 Real)
; bar_domain
(assert (and (or (= b1 0) (= b1 1) (= b1 2) (= b1 3) (= b1 4) (= b1 5) (= b1 6) (= b1 7) (= b1 8) (= b1 9) (= b1 10) (= b1 11) (= b1 12) (= b1 13) (= b1 14) (= b1 15) (= b1 16) (= b1 17) (= b1 18) (= b1 19) (= b1 20) (= b1 21) (= b1 22) (= b1 23)) (or (= b2 0) (= b2 1) (= b2 2) (= b2 3) (= b2 4) (= b2 5) (= b2 6) (= b2 7) (= b2 8) (= b2 9) (= b2 10) (= b2 11) (= b2 12) (= b2 13) (= b2 14) (= b2 15) (= b2 16) (= b2 17) (= b2 18) (= b2 19) (= b2 20) (= b2 21) (= b2 22) (= b2 23))))
; use_once
(assert (<= (+ b1 b2) 23))
; one_enclosure
(assert (or (= c 1) (= c 2) (= c 3) (= c 4) (= c 5)))
; value_first
(assert (= q1 (+ (* 10 b1) (ite (= c 3) 100 0))))
; value_second
(assert (= q2 (+ (* 10 b2) (ite (= c 4) 100 0))))
(check-sat)
(get-value (b1 b2 c q1 q2))
(reset)
; n23_duplicate
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const b1 Real)
(declare-const b2 Real)
(declare-const c Real)
(declare-const q1 Real)
(declare-const q2 Real)
; bar_domain
(assert (and (or (= b1 0) (= b1 1) (= b1 2) (= b1 3) (= b1 4) (= b1 5) (= b1 6) (= b1 7) (= b1 8) (= b1 9) (= b1 10) (= b1 11) (= b1 12) (= b1 13) (= b1 14) (= b1 15) (= b1 16) (= b1 17) (= b1 18) (= b1 19) (= b1 20) (= b1 21) (= b1 22) (= b1 23)) (or (= b2 0) (= b2 1) (= b2 2) (= b2 3) (= b2 4) (= b2 5) (= b2 6) (= b2 7) (= b2 8) (= b2 9) (= b2 10) (= b2 11) (= b2 12) (= b2 13) (= b2 14) (= b2 15) (= b2 16) (= b2 17) (= b2 18) (= b2 19) (= b2 20) (= b2 21) (= b2 22) (= b2 23))))
; use_once
(assert (<= (+ b1 b2) 23))
; one_enclosure
(assert (or (= c 1) (= c 2) (= c 3) (= c 4) (= c 5)))
; value_first
(assert (= q1 (+ (* 10 b1) (ite (= c 3) 100 0))))
; value_second
(assert (= q2 (+ (* 10 b2) (ite (= c 4) 100 0))))
; query
(assert (and (= q1 120) (= q2 120)))
(check-sat)
(get-value (b1 b2 c q1 q2))
(reset)
; n23_without_duplicate
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const b1 Real)
(declare-const b2 Real)
(declare-const c Real)
(declare-const q1 Real)
(declare-const q2 Real)
; bar_domain
(assert (and (or (= b1 0) (= b1 1) (= b1 2) (= b1 3) (= b1 4) (= b1 5) (= b1 6) (= b1 7) (= b1 8) (= b1 9) (= b1 10) (= b1 11) (= b1 12) (= b1 13) (= b1 14) (= b1 15) (= b1 16) (= b1 17) (= b1 18) (= b1 19) (= b1 20) (= b1 21) (= b1 22) (= b1 23)) (or (= b2 0) (= b2 1) (= b2 2) (= b2 3) (= b2 4) (= b2 5) (= b2 6) (= b2 7) (= b2 8) (= b2 9) (= b2 10) (= b2 11) (= b2 12) (= b2 13) (= b2 14) (= b2 15) (= b2 16) (= b2 17) (= b2 18) (= b2 19) (= b2 20) (= b2 21) (= b2 22) (= b2 23))))
; use_once
(assert (<= (+ b1 b2) 23))
; one_enclosure
(assert (or (= c 1) (= c 2) (= c 3) (= c 4) (= c 5)))
; value_first
(assert (= q1 (+ (* 10 b1) (ite (= c 3) 100 0))))
; value_second
(assert (= q2 (+ (* 10 b2) (ite (= c 4) 100 0))))
; query
(assert (not (and (= q1 120) (= q2 120))))
(check-sat)
(get-value (b1 b2 c q1 q2))
(reset)
; n23_block_duplicate
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const b1 Real)
(declare-const b2 Real)
(declare-const c Real)
(declare-const q1 Real)
(declare-const q2 Real)
; bar_domain
(assert (and (or (= b1 0) (= b1 1) (= b1 2) (= b1 3) (= b1 4) (= b1 5) (= b1 6) (= b1 7) (= b1 8) (= b1 9) (= b1 10) (= b1 11) (= b1 12) (= b1 13) (= b1 14) (= b1 15) (= b1 16) (= b1 17) (= b1 18) (= b1 19) (= b1 20) (= b1 21) (= b1 22) (= b1 23)) (or (= b2 0) (= b2 1) (= b2 2) (= b2 3) (= b2 4) (= b2 5) (= b2 6) (= b2 7) (= b2 8) (= b2 9) (= b2 10) (= b2 11) (= b2 12) (= b2 13) (= b2 14) (= b2 15) (= b2 16) (= b2 17) (= b2 18) (= b2 19) (= b2 20) (= b2 21) (= b2 22) (= b2 23))))
; use_once
(assert (<= (+ b1 b2) 23))
; one_enclosure
(assert (or (= c 1) (= c 2) (= c 3) (= c 4) (= c 5)))
; value_first
(assert (= q1 (+ (* 10 b1) (ite (= c 3) 100 0))))
; value_second
(assert (= q2 (+ (* 10 b2) (ite (= c 4) 100 0))))
; query
(assert (and (= q1 120) (= q2 120)))
; block0
(assert (not (and (= b1 2) (= b2 12) (= c 3) (= q1 120) (= q2 120))))
; block1
(assert (not (and (= b1 12) (= b2 2) (= c 4) (= q1 120) (= q2 120))))
(check-sat)
(reset)
; n23_no_hundred
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const b1 Real)
(declare-const b2 Real)
(declare-const c Real)
(declare-const q1 Real)
(declare-const q2 Real)
; bar_domain
(assert (and (or (= b1 0) (= b1 1) (= b1 2) (= b1 3) (= b1 4) (= b1 5) (= b1 6) (= b1 7) (= b1 8) (= b1 9) (= b1 10) (= b1 11) (= b1 12) (= b1 13) (= b1 14) (= b1 15) (= b1 16) (= b1 17) (= b1 18) (= b1 19) (= b1 20) (= b1 21) (= b1 22) (= b1 23)) (or (= b2 0) (= b2 1) (= b2 2) (= b2 3) (= b2 4) (= b2 5) (= b2 6) (= b2 7) (= b2 8) (= b2 9) (= b2 10) (= b2 11) (= b2 12) (= b2 13) (= b2 14) (= b2 15) (= b2 16) (= b2 17) (= b2 18) (= b2 19) (= b2 20) (= b2 21) (= b2 22) (= b2 23))))
; use_once
(assert (<= (+ b1 b2) 23))
; one_enclosure
(assert (or (= c 1) (= c 2) (= c 3) (= c 4) (= c 5)))
; value_first
(assert (= q1 (+ (* 10 b1) (ite (= c 3) 100 0))))
; value_second
(assert (= q2 (+ (* 10 b2) (ite (= c 4) 100 0))))
; independent
(assert (or (= c 1) (= c 2) (= c 5)))
(check-sat)
(get-value (b1 b2 c q1 q2))
(reset)
; n23_no_hundred_duplicate
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const b1 Real)
(declare-const b2 Real)
(declare-const c Real)
(declare-const q1 Real)
(declare-const q2 Real)
; bar_domain
(assert (and (or (= b1 0) (= b1 1) (= b1 2) (= b1 3) (= b1 4) (= b1 5) (= b1 6) (= b1 7) (= b1 8) (= b1 9) (= b1 10) (= b1 11) (= b1 12) (= b1 13) (= b1 14) (= b1 15) (= b1 16) (= b1 17) (= b1 18) (= b1 19) (= b1 20) (= b1 21) (= b1 22) (= b1 23)) (or (= b2 0) (= b2 1) (= b2 2) (= b2 3) (= b2 4) (= b2 5) (= b2 6) (= b2 7) (= b2 8) (= b2 9) (= b2 10) (= b2 11) (= b2 12) (= b2 13) (= b2 14) (= b2 15) (= b2 16) (= b2 17) (= b2 18) (= b2 19) (= b2 20) (= b2 21) (= b2 22) (= b2 23))))
; use_once
(assert (<= (+ b1 b2) 23))
; one_enclosure
(assert (or (= c 1) (= c 2) (= c 3) (= c 4) (= c 5)))
; value_first
(assert (= q1 (+ (* 10 b1) (ite (= c 3) 100 0))))
; value_second
(assert (= q2 (+ (* 10 b2) (ite (= c 4) 100 0))))
; independent
(assert (or (= c 1) (= c 2) (= c 5)))
; query
(assert (and (= q1 120) (= q2 120)))
(check-sat)
(reset)
; n23_no_hundred_free
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const b1 Real)
(declare-const b2 Real)
(declare-const c Real)
(declare-const q1 Real)
(declare-const q2 Real)
; bar_domain
(assert (and (or (= b1 0) (= b1 1) (= b1 2) (= b1 3) (= b1 4) (= b1 5) (= b1 6) (= b1 7) (= b1 8) (= b1 9) (= b1 10) (= b1 11) (= b1 12) (= b1 13) (= b1 14) (= b1 15) (= b1 16) (= b1 17) (= b1 18) (= b1 19) (= b1 20) (= b1 21) (= b1 22) (= b1 23)) (or (= b2 0) (= b2 1) (= b2 2) (= b2 3) (= b2 4) (= b2 5) (= b2 6) (= b2 7) (= b2 8) (= b2 9) (= b2 10) (= b2 11) (= b2 12) (= b2 13) (= b2 14) (= b2 15) (= b2 16) (= b2 17) (= b2 18) (= b2 19) (= b2 20) (= b2 21) (= b2 22) (= b2 23))))
; use_once
(assert (<= (+ b1 b2) 23))
; one_enclosure
(assert (or (= c 1) (= c 2) (= c 3) (= c 4) (= c 5)))
; value_first
(assert (= q1 (+ (* 10 b1) (ite (= c 3) 100 0))))
; value_second
(assert (= q2 (+ (* 10 b2) (ite (= c 4) 100 0))))
; independent
(assert (or (= c 1) (= c 2) (= c 5)))
; query
(assert (not (and (= q1 120) (= q2 120))))
(check-sat)
(get-value (b1 b2 c q1 q2))
(reset)
; n24_base
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const b1 Real)
(declare-const b2 Real)
(declare-const c Real)
(declare-const q1 Real)
(declare-const q2 Real)
; bar_domain
(assert (and (or (= b1 0) (= b1 1) (= b1 2) (= b1 3) (= b1 4) (= b1 5) (= b1 6) (= b1 7) (= b1 8) (= b1 9) (= b1 10) (= b1 11) (= b1 12) (= b1 13) (= b1 14) (= b1 15) (= b1 16) (= b1 17) (= b1 18) (= b1 19) (= b1 20) (= b1 21) (= b1 22) (= b1 23) (= b1 24)) (or (= b2 0) (= b2 1) (= b2 2) (= b2 3) (= b2 4) (= b2 5) (= b2 6) (= b2 7) (= b2 8) (= b2 9) (= b2 10) (= b2 11) (= b2 12) (= b2 13) (= b2 14) (= b2 15) (= b2 16) (= b2 17) (= b2 18) (= b2 19) (= b2 20) (= b2 21) (= b2 22) (= b2 23) (= b2 24))))
; use_once
(assert (<= (+ b1 b2) 24))
; one_enclosure
(assert (or (= c 1) (= c 2) (= c 3) (= c 4) (= c 5)))
; value_first
(assert (= q1 (+ (* 10 b1) (ite (= c 3) 100 0))))
; value_second
(assert (= q2 (+ (* 10 b2) (ite (= c 4) 100 0))))
(check-sat)
(get-value (b1 b2 c q1 q2))
(reset)
; n24_duplicate
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const b1 Real)
(declare-const b2 Real)
(declare-const c Real)
(declare-const q1 Real)
(declare-const q2 Real)
; bar_domain
(assert (and (or (= b1 0) (= b1 1) (= b1 2) (= b1 3) (= b1 4) (= b1 5) (= b1 6) (= b1 7) (= b1 8) (= b1 9) (= b1 10) (= b1 11) (= b1 12) (= b1 13) (= b1 14) (= b1 15) (= b1 16) (= b1 17) (= b1 18) (= b1 19) (= b1 20) (= b1 21) (= b1 22) (= b1 23) (= b1 24)) (or (= b2 0) (= b2 1) (= b2 2) (= b2 3) (= b2 4) (= b2 5) (= b2 6) (= b2 7) (= b2 8) (= b2 9) (= b2 10) (= b2 11) (= b2 12) (= b2 13) (= b2 14) (= b2 15) (= b2 16) (= b2 17) (= b2 18) (= b2 19) (= b2 20) (= b2 21) (= b2 22) (= b2 23) (= b2 24))))
; use_once
(assert (<= (+ b1 b2) 24))
; one_enclosure
(assert (or (= c 1) (= c 2) (= c 3) (= c 4) (= c 5)))
; value_first
(assert (= q1 (+ (* 10 b1) (ite (= c 3) 100 0))))
; value_second
(assert (= q2 (+ (* 10 b2) (ite (= c 4) 100 0))))
; query
(assert (and (= q1 120) (= q2 120)))
(check-sat)
(get-value (b1 b2 c q1 q2))
(reset)
; n24_without_duplicate
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const b1 Real)
(declare-const b2 Real)
(declare-const c Real)
(declare-const q1 Real)
(declare-const q2 Real)
; bar_domain
(assert (and (or (= b1 0) (= b1 1) (= b1 2) (= b1 3) (= b1 4) (= b1 5) (= b1 6) (= b1 7) (= b1 8) (= b1 9) (= b1 10) (= b1 11) (= b1 12) (= b1 13) (= b1 14) (= b1 15) (= b1 16) (= b1 17) (= b1 18) (= b1 19) (= b1 20) (= b1 21) (= b1 22) (= b1 23) (= b1 24)) (or (= b2 0) (= b2 1) (= b2 2) (= b2 3) (= b2 4) (= b2 5) (= b2 6) (= b2 7) (= b2 8) (= b2 9) (= b2 10) (= b2 11) (= b2 12) (= b2 13) (= b2 14) (= b2 15) (= b2 16) (= b2 17) (= b2 18) (= b2 19) (= b2 20) (= b2 21) (= b2 22) (= b2 23) (= b2 24))))
; use_once
(assert (<= (+ b1 b2) 24))
; one_enclosure
(assert (or (= c 1) (= c 2) (= c 3) (= c 4) (= c 5)))
; value_first
(assert (= q1 (+ (* 10 b1) (ite (= c 3) 100 0))))
; value_second
(assert (= q2 (+ (* 10 b2) (ite (= c 4) 100 0))))
; query
(assert (not (and (= q1 120) (= q2 120))))
(check-sat)
(get-value (b1 b2 c q1 q2))
(reset)
; n24_block_duplicate
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const b1 Real)
(declare-const b2 Real)
(declare-const c Real)
(declare-const q1 Real)
(declare-const q2 Real)
; bar_domain
(assert (and (or (= b1 0) (= b1 1) (= b1 2) (= b1 3) (= b1 4) (= b1 5) (= b1 6) (= b1 7) (= b1 8) (= b1 9) (= b1 10) (= b1 11) (= b1 12) (= b1 13) (= b1 14) (= b1 15) (= b1 16) (= b1 17) (= b1 18) (= b1 19) (= b1 20) (= b1 21) (= b1 22) (= b1 23) (= b1 24)) (or (= b2 0) (= b2 1) (= b2 2) (= b2 3) (= b2 4) (= b2 5) (= b2 6) (= b2 7) (= b2 8) (= b2 9) (= b2 10) (= b2 11) (= b2 12) (= b2 13) (= b2 14) (= b2 15) (= b2 16) (= b2 17) (= b2 18) (= b2 19) (= b2 20) (= b2 21) (= b2 22) (= b2 23) (= b2 24))))
; use_once
(assert (<= (+ b1 b2) 24))
; one_enclosure
(assert (or (= c 1) (= c 2) (= c 3) (= c 4) (= c 5)))
; value_first
(assert (= q1 (+ (* 10 b1) (ite (= c 3) 100 0))))
; value_second
(assert (= q2 (+ (* 10 b2) (ite (= c 4) 100 0))))
; query
(assert (and (= q1 120) (= q2 120)))
; block0
(assert (not (and (= b1 2) (= b2 12) (= c 3) (= q1 120) (= q2 120))))
; block1
(assert (not (and (= b1 12) (= b2 2) (= c 4) (= q1 120) (= q2 120))))
; block2
(assert (not (and (= b1 12) (= b2 12) (= c 1) (= q1 120) (= q2 120))))
; block3
(assert (not (and (= b1 12) (= b2 12) (= c 2) (= q1 120) (= q2 120))))
; block4
(assert (not (and (= b1 12) (= b2 12) (= c 5) (= q1 120) (= q2 120))))
(check-sat)
(reset)
; n24_no_hundred
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const b1 Real)
(declare-const b2 Real)
(declare-const c Real)
(declare-const q1 Real)
(declare-const q2 Real)
; bar_domain
(assert (and (or (= b1 0) (= b1 1) (= b1 2) (= b1 3) (= b1 4) (= b1 5) (= b1 6) (= b1 7) (= b1 8) (= b1 9) (= b1 10) (= b1 11) (= b1 12) (= b1 13) (= b1 14) (= b1 15) (= b1 16) (= b1 17) (= b1 18) (= b1 19) (= b1 20) (= b1 21) (= b1 22) (= b1 23) (= b1 24)) (or (= b2 0) (= b2 1) (= b2 2) (= b2 3) (= b2 4) (= b2 5) (= b2 6) (= b2 7) (= b2 8) (= b2 9) (= b2 10) (= b2 11) (= b2 12) (= b2 13) (= b2 14) (= b2 15) (= b2 16) (= b2 17) (= b2 18) (= b2 19) (= b2 20) (= b2 21) (= b2 22) (= b2 23) (= b2 24))))
; use_once
(assert (<= (+ b1 b2) 24))
; one_enclosure
(assert (or (= c 1) (= c 2) (= c 3) (= c 4) (= c 5)))
; value_first
(assert (= q1 (+ (* 10 b1) (ite (= c 3) 100 0))))
; value_second
(assert (= q2 (+ (* 10 b2) (ite (= c 4) 100 0))))
; independent
(assert (or (= c 1) (= c 2) (= c 5)))
(check-sat)
(get-value (b1 b2 c q1 q2))
(reset)
; n24_no_hundred_duplicate
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const b1 Real)
(declare-const b2 Real)
(declare-const c Real)
(declare-const q1 Real)
(declare-const q2 Real)
; bar_domain
(assert (and (or (= b1 0) (= b1 1) (= b1 2) (= b1 3) (= b1 4) (= b1 5) (= b1 6) (= b1 7) (= b1 8) (= b1 9) (= b1 10) (= b1 11) (= b1 12) (= b1 13) (= b1 14) (= b1 15) (= b1 16) (= b1 17) (= b1 18) (= b1 19) (= b1 20) (= b1 21) (= b1 22) (= b1 23) (= b1 24)) (or (= b2 0) (= b2 1) (= b2 2) (= b2 3) (= b2 4) (= b2 5) (= b2 6) (= b2 7) (= b2 8) (= b2 9) (= b2 10) (= b2 11) (= b2 12) (= b2 13) (= b2 14) (= b2 15) (= b2 16) (= b2 17) (= b2 18) (= b2 19) (= b2 20) (= b2 21) (= b2 22) (= b2 23) (= b2 24))))
; use_once
(assert (<= (+ b1 b2) 24))
; one_enclosure
(assert (or (= c 1) (= c 2) (= c 3) (= c 4) (= c 5)))
; value_first
(assert (= q1 (+ (* 10 b1) (ite (= c 3) 100 0))))
; value_second
(assert (= q2 (+ (* 10 b2) (ite (= c 4) 100 0))))
; independent
(assert (or (= c 1) (= c 2) (= c 5)))
; query
(assert (and (= q1 120) (= q2 120)))
(check-sat)
(get-value (b1 b2 c q1 q2))
(reset)
; n24_no_hundred_free
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const b1 Real)
(declare-const b2 Real)
(declare-const c Real)
(declare-const q1 Real)
(declare-const q2 Real)
; bar_domain
(assert (and (or (= b1 0) (= b1 1) (= b1 2) (= b1 3) (= b1 4) (= b1 5) (= b1 6) (= b1 7) (= b1 8) (= b1 9) (= b1 10) (= b1 11) (= b1 12) (= b1 13) (= b1 14) (= b1 15) (= b1 16) (= b1 17) (= b1 18) (= b1 19) (= b1 20) (= b1 21) (= b1 22) (= b1 23) (= b1 24)) (or (= b2 0) (= b2 1) (= b2 2) (= b2 3) (= b2 4) (= b2 5) (= b2 6) (= b2 7) (= b2 8) (= b2 9) (= b2 10) (= b2 11) (= b2 12) (= b2 13) (= b2 14) (= b2 15) (= b2 16) (= b2 17) (= b2 18) (= b2 19) (= b2 20) (= b2 21) (= b2 22) (= b2 23) (= b2 24))))
; use_once
(assert (<= (+ b1 b2) 24))
; one_enclosure
(assert (or (= c 1) (= c 2) (= c 3) (= c 4) (= c 5)))
; value_first
(assert (= q1 (+ (* 10 b1) (ite (= c 3) 100 0))))
; value_second
(assert (= q2 (+ (* 10 b2) (ite (= c 4) 100 0))))
; independent
(assert (or (= c 1) (= c 2) (= c 5)))
; query
(assert (not (and (= q1 120) (= q2 120))))
(check-sat)
(get-value (b1 b2 c q1 q2))
(reset)
