(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const A Real)
(declare-const B Real)
(declare-const C Real)
(declare-const D Real)
(declare-const E Real)
(declare-const F Real)
(declare-const G Real)
(declare-const K Real)
(declare-const U Real)
(declare-const V Real)
(declare-const X Real)
(declare-const Y Real)
(declare-const R Real)
(declare-const T Real)
(declare-const M Real)
(declare-const Z Real)
(declare-const J Real)
(declare-const W Real)
(declare-const H Real)
; row_A
(assert (or (= A 0) (= A 12)))
; row_B
(assert (or (= B 0) (= B 12)))
; row_C
(assert (or (= C 0) (= C 6)))
; row_D
(assert (or (= D 0) (= D 24)))
; row_E
(assert (or (= E 0) (= E 5)))
; row_F
(assert (or (= F 0) (= F 3)))
; row_G
(assert (or (= G 0) (= G 4)))
; assigned
(assert (= (+ A B C D E F G) K))
; P
(assert (= B 12))
; separate
(assert (= A 0))
; fixed_total_equal_rate
(assert (or (and (= K 1) (= X (* 1 U)) (= Y (* 65 U))) (and (= K 2) (= X (* 2 U)) (= Y (* 64 U))) (and (= K 3) (= X (* 3 U)) (= Y (* 63 U))) (and (= K 4) (= X (* 4 U)) (= Y (* 62 U))) (and (= K 5) (= X (* 5 U)) (= Y (* 61 U))) (and (= K 6) (= X (* 6 U)) (= Y (* 60 U))) (and (= K 7) (= X (* 7 U)) (= Y (* 59 U))) (and (= K 8) (= X (* 8 U)) (= Y (* 58 U))) (and (= K 9) (= X (* 9 U)) (= Y (* 57 U))) (and (= K 10) (= X (* 10 U)) (= Y (* 56 U))) (and (= K 11) (= X (* 11 U)) (= Y (* 55 U))) (and (= K 12) (= X (* 12 U)) (= Y (* 54 U))) (and (= K 13) (= X (* 13 U)) (= Y (* 53 U))) (and (= K 14) (= X (* 14 U)) (= Y (* 52 U))) (and (= K 15) (= X (* 15 U)) (= Y (* 51 U))) (and (= K 16) (= X (* 16 U)) (= Y (* 50 U))) (and (= K 17) (= X (* 17 U)) (= Y (* 49 U))) (and (= K 18) (= X (* 18 U)) (= Y (* 48 U))) (and (= K 19) (= X (* 19 U)) (= Y (* 47 U))) (and (= K 20) (= X (* 20 U)) (= Y (* 46 U))) (and (= K 21) (= X (* 21 U)) (= Y (* 45 U))) (and (= K 22) (= X (* 22 U)) (= Y (* 44 U))) (and (= K 23) (= X (* 23 U)) (= Y (* 43 U))) (and (= K 24) (= X (* 24 U)) (= Y (* 42 U))) (and (= K 25) (= X (* 25 U)) (= Y (* 41 U))) (and (= K 26) (= X (* 26 U)) (= Y (* 40 U))) (and (= K 27) (= X (* 27 U)) (= Y (* 39 U))) (and (= K 28) (= X (* 28 U)) (= Y (* 38 U))) (and (= K 29) (= X (* 29 U)) (= Y (* 37 U))) (and (= K 30) (= X (* 30 U)) (= Y (* 36 U))) (and (= K 31) (= X (* 31 U)) (= Y (* 35 U))) (and (= K 32) (= X (* 32 U)) (= Y (* 34 U))) (and (= K 33) (= X (* 33 U)) (= Y (* 33 U))) (and (= K 34) (= X (* 34 U)) (= Y (* 32 U))) (and (= K 35) (= X (* 35 U)) (= Y (* 31 U))) (and (= K 36) (= X (* 36 U)) (= Y (* 30 U))) (and (= K 37) (= X (* 37 U)) (= Y (* 29 U))) (and (= K 38) (= X (* 38 U)) (= Y (* 28 U))) (and (= K 39) (= X (* 39 U)) (= Y (* 27 U))) (and (= K 40) (= X (* 40 U)) (= Y (* 26 U))) (and (= K 41) (= X (* 41 U)) (= Y (* 25 U))) (and (= K 42) (= X (* 42 U)) (= Y (* 24 U))) (and (= K 43) (= X (* 43 U)) (= Y (* 23 U))) (and (= K 44) (= X (* 44 U)) (= Y (* 22 U))) (and (= K 45) (= X (* 45 U)) (= Y (* 21 U))) (and (= K 46) (= X (* 46 U)) (= Y (* 20 U))) (and (= K 47) (= X (* 47 U)) (= Y (* 19 U))) (and (= K 48) (= X (* 48 U)) (= Y (* 18 U))) (and (= K 49) (= X (* 49 U)) (= Y (* 17 U))) (and (= K 50) (= X (* 50 U)) (= Y (* 16 U))) (and (= K 51) (= X (* 51 U)) (= Y (* 15 U))) (and (= K 52) (= X (* 52 U)) (= Y (* 14 U))) (and (= K 53) (= X (* 53 U)) (= Y (* 13 U))) (and (= K 54) (= X (* 54 U)) (= Y (* 12 U))) (and (= K 55) (= X (* 55 U)) (= Y (* 11 U))) (and (= K 56) (= X (* 56 U)) (= Y (* 10 U))) (and (= K 57) (= X (* 57 U)) (= Y (* 9 U))) (and (= K 58) (= X (* 58 U)) (= Y (* 8 U))) (and (= K 59) (= X (* 59 U)) (= Y (* 7 U))) (and (= K 60) (= X (* 60 U)) (= Y (* 6 U))) (and (= K 61) (= X (* 61 U)) (= Y (* 5 U))) (and (= K 62) (= X (* 62 U)) (= Y (* 4 U))) (and (= K 63) (= X (* 63 U)) (= Y (* 3 U))) (and (= K 64) (= X (* 64 U)) (= Y (* 2 U))) (and (= K 65) (= X (* 65 U)) (= Y (* 1 U)))))
; unit
(assert (> U 0))
; first
(assert (>= X 33))
; second
(assert (= Y 33))
; edge
(assert (= (* 5 X) 198))
(check-sat)
(get-value (A B C D E F G K U V X Y R T M Z J W H))
