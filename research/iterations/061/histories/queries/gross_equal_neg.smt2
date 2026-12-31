(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const E Real)
(declare-const J Real)
(declare-const V Real)
(declare-const C Real)
(declare-const x Real)
(declare-const t Real)
(declare-const H Real)
(declare-const o1 Real)
(declare-const o2 Real)
(declare-const o3 Real)
(declare-const o4 Real)
(declare-const m1 Real)
(declare-const m2 Real)
(declare-const m3 Real)
(declare-const m4 Real)
(declare-const k1 Real)
(declare-const k2 Real)
(declare-const k3 Real)
(declare-const k4 Real)
(declare-const a Real)
(declare-const aexternal Real)
(declare-const afo1 Real)
(declare-const afo2 Real)
(declare-const afo3 Real)
(declare-const afo4 Real)
(declare-const aro1 Real)
(declare-const aro2 Real)
(declare-const aro3 Real)
(declare-const aro4 Real)
(declare-const astocko1 Real)
(declare-const astocko2 Real)
(declare-const astocko3 Real)
(declare-const astocko4 Real)
(declare-const afinalo Real)
(declare-const afm1 Real)
(declare-const afm2 Real)
(declare-const afm3 Real)
(declare-const afm4 Real)
(declare-const arm1 Real)
(declare-const arm2 Real)
(declare-const arm3 Real)
(declare-const arm4 Real)
(declare-const astockm1 Real)
(declare-const astockm2 Real)
(declare-const astockm3 Real)
(declare-const astockm4 Real)
(declare-const afinalm Real)
(declare-const agrossm1 Real)
(declare-const agrossm2 Real)
(declare-const agrossm3 Real)
(declare-const agrossm4 Real)
(declare-const ark1 Real)
(declare-const ark2 Real)
(declare-const ark3 Real)
(declare-const ark4 Real)
(declare-const b Real)
(declare-const bexternal Real)
(declare-const bfo1 Real)
(declare-const bfo2 Real)
(declare-const bfo3 Real)
(declare-const bfo4 Real)
(declare-const bro1 Real)
(declare-const bro2 Real)
(declare-const bro3 Real)
(declare-const bro4 Real)
(declare-const bstocko1 Real)
(declare-const bstocko2 Real)
(declare-const bstocko3 Real)
(declare-const bstocko4 Real)
(declare-const bfinalo Real)
(declare-const bfm1 Real)
(declare-const bfm2 Real)
(declare-const bfm3 Real)
(declare-const bfm4 Real)
(declare-const brm1 Real)
(declare-const brm2 Real)
(declare-const brm3 Real)
(declare-const brm4 Real)
(declare-const bstockm1 Real)
(declare-const bstockm2 Real)
(declare-const bstockm3 Real)
(declare-const bstockm4 Real)
(declare-const bfinalm Real)
(declare-const bgrossm1 Real)
(declare-const bgrossm2 Real)
(declare-const bgrossm3 Real)
(declare-const bgrossm4 Real)
(declare-const brk1 Real)
(declare-const brk2 Real)
(declare-const brk3 Real)
(declare-const brk4 Real)
; illustration
(assert (and (= (* 2 J) 1) (= (* 5 E) 1) (= (* 5 x) 4) (= (* 12 t) 1)))
; tails
(assert (and (= C (+ J E)) (= V (+ E J)) (> H 0) (< H 1)))
; KI_TA_I
(assert (and (= o1 31) (= m1 (+ 8 E)) (= k1 (+ 1 x))))
; PU_131a
(assert (and (= o2 (+ 31 J)) (= m2 (+ 8 V)) (= k2 (+ 2 x))))
; SA_RU
(assert (and (= o3 16) (= m3 (+ 4 t)) (= k3 C)))
; DA_TU
(assert (and (= o4 15) (= m4 (+ 4 E)) (= k4 C)))
; close
(assert (and (= (+ o1 o2 o3 o4) (+ 93 J)) (= (+ m1 m2 m3 m4) (+ 25 H)) (= (+ k1 k2 k3 k4) 6)))
; direction_a
(assert (or (= a (- 1)) (= a 0) (= a 1)))
; post_a_o1
(assert (and (= afo1 (ite (= a 1) o1 (ite (= a 0) 0 (- o1)))) (= astocko1 (- 40 afo1)) (>= astocko1 0)))
; register_a_o1
(assert (= aro1 (ite (= a 0) o1 (ite (>= afo1 0) afo1 (- afo1)))))
; post_a_o2
(assert (and (= afo2 (ite (= a 1) o2 (ite (= a 0) 0 (- o2)))) (= astocko2 (- 40 afo2)) (>= astocko2 0)))
; register_a_o2
(assert (= aro2 (ite (= a 0) o2 (ite (>= afo2 0) afo2 (- afo2)))))
; post_a_o3
(assert (and (= afo3 (ite (= a 1) o3 (ite (= a 0) 0 (- o3)))) (= astocko3 (- 40 afo3)) (>= astocko3 0)))
; register_a_o3
(assert (= aro3 (ite (= a 0) o3 (ite (>= afo3 0) afo3 (- afo3)))))
; post_a_o4
(assert (and (= afo4 (ite (= a 1) o4 (ite (= a 0) 0 (- o4)))) (= astocko4 (- 40 afo4)) (>= astocko4 0)))
; register_a_o4
(assert (= aro4 (ite (= a 0) o4 (ite (>= afo4 0) afo4 (- afo4)))))
; stock_a_o
(assert (and (= afinalo (+ 100 (+ afo1 afo2 afo3 afo4) 0)) (>= afinalo 0)))
; post_a_m1
(assert (and (= afm1 (ite (= a 1) m1 (ite (= a 0) 0 (- m1)))) (= astockm1 (- 10 afm1)) (>= astockm1 0)))
; register_a_m1
(assert (= arm1 (ite (= a 0) m1 (ite (>= afm1 0) afm1 (- afm1)))))
; post_a_m2
(assert (and (= afm2 (ite (= a 1) m2 (ite (= a 0) 0 (- m2)))) (= astockm2 (- 10 afm2)) (>= astockm2 0)))
; register_a_m2
(assert (= arm2 (ite (= a 0) m2 (ite (>= afm2 0) afm2 (- afm2)))))
; post_a_m3
(assert (and (= afm3 (ite (= a 1) m3 (ite (= a 0) 0 (- m3)))) (= astockm3 (- 10 afm3)) (>= astockm3 0)))
; register_a_m3
(assert (= arm3 (ite (= a 0) m3 (ite (>= afm3 0) afm3 (- afm3)))))
; post_a_m4
(assert (and (= afm4 (ite (= a 1) m4 (ite (= a 0) 0 (- m4)))) (= astockm4 (- 10 afm4)) (>= astockm4 0)))
; register_a_m4
(assert (= arm4 (ite (= a 0) m4 (ite (>= afm4 0) afm4 (- afm4)))))
; stock_a_m
(assert (and (= afinalm (+ 40 (+ afm1 afm2 afm3 afm4) aexternal)) (>= afinalm 0)))
; pending_a_1
(assert (and (= agrossm1 (+ m1 k1)) (= ark1 (- agrossm1 arm1))))
; pending_a_2
(assert (and (= agrossm2 (+ m2 k2)) (= ark2 (- agrossm2 arm2))))
; pending_a_3
(assert (and (= agrossm3 (+ m3 k3)) (= ark3 (- agrossm3 arm3))))
; pending_a_4
(assert (and (= agrossm4 (+ m4 k4)) (= ark4 (- agrossm4 arm4))))
; direction_b
(assert (or (= b (- 1)) (= b 0) (= b 1)))
; post_b_o1
(assert (and (= bfo1 (ite (= b 1) o1 (ite (= b 0) 0 (- o1)))) (= bstocko1 (- 40 bfo1)) (>= bstocko1 0)))
; register_b_o1
(assert (= bro1 (ite (= b 0) o1 (ite (>= bfo1 0) bfo1 (- bfo1)))))
; post_b_o2
(assert (and (= bfo2 (ite (= b 1) o2 (ite (= b 0) 0 (- o2)))) (= bstocko2 (- 40 bfo2)) (>= bstocko2 0)))
; register_b_o2
(assert (= bro2 (ite (= b 0) o2 (ite (>= bfo2 0) bfo2 (- bfo2)))))
; post_b_o3
(assert (and (= bfo3 (ite (= b 1) o3 (ite (= b 0) 0 (- o3)))) (= bstocko3 (- 40 bfo3)) (>= bstocko3 0)))
; register_b_o3
(assert (= bro3 (ite (= b 0) o3 (ite (>= bfo3 0) bfo3 (- bfo3)))))
; post_b_o4
(assert (and (= bfo4 (ite (= b 1) o4 (ite (= b 0) 0 (- o4)))) (= bstocko4 (- 40 bfo4)) (>= bstocko4 0)))
; register_b_o4
(assert (= bro4 (ite (= b 0) o4 (ite (>= bfo4 0) bfo4 (- bfo4)))))
; stock_b_o
(assert (and (= bfinalo (+ 100 (+ bfo1 bfo2 bfo3 bfo4) 0)) (>= bfinalo 0)))
; post_b_m1
(assert (and (= bfm1 (ite (= b 1) m1 (ite (= b 0) 0 (- m1)))) (= bstockm1 (- 10 bfm1)) (>= bstockm1 0)))
; register_b_m1
(assert (= brm1 (ite (= b 0) m1 (ite (>= bfm1 0) bfm1 (- bfm1)))))
; post_b_m2
(assert (and (= bfm2 (ite (= b 1) m2 (ite (= b 0) 0 (- m2)))) (= bstockm2 (- 10 bfm2)) (>= bstockm2 0)))
; register_b_m2
(assert (= brm2 (ite (= b 0) m2 (ite (>= bfm2 0) bfm2 (- bfm2)))))
; post_b_m3
(assert (and (= bfm3 (ite (= b 1) m3 (ite (= b 0) 0 (- m3)))) (= bstockm3 (- 10 bfm3)) (>= bstockm3 0)))
; register_b_m3
(assert (= brm3 (ite (= b 0) m3 (ite (>= bfm3 0) bfm3 (- bfm3)))))
; post_b_m4
(assert (and (= bfm4 (ite (= b 1) m4 (ite (= b 0) 0 (- m4)))) (= bstockm4 (- 10 bfm4)) (>= bstockm4 0)))
; register_b_m4
(assert (= brm4 (ite (= b 0) m4 (ite (>= bfm4 0) bfm4 (- bfm4)))))
; stock_b_m
(assert (and (= bfinalm (+ 40 (+ bfm1 bfm2 bfm3 bfm4) bexternal)) (>= bfinalm 0)))
; pending_b_1
(assert (and (= bgrossm1 (+ m1 k1)) (= brk1 (- bgrossm1 brm1))))
; pending_b_2
(assert (and (= bgrossm2 (+ m2 k2)) (= brk2 (- bgrossm2 brm2))))
; pending_b_3
(assert (and (= bgrossm3 (+ m3 k3)) (= brk3 (- bgrossm3 brm3))))
; pending_b_4
(assert (and (= bgrossm4 (+ m4 k4)) (= brk4 (- bgrossm4 brm4))))
; opposite
(assert (and (= a 1) (= b (- 1))))
; same_record
(assert (and (= aro1 bro1) (= aro2 bro2) (= aro3 bro3) (= aro4 bro4) (= arm1 brm1) (= arm2 brm2) (= arm3 brm3) (= arm4 brm4) (= ark1 brk1) (= ark2 brk2) (= ark3 brk3) (= ark4 brk4)))
; exclusive
(assert (and (= aexternal 0) (= bexternal 0)))
; denial
(assert (not (= agrossm2 bgrossm2)))
(check-sat)
