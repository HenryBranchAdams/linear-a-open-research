(set-option :produce-models true)
(set-logic QF_LRA)
(declare-const x Real)
(declare-const y Real)
(declare-const a Real)
(declare-const b Real)
(declare-const c Real)
(declare-const d Real)
(declare-const e Real)
(declare-const z Real)
(declare-const f Real)
(declare-const g Real)
(declare-const h Real)
(declare-const i Real)
; four-type candidates
(assert (or (and (= x 41) (= y 37) (= a 33) (= b 53) (= c 60) (= d 77) (= e 75) (= z 35))))
; short form
(assert (or (and (= f 33) (= g 53) (= h 60) (= d 77)) (and (= f 33) (= g 70) (= h 90) (= d 77)) (and (= f 40) (= g 71) (= h 55) (= d 77)) (and (= f 76) (= g 82) (= h 71) (= d 77)) (and (= f 87) (= g 42) (= h 64) (= d 77)) (and (= f 90) (= g 87) (= h 53) (= d 77))))
; linker
(assert (or (and (= g 10) (= a 33) (= i 80)) (and (= g 35) (= a 33) (= i 51)) (and (= g 38) (= a 33) (= i 52)) (and (= g 40) (= a 33) (= i 34)) (and (= g 40) (= a 33) (= i 78)) (and (= g 53) (= a 33) (= i 40)) (and (= g 53) (= a 33) (= i 85)) (and (= g 58) (= a 33) (= i 77)) (and (= g 62) (= a 33) (= i 34)) (and (= g 62) (= a 33) (= i 36)) (and (= g 62) (= a 33) (= i 52)) (and (= g 70) (= a 33) (= i 90)) (and (= g 71) (= a 33) (= i 42)) (and (= g 82) (= a 33) (= i 34)) (and (= g 82) (= a 33) (= i 77)) (and (= g 85) (= a 33) (= i 55)) (and (= g 85) (= a 33) (= i 78))))
; all signs different
(assert (and (not (= x y)) (not (= x a)) (not (= x b)) (not (= x c)) (not (= x d)) (not (= x e)) (not (= x z)) (not (= x f)) (not (= x g)) (not (= x h)) (not (= x i)) (not (= y a)) (not (= y b)) (not (= y c)) (not (= y d)) (not (= y e)) (not (= y z)) (not (= y f)) (not (= y g)) (not (= y h)) (not (= y i)) (not (= a b)) (not (= a c)) (not (= a d)) (not (= a e)) (not (= a z)) (not (= a f)) (not (= a g)) (not (= a h)) (not (= a i)) (not (= b c)) (not (= b d)) (not (= b e)) (not (= b z)) (not (= b f)) (not (= b g)) (not (= b h)) (not (= b i)) (not (= c d)) (not (= c e)) (not (= c z)) (not (= c f)) (not (= c g)) (not (= c h)) (not (= c i)) (not (= d e)) (not (= d z)) (not (= d f)) (not (= d g)) (not (= d h)) (not (= d i)) (not (= e z)) (not (= e f)) (not (= e g)) (not (= e h)) (not (= e i)) (not (= z f)) (not (= z g)) (not (= z h)) (not (= z i)) (not (= f g)) (not (= f h)) (not (= f i)) (not (= g h)) (not (= g i)) (not (= h i))))
; exclude assignment 1
(assert (not (and (= x 41) (= y 37) (= a 33) (= b 53) (= c 60) (= d 77) (= e 75) (= z 35) (= f 76) (= g 82) (= h 71) (= i 34))))
; exclude assignment 2
(assert (not (and (= x 41) (= y 37) (= a 33) (= b 53) (= c 60) (= d 77) (= e 75) (= z 35) (= f 40) (= g 71) (= h 55) (= i 42))))
(check-sat)
