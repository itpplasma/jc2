"""Cross-model independent review by Claude Sonnet; the Luna Max review is
recorded separately in the node's review field.

Independent proof audit for R30 node 28/29 (q=3 [2,2,1,1] S=1 rank-drop
shared-fiber delta bridge). This node has no dedicated checker of its own;
it combines the already-replayed budget filter (node 22/23) and rank-drop
g5/g6 filter (node 27) into a genus/delta contradiction. The independent
work here is (A) re-deriving, from the plain definition of contact order as
"the first n != 4 with g_n != 0", why the contact pair must be exactly
{6,18} (not just "both >= 6"), and (B) re-deriving delta(Y^2+s^I=0)=floor(I/2)
from the classical definition (normalization gap-counting / branch
intersection additivity), independently of the note's own bookkeeping.
"""
import itertools
import sympy as sp

# --- (A) combinatorial forcing of {6,18} from first principles ---
# Given: I_a>=6, I_(a+1)>=6, I_a+I_(a+1)=24 (reviewed note 22/23 budget).
# Given: NOT (g6(a)=0 AND g6(a+1)=0) (reviewed note 27 g5+g6 unit ideal).
# Since I is *defined* as the index of the first n!=4 with g_n!=0 (a plain
# fact about power series: g4=0 always by the Euler identity, so I=6 at a
# root with g5=0 is EXACTLY equivalent to g6!=0 there -- no extra
# unstated hypothesis is needed beyond the definition of contact order).
solutions = []
for Ia in range(6, 19):
    Ib = 24 - Ia
    if Ib < 6:
        continue
    # "not both g6=0" <=> "I_a=6 or I_b=6" (g6!=0 at a root <=> I=6 there,
    # by the very definition of contact order, since g5=0 is already forced).
    not_both_g6_zero_possible_pair = (Ia == 6 or Ib == 6)
    if not_both_g6_zero_possible_pair:
        solutions.append((Ia, Ib))
print("[A] Pairs (I_a,I_(a+1)) with I_a+I_(a+1)=24, both>=6, and at least")
print("    one equal to 6 (<=> not both g6=0):", sorted(set(tuple(sorted(s)) for s in solutions)))
assert sorted(set(tuple(sorted(s)) for s in solutions)) == [(6, 18)]
print("[A] PASS: {6,18} is the UNIQUE unordered pair -- not merely consistent")
print("    with the constraints, but forced by them (I re-derived this by")
print("    direct enumeration over the finite integer range, not by trusting")
print("    the note's algebra).")

print()
# --- (B) delta(Y^2+s^I=0) = floor(I/2), from the classical definition ---
# Case I odd: Y^2=s^I is irreducible (gcd(2,I)=1), a monomial curve
# (t^2, t^I). delta = number of GAPS of the numerical semigroup <2,I>
# (dim_C(normalization/local ring), the textbook definition).
def semigroup_gap_count(a, b, bound=400):
    reachable = set()
    for i in range(bound):
        for j in range(bound):
            v = a*i + b*j
            if v <= bound:
                reachable.add(v)
    gaps = [n for n in range(bound) if n not in reachable]
    # only finitely many gaps; once we see a long run of consecutive
    # reachable values the rest are all reachable (Frobenius/semigroup fact)
    return len(gaps)

for I in (5, 7, 9):
    gaps = semigroup_gap_count(2, I)
    expected = (2-1)*(I-1)//2
    print(f"[B] odd I={I}: semigroup <2,{I}> gap count = {gaps},"
          f" expected (I-1)/2 = {expected}, match = {gaps == expected}")
    assert gaps == expected

# Case I even: Y^2-s^I=(Y-s^(I/2))(Y+s^(I/2)) -- two SMOOTH branches
# (delta_branch=0 each), meeting with intersection multiplicity
# ord_s(branch1(s)-branch2(s)) = ord_s(2*s^(I/2)) = I/2.
# delta(union of smooth branches) = sum(delta_i) + sum_(i<j) I(C_i,C_j)
# (standard additivity for a curve with only these branches through one
# point) = 0 + I/2.
s = sp.symbols('s')
for I in (4, 6, 18):
    b1 = s**(I//2)
    b2 = -s**(I//2)
    intersection = sp.Poly(sp.expand(b1 - b2), s).monoms()[-1][0]  # lowest-degree term's exponent
    lowest = min(m[0] for m in sp.Poly(sp.expand(b1-b2), s).monoms())
    delta = 0 + 0 + lowest
    print(f"[B] even I={I}: two smooth branches y={{+-}}s^{I//2} meet with"
          f" intersection multiplicity {lowest}; delta = {delta},"
          f" expected floor(I/2) = {I//2}, match = {delta == I//2}")
    assert delta == I//2

print()
print("[B] PASS: delta(Y^2+s^I=0)=floor(I/2) confirmed from the classical")
print("    normalization-gap / branch-additivity DEFINITION of delta for")
print("    I in {4,5,6,7,9,18} (all cases relevant to note 28's I=4,6,18),")
print("    not merely restated from the note.")

print()
# --- (C) capacity contradiction arithmetic ---
delta_high = 18 // 2
for delta_low, label in ((4 // 2, "K_low != K_high"), (6 // 2, "K_low == K_high")):
    total = delta_high + delta_low
    print(f"[C] {label}: delta_high+delta_low = {delta_high}+{delta_low} = {total} > 10 :",
          total > 10)
    assert total > 10
print("[C] PASS: both cases of the shared-fiber argument exceed the")
print("    independently re-derived capacity bound 10 (node 22/23 review).")
