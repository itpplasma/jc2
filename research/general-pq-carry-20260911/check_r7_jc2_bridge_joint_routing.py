#!/usr/bin/env python3
"""Exact regression checks for r7-jc2-bridge-joint-routing-gpt-5-6-sol-20260915.md.

Predictions frozen before the first run:

P1. H6 zero-root arithmetic gives W-(rho-h)r0=h(r0-s0)>0 for every
    rho>h>=1, r0>s0>=0.
P2. At any root A=z^E U, C=c1*z+..., the constant term of
    W*C' - a*(A'/A)C is (W-aE)c1. Thus aE=W cannot produce -h!=0.
P3. Every nonresonant root has the exhaustive sign split Z=aE-W >0 or <0;
    Z<0 is exactly a*(E/W)<1.
P4. The adapter delta=beta+v*tau^-a, t=tau^b has determinant
    b*tau^(b-a-1) and sends K*t^p to
    b*K*tau^(b(p+1)-a-1).
P5. The exponent map (k,j)->(k,bj-ak) is injective and its image condition
    is ell+ak == 0 mod b.
P6. Translation plus the exponent map has an exact binomial inverse on
    arbitrary finite Laurent coefficient dictionaries, including negative
    t powers and cancellation strata.
P7. For any finite adapter chain, the recursive source exponent equals
    B*(p0+1)-sum_i a_i*prod_{j>i}b_j-1, and the coefficient multiplier is
    prod_i b_i.
P8. The old toric root beta=0 is strictly subcritical from H6 data.
P9. A synthetic resonant datum aE=W fails the constant source equation at
    the first local coefficient, so resonance exclusion genuinely uses the
    auxiliary/source identity rather than a genericity assumption.

This checker proves only these algebraic identities. The universal R7-H9
positive-defect termination and H10 regular-branch theorem are reviewed inputs,
not finite-computation claims of this script.
"""

from math import comb
import random
import sympy as sp

checks = 0


def ck(cond, msg):
    global checks
    checks += 1
    if not cond:
        raise AssertionError(msg)


# P1, P8: exact H6 arithmetic over a broad integer box.
for rho in range(2, 12):
    for h in range(1, rho):
        for r0 in range(1, 10):
            for s0 in range(r0):
                W = rho*r0 - h*s0
                a = rho-h
                ck(W-a*r0 == h*(r0-s0), "P1 identity")
                ck(W-a*r0 > 0, "P8 toric zero must be subcritical")


# P2/P9: definition-level local constant coefficient.
z = sp.symbols("z")
for W in range(1, 14):
    for a in range(1, 8):
        for E in range(1, 8):
            c1, c2, u1, hsrc = sp.symbols("c1 c2 u1 hsrc", nonzero=True)
            # Enough jets to read the constant term. A=z^E(1+u1 z),
            # C=c1 z+c2 z^2.
            A = z**E*(1+u1*z)
            C = c1*z+c2*z**2
            expr = sp.series(W*sp.diff(C,z)-a*(sp.diff(A,z)/A)*C, z, 0, 2).removeO()
            const = sp.expand(expr).coeff(z, 0)
            ck(sp.simplify(const-(W-a*E)*c1) == 0, "P2 local coefficient")
            if W == a*E:
                ck(sp.simplify(const) == 0, "P9 resonant constant must vanish")


# P3: exhaustive sign split and exact H10 regular inequality.
for W in range(1, 40):
    for a in range(1, 15):
        for E in range(1, 20):
            Z = a*E-W
            if Z == 0:
                continue  # excluded by Theorem 1, tested above
            ck((Z > 0) ^ (Z < 0), "P3 sign split")
            ck((Z < 0) == (sp.Rational(a*E, W) < 1), "P3 H10 inequality")


# P4: Jacobian and source transform from coordinate definitions.
v, tau = sp.symbols("v tau", nonzero=True)
beta = sp.symbols("beta")
for aa in range(1, 6):
    for bb in range(1, 6):
        delta = beta + v*tau**(-aa)
        tt = tau**bb
        det = sp.simplify(sp.diff(delta,v)*sp.diff(tt,tau)-sp.diff(delta,tau)*sp.diff(tt,v))
        ck(sp.simplify(det-bb*tau**(bb-aa-1)) == 0, "P4 determinant")
        for pp in range(0, 5):
            lhs = sp.expand(det*tt**pp)
            rhs = bb*tau**(bb*(pp+1)-aa-1)
            ck(sp.simplify(lhs-rhs) == 0, "P4 source exponent")


# P5: exponent injectivity and image congruence over signed Laurent rows.
for aa in range(1, 6):
    for bb in range(1, 6):
        seen = {}
        for k in range(0, 9):
            for j in range(-8, 9):
                image = (k, bb*j-aa*k)
                ck(image not in seen, "P5 exponent collision")
                seen[image] = (k,j)
                ell = image[1]
                ck((ell+aa*k) % bb == 0, "P5 image congruence")
                ck((ell+aa*k)//bb == j, "P5 inverse exponent")


def forward(coeff, aa, bb, beta0):
    """delta^k t^j -> (beta+v tau^-a)^k tau^(bj)."""
    out = {}
    for (k,j), c in coeff.items():
        for r in range(k+1):
            ell = bb*j-aa*r
            out[(r,ell)] = out.get((r,ell), 0) + c*comb(k,r)*beta0**(k-r)
    return {q:c for q,c in out.items() if c}


def inverse(out, aa, bb, beta0):
    """Invert monomial ramification, then w=delta-beta."""
    wt = {}
    for (k,ell), c in out.items():
        q = ell+aa*k
        if q % bb:
            raise AssertionError("terminal coefficient outside exact image")
        j = q//bb
        wt[(k,j)] = wt.get((k,j), 0) + c
    old = {}
    for (k,j), c in wt.items():
        for r in range(k+1):
            old[(r,j)] = old.get((r,j), 0) + c*comb(k,r)*(-beta0)**(k-r)
    return {q:c for q,c in old.items() if c}


# P6: deterministic hostile coefficient dictionaries plus seeded random ones.
fixtures = [
    {(0,-7): 3, (4,-2): -5, (5,3): 2, (2,0): 9},
    {(6,-5): 1, (5,-5): -6, (4,-5): 15, (3,-5): -20,
     (2,-5): 15, (1,-5): -6, (0,-5): 1},  # cancellation-rich binomial
    {(0,-1): 1, (1,-1): -1, (2,-1): 1, (7,4): -3},
]
for coeff in fixtures:
    for aa in range(1,5):
        for bb in range(1,5):
            for beta0 in (-2,-1,0,1,3):
                ck(inverse(forward(coeff,aa,bb,beta0),aa,bb,beta0) == coeff,
                   "P6 deterministic inverse")

rng = random.Random(20260915)
for _ in range(300):
    aa = rng.randint(1,7)
    bb = rng.randint(1,7)
    beta0 = rng.randint(-4,4)
    coeff = {}
    for k in range(0,7):
        for j in range(-6,7):
            if rng.random() < 0.12:
                c = rng.randint(-5,5)
                if c:
                    coeff[(k,j)] = c
    out = forward(coeff,aa,bb,beta0)
    ck(inverse(out,aa,bb,beta0) == coeff, "P6 random inverse")


# P7: recursive vs closed-form source exponent and coefficient multiplier.
for _ in range(500):
    s = rng.randint(1,8)
    avec = [rng.randint(1,6) for _ in range(s)]
    bvec = [rng.randint(1,6) for _ in range(s)]
    p0 = rng.randint(0,9)
    K0 = rng.randint(1,9)
    pcur, Kcur = p0, K0
    for aa,bb in zip(avec,bvec):
        pcur = bb*(pcur+1)-aa-1
        Kcur = bb*Kcur
    B = 1
    for bb in bvec:
        B *= bb
    correction = 0
    for i,aa in enumerate(avec):
        tail = 1
        for bb in bvec[i+1:]:
            tail *= bb
        correction += aa*tail
    pclosed = B*(p0+1)-correction-1
    ck(pcur == pclosed, "P7 exponent closed form")
    ck(Kcur == B*K0, "P7 coefficient product")

print(f"PASS: {checks} exact checks; joint-routing algebra only")
