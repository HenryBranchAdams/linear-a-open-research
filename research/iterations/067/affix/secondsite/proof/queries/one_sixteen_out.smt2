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
(assert (= (* 33 R) 56))
; chart
(assert (and (= (* 4 J) 1) (= (* 1792 W) 167) (= (* 32 F) 1)))
; high
(assert (= (+ 128 (* 3 J) F (* 21 R) (* (/ 56 33) (+ J W))) 165))
; close
(assert (= (+ 1004 (* 33 R)) 1060))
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
