; paired_12_base
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const bars Real)
(declare-const seals Real)
(declare-const kept Real)
(declare-const circle Real)
(declare-const value Real)
; reported_or_test
(assert (= bars 12))
; top_and_side
(assert (or (= seals 13) (= seals 14) (= seals 15) (= seals 16) (= seals 17) (= seals 18) (= seals 19) (= seals 20) (= seals 21) (= seals 22) (= seals 23) (= seals 24) (= seals 25)))
; retained
(assert (or (= kept 0) (= kept 1) (= kept 2) (= kept 3) (= kept 4) (= kept 5) (= kept 6) (= kept 7) (= kept 8) (= kept 9) (= kept 10) (= kept 11) (= kept 12)))
; read_enclosure
(assert (or (= circle 0) (= circle 100)))
; units
(assert (= value (+ (* 10 kept) circle)))
(check-sat)
(get-value (bars seals kept circle value))
(reset)
; paired_12_rule
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const bars Real)
(declare-const seals Real)
(declare-const kept Real)
(declare-const circle Real)
(declare-const value Real)
; reported_or_test
(assert (= bars 12))
; top_and_side
(assert (or (= seals 13) (= seals 14) (= seals 15) (= seals 16) (= seals 17) (= seals 18) (= seals 19) (= seals 20) (= seals 21) (= seals 22) (= seals 23) (= seals 24) (= seals 25)))
; retained
(assert (or (= kept 0) (= kept 1) (= kept 2) (= kept 3) (= kept 4) (= kept 5) (= kept 6) (= kept 7) (= kept 8) (= kept 9) (= kept 10) (= kept 11) (= kept 12)))
; read_enclosure
(assert (or (= circle 0) (= circle 100)))
; units
(assert (= value (+ (* 10 kept) circle)))
; paired
(assert (= seals (+ bars 0)))
(check-sat)
(reset)
; paired_12_rival
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const bars Real)
(declare-const seals Real)
(declare-const kept Real)
(declare-const circle Real)
(declare-const value Real)
; reported_or_test
(assert (= bars 12))
; top_and_side
(assert (or (= seals 13) (= seals 14) (= seals 15) (= seals 16) (= seals 17) (= seals 18) (= seals 19) (= seals 20) (= seals 21) (= seals 22) (= seals 23) (= seals 24) (= seals 25)))
; retained
(assert (or (= kept 0) (= kept 1) (= kept 2) (= kept 3) (= kept 4) (= kept 5) (= kept 6) (= kept 7) (= kept 8) (= kept 9) (= kept 10) (= kept 11) (= kept 12)))
; read_enclosure
(assert (or (= circle 0) (= circle 100)))
; units
(assert (= value (+ (* 10 kept) circle)))
; independent
(assert (not (= seals (+ bars 0))))
(check-sat)
(get-value (bars seals kept circle value))
(reset)
; one_extra_12_base
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const bars Real)
(declare-const seals Real)
(declare-const kept Real)
(declare-const circle Real)
(declare-const value Real)
; reported_or_test
(assert (= bars 12))
; top_and_side
(assert (or (= seals 13) (= seals 14) (= seals 15) (= seals 16) (= seals 17) (= seals 18) (= seals 19) (= seals 20) (= seals 21) (= seals 22) (= seals 23) (= seals 24) (= seals 25)))
; retained
(assert (or (= kept 0) (= kept 1) (= kept 2) (= kept 3) (= kept 4) (= kept 5) (= kept 6) (= kept 7) (= kept 8) (= kept 9) (= kept 10) (= kept 11) (= kept 12)))
; read_enclosure
(assert (or (= circle 0) (= circle 100)))
; units
(assert (= value (+ (* 10 kept) circle)))
(check-sat)
(get-value (bars seals kept circle value))
(reset)
; one_extra_12_rule
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const bars Real)
(declare-const seals Real)
(declare-const kept Real)
(declare-const circle Real)
(declare-const value Real)
; reported_or_test
(assert (= bars 12))
; top_and_side
(assert (or (= seals 13) (= seals 14) (= seals 15) (= seals 16) (= seals 17) (= seals 18) (= seals 19) (= seals 20) (= seals 21) (= seals 22) (= seals 23) (= seals 24) (= seals 25)))
; retained
(assert (or (= kept 0) (= kept 1) (= kept 2) (= kept 3) (= kept 4) (= kept 5) (= kept 6) (= kept 7) (= kept 8) (= kept 9) (= kept 10) (= kept 11) (= kept 12)))
; read_enclosure
(assert (or (= circle 0) (= circle 100)))
; units
(assert (= value (+ (* 10 kept) circle)))
; paired
(assert (= seals (+ bars 1)))
(check-sat)
(get-value (bars seals kept circle value))
(reset)
; one_extra_12_rival
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const bars Real)
(declare-const seals Real)
(declare-const kept Real)
(declare-const circle Real)
(declare-const value Real)
; reported_or_test
(assert (= bars 12))
; top_and_side
(assert (or (= seals 13) (= seals 14) (= seals 15) (= seals 16) (= seals 17) (= seals 18) (= seals 19) (= seals 20) (= seals 21) (= seals 22) (= seals 23) (= seals 24) (= seals 25)))
; retained
(assert (or (= kept 0) (= kept 1) (= kept 2) (= kept 3) (= kept 4) (= kept 5) (= kept 6) (= kept 7) (= kept 8) (= kept 9) (= kept 10) (= kept 11) (= kept 12)))
; read_enclosure
(assert (or (= circle 0) (= circle 100)))
; units
(assert (= value (+ (* 10 kept) circle)))
; independent
(assert (not (= seals (+ bars 1))))
(check-sat)
(get-value (bars seals kept circle value))
(reset)
; one_extra_12_subset_120
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const bars Real)
(declare-const seals Real)
(declare-const kept Real)
(declare-const circle Real)
(declare-const value Real)
; reported_or_test
(assert (= bars 12))
; top_and_side
(assert (or (= seals 13) (= seals 14) (= seals 15) (= seals 16) (= seals 17) (= seals 18) (= seals 19) (= seals 20) (= seals 21) (= seals 22) (= seals 23) (= seals 24) (= seals 25)))
; retained
(assert (or (= kept 0) (= kept 1) (= kept 2) (= kept 3) (= kept 4) (= kept 5) (= kept 6) (= kept 7) (= kept 8) (= kept 9) (= kept 10) (= kept 11) (= kept 12)))
; read_enclosure
(assert (or (= circle 0) (= circle 100)))
; units
(assert (= value (+ (* 10 kept) circle)))
; paired
(assert (= seals (+ bars 1)))
; yes
(assert (= value 120))
(check-sat)
(get-value (bars seals kept circle value))
(reset)
; one_extra_12_subset_other
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const bars Real)
(declare-const seals Real)
(declare-const kept Real)
(declare-const circle Real)
(declare-const value Real)
; reported_or_test
(assert (= bars 12))
; top_and_side
(assert (or (= seals 13) (= seals 14) (= seals 15) (= seals 16) (= seals 17) (= seals 18) (= seals 19) (= seals 20) (= seals 21) (= seals 22) (= seals 23) (= seals 24) (= seals 25)))
; retained
(assert (or (= kept 0) (= kept 1) (= kept 2) (= kept 3) (= kept 4) (= kept 5) (= kept 6) (= kept 7) (= kept 8) (= kept 9) (= kept 10) (= kept 11) (= kept 12)))
; read_enclosure
(assert (or (= circle 0) (= circle 100)))
; units
(assert (= value (+ (* 10 kept) circle)))
; paired
(assert (= seals (+ bars 1)))
; no
(assert (not (= value 120)))
(check-sat)
(get-value (bars seals kept circle value))
(reset)
; one_extra_12_subset_blocked
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const bars Real)
(declare-const seals Real)
(declare-const kept Real)
(declare-const circle Real)
(declare-const value Real)
; reported_or_test
(assert (= bars 12))
; top_and_side
(assert (or (= seals 13) (= seals 14) (= seals 15) (= seals 16) (= seals 17) (= seals 18) (= seals 19) (= seals 20) (= seals 21) (= seals 22) (= seals 23) (= seals 24) (= seals 25)))
; retained
(assert (or (= kept 0) (= kept 1) (= kept 2) (= kept 3) (= kept 4) (= kept 5) (= kept 6) (= kept 7) (= kept 8) (= kept 9) (= kept 10) (= kept 11) (= kept 12)))
; read_enclosure
(assert (or (= circle 0) (= circle 100)))
; units
(assert (= value (+ (* 10 kept) circle)))
; paired
(assert (= seals (+ bars 1)))
; yes
(assert (= value 120))
; block0
(assert (not (and (= bars 12) (= seals 13) (= kept 2) (= circle 100) (= value 120))))
; block1
(assert (not (and (= bars 12) (= seals 13) (= kept 12) (= circle 0) (= value 120))))
(check-sat)
(reset)
; one_extra_12_all_120
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const bars Real)
(declare-const seals Real)
(declare-const kept Real)
(declare-const circle Real)
(declare-const value Real)
; reported_or_test
(assert (= bars 12))
; top_and_side
(assert (or (= seals 13) (= seals 14) (= seals 15) (= seals 16) (= seals 17) (= seals 18) (= seals 19) (= seals 20) (= seals 21) (= seals 22) (= seals 23) (= seals 24) (= seals 25)))
; retained
(assert (or (= kept 0) (= kept 1) (= kept 2) (= kept 3) (= kept 4) (= kept 5) (= kept 6) (= kept 7) (= kept 8) (= kept 9) (= kept 10) (= kept 11) (= kept 12)))
; read_enclosure
(assert (or (= circle 0) (= circle 100)))
; units
(assert (= value (+ (* 10 kept) circle)))
; paired
(assert (= seals (+ bars 1)))
; valid
(assert (= kept bars))
; yes
(assert (= value 120))
(check-sat)
(get-value (bars seals kept circle value))
(reset)
; one_extra_12_all_other
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const bars Real)
(declare-const seals Real)
(declare-const kept Real)
(declare-const circle Real)
(declare-const value Real)
; reported_or_test
(assert (= bars 12))
; top_and_side
(assert (or (= seals 13) (= seals 14) (= seals 15) (= seals 16) (= seals 17) (= seals 18) (= seals 19) (= seals 20) (= seals 21) (= seals 22) (= seals 23) (= seals 24) (= seals 25)))
; retained
(assert (or (= kept 0) (= kept 1) (= kept 2) (= kept 3) (= kept 4) (= kept 5) (= kept 6) (= kept 7) (= kept 8) (= kept 9) (= kept 10) (= kept 11) (= kept 12)))
; read_enclosure
(assert (or (= circle 0) (= circle 100)))
; units
(assert (= value (+ (* 10 kept) circle)))
; paired
(assert (= seals (+ bars 1)))
; valid
(assert (= kept bars))
; no
(assert (not (= value 120)))
(check-sat)
(get-value (bars seals kept circle value))
(reset)
; one_extra_12_all_blocked
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const bars Real)
(declare-const seals Real)
(declare-const kept Real)
(declare-const circle Real)
(declare-const value Real)
; reported_or_test
(assert (= bars 12))
; top_and_side
(assert (or (= seals 13) (= seals 14) (= seals 15) (= seals 16) (= seals 17) (= seals 18) (= seals 19) (= seals 20) (= seals 21) (= seals 22) (= seals 23) (= seals 24) (= seals 25)))
; retained
(assert (or (= kept 0) (= kept 1) (= kept 2) (= kept 3) (= kept 4) (= kept 5) (= kept 6) (= kept 7) (= kept 8) (= kept 9) (= kept 10) (= kept 11) (= kept 12)))
; read_enclosure
(assert (or (= circle 0) (= circle 100)))
; units
(assert (= value (+ (* 10 kept) circle)))
; paired
(assert (= seals (+ bars 1)))
; valid
(assert (= kept bars))
; yes
(assert (= value 120))
; block0
(assert (not (and (= bars 12) (= seals 13) (= kept 12) (= circle 0) (= value 120))))
(check-sat)
(reset)
; paired_13_base
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const bars Real)
(declare-const seals Real)
(declare-const kept Real)
(declare-const circle Real)
(declare-const value Real)
; reported_or_test
(assert (= bars 13))
; top_and_side
(assert (or (= seals 13) (= seals 14) (= seals 15) (= seals 16) (= seals 17) (= seals 18) (= seals 19) (= seals 20) (= seals 21) (= seals 22) (= seals 23) (= seals 24) (= seals 25)))
; retained
(assert (or (= kept 0) (= kept 1) (= kept 2) (= kept 3) (= kept 4) (= kept 5) (= kept 6) (= kept 7) (= kept 8) (= kept 9) (= kept 10) (= kept 11) (= kept 12) (= kept 13)))
; read_enclosure
(assert (or (= circle 0) (= circle 100)))
; units
(assert (= value (+ (* 10 kept) circle)))
(check-sat)
(get-value (bars seals kept circle value))
(reset)
; paired_13_rule
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const bars Real)
(declare-const seals Real)
(declare-const kept Real)
(declare-const circle Real)
(declare-const value Real)
; reported_or_test
(assert (= bars 13))
; top_and_side
(assert (or (= seals 13) (= seals 14) (= seals 15) (= seals 16) (= seals 17) (= seals 18) (= seals 19) (= seals 20) (= seals 21) (= seals 22) (= seals 23) (= seals 24) (= seals 25)))
; retained
(assert (or (= kept 0) (= kept 1) (= kept 2) (= kept 3) (= kept 4) (= kept 5) (= kept 6) (= kept 7) (= kept 8) (= kept 9) (= kept 10) (= kept 11) (= kept 12) (= kept 13)))
; read_enclosure
(assert (or (= circle 0) (= circle 100)))
; units
(assert (= value (+ (* 10 kept) circle)))
; paired
(assert (= seals (+ bars 0)))
(check-sat)
(get-value (bars seals kept circle value))
(reset)
; paired_13_rival
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const bars Real)
(declare-const seals Real)
(declare-const kept Real)
(declare-const circle Real)
(declare-const value Real)
; reported_or_test
(assert (= bars 13))
; top_and_side
(assert (or (= seals 13) (= seals 14) (= seals 15) (= seals 16) (= seals 17) (= seals 18) (= seals 19) (= seals 20) (= seals 21) (= seals 22) (= seals 23) (= seals 24) (= seals 25)))
; retained
(assert (or (= kept 0) (= kept 1) (= kept 2) (= kept 3) (= kept 4) (= kept 5) (= kept 6) (= kept 7) (= kept 8) (= kept 9) (= kept 10) (= kept 11) (= kept 12) (= kept 13)))
; read_enclosure
(assert (or (= circle 0) (= circle 100)))
; units
(assert (= value (+ (* 10 kept) circle)))
; independent
(assert (not (= seals (+ bars 0))))
(check-sat)
(get-value (bars seals kept circle value))
(reset)
; paired_13_subset_120
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const bars Real)
(declare-const seals Real)
(declare-const kept Real)
(declare-const circle Real)
(declare-const value Real)
; reported_or_test
(assert (= bars 13))
; top_and_side
(assert (or (= seals 13) (= seals 14) (= seals 15) (= seals 16) (= seals 17) (= seals 18) (= seals 19) (= seals 20) (= seals 21) (= seals 22) (= seals 23) (= seals 24) (= seals 25)))
; retained
(assert (or (= kept 0) (= kept 1) (= kept 2) (= kept 3) (= kept 4) (= kept 5) (= kept 6) (= kept 7) (= kept 8) (= kept 9) (= kept 10) (= kept 11) (= kept 12) (= kept 13)))
; read_enclosure
(assert (or (= circle 0) (= circle 100)))
; units
(assert (= value (+ (* 10 kept) circle)))
; paired
(assert (= seals (+ bars 0)))
; yes
(assert (= value 120))
(check-sat)
(get-value (bars seals kept circle value))
(reset)
; paired_13_subset_other
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const bars Real)
(declare-const seals Real)
(declare-const kept Real)
(declare-const circle Real)
(declare-const value Real)
; reported_or_test
(assert (= bars 13))
; top_and_side
(assert (or (= seals 13) (= seals 14) (= seals 15) (= seals 16) (= seals 17) (= seals 18) (= seals 19) (= seals 20) (= seals 21) (= seals 22) (= seals 23) (= seals 24) (= seals 25)))
; retained
(assert (or (= kept 0) (= kept 1) (= kept 2) (= kept 3) (= kept 4) (= kept 5) (= kept 6) (= kept 7) (= kept 8) (= kept 9) (= kept 10) (= kept 11) (= kept 12) (= kept 13)))
; read_enclosure
(assert (or (= circle 0) (= circle 100)))
; units
(assert (= value (+ (* 10 kept) circle)))
; paired
(assert (= seals (+ bars 0)))
; no
(assert (not (= value 120)))
(check-sat)
(get-value (bars seals kept circle value))
(reset)
; paired_13_subset_blocked
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const bars Real)
(declare-const seals Real)
(declare-const kept Real)
(declare-const circle Real)
(declare-const value Real)
; reported_or_test
(assert (= bars 13))
; top_and_side
(assert (or (= seals 13) (= seals 14) (= seals 15) (= seals 16) (= seals 17) (= seals 18) (= seals 19) (= seals 20) (= seals 21) (= seals 22) (= seals 23) (= seals 24) (= seals 25)))
; retained
(assert (or (= kept 0) (= kept 1) (= kept 2) (= kept 3) (= kept 4) (= kept 5) (= kept 6) (= kept 7) (= kept 8) (= kept 9) (= kept 10) (= kept 11) (= kept 12) (= kept 13)))
; read_enclosure
(assert (or (= circle 0) (= circle 100)))
; units
(assert (= value (+ (* 10 kept) circle)))
; paired
(assert (= seals (+ bars 0)))
; yes
(assert (= value 120))
; block0
(assert (not (and (= bars 13) (= seals 13) (= kept 2) (= circle 100) (= value 120))))
; block1
(assert (not (and (= bars 13) (= seals 13) (= kept 12) (= circle 0) (= value 120))))
(check-sat)
(reset)
; paired_13_all_120
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const bars Real)
(declare-const seals Real)
(declare-const kept Real)
(declare-const circle Real)
(declare-const value Real)
; reported_or_test
(assert (= bars 13))
; top_and_side
(assert (or (= seals 13) (= seals 14) (= seals 15) (= seals 16) (= seals 17) (= seals 18) (= seals 19) (= seals 20) (= seals 21) (= seals 22) (= seals 23) (= seals 24) (= seals 25)))
; retained
(assert (or (= kept 0) (= kept 1) (= kept 2) (= kept 3) (= kept 4) (= kept 5) (= kept 6) (= kept 7) (= kept 8) (= kept 9) (= kept 10) (= kept 11) (= kept 12) (= kept 13)))
; read_enclosure
(assert (or (= circle 0) (= circle 100)))
; units
(assert (= value (+ (* 10 kept) circle)))
; paired
(assert (= seals (+ bars 0)))
; valid
(assert (= kept bars))
; yes
(assert (= value 120))
(check-sat)
(reset)
; paired_13_all_other
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const bars Real)
(declare-const seals Real)
(declare-const kept Real)
(declare-const circle Real)
(declare-const value Real)
; reported_or_test
(assert (= bars 13))
; top_and_side
(assert (or (= seals 13) (= seals 14) (= seals 15) (= seals 16) (= seals 17) (= seals 18) (= seals 19) (= seals 20) (= seals 21) (= seals 22) (= seals 23) (= seals 24) (= seals 25)))
; retained
(assert (or (= kept 0) (= kept 1) (= kept 2) (= kept 3) (= kept 4) (= kept 5) (= kept 6) (= kept 7) (= kept 8) (= kept 9) (= kept 10) (= kept 11) (= kept 12) (= kept 13)))
; read_enclosure
(assert (or (= circle 0) (= circle 100)))
; units
(assert (= value (+ (* 10 kept) circle)))
; paired
(assert (= seals (+ bars 0)))
; valid
(assert (= kept bars))
; no
(assert (not (= value 120)))
(check-sat)
(get-value (bars seals kept circle value))
(reset)
; one_extra_13_base
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const bars Real)
(declare-const seals Real)
(declare-const kept Real)
(declare-const circle Real)
(declare-const value Real)
; reported_or_test
(assert (= bars 13))
; top_and_side
(assert (or (= seals 13) (= seals 14) (= seals 15) (= seals 16) (= seals 17) (= seals 18) (= seals 19) (= seals 20) (= seals 21) (= seals 22) (= seals 23) (= seals 24) (= seals 25)))
; retained
(assert (or (= kept 0) (= kept 1) (= kept 2) (= kept 3) (= kept 4) (= kept 5) (= kept 6) (= kept 7) (= kept 8) (= kept 9) (= kept 10) (= kept 11) (= kept 12) (= kept 13)))
; read_enclosure
(assert (or (= circle 0) (= circle 100)))
; units
(assert (= value (+ (* 10 kept) circle)))
(check-sat)
(get-value (bars seals kept circle value))
(reset)
; one_extra_13_rule
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const bars Real)
(declare-const seals Real)
(declare-const kept Real)
(declare-const circle Real)
(declare-const value Real)
; reported_or_test
(assert (= bars 13))
; top_and_side
(assert (or (= seals 13) (= seals 14) (= seals 15) (= seals 16) (= seals 17) (= seals 18) (= seals 19) (= seals 20) (= seals 21) (= seals 22) (= seals 23) (= seals 24) (= seals 25)))
; retained
(assert (or (= kept 0) (= kept 1) (= kept 2) (= kept 3) (= kept 4) (= kept 5) (= kept 6) (= kept 7) (= kept 8) (= kept 9) (= kept 10) (= kept 11) (= kept 12) (= kept 13)))
; read_enclosure
(assert (or (= circle 0) (= circle 100)))
; units
(assert (= value (+ (* 10 kept) circle)))
; paired
(assert (= seals (+ bars 1)))
(check-sat)
(get-value (bars seals kept circle value))
(reset)
; one_extra_13_rival
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const bars Real)
(declare-const seals Real)
(declare-const kept Real)
(declare-const circle Real)
(declare-const value Real)
; reported_or_test
(assert (= bars 13))
; top_and_side
(assert (or (= seals 13) (= seals 14) (= seals 15) (= seals 16) (= seals 17) (= seals 18) (= seals 19) (= seals 20) (= seals 21) (= seals 22) (= seals 23) (= seals 24) (= seals 25)))
; retained
(assert (or (= kept 0) (= kept 1) (= kept 2) (= kept 3) (= kept 4) (= kept 5) (= kept 6) (= kept 7) (= kept 8) (= kept 9) (= kept 10) (= kept 11) (= kept 12) (= kept 13)))
; read_enclosure
(assert (or (= circle 0) (= circle 100)))
; units
(assert (= value (+ (* 10 kept) circle)))
; independent
(assert (not (= seals (+ bars 1))))
(check-sat)
(get-value (bars seals kept circle value))
(reset)
; one_extra_13_subset_120
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const bars Real)
(declare-const seals Real)
(declare-const kept Real)
(declare-const circle Real)
(declare-const value Real)
; reported_or_test
(assert (= bars 13))
; top_and_side
(assert (or (= seals 13) (= seals 14) (= seals 15) (= seals 16) (= seals 17) (= seals 18) (= seals 19) (= seals 20) (= seals 21) (= seals 22) (= seals 23) (= seals 24) (= seals 25)))
; retained
(assert (or (= kept 0) (= kept 1) (= kept 2) (= kept 3) (= kept 4) (= kept 5) (= kept 6) (= kept 7) (= kept 8) (= kept 9) (= kept 10) (= kept 11) (= kept 12) (= kept 13)))
; read_enclosure
(assert (or (= circle 0) (= circle 100)))
; units
(assert (= value (+ (* 10 kept) circle)))
; paired
(assert (= seals (+ bars 1)))
; yes
(assert (= value 120))
(check-sat)
(get-value (bars seals kept circle value))
(reset)
; one_extra_13_subset_other
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const bars Real)
(declare-const seals Real)
(declare-const kept Real)
(declare-const circle Real)
(declare-const value Real)
; reported_or_test
(assert (= bars 13))
; top_and_side
(assert (or (= seals 13) (= seals 14) (= seals 15) (= seals 16) (= seals 17) (= seals 18) (= seals 19) (= seals 20) (= seals 21) (= seals 22) (= seals 23) (= seals 24) (= seals 25)))
; retained
(assert (or (= kept 0) (= kept 1) (= kept 2) (= kept 3) (= kept 4) (= kept 5) (= kept 6) (= kept 7) (= kept 8) (= kept 9) (= kept 10) (= kept 11) (= kept 12) (= kept 13)))
; read_enclosure
(assert (or (= circle 0) (= circle 100)))
; units
(assert (= value (+ (* 10 kept) circle)))
; paired
(assert (= seals (+ bars 1)))
; no
(assert (not (= value 120)))
(check-sat)
(get-value (bars seals kept circle value))
(reset)
; one_extra_13_subset_blocked
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const bars Real)
(declare-const seals Real)
(declare-const kept Real)
(declare-const circle Real)
(declare-const value Real)
; reported_or_test
(assert (= bars 13))
; top_and_side
(assert (or (= seals 13) (= seals 14) (= seals 15) (= seals 16) (= seals 17) (= seals 18) (= seals 19) (= seals 20) (= seals 21) (= seals 22) (= seals 23) (= seals 24) (= seals 25)))
; retained
(assert (or (= kept 0) (= kept 1) (= kept 2) (= kept 3) (= kept 4) (= kept 5) (= kept 6) (= kept 7) (= kept 8) (= kept 9) (= kept 10) (= kept 11) (= kept 12) (= kept 13)))
; read_enclosure
(assert (or (= circle 0) (= circle 100)))
; units
(assert (= value (+ (* 10 kept) circle)))
; paired
(assert (= seals (+ bars 1)))
; yes
(assert (= value 120))
; block0
(assert (not (and (= bars 13) (= seals 14) (= kept 2) (= circle 100) (= value 120))))
; block1
(assert (not (and (= bars 13) (= seals 14) (= kept 12) (= circle 0) (= value 120))))
(check-sat)
(reset)
; one_extra_13_all_120
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const bars Real)
(declare-const seals Real)
(declare-const kept Real)
(declare-const circle Real)
(declare-const value Real)
; reported_or_test
(assert (= bars 13))
; top_and_side
(assert (or (= seals 13) (= seals 14) (= seals 15) (= seals 16) (= seals 17) (= seals 18) (= seals 19) (= seals 20) (= seals 21) (= seals 22) (= seals 23) (= seals 24) (= seals 25)))
; retained
(assert (or (= kept 0) (= kept 1) (= kept 2) (= kept 3) (= kept 4) (= kept 5) (= kept 6) (= kept 7) (= kept 8) (= kept 9) (= kept 10) (= kept 11) (= kept 12) (= kept 13)))
; read_enclosure
(assert (or (= circle 0) (= circle 100)))
; units
(assert (= value (+ (* 10 kept) circle)))
; paired
(assert (= seals (+ bars 1)))
; valid
(assert (= kept bars))
; yes
(assert (= value 120))
(check-sat)
(reset)
; one_extra_13_all_other
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const bars Real)
(declare-const seals Real)
(declare-const kept Real)
(declare-const circle Real)
(declare-const value Real)
; reported_or_test
(assert (= bars 13))
; top_and_side
(assert (or (= seals 13) (= seals 14) (= seals 15) (= seals 16) (= seals 17) (= seals 18) (= seals 19) (= seals 20) (= seals 21) (= seals 22) (= seals 23) (= seals 24) (= seals 25)))
; retained
(assert (or (= kept 0) (= kept 1) (= kept 2) (= kept 3) (= kept 4) (= kept 5) (= kept 6) (= kept 7) (= kept 8) (= kept 9) (= kept 10) (= kept 11) (= kept 12) (= kept 13)))
; read_enclosure
(assert (or (= circle 0) (= circle 100)))
; units
(assert (= value (+ (* 10 kept) circle)))
; paired
(assert (= seals (+ bars 1)))
; valid
(assert (= kept bars))
; no
(assert (not (= value 120)))
(check-sat)
(get-value (bars seals kept circle value))
(reset)
; paired_14_base
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const bars Real)
(declare-const seals Real)
(declare-const kept Real)
(declare-const circle Real)
(declare-const value Real)
; reported_or_test
(assert (= bars 14))
; top_and_side
(assert (or (= seals 13) (= seals 14) (= seals 15) (= seals 16) (= seals 17) (= seals 18) (= seals 19) (= seals 20) (= seals 21) (= seals 22) (= seals 23) (= seals 24) (= seals 25)))
; retained
(assert (or (= kept 0) (= kept 1) (= kept 2) (= kept 3) (= kept 4) (= kept 5) (= kept 6) (= kept 7) (= kept 8) (= kept 9) (= kept 10) (= kept 11) (= kept 12) (= kept 13) (= kept 14)))
; read_enclosure
(assert (or (= circle 0) (= circle 100)))
; units
(assert (= value (+ (* 10 kept) circle)))
(check-sat)
(get-value (bars seals kept circle value))
(reset)
; paired_14_rule
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const bars Real)
(declare-const seals Real)
(declare-const kept Real)
(declare-const circle Real)
(declare-const value Real)
; reported_or_test
(assert (= bars 14))
; top_and_side
(assert (or (= seals 13) (= seals 14) (= seals 15) (= seals 16) (= seals 17) (= seals 18) (= seals 19) (= seals 20) (= seals 21) (= seals 22) (= seals 23) (= seals 24) (= seals 25)))
; retained
(assert (or (= kept 0) (= kept 1) (= kept 2) (= kept 3) (= kept 4) (= kept 5) (= kept 6) (= kept 7) (= kept 8) (= kept 9) (= kept 10) (= kept 11) (= kept 12) (= kept 13) (= kept 14)))
; read_enclosure
(assert (or (= circle 0) (= circle 100)))
; units
(assert (= value (+ (* 10 kept) circle)))
; paired
(assert (= seals (+ bars 0)))
(check-sat)
(get-value (bars seals kept circle value))
(reset)
; paired_14_rival
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const bars Real)
(declare-const seals Real)
(declare-const kept Real)
(declare-const circle Real)
(declare-const value Real)
; reported_or_test
(assert (= bars 14))
; top_and_side
(assert (or (= seals 13) (= seals 14) (= seals 15) (= seals 16) (= seals 17) (= seals 18) (= seals 19) (= seals 20) (= seals 21) (= seals 22) (= seals 23) (= seals 24) (= seals 25)))
; retained
(assert (or (= kept 0) (= kept 1) (= kept 2) (= kept 3) (= kept 4) (= kept 5) (= kept 6) (= kept 7) (= kept 8) (= kept 9) (= kept 10) (= kept 11) (= kept 12) (= kept 13) (= kept 14)))
; read_enclosure
(assert (or (= circle 0) (= circle 100)))
; units
(assert (= value (+ (* 10 kept) circle)))
; independent
(assert (not (= seals (+ bars 0))))
(check-sat)
(get-value (bars seals kept circle value))
(reset)
; paired_14_subset_120
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const bars Real)
(declare-const seals Real)
(declare-const kept Real)
(declare-const circle Real)
(declare-const value Real)
; reported_or_test
(assert (= bars 14))
; top_and_side
(assert (or (= seals 13) (= seals 14) (= seals 15) (= seals 16) (= seals 17) (= seals 18) (= seals 19) (= seals 20) (= seals 21) (= seals 22) (= seals 23) (= seals 24) (= seals 25)))
; retained
(assert (or (= kept 0) (= kept 1) (= kept 2) (= kept 3) (= kept 4) (= kept 5) (= kept 6) (= kept 7) (= kept 8) (= kept 9) (= kept 10) (= kept 11) (= kept 12) (= kept 13) (= kept 14)))
; read_enclosure
(assert (or (= circle 0) (= circle 100)))
; units
(assert (= value (+ (* 10 kept) circle)))
; paired
(assert (= seals (+ bars 0)))
; yes
(assert (= value 120))
(check-sat)
(get-value (bars seals kept circle value))
(reset)
; paired_14_subset_other
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const bars Real)
(declare-const seals Real)
(declare-const kept Real)
(declare-const circle Real)
(declare-const value Real)
; reported_or_test
(assert (= bars 14))
; top_and_side
(assert (or (= seals 13) (= seals 14) (= seals 15) (= seals 16) (= seals 17) (= seals 18) (= seals 19) (= seals 20) (= seals 21) (= seals 22) (= seals 23) (= seals 24) (= seals 25)))
; retained
(assert (or (= kept 0) (= kept 1) (= kept 2) (= kept 3) (= kept 4) (= kept 5) (= kept 6) (= kept 7) (= kept 8) (= kept 9) (= kept 10) (= kept 11) (= kept 12) (= kept 13) (= kept 14)))
; read_enclosure
(assert (or (= circle 0) (= circle 100)))
; units
(assert (= value (+ (* 10 kept) circle)))
; paired
(assert (= seals (+ bars 0)))
; no
(assert (not (= value 120)))
(check-sat)
(get-value (bars seals kept circle value))
(reset)
; paired_14_subset_blocked
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const bars Real)
(declare-const seals Real)
(declare-const kept Real)
(declare-const circle Real)
(declare-const value Real)
; reported_or_test
(assert (= bars 14))
; top_and_side
(assert (or (= seals 13) (= seals 14) (= seals 15) (= seals 16) (= seals 17) (= seals 18) (= seals 19) (= seals 20) (= seals 21) (= seals 22) (= seals 23) (= seals 24) (= seals 25)))
; retained
(assert (or (= kept 0) (= kept 1) (= kept 2) (= kept 3) (= kept 4) (= kept 5) (= kept 6) (= kept 7) (= kept 8) (= kept 9) (= kept 10) (= kept 11) (= kept 12) (= kept 13) (= kept 14)))
; read_enclosure
(assert (or (= circle 0) (= circle 100)))
; units
(assert (= value (+ (* 10 kept) circle)))
; paired
(assert (= seals (+ bars 0)))
; yes
(assert (= value 120))
; block0
(assert (not (and (= bars 14) (= seals 14) (= kept 2) (= circle 100) (= value 120))))
; block1
(assert (not (and (= bars 14) (= seals 14) (= kept 12) (= circle 0) (= value 120))))
(check-sat)
(reset)
; paired_14_all_120
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const bars Real)
(declare-const seals Real)
(declare-const kept Real)
(declare-const circle Real)
(declare-const value Real)
; reported_or_test
(assert (= bars 14))
; top_and_side
(assert (or (= seals 13) (= seals 14) (= seals 15) (= seals 16) (= seals 17) (= seals 18) (= seals 19) (= seals 20) (= seals 21) (= seals 22) (= seals 23) (= seals 24) (= seals 25)))
; retained
(assert (or (= kept 0) (= kept 1) (= kept 2) (= kept 3) (= kept 4) (= kept 5) (= kept 6) (= kept 7) (= kept 8) (= kept 9) (= kept 10) (= kept 11) (= kept 12) (= kept 13) (= kept 14)))
; read_enclosure
(assert (or (= circle 0) (= circle 100)))
; units
(assert (= value (+ (* 10 kept) circle)))
; paired
(assert (= seals (+ bars 0)))
; valid
(assert (= kept bars))
; yes
(assert (= value 120))
(check-sat)
(reset)
; paired_14_all_other
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const bars Real)
(declare-const seals Real)
(declare-const kept Real)
(declare-const circle Real)
(declare-const value Real)
; reported_or_test
(assert (= bars 14))
; top_and_side
(assert (or (= seals 13) (= seals 14) (= seals 15) (= seals 16) (= seals 17) (= seals 18) (= seals 19) (= seals 20) (= seals 21) (= seals 22) (= seals 23) (= seals 24) (= seals 25)))
; retained
(assert (or (= kept 0) (= kept 1) (= kept 2) (= kept 3) (= kept 4) (= kept 5) (= kept 6) (= kept 7) (= kept 8) (= kept 9) (= kept 10) (= kept 11) (= kept 12) (= kept 13) (= kept 14)))
; read_enclosure
(assert (or (= circle 0) (= circle 100)))
; units
(assert (= value (+ (* 10 kept) circle)))
; paired
(assert (= seals (+ bars 0)))
; valid
(assert (= kept bars))
; no
(assert (not (= value 120)))
(check-sat)
(get-value (bars seals kept circle value))
(reset)
; one_extra_14_base
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const bars Real)
(declare-const seals Real)
(declare-const kept Real)
(declare-const circle Real)
(declare-const value Real)
; reported_or_test
(assert (= bars 14))
; top_and_side
(assert (or (= seals 13) (= seals 14) (= seals 15) (= seals 16) (= seals 17) (= seals 18) (= seals 19) (= seals 20) (= seals 21) (= seals 22) (= seals 23) (= seals 24) (= seals 25)))
; retained
(assert (or (= kept 0) (= kept 1) (= kept 2) (= kept 3) (= kept 4) (= kept 5) (= kept 6) (= kept 7) (= kept 8) (= kept 9) (= kept 10) (= kept 11) (= kept 12) (= kept 13) (= kept 14)))
; read_enclosure
(assert (or (= circle 0) (= circle 100)))
; units
(assert (= value (+ (* 10 kept) circle)))
(check-sat)
(get-value (bars seals kept circle value))
(reset)
; one_extra_14_rule
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const bars Real)
(declare-const seals Real)
(declare-const kept Real)
(declare-const circle Real)
(declare-const value Real)
; reported_or_test
(assert (= bars 14))
; top_and_side
(assert (or (= seals 13) (= seals 14) (= seals 15) (= seals 16) (= seals 17) (= seals 18) (= seals 19) (= seals 20) (= seals 21) (= seals 22) (= seals 23) (= seals 24) (= seals 25)))
; retained
(assert (or (= kept 0) (= kept 1) (= kept 2) (= kept 3) (= kept 4) (= kept 5) (= kept 6) (= kept 7) (= kept 8) (= kept 9) (= kept 10) (= kept 11) (= kept 12) (= kept 13) (= kept 14)))
; read_enclosure
(assert (or (= circle 0) (= circle 100)))
; units
(assert (= value (+ (* 10 kept) circle)))
; paired
(assert (= seals (+ bars 1)))
(check-sat)
(get-value (bars seals kept circle value))
(reset)
; one_extra_14_rival
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const bars Real)
(declare-const seals Real)
(declare-const kept Real)
(declare-const circle Real)
(declare-const value Real)
; reported_or_test
(assert (= bars 14))
; top_and_side
(assert (or (= seals 13) (= seals 14) (= seals 15) (= seals 16) (= seals 17) (= seals 18) (= seals 19) (= seals 20) (= seals 21) (= seals 22) (= seals 23) (= seals 24) (= seals 25)))
; retained
(assert (or (= kept 0) (= kept 1) (= kept 2) (= kept 3) (= kept 4) (= kept 5) (= kept 6) (= kept 7) (= kept 8) (= kept 9) (= kept 10) (= kept 11) (= kept 12) (= kept 13) (= kept 14)))
; read_enclosure
(assert (or (= circle 0) (= circle 100)))
; units
(assert (= value (+ (* 10 kept) circle)))
; independent
(assert (not (= seals (+ bars 1))))
(check-sat)
(get-value (bars seals kept circle value))
(reset)
; one_extra_14_subset_120
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const bars Real)
(declare-const seals Real)
(declare-const kept Real)
(declare-const circle Real)
(declare-const value Real)
; reported_or_test
(assert (= bars 14))
; top_and_side
(assert (or (= seals 13) (= seals 14) (= seals 15) (= seals 16) (= seals 17) (= seals 18) (= seals 19) (= seals 20) (= seals 21) (= seals 22) (= seals 23) (= seals 24) (= seals 25)))
; retained
(assert (or (= kept 0) (= kept 1) (= kept 2) (= kept 3) (= kept 4) (= kept 5) (= kept 6) (= kept 7) (= kept 8) (= kept 9) (= kept 10) (= kept 11) (= kept 12) (= kept 13) (= kept 14)))
; read_enclosure
(assert (or (= circle 0) (= circle 100)))
; units
(assert (= value (+ (* 10 kept) circle)))
; paired
(assert (= seals (+ bars 1)))
; yes
(assert (= value 120))
(check-sat)
(get-value (bars seals kept circle value))
(reset)
; one_extra_14_subset_other
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const bars Real)
(declare-const seals Real)
(declare-const kept Real)
(declare-const circle Real)
(declare-const value Real)
; reported_or_test
(assert (= bars 14))
; top_and_side
(assert (or (= seals 13) (= seals 14) (= seals 15) (= seals 16) (= seals 17) (= seals 18) (= seals 19) (= seals 20) (= seals 21) (= seals 22) (= seals 23) (= seals 24) (= seals 25)))
; retained
(assert (or (= kept 0) (= kept 1) (= kept 2) (= kept 3) (= kept 4) (= kept 5) (= kept 6) (= kept 7) (= kept 8) (= kept 9) (= kept 10) (= kept 11) (= kept 12) (= kept 13) (= kept 14)))
; read_enclosure
(assert (or (= circle 0) (= circle 100)))
; units
(assert (= value (+ (* 10 kept) circle)))
; paired
(assert (= seals (+ bars 1)))
; no
(assert (not (= value 120)))
(check-sat)
(get-value (bars seals kept circle value))
(reset)
; one_extra_14_subset_blocked
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const bars Real)
(declare-const seals Real)
(declare-const kept Real)
(declare-const circle Real)
(declare-const value Real)
; reported_or_test
(assert (= bars 14))
; top_and_side
(assert (or (= seals 13) (= seals 14) (= seals 15) (= seals 16) (= seals 17) (= seals 18) (= seals 19) (= seals 20) (= seals 21) (= seals 22) (= seals 23) (= seals 24) (= seals 25)))
; retained
(assert (or (= kept 0) (= kept 1) (= kept 2) (= kept 3) (= kept 4) (= kept 5) (= kept 6) (= kept 7) (= kept 8) (= kept 9) (= kept 10) (= kept 11) (= kept 12) (= kept 13) (= kept 14)))
; read_enclosure
(assert (or (= circle 0) (= circle 100)))
; units
(assert (= value (+ (* 10 kept) circle)))
; paired
(assert (= seals (+ bars 1)))
; yes
(assert (= value 120))
; block0
(assert (not (and (= bars 14) (= seals 15) (= kept 2) (= circle 100) (= value 120))))
; block1
(assert (not (and (= bars 14) (= seals 15) (= kept 12) (= circle 0) (= value 120))))
(check-sat)
(reset)
; one_extra_14_all_120
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const bars Real)
(declare-const seals Real)
(declare-const kept Real)
(declare-const circle Real)
(declare-const value Real)
; reported_or_test
(assert (= bars 14))
; top_and_side
(assert (or (= seals 13) (= seals 14) (= seals 15) (= seals 16) (= seals 17) (= seals 18) (= seals 19) (= seals 20) (= seals 21) (= seals 22) (= seals 23) (= seals 24) (= seals 25)))
; retained
(assert (or (= kept 0) (= kept 1) (= kept 2) (= kept 3) (= kept 4) (= kept 5) (= kept 6) (= kept 7) (= kept 8) (= kept 9) (= kept 10) (= kept 11) (= kept 12) (= kept 13) (= kept 14)))
; read_enclosure
(assert (or (= circle 0) (= circle 100)))
; units
(assert (= value (+ (* 10 kept) circle)))
; paired
(assert (= seals (+ bars 1)))
; valid
(assert (= kept bars))
; yes
(assert (= value 120))
(check-sat)
(reset)
; one_extra_14_all_other
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const bars Real)
(declare-const seals Real)
(declare-const kept Real)
(declare-const circle Real)
(declare-const value Real)
; reported_or_test
(assert (= bars 14))
; top_and_side
(assert (or (= seals 13) (= seals 14) (= seals 15) (= seals 16) (= seals 17) (= seals 18) (= seals 19) (= seals 20) (= seals 21) (= seals 22) (= seals 23) (= seals 24) (= seals 25)))
; retained
(assert (or (= kept 0) (= kept 1) (= kept 2) (= kept 3) (= kept 4) (= kept 5) (= kept 6) (= kept 7) (= kept 8) (= kept 9) (= kept 10) (= kept 11) (= kept 12) (= kept 13) (= kept 14)))
; read_enclosure
(assert (or (= circle 0) (= circle 100)))
; units
(assert (= value (+ (* 10 kept) circle)))
; paired
(assert (= seals (+ bars 1)))
; valid
(assert (= kept bars))
; no
(assert (not (= value 120)))
(check-sat)
(get-value (bars seals kept circle value))
(reset)
; paired_24_base
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const bars Real)
(declare-const seals Real)
(declare-const kept Real)
(declare-const circle Real)
(declare-const value Real)
; reported_or_test
(assert (= bars 24))
; top_and_side
(assert (or (= seals 13) (= seals 14) (= seals 15) (= seals 16) (= seals 17) (= seals 18) (= seals 19) (= seals 20) (= seals 21) (= seals 22) (= seals 23) (= seals 24) (= seals 25)))
; retained
(assert (or (= kept 0) (= kept 1) (= kept 2) (= kept 3) (= kept 4) (= kept 5) (= kept 6) (= kept 7) (= kept 8) (= kept 9) (= kept 10) (= kept 11) (= kept 12) (= kept 13) (= kept 14) (= kept 15) (= kept 16) (= kept 17) (= kept 18) (= kept 19) (= kept 20) (= kept 21) (= kept 22) (= kept 23) (= kept 24)))
; read_enclosure
(assert (or (= circle 0) (= circle 100)))
; units
(assert (= value (+ (* 10 kept) circle)))
(check-sat)
(get-value (bars seals kept circle value))
(reset)
; paired_24_rule
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const bars Real)
(declare-const seals Real)
(declare-const kept Real)
(declare-const circle Real)
(declare-const value Real)
; reported_or_test
(assert (= bars 24))
; top_and_side
(assert (or (= seals 13) (= seals 14) (= seals 15) (= seals 16) (= seals 17) (= seals 18) (= seals 19) (= seals 20) (= seals 21) (= seals 22) (= seals 23) (= seals 24) (= seals 25)))
; retained
(assert (or (= kept 0) (= kept 1) (= kept 2) (= kept 3) (= kept 4) (= kept 5) (= kept 6) (= kept 7) (= kept 8) (= kept 9) (= kept 10) (= kept 11) (= kept 12) (= kept 13) (= kept 14) (= kept 15) (= kept 16) (= kept 17) (= kept 18) (= kept 19) (= kept 20) (= kept 21) (= kept 22) (= kept 23) (= kept 24)))
; read_enclosure
(assert (or (= circle 0) (= circle 100)))
; units
(assert (= value (+ (* 10 kept) circle)))
; paired
(assert (= seals (+ bars 0)))
(check-sat)
(get-value (bars seals kept circle value))
(reset)
; paired_24_rival
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const bars Real)
(declare-const seals Real)
(declare-const kept Real)
(declare-const circle Real)
(declare-const value Real)
; reported_or_test
(assert (= bars 24))
; top_and_side
(assert (or (= seals 13) (= seals 14) (= seals 15) (= seals 16) (= seals 17) (= seals 18) (= seals 19) (= seals 20) (= seals 21) (= seals 22) (= seals 23) (= seals 24) (= seals 25)))
; retained
(assert (or (= kept 0) (= kept 1) (= kept 2) (= kept 3) (= kept 4) (= kept 5) (= kept 6) (= kept 7) (= kept 8) (= kept 9) (= kept 10) (= kept 11) (= kept 12) (= kept 13) (= kept 14) (= kept 15) (= kept 16) (= kept 17) (= kept 18) (= kept 19) (= kept 20) (= kept 21) (= kept 22) (= kept 23) (= kept 24)))
; read_enclosure
(assert (or (= circle 0) (= circle 100)))
; units
(assert (= value (+ (* 10 kept) circle)))
; independent
(assert (not (= seals (+ bars 0))))
(check-sat)
(get-value (bars seals kept circle value))
(reset)
; paired_24_subset_120
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const bars Real)
(declare-const seals Real)
(declare-const kept Real)
(declare-const circle Real)
(declare-const value Real)
; reported_or_test
(assert (= bars 24))
; top_and_side
(assert (or (= seals 13) (= seals 14) (= seals 15) (= seals 16) (= seals 17) (= seals 18) (= seals 19) (= seals 20) (= seals 21) (= seals 22) (= seals 23) (= seals 24) (= seals 25)))
; retained
(assert (or (= kept 0) (= kept 1) (= kept 2) (= kept 3) (= kept 4) (= kept 5) (= kept 6) (= kept 7) (= kept 8) (= kept 9) (= kept 10) (= kept 11) (= kept 12) (= kept 13) (= kept 14) (= kept 15) (= kept 16) (= kept 17) (= kept 18) (= kept 19) (= kept 20) (= kept 21) (= kept 22) (= kept 23) (= kept 24)))
; read_enclosure
(assert (or (= circle 0) (= circle 100)))
; units
(assert (= value (+ (* 10 kept) circle)))
; paired
(assert (= seals (+ bars 0)))
; yes
(assert (= value 120))
(check-sat)
(get-value (bars seals kept circle value))
(reset)
; paired_24_subset_other
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const bars Real)
(declare-const seals Real)
(declare-const kept Real)
(declare-const circle Real)
(declare-const value Real)
; reported_or_test
(assert (= bars 24))
; top_and_side
(assert (or (= seals 13) (= seals 14) (= seals 15) (= seals 16) (= seals 17) (= seals 18) (= seals 19) (= seals 20) (= seals 21) (= seals 22) (= seals 23) (= seals 24) (= seals 25)))
; retained
(assert (or (= kept 0) (= kept 1) (= kept 2) (= kept 3) (= kept 4) (= kept 5) (= kept 6) (= kept 7) (= kept 8) (= kept 9) (= kept 10) (= kept 11) (= kept 12) (= kept 13) (= kept 14) (= kept 15) (= kept 16) (= kept 17) (= kept 18) (= kept 19) (= kept 20) (= kept 21) (= kept 22) (= kept 23) (= kept 24)))
; read_enclosure
(assert (or (= circle 0) (= circle 100)))
; units
(assert (= value (+ (* 10 kept) circle)))
; paired
(assert (= seals (+ bars 0)))
; no
(assert (not (= value 120)))
(check-sat)
(get-value (bars seals kept circle value))
(reset)
; paired_24_subset_blocked
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const bars Real)
(declare-const seals Real)
(declare-const kept Real)
(declare-const circle Real)
(declare-const value Real)
; reported_or_test
(assert (= bars 24))
; top_and_side
(assert (or (= seals 13) (= seals 14) (= seals 15) (= seals 16) (= seals 17) (= seals 18) (= seals 19) (= seals 20) (= seals 21) (= seals 22) (= seals 23) (= seals 24) (= seals 25)))
; retained
(assert (or (= kept 0) (= kept 1) (= kept 2) (= kept 3) (= kept 4) (= kept 5) (= kept 6) (= kept 7) (= kept 8) (= kept 9) (= kept 10) (= kept 11) (= kept 12) (= kept 13) (= kept 14) (= kept 15) (= kept 16) (= kept 17) (= kept 18) (= kept 19) (= kept 20) (= kept 21) (= kept 22) (= kept 23) (= kept 24)))
; read_enclosure
(assert (or (= circle 0) (= circle 100)))
; units
(assert (= value (+ (* 10 kept) circle)))
; paired
(assert (= seals (+ bars 0)))
; yes
(assert (= value 120))
; block0
(assert (not (and (= bars 24) (= seals 24) (= kept 2) (= circle 100) (= value 120))))
; block1
(assert (not (and (= bars 24) (= seals 24) (= kept 12) (= circle 0) (= value 120))))
(check-sat)
(reset)
; paired_24_all_120
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const bars Real)
(declare-const seals Real)
(declare-const kept Real)
(declare-const circle Real)
(declare-const value Real)
; reported_or_test
(assert (= bars 24))
; top_and_side
(assert (or (= seals 13) (= seals 14) (= seals 15) (= seals 16) (= seals 17) (= seals 18) (= seals 19) (= seals 20) (= seals 21) (= seals 22) (= seals 23) (= seals 24) (= seals 25)))
; retained
(assert (or (= kept 0) (= kept 1) (= kept 2) (= kept 3) (= kept 4) (= kept 5) (= kept 6) (= kept 7) (= kept 8) (= kept 9) (= kept 10) (= kept 11) (= kept 12) (= kept 13) (= kept 14) (= kept 15) (= kept 16) (= kept 17) (= kept 18) (= kept 19) (= kept 20) (= kept 21) (= kept 22) (= kept 23) (= kept 24)))
; read_enclosure
(assert (or (= circle 0) (= circle 100)))
; units
(assert (= value (+ (* 10 kept) circle)))
; paired
(assert (= seals (+ bars 0)))
; valid
(assert (= kept bars))
; yes
(assert (= value 120))
(check-sat)
(reset)
; paired_24_all_other
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const bars Real)
(declare-const seals Real)
(declare-const kept Real)
(declare-const circle Real)
(declare-const value Real)
; reported_or_test
(assert (= bars 24))
; top_and_side
(assert (or (= seals 13) (= seals 14) (= seals 15) (= seals 16) (= seals 17) (= seals 18) (= seals 19) (= seals 20) (= seals 21) (= seals 22) (= seals 23) (= seals 24) (= seals 25)))
; retained
(assert (or (= kept 0) (= kept 1) (= kept 2) (= kept 3) (= kept 4) (= kept 5) (= kept 6) (= kept 7) (= kept 8) (= kept 9) (= kept 10) (= kept 11) (= kept 12) (= kept 13) (= kept 14) (= kept 15) (= kept 16) (= kept 17) (= kept 18) (= kept 19) (= kept 20) (= kept 21) (= kept 22) (= kept 23) (= kept 24)))
; read_enclosure
(assert (or (= circle 0) (= circle 100)))
; units
(assert (= value (+ (* 10 kept) circle)))
; paired
(assert (= seals (+ bars 0)))
; valid
(assert (= kept bars))
; no
(assert (not (= value 120)))
(check-sat)
(get-value (bars seals kept circle value))
(reset)
; one_extra_24_base
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const bars Real)
(declare-const seals Real)
(declare-const kept Real)
(declare-const circle Real)
(declare-const value Real)
; reported_or_test
(assert (= bars 24))
; top_and_side
(assert (or (= seals 13) (= seals 14) (= seals 15) (= seals 16) (= seals 17) (= seals 18) (= seals 19) (= seals 20) (= seals 21) (= seals 22) (= seals 23) (= seals 24) (= seals 25)))
; retained
(assert (or (= kept 0) (= kept 1) (= kept 2) (= kept 3) (= kept 4) (= kept 5) (= kept 6) (= kept 7) (= kept 8) (= kept 9) (= kept 10) (= kept 11) (= kept 12) (= kept 13) (= kept 14) (= kept 15) (= kept 16) (= kept 17) (= kept 18) (= kept 19) (= kept 20) (= kept 21) (= kept 22) (= kept 23) (= kept 24)))
; read_enclosure
(assert (or (= circle 0) (= circle 100)))
; units
(assert (= value (+ (* 10 kept) circle)))
(check-sat)
(get-value (bars seals kept circle value))
(reset)
; one_extra_24_rule
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const bars Real)
(declare-const seals Real)
(declare-const kept Real)
(declare-const circle Real)
(declare-const value Real)
; reported_or_test
(assert (= bars 24))
; top_and_side
(assert (or (= seals 13) (= seals 14) (= seals 15) (= seals 16) (= seals 17) (= seals 18) (= seals 19) (= seals 20) (= seals 21) (= seals 22) (= seals 23) (= seals 24) (= seals 25)))
; retained
(assert (or (= kept 0) (= kept 1) (= kept 2) (= kept 3) (= kept 4) (= kept 5) (= kept 6) (= kept 7) (= kept 8) (= kept 9) (= kept 10) (= kept 11) (= kept 12) (= kept 13) (= kept 14) (= kept 15) (= kept 16) (= kept 17) (= kept 18) (= kept 19) (= kept 20) (= kept 21) (= kept 22) (= kept 23) (= kept 24)))
; read_enclosure
(assert (or (= circle 0) (= circle 100)))
; units
(assert (= value (+ (* 10 kept) circle)))
; paired
(assert (= seals (+ bars 1)))
(check-sat)
(get-value (bars seals kept circle value))
(reset)
; one_extra_24_rival
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const bars Real)
(declare-const seals Real)
(declare-const kept Real)
(declare-const circle Real)
(declare-const value Real)
; reported_or_test
(assert (= bars 24))
; top_and_side
(assert (or (= seals 13) (= seals 14) (= seals 15) (= seals 16) (= seals 17) (= seals 18) (= seals 19) (= seals 20) (= seals 21) (= seals 22) (= seals 23) (= seals 24) (= seals 25)))
; retained
(assert (or (= kept 0) (= kept 1) (= kept 2) (= kept 3) (= kept 4) (= kept 5) (= kept 6) (= kept 7) (= kept 8) (= kept 9) (= kept 10) (= kept 11) (= kept 12) (= kept 13) (= kept 14) (= kept 15) (= kept 16) (= kept 17) (= kept 18) (= kept 19) (= kept 20) (= kept 21) (= kept 22) (= kept 23) (= kept 24)))
; read_enclosure
(assert (or (= circle 0) (= circle 100)))
; units
(assert (= value (+ (* 10 kept) circle)))
; independent
(assert (not (= seals (+ bars 1))))
(check-sat)
(get-value (bars seals kept circle value))
(reset)
; one_extra_24_subset_120
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const bars Real)
(declare-const seals Real)
(declare-const kept Real)
(declare-const circle Real)
(declare-const value Real)
; reported_or_test
(assert (= bars 24))
; top_and_side
(assert (or (= seals 13) (= seals 14) (= seals 15) (= seals 16) (= seals 17) (= seals 18) (= seals 19) (= seals 20) (= seals 21) (= seals 22) (= seals 23) (= seals 24) (= seals 25)))
; retained
(assert (or (= kept 0) (= kept 1) (= kept 2) (= kept 3) (= kept 4) (= kept 5) (= kept 6) (= kept 7) (= kept 8) (= kept 9) (= kept 10) (= kept 11) (= kept 12) (= kept 13) (= kept 14) (= kept 15) (= kept 16) (= kept 17) (= kept 18) (= kept 19) (= kept 20) (= kept 21) (= kept 22) (= kept 23) (= kept 24)))
; read_enclosure
(assert (or (= circle 0) (= circle 100)))
; units
(assert (= value (+ (* 10 kept) circle)))
; paired
(assert (= seals (+ bars 1)))
; yes
(assert (= value 120))
(check-sat)
(get-value (bars seals kept circle value))
(reset)
; one_extra_24_subset_other
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const bars Real)
(declare-const seals Real)
(declare-const kept Real)
(declare-const circle Real)
(declare-const value Real)
; reported_or_test
(assert (= bars 24))
; top_and_side
(assert (or (= seals 13) (= seals 14) (= seals 15) (= seals 16) (= seals 17) (= seals 18) (= seals 19) (= seals 20) (= seals 21) (= seals 22) (= seals 23) (= seals 24) (= seals 25)))
; retained
(assert (or (= kept 0) (= kept 1) (= kept 2) (= kept 3) (= kept 4) (= kept 5) (= kept 6) (= kept 7) (= kept 8) (= kept 9) (= kept 10) (= kept 11) (= kept 12) (= kept 13) (= kept 14) (= kept 15) (= kept 16) (= kept 17) (= kept 18) (= kept 19) (= kept 20) (= kept 21) (= kept 22) (= kept 23) (= kept 24)))
; read_enclosure
(assert (or (= circle 0) (= circle 100)))
; units
(assert (= value (+ (* 10 kept) circle)))
; paired
(assert (= seals (+ bars 1)))
; no
(assert (not (= value 120)))
(check-sat)
(get-value (bars seals kept circle value))
(reset)
; one_extra_24_subset_blocked
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const bars Real)
(declare-const seals Real)
(declare-const kept Real)
(declare-const circle Real)
(declare-const value Real)
; reported_or_test
(assert (= bars 24))
; top_and_side
(assert (or (= seals 13) (= seals 14) (= seals 15) (= seals 16) (= seals 17) (= seals 18) (= seals 19) (= seals 20) (= seals 21) (= seals 22) (= seals 23) (= seals 24) (= seals 25)))
; retained
(assert (or (= kept 0) (= kept 1) (= kept 2) (= kept 3) (= kept 4) (= kept 5) (= kept 6) (= kept 7) (= kept 8) (= kept 9) (= kept 10) (= kept 11) (= kept 12) (= kept 13) (= kept 14) (= kept 15) (= kept 16) (= kept 17) (= kept 18) (= kept 19) (= kept 20) (= kept 21) (= kept 22) (= kept 23) (= kept 24)))
; read_enclosure
(assert (or (= circle 0) (= circle 100)))
; units
(assert (= value (+ (* 10 kept) circle)))
; paired
(assert (= seals (+ bars 1)))
; yes
(assert (= value 120))
; block0
(assert (not (and (= bars 24) (= seals 25) (= kept 2) (= circle 100) (= value 120))))
; block1
(assert (not (and (= bars 24) (= seals 25) (= kept 12) (= circle 0) (= value 120))))
(check-sat)
(reset)
; one_extra_24_all_120
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const bars Real)
(declare-const seals Real)
(declare-const kept Real)
(declare-const circle Real)
(declare-const value Real)
; reported_or_test
(assert (= bars 24))
; top_and_side
(assert (or (= seals 13) (= seals 14) (= seals 15) (= seals 16) (= seals 17) (= seals 18) (= seals 19) (= seals 20) (= seals 21) (= seals 22) (= seals 23) (= seals 24) (= seals 25)))
; retained
(assert (or (= kept 0) (= kept 1) (= kept 2) (= kept 3) (= kept 4) (= kept 5) (= kept 6) (= kept 7) (= kept 8) (= kept 9) (= kept 10) (= kept 11) (= kept 12) (= kept 13) (= kept 14) (= kept 15) (= kept 16) (= kept 17) (= kept 18) (= kept 19) (= kept 20) (= kept 21) (= kept 22) (= kept 23) (= kept 24)))
; read_enclosure
(assert (or (= circle 0) (= circle 100)))
; units
(assert (= value (+ (* 10 kept) circle)))
; paired
(assert (= seals (+ bars 1)))
; valid
(assert (= kept bars))
; yes
(assert (= value 120))
(check-sat)
(reset)
; one_extra_24_all_other
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const bars Real)
(declare-const seals Real)
(declare-const kept Real)
(declare-const circle Real)
(declare-const value Real)
; reported_or_test
(assert (= bars 24))
; top_and_side
(assert (or (= seals 13) (= seals 14) (= seals 15) (= seals 16) (= seals 17) (= seals 18) (= seals 19) (= seals 20) (= seals 21) (= seals 22) (= seals 23) (= seals 24) (= seals 25)))
; retained
(assert (or (= kept 0) (= kept 1) (= kept 2) (= kept 3) (= kept 4) (= kept 5) (= kept 6) (= kept 7) (= kept 8) (= kept 9) (= kept 10) (= kept 11) (= kept 12) (= kept 13) (= kept 14) (= kept 15) (= kept 16) (= kept 17) (= kept 18) (= kept 19) (= kept 20) (= kept 21) (= kept 22) (= kept 23) (= kept 24)))
; read_enclosure
(assert (or (= circle 0) (= circle 100)))
; units
(assert (= value (+ (* 10 kept) circle)))
; paired
(assert (= seals (+ bars 1)))
; valid
(assert (= kept bars))
; no
(assert (not (= value 120)))
(check-sat)
(get-value (bars seals kept circle value))
(reset)
; chronology
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const cut1 Real)
(declare-const cut2 Real)
(declare-const seal1 Real)
(declare-const seal2 Real)
; order_domain
(assert (and (or (= cut1 1) (= cut1 2) (= cut1 3) (= cut1 4)) (or (= cut2 1) (= cut2 2) (= cut2 3) (= cut2 4)) (or (= seal1 1) (= seal1 2) (= seal1 3) (= seal1 4)) (or (= seal2 1) (= seal2 2) (= seal2 3) (= seal2 4))))
; distinct
(assert (and (not (= cut2 cut1)) (not (= seal1 cut1)) (not (= seal1 cut2)) (not (= seal2 cut1)) (not (= seal2 cut2)) (not (= seal2 seal1))))
; numbering
(assert (and (< cut1 cut2) (< seal1 seal2)))
(check-sat)
(get-value (cut1 cut2 seal1 seal2))
(reset)
; batch
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const cut1 Real)
(declare-const cut2 Real)
(declare-const seal1 Real)
(declare-const seal2 Real)
; order_domain
(assert (and (or (= cut1 1) (= cut1 2) (= cut1 3) (= cut1 4)) (or (= cut2 1) (= cut2 2) (= cut2 3) (= cut2 4)) (or (= seal1 1) (= seal1 2) (= seal1 3) (= seal1 4)) (or (= seal2 1) (= seal2 2) (= seal2 3) (= seal2 4))))
; distinct
(assert (and (not (= cut2 cut1)) (not (= seal1 cut1)) (not (= seal1 cut2)) (not (= seal2 cut1)) (not (= seal2 cut2)) (not (= seal2 seal1))))
; numbering
(assert (and (< cut1 cut2) (< seal1 seal2)))
; batch
(assert (< cut2 seal1))
(check-sat)
(get-value (cut1 cut2 seal1 seal2))
(reset)
; without_batch
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const cut1 Real)
(declare-const cut2 Real)
(declare-const seal1 Real)
(declare-const seal2 Real)
; order_domain
(assert (and (or (= cut1 1) (= cut1 2) (= cut1 3) (= cut1 4)) (or (= cut2 1) (= cut2 2) (= cut2 3) (= cut2 4)) (or (= seal1 1) (= seal1 2) (= seal1 3) (= seal1 4)) (or (= seal2 1) (= seal2 2) (= seal2 3) (= seal2 4))))
; distinct
(assert (and (not (= cut2 cut1)) (not (= seal1 cut1)) (not (= seal1 cut2)) (not (= seal2 cut1)) (not (= seal2 cut2)) (not (= seal2 seal1))))
; numbering
(assert (and (< cut1 cut2) (< seal1 seal2)))
; rival
(assert (not (< cut2 seal1)))
(check-sat)
(get-value (cut1 cut2 seal1 seal2))
(reset)
; interleaved
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const cut1 Real)
(declare-const cut2 Real)
(declare-const seal1 Real)
(declare-const seal2 Real)
; order_domain
(assert (and (or (= cut1 1) (= cut1 2) (= cut1 3) (= cut1 4)) (or (= cut2 1) (= cut2 2) (= cut2 3) (= cut2 4)) (or (= seal1 1) (= seal1 2) (= seal1 3) (= seal1 4)) (or (= seal2 1) (= seal2 2) (= seal2 3) (= seal2 4))))
; distinct
(assert (and (not (= cut2 cut1)) (not (= seal1 cut1)) (not (= seal1 cut2)) (not (= seal2 cut1)) (not (= seal2 cut2)) (not (= seal2 seal1))))
; numbering
(assert (and (< cut1 cut2) (< seal1 seal2)))
; interleaved
(assert (and (< cut1 seal1) (< seal1 cut2) (< cut2 seal2)))
(check-sat)
(get-value (cut1 cut2 seal1 seal2))
(reset)
; without_interleaved
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const cut1 Real)
(declare-const cut2 Real)
(declare-const seal1 Real)
(declare-const seal2 Real)
; order_domain
(assert (and (or (= cut1 1) (= cut1 2) (= cut1 3) (= cut1 4)) (or (= cut2 1) (= cut2 2) (= cut2 3) (= cut2 4)) (or (= seal1 1) (= seal1 2) (= seal1 3) (= seal1 4)) (or (= seal2 1) (= seal2 2) (= seal2 3) (= seal2 4))))
; distinct
(assert (and (not (= cut2 cut1)) (not (= seal1 cut1)) (not (= seal1 cut2)) (not (= seal2 cut1)) (not (= seal2 cut2)) (not (= seal2 seal1))))
; numbering
(assert (and (< cut1 cut2) (< seal1 seal2)))
; rival
(assert (not (and (< cut1 seal1) (< seal1 cut2) (< cut2 seal2))))
(check-sat)
(get-value (cut1 cut2 seal1 seal2))
(reset)
; interleaved_batch
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const cut1 Real)
(declare-const cut2 Real)
(declare-const seal1 Real)
(declare-const seal2 Real)
; order_domain
(assert (and (or (= cut1 1) (= cut1 2) (= cut1 3) (= cut1 4)) (or (= cut2 1) (= cut2 2) (= cut2 3) (= cut2 4)) (or (= seal1 1) (= seal1 2) (= seal1 3) (= seal1 4)) (or (= seal2 1) (= seal2 2) (= seal2 3) (= seal2 4))))
; distinct
(assert (and (not (= cut2 cut1)) (not (= seal1 cut1)) (not (= seal1 cut2)) (not (= seal2 cut1)) (not (= seal2 cut2)) (not (= seal2 seal1))))
; numbering
(assert (and (< cut1 cut2) (< seal1 seal2)))
; interleaved
(assert (and (< cut1 seal1) (< seal1 cut2) (< cut2 seal2)))
; batch
(assert (< cut2 seal1))
(check-sat)
(reset)
; same_order
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const cut1 Real)
(declare-const cut2 Real)
(declare-const seal1 Real)
(declare-const seal2 Real)
; order_domain
(assert (and (or (= cut1 1) (= cut1 2) (= cut1 3) (= cut1 4)) (or (= cut2 1) (= cut2 2) (= cut2 3) (= cut2 4)) (or (= seal1 1) (= seal1 2) (= seal1 3) (= seal1 4)) (or (= seal2 1) (= seal2 2) (= seal2 3) (= seal2 4))))
; distinct
(assert (and (not (= cut2 cut1)) (not (= seal1 cut1)) (not (= seal1 cut2)) (not (= seal2 cut1)) (not (= seal2 cut2)) (not (= seal2 seal1))))
; numbering
(assert (and (< cut1 cut2) (< seal1 seal2)))
; same_order
(assert (and (< cut1 seal1) (< cut2 seal2)))
(check-sat)
(get-value (cut1 cut2 seal1 seal2))
(reset)
; without_same_order
(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const cut1 Real)
(declare-const cut2 Real)
(declare-const seal1 Real)
(declare-const seal2 Real)
; order_domain
(assert (and (or (= cut1 1) (= cut1 2) (= cut1 3) (= cut1 4)) (or (= cut2 1) (= cut2 2) (= cut2 3) (= cut2 4)) (or (= seal1 1) (= seal1 2) (= seal1 3) (= seal1 4)) (or (= seal2 1) (= seal2 2) (= seal2 3) (= seal2 4))))
; distinct
(assert (and (not (= cut2 cut1)) (not (= seal1 cut1)) (not (= seal1 cut2)) (not (= seal2 cut1)) (not (= seal2 cut2)) (not (= seal2 seal1))))
; numbering
(assert (and (< cut1 cut2) (< seal1 seal2)))
; rival
(assert (not (and (< cut1 seal1) (< cut2 seal2))))
(check-sat)
(get-value (cut1 cut2 seal1 seal2))
(reset)
