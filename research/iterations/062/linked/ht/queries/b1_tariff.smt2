(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const B Real)
(declare-const U Real)
(declare-const L Real)
(declare-const V Real)
(declare-const J Real)
(declare-const X Real)
(declare-const R Real)
(declare-const Y Real)
(declare-const W Real)
(declare-const Z Real)
(declare-const P Real)
(declare-const T Real)
(declare-const E Real)
; saru
(assert (= R 10))
; next
(assert (= X R))
; end
(assert (= Y R))
; next_seen
(assert (= X 10))
; end_seen
(assert (= Y 10))
(check-sat)
(get-value (B U L V J X R Y W Z P T E))
