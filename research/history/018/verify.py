from fractions import Fraction

pairs = [
    ("PA-DE", Fraction(23,4), 3),
    ("*306-TU", 10, 8),
    ("*324-DI-RA", Fraction(5,2), 2),
    ("QE-PU", 2, 2),
    ("TA-I-*123", Fraction(5,2), 2),
    ("DI-NA-U", 4, 4),
]

rels = [(n, (b>a)-(b<a)) for n,a,b in pairs]
assert sum(r == -1 for _,r in rels) == 4
assert sum(r == 0 for _,r in rels) == 2
assert sum(r == 1 for _,r in rels) == 0

# Conditional sign test on non-ties under symmetric direction null.
non_ties = sum(r != 0 for _,r in rels)
p_all_same_direction = Fraction(1, 2**non_ties)
assert p_all_same_direction == Fraction(1,16)

# HT34 current edited state.
reference, pa3, kiro = 100, 70, 30
assert pa3 + kiro == reference
assert reference - pa3 == kiro

print("Iteration 18 checks passed.")
print("HT9: 4 decreases, 2 ties, 0 increases")
print("Conditional one-direction sign-null probability:", float(p_all_same_direction))
print("HT34: 100 = 70 + 30")
