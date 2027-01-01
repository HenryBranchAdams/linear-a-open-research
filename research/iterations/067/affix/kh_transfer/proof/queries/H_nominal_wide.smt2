(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const X Real)
(declare-const W Real)
(declare-const L Real)
(declare-const R Real)
(declare-const E Real)
(declare-const B Real)
(declare-const M Real)
(declare-const H Real)
(declare-const U Real)
(declare-const V Real)
(declare-const C Real)
(declare-const N Real)
(declare-const D Real)
(declare-const A Real)
(declare-const J Real)
(declare-const T Real)
(declare-const P Real)
(declare-const K Real)
(declare-const S Real)
(declare-const Y Real)
; left
(assert (and (>= L 46) (<= L 50)))
; right
(assert (and (>= R 47) (<= R 51)))
; placement
(assert (= W (+ X R)))
; clearance
(assert (>= (* 2 (+ X E)) 123))
; uncertainty
(assert (and (>= E 0) (<= E 3)))
; noerror
(assert (= E 0))
; place
(assert (= X 68))
; exact
(assert (and (= L 48) (= R 49)))
; width
(assert (= W 117))
(check-sat)
(get-value (X W L R E B M H U V C N D A J T P K S Y))
