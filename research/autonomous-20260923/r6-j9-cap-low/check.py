"""Independent finite-permutation oracle for the written orbit argument."""
from fractions import Fraction
from math import gcd

def cycles(p):
    unseen=set(range(len(p))); out=[]
    while unseen:
        x=min(unseen); c=[]
        while x in unseen:
            unseen.remove(x); c.append(x); x=p[x]
        out.append(len(c))
    return sorted(out)

def power(p,k):
    k%=6*len(p)
    out=[]
    for x in range(len(p)):
        for _ in range(k): x=p[x]
        out.append(x)
    return out

# Explicit deck translations, not a gcd formula for the claimed answer.
for l in (1,3,4):
    for s in range(3):
        H=[3*i+(z+1)%3 for i in range(l) for z in range(3)]
        T=[3*((i+1)%l)+(z+(s if i==l-1 else 0))%3
           for i in range(l) for z in range(3)]
        T9=power(T,9); Hminus4=power(H,2)
        Z=[T9[Hminus4[x]] for x in range(3*l)]
        assert cycles(Z)==([3*l] if l in (1,4) else [3,3,3])
        # Mutation removing the literal fibre term must be distinguishable.
        if l==1 and s==0: assert cycles(T9)!=cycles(Z)
for q in (1,3):
    actual=[]
    for r in range(9):
        for a2 in range(2):
            for a5 in range(2):
                if 1-Fraction(a2,2)-Fraction(4*a5,5)==-Fraction(3*(q+r),10)+r:
                    actual.append((r,a2,a5))
    assert actual==([(0,1,1)] if q==1 else [(2,1,0)])
assert 9*6-4*11==10 and 9-4*2==1
print('PASS: all 9 twisted torus actions, Euler positive control, and slope mutation')
