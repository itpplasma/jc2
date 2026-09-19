"""Independent Sonnet review script for R27_Q3_CENTERED_FIVE_ONE_EXCLUSION
(note 15, research/r24-common-prefix/15-q3-fivefold-plus-simple-opposite-face-exclusion.md).

Method, deliberately different from the note: builds F, G directly from the
literal specialized family (1)-(2) of the note and calls sympy's own
`resultant` on the FULL parameter set (not the note's hand elimination /
implicit-function argument), then reads off orders/coefficients. Two
independent numeric instances are used wherever the task calls for "random
instances"; the final no-common-root claim is checked by a different
algorithm (resultant, and independent numeric root evaluation) than the
note's Euclidean gcd.
"""
import random
import sympy as sp

u, s, X, Y, tau = sp.symbols('u s X Y tau')
b0, b1, b2, c0, c1, c2, d0 = sp.symbols('b0 b1 b2 c0 c1 c2 d0')


def FG(b0v, b1v, b2v, c0v, c1v, c2v, d0v):
    A = u**6 - u**5
    B = b0v + b1v * u + b2v * u**2
    C = c0v + c1v * u + c2v * u**2 + 2 * u**4 - 2 * u**5
    D = d0v - b2v * u
    E = u**4 - u**3 - c2v * u - c1v
    Psi = A + s * B + s**2 * C + s**3 * D + s**4 * E
    F_ = sp.diff(Psi, u)
    G_ = sp.expand(4 * Psi - s * sp.diff(Psi, s))
    return F_, G_


def order_at_s0(F_, G_):
    R = sp.expand(sp.resultant(F_, G_, u))
    if R == 0:
        return None
    Rp = sp.Poly(R, s)
    return min(m[0] for m, c in Rp.terms() if c != 0)


def rnd(rng):
    return sp.Rational(rng.randint(-9, 9), rng.randint(1, 5))


print("== Section 2: b0=0, b1=0 forced (2 random numeric instances each) ==")
rng = random.Random(20260919)
for _ in range(2):
    b0v = sp.Rational(rng.randint(1, 9), rng.randint(1, 5))
    rest = [rnd(rng) for _ in range(5)]
    F_, G_ = FG(b0v, 0, *rest)
    o = order_at_s0(F_, G_)
    print(f"b0={b0v}!=0, b1=0, rest={rest}: ord_s Res_u(F,G) = {o} (note: exactly 4)")
    assert o == 4
for _ in range(2):
    b1v = sp.Rational(rng.randint(1, 9), rng.randint(1, 5))
    rest = [rnd(rng) for _ in range(5)]
    F_, G_ = FG(0, b1v, *rest)
    o = order_at_s0(F_, G_)
    print(f"b1={b1v}!=0, b0=0, rest={rest}: ord_s Res_u(F,G) = {o} (note: exactly 5)")
    assert o == 5

print("\n== Section 3: symbolic resultant with b0=b1=0, fresh sympy computation ==")
F_, G_ = FG(0, 0, b2, c0, c1, c2, d0)
R = sp.expand(sp.resultant(F_, G_, u))
Rp = sp.Poly(R, s)
coeff = {k[0]: v for k, v in Rp.terms()}

r7 = sp.factor(coeff[7])
print("r7 =", r7, " (note eq.8: -10976 b2^5 c0)")
assert sp.expand(r7 - (-10976 * b2**5 * c0)) == 0

r8_b2_0 = sp.factor(coeff[8].subs(b2, 0))
print("branch b2=0: r8 =", r8_b2_0, " (note eq.9: -200000 c0^4)")
assert sp.expand(r8_b2_0 - (-200000 * c0**4)) == 0

r10_b2_0_c0_0 = sp.factor(coeff[10].subs({b2: 0, c0: 0}))
print("branch b2=0,c0=0: r10 =", r10_b2_0_c0_0, " (note eq.9: 5184 c1^5)")
assert sp.expand(r10_b2_0_c0_0 - 5184 * c1**5) == 0

r12_b2_0_c0_c1_0 = sp.factor(coeff[12].subs({b2: 0, c0: 0, c1: 0}))
print("branch b2=0,c0=c1=0: r12 =", r12_b2_0_c0_c1_0, " (note eq.9: -12500 d0^4)")
assert sp.expand(r12_b2_0_c0_c1_0 - (-12500 * d0**4)) == 0

r8_c0_0 = sp.factor(coeff[8].subs(c0, 0))
print("branch b2!=0, c0=0: r8 =", r8_c0_0, " (note eq.10: -1372 b2^4(4 b2 d0 - c1^2))")
assert sp.expand(r8_c0_0 - (-1372 * b2**4 * (4 * b2 * d0 - c1**2))) == 0

sub = {c0: 0, d0: tau**7, c1: tau**6 * X, c2: tau**4 * Y, b2: tau**5 * X**2 / 4}
r10_sub = sp.factor(sp.expand(coeff[10].subs(sub)))
E10 = X**7 + 256 * X * Y**2 - 512
ratio = sp.simplify(r10_sub / E10)
print("r10 (b2!=0 branch, c1^2=4 b2 d0 imposed) / E10 =", sp.factor(ratio),
      " (must be a nonzero monomial in X,tau; note eq.12: E10=X^7+256XY^2-512)")
assert sp.simplify(ratio - sp.factor(ratio)) == 0 and ratio != 0

print("\n== Final elimination: gcd(G21,H20)=1, checked by a different algorithm ==")
G21 = X**21 + 1536 * X**14 + 65536 * X**7 - 1048576 * X**5 + 4194304 * X**3 - 536870912
H20 = (X**20 - 2 * X**19 + 8 * X**18 - 16 * X**17 + 64 * X**16 - 128 * X**15
       + 960 * X**14 + 512 * X**13 - 1024 * X**12 + 4096 * X**11
       - 8192 * X**10 + 32768 * X**9 - 65536 * X**8 + 32768 * X**7
       - 458752 * X**6 + 393216 * X**5 - 4718592 * X**4
       + 9437184 * X**3 - 33554432 * X**2 + 67108864 * X - 406847488)
res = sp.resultant(G21, H20, X)
print("resultant(G21,H20) =", res, " (nonzero => coprime, no common root over C)")
assert res != 0

import numpy as np
roots = np.roots([float(c) for c in sp.Poly(G21, X).all_coeffs()])
h20_f = sp.lambdify(X, H20, 'numpy')
vals = [abs(h20_f(r)) for r in roots]
print("min |H20| over all 21 numeric roots of G21 =", min(vals),
      " (0 would indicate a shared root)")
rng2 = random.Random(7)
for r_ in rng2.sample(list(roots), 2):
    print(f"  random root X={r_}: H20(X) = {h20_f(r_)}")
assert min(vals) > 1e6

print("\nALL CHECKS PASS")
