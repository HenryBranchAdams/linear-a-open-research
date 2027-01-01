(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const J Real)
(declare-const L Real)
(declare-const T Real)
(declare-const B Real)
(declare-const X Real)
(declare-const Y Real)
(declare-const Z Real)
(declare-const N Real)
(declare-const V Real)
(declare-const O Real)
(declare-const R Real)
(declare-const A Real)
(declare-const D Real)
(declare-const I Real)
(declare-const W Real)
(declare-const U Real)
(declare-const G Real)
(declare-const M Real)
(declare-const H Real)
(declare-const P Real)
(declare-const K Real)
(declare-const S Real)
; first_G
(assert (= X 30))
; first_MI
(assert (= Y 3))
; first_DI
(assert (= Z 3))
; first_304
(assert (= A 9))
; first_olives
(assert (= V 13))
; MI
(assert (= M 5))
; DI
(assert (= D 4))
; A304
(assert (= R 6))
; olives
(assert (= O 14))
; grain
(assert (= G 45))
; positive
(assert (> T 0))
; negated
(assert (not (and (= G (* 30 T)) (= M (* 3 T)) (= D (* 3 T)) (= R (* 9 T)) (= O (* 13 T)))))
(check-sat)
(get-value (J L T B X Y Z N V O R A D I W U G M H P K S))
