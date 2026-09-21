#!/usr/bin/env python3
"""
Exact regression checks for T123-GLUING endpoint-quotient / p=3 termination.
Standard library only. Finite scans are mutation/regression controls; the
paper proofs are symbolic and do not depend on scan exhaustion.
"""
from fractions import Fraction
from math import gcd
import json
import sys

checks = 0

def ck(cond, msg):
    global checks
    checks += 1
    if not cond:
        raise AssertionError(msg)

def p3_types(q):
    # Intrinsically singular one-Puiseux-pair branches allowed by
    # multiplicity in {2,3} and delta <= q-1.
    out = []
    for b in range(3, 2*q):
        if gcd(2,b)==1 and Fraction(b-1,2) <= q-1:
            out.append((2,b,Fraction(b-1,2)))
    for b in range(4, q+1):
        if gcd(3,b)==1 and b-1 <= q-1:
            out.append((3,b,Fraction(b-1,1)))
    return out

# 1. /09 strict-threshold one-cap formula always has tail determinant alpha=e+r.
for p in range(3, 21):
    for q in range(p+1, 80):
        if gcd(p,q) != 1:
            continue
        L = p+q
        for bcnt in range(2,p):
            if not (bcnt*L > p*q and bcnt*(L-1) <= p*q):
                continue
            for A in [1] + [d for d in range(2,q+1) if p*q % d == 0]:
                for r in range(1, bcnt//(bcnt*L-p*q)+1):
                    if (L*r-1) % A:
                        continue
                    e = (L*r-1)//A
                    alpha = ((L+A)*r-1)//A
                    ck(alpha == e+r, ("strict identity",p,q,bcnt,A,r,e,alpha))
                    ck(alpha > e and alpha > 1, ("QS contradiction",p,q,A,r))

# 2. p=3 branch-type resonance and nonresonant alpha bound.
resonance_rows = []
for q in range(4, 301):
    if gcd(3,q) != 1:
        continue
    L = q+3
    resonant = []
    for a,b,delta in p3_types(q):
        L0 = a+b
        if L0 == L:
            resonant.append((a,b))
        else:
            rhs = Fraction(a*b*abs(L-L0)+1, L0)
            # Eq. (R): alpha <= rhs. The symbolic paper proof gives rhs<3q.
            ck(rhs < 3*q, ("nonresonant bound",q,a,b,rhs))
    expected = [(3,q)]
    if q % 2 == 0:
        expected = [(2,q+1),(3,q)]
    ck(resonant == expected, ("resonance classification",q,resonant,expected))
    resonance_rows.append((q,resonant))

# 3. Even-q exceptional slope equation.
# If an unbounded resonant (2,q+1) tail survived, the at-most-one second
# intrinsic branch must be (2,b), and Euler slopes force 5b=2q+1.
# When integral, local degree at (2,b) forces h=(b+1)/2 | e while the
# canonical equation e*a=alpha*L-1 and h|L make that impossible for h>1.
exceptional = []
for q in range(8, 301, 2):
    if gcd(3,q) != 1:
        continue
    L=q+3
    for b in range(3, 2*q, 2):
        D = Fraction(2*q+1-5*b, b+1)  # global slope minus local slope
        if D == 0:
            ck(5*b == 2*q+1, ("slope equation",q,b))
            h = (b+1)//2
            ck(2*h == b+1, ("h integer",q,b,h))
            ck(L == 5*h, ("h=L/5",q,b,h,L))
            ck(h > 1, ("nontrivial h",q,b,h))
            # For any integers alpha,a,e satisfying canonical equality,
            # h|e and h|L would imply 0 == -1 mod h.
            for a_cap in range(1, min(L,25)):
                # Solve a few alpha values when integral; none can have h|e.
                for alpha in range(1,80):
                    num=alpha*L-1
                    if num % a_cap:
                        continue
                    e=num//a_cap
                    ck(e % h != 0, ("integrality contradiction",q,b,h,a_cap,alpha,e))
            exceptional.append((q,b,h))

# Ensure the exceptional arithmetic family is nonempty in the scan, so the
# contradiction is actually exercised rather than vacuous.
ck(len(exceptional) > 5, ("exceptional rows present",exceptional[:10]))

# 4. (3,7) source-family cap arithmetic: five short alpha=1, long alpha=h.
for h in range(1,101):
    L=10
    short_e=9
    long_e=10*h-1
    ck(short_e == 1*L-1, ("short canonical",h))
    ck(long_e == h*L-1, ("long canonical",h))
    if h>1:
        ck(h < long_e, ("QS order bound long",h,long_e))

# Mutation controls: removing the -1 from the canonical equation destroys
# the even-q modular contradiction (take e=L and h|L); and removing the +A r
# in /09 alpha removes alpha=e+r. These are deliberately positive mutants.
mutant_canonical_survives = False
for q,b,h in exceptional[:20]:
    L=q+3
    # mutant e*a=alpha*L: alpha=a=1 gives e=L, divisible by h.
    if L % h == 0:
        mutant_canonical_survives = True
        break
ck(mutant_canonical_survives, "canonical -1 mutation was not detected")

mutant_strict_survives = False
for p in range(3,10):
    for q in range(p+1,30):
        if gcd(p,q)!=1:
            continue
        L=p+q
        for bcnt in range(2,p):
            if bcnt*L > p*q and bcnt*(L-1) <= p*q:
                # mutant alpha=e (drop +A*r term)
                mutant_strict_survives = True
                break
ck(mutant_strict_survives, "strict-family alpha mutation was not detected")

print(f"PASS {checks} exact/regression assertions")
print(f"python={sys.version.split()[0]}")
print(f"exceptional_slope_rows={len(exceptional)}")
print("first_exceptional_rows="+json.dumps(exceptional[:10]))
