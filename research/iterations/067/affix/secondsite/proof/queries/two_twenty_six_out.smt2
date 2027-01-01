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
; rate
(assert (= (* 37 R) 42))
; chart
(assert (and (= (* 3 J) 1) (= (* 48 W) 13) (= (* 8 F) 1)))
; high
(assert (= (+ 128 (* 3 J) F (* 31 R) (* (/ 42 37) (+ J W))) 165))
; close
(assert (= (+ 976 (* 74 R)) 1060))
; start
(assert (= K 1060))
; end
(assert (= T (+ K (* H 1060))))
; stock
(assert (and (>= T 0) (<= T 2120)))
; flow
(assert (= H (- 1)))
(check-sat)
(get-value (A B C D E F G K U V X Y R T M Z J W H))
