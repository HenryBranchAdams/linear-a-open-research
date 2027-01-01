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
; SA_D
(assert (= X 1))
; SA_D_b
(assert (= Y (* 5 B)))
; SA_N
(assert (= A 2))
; SA_N_b
(assert (= N (* 2 B)))
; SA_V
(assert (= D 3))
; SA_V_b
(assert (= V (* 4 B)))
; positive
(assert (> B 0))
; same_scale
(assert (= B 1))
; negated
(assert (not (and (= (- X Y) (- A N)) (= (- A N) (- D V)))))
(check-sat)
(get-value (J L T B X Y Z N V O R A D I W U G M H P K S))
