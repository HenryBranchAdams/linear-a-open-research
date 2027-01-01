(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const x Real)
(declare-const y Real)
; LEFT_22
(assert (or (and (= y 72) (>= x 182)) (and (= y 73) (>= x 181)) (and (= y 74) (>= x 181)) (and (= y 75) (>= x 181)) (and (= y 76) (>= x 180)) (and (= y 77) (>= x 180)) (and (= y 78) (>= x 180))))
; RIGHT_41
(assert (or (and (= y 72) (<= x 174)) (and (= y 73) (<= x 173)) (and (= y 74) (<= x 173)) (and (= y 75) (<= x 172)) (and (= y 76) (<= x 172)) (and (= y 77) (<= x 172)) (and (= y 78) (<= x 172))))
(check-sat)
