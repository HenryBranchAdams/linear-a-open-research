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
(assert (or (and (= x 25) (= y 40) (= a 8) (= b 11) (= c 41) (= d 32) (= e 45) (= z 1)) (and (= x 25) (= y 40) (= a 24) (= b 11) (= c 41) (= d 32) (= e 45) (= z 1)) (and (= x 49) (= y 45) (= a 27) (= b 11) (= c 37) (= d 34) (= e 38) (= z 10)) (and (= x 49) (= y 45) (= a 27) (= b 11) (= c 37) (= d 34) (= e 38) (= z 23)) (and (= x 49) (= y 45) (= a 27) (= b 11) (= c 37) (= d 34) (= e 38) (= z 31)) (and (= x 49) (= y 45) (= a 27) (= b 11) (= c 37) (= d 34) (= e 38) (= z 43))))
; short form
(assert (or (and (= f 1) (= g 3) (= h 41) (= d 32)) (and (= f 1) (= g 11) (= h 41) (= d 32)) (and (= f 1) (= g 40) (= h 44) (= d 34)) (and (= f 2) (= g 45) (= h 40) (= d 34)) (and (= f 4) (= g 31) (= h 26) (= d 34)) (and (= f 6) (= g 19) (= h 26) (= d 34)) (and (= f 6) (= g 45) (= h 10) (= d 34)) (and (= f 6) (= g 45) (= h 46) (= d 32)) (and (= f 8) (= g 11) (= h 41) (= d 32)) (and (= f 10) (= g 31) (= h 45) (= d 34)) (and (= f 10) (= g 46) (= h 42) (= d 34)) (and (= f 14) (= g 2) (= h 15) (= d 34)) (and (= f 15) (= g 43) (= h 27) (= d 34)) (and (= f 16) (= g 32) (= h 45) (= d 34)) (and (= f 23) (= g 19) (= h 41) (= d 32)) (and (= f 23) (= g 43) (= h 41) (= d 32)) (and (= f 24) (= g 11) (= h 41) (= d 32)) (and (= f 26) (= g 35) (= h 6) (= d 34)) (and (= f 27) (= g 11) (= h 37) (= d 34)) (and (= f 28) (= g 31) (= h 3) (= d 34)) (and (= f 28) (= g 31) (= h 43) (= d 34)) (and (= f 33) (= g 19) (= h 13) (= d 34)) (and (= f 35) (= g 13) (= h 45) (= d 34)) (and (= f 42) (= g 33) (= h 2) (= d 34)) (and (= f 43) (= g 35) (= h 13) (= d 34)) (and (= f 46) (= g 42) (= h 13) (= d 34)) (and (= f 48) (= g 6) (= h 43) (= d 34))))
; linker
(assert (or (and (= g 1) (= a 24) (= i 40)) (and (= g 1) (= a 27) (= i 10)) (and (= g 1) (= a 27) (= i 11)) (and (= g 4) (= a 24) (= i 6)) (and (= g 6) (= a 24) (= i 32)) (and (= g 7) (= a 8) (= i 41)) (and (= g 33) (= a 8) (= i 13))))
; all signs different
(assert (and (not (= x y)) (not (= x a)) (not (= x b)) (not (= x c)) (not (= x d)) (not (= x e)) (not (= x z)) (not (= x f)) (not (= x g)) (not (= x h)) (not (= x i)) (not (= y a)) (not (= y b)) (not (= y c)) (not (= y d)) (not (= y e)) (not (= y z)) (not (= y f)) (not (= y g)) (not (= y h)) (not (= y i)) (not (= a b)) (not (= a c)) (not (= a d)) (not (= a e)) (not (= a z)) (not (= a f)) (not (= a g)) (not (= a h)) (not (= a i)) (not (= b c)) (not (= b d)) (not (= b e)) (not (= b z)) (not (= b f)) (not (= b g)) (not (= b h)) (not (= b i)) (not (= c d)) (not (= c e)) (not (= c z)) (not (= c f)) (not (= c g)) (not (= c h)) (not (= c i)) (not (= d e)) (not (= d z)) (not (= d f)) (not (= d g)) (not (= d h)) (not (= d i)) (not (= e z)) (not (= e f)) (not (= e g)) (not (= e h)) (not (= e i)) (not (= z f)) (not (= z g)) (not (= z h)) (not (= z i)) (not (= f g)) (not (= f h)) (not (= f i)) (not (= g h)) (not (= g i)) (not (= h i))))
(check-sat)
