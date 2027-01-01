(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const x Real)
(declare-const y Real)
; LEFT_22
(assert (or (and (= y 72) (>= x 185)) (and (= y 73) (>= x 185)) (and (= y 74) (>= x 184)) (and (= y 75) (>= x 184)) (and (= y 76) (>= x 184)) (and (= y 77) (>= x 183)) (and (= y 78) (>= x 183)) (and (= y 79) (>= x 183)) (and (= y 80) (>= x 182)) (and (= y 81) (>= x 182)) (and (= y 82) (>= x 182)) (and (= y 83) (>= x 182)) (and (= y 84) (>= x 181)) (and (= y 85) (>= x 181)) (and (= y 86) (>= x 181)) (and (= y 87) (>= x 180)) (and (= y 88) (>= x 180)) (and (= y 89) (>= x 180)) (and (= y 90) (>= x 179)) (and (= y 91) (>= x 179)) (and (= y 92) (>= x 179)) (and (= y 93) (>= x 178)) (and (= y 94) (>= x 178)) (and (= y 95) (>= x 178)) (and (= y 96) (>= x 178)) (and (= y 97) (>= x 177)) (and (= y 98) (>= x 177)) (and (= y 99) (>= x 177)) (and (= y 100) (>= x 176))))
; RIGHT_41
(assert (or (and (= y 72) (<= x 168)) (and (= y 73) (<= x 166)) (and (= y 74) (<= x 164)) (and (= y 75) (<= x 163)) (and (= y 76) (<= x 163)) (and (= y 77) (<= x 162)) (and (= y 78) (<= x 161)) (and (= y 79) (<= x 161)) (and (= y 80) (<= x 160)) (and (= y 81) (<= x 160)) (and (= y 82) (<= x 160)) (and (= y 83) (<= x 159)) (and (= y 84) (<= x 159)) (and (= y 85) (<= x 159)) (and (= y 86) (<= x 159)) (and (= y 87) (<= x 159)) (and (= y 88) (<= x 159)) (and (= y 89) (<= x 159)) (and (= y 90) (<= x 160)) (and (= y 91) (<= x 160)) (and (= y 92) (<= x 160)) (and (= y 93) (<= x 161)) (and (= y 94) (<= x 162)) (and (= y 95) (<= x 163)) (and (= y 96) (<= x 165)) (and (= y 97) (<= x 167)) (and (= y 98) (<= x 169)) (and (= y 99) (<= x 170)) (and (= y 100) (<= x 170))))
(check-sat)
