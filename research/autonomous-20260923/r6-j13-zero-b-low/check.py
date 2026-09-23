"""Independent finite arithmetic checks; no topology or source admission verifier."""
from fractions import Fraction as F
from math import gcd

# Count semigroup gaps directly, independent of the displayed Apery formula.
values={6*a+10*b+43*c for a in range(40) for b in range(25) for c in range(6)}
gaps=[i for i in range(150) if i not in values]
assert len(gaps)==29 and max(gaps)==57

# Direct permutation cycle traversal, without a gcd-order formula.
for L in range(1,14):
    unseen=set(range(L)); sizes=[]
    while unseen:
        start=next(iter(unseen)); x=start; n=0
        while x in unseen:
            unseen.remove(x); n+=1; x=(x+13)%L
        sizes.append(n)
    assert len(sizes)==gcd(L,13)
    if L<=12:
        assert sizes==[L]

# Compare rational orbifold Euler characteristics, not rearranged integer eq.
def records(q):
    return [(r,a,b) for r in range(20) for a in (0,1) for b in (0,1)
            if 1-F(a,2)-F(4*b,5)==-F(3*(q+r),10)+r]
assert records(1)==[(0,1,1)]
assert (2,1,0) in records(3)  # known positive local control
assert (7,0,0) in records(13) # cutoff matters

# Exhaust the full source degree totals once q=1 is derived.
for e in range(2,7):
    possibilities=[(k,t) for k in range(e+1) for t in range(1,e+2)
                   if 2*(t-1)==e-k and e+k==2*e]
    assert possibilities==[(e,1)]
    assert not any((2*a)%(2*e)==1 for a in range(2*e))
# Odd-degree positive control for the same root congruence.
assert (2*4)%7==1
print('PASS: semigroup gaps, literal slope permutations, Euler controls, source totals, roots')
