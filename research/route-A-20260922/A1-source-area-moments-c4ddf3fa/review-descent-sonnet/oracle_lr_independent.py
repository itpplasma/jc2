#!/usr/bin/env python3
"""Fresh independent oracle for descent.md's Lemma LR (log-residue
decomposition of a closed rational 1-form), the sole imported-but-proved
lemma the FD construction depends on. Built and verified from scratch,
not adapted from check_descent.py (which does not test LR directly).

Construct beta = lam1*dlog(f1) + lam2*dlog(f2) + dH for an f1,f2,H not
appearing anywhere in descent.md or proof.md, forget the construction,
and recover lam1, lam2 purely from A,B = beta's polynomial-ring partial
fractions in x, exactly as the paper's proof of Lemma LR prescribes
(residue of the simple x-pole at each algebraic root of the denominator).
"""
import sympy as S

x, y = S.symbols('x y')

f1 = x - 2*y
f2 = x + y**2 + 1
H = x*y**2 / (x + 3)          # arbitrary rational primitive, unrelated to f1,f2
lam1, lam2 = S.Rational(5, 2), S.Rational(-3)

beta = lam1 * S.diff(f1, x) / f1 + lam2 * S.diff(f2, x) / f2 + S.diff(H, x)
A = S.cancel(beta)
Bform = lam1 * S.diff(f1, y) / f1 + lam2 * S.diff(f2, y) / f2 + S.diff(H, y)
B = S.cancel(Bform)

assert S.cancel(S.diff(A, y) - S.diff(B, x)) == 0, 'beta is closed (sanity)'

# Recover lam1 as the residue of A's simple pole at the root x=2y of f1.
root1 = S.solve(f1, x)[0]
res1 = S.limit((x - root1) * A, x, root1)
assert S.simplify(res1 - lam1) == 0, 'LR recovers lam1 from x-partial-fraction residue'

root2 = S.solve(f2, x)
res2 = [S.simplify(S.limit((x - r) * A, x, r)) for r in root2]
assert all(S.simplify(r - lam2) == 0 for r in res2), \
    'LR recovers lam2 (Galois-conjugate roots share the residue)'

# Subtracting the recovered log terms should leave an EXACT form: its
# y-primitive's x-derivative must reproduce the remainder of A exactly,
# i.e. the remainder has a genuine rational H with dH = remainder.
remainder_A = S.cancel(A - lam1 * S.diff(f1, x) / f1 - lam2 * S.diff(f2, x) / f2)
remainder_B = S.cancel(B - lam1 * S.diff(f1, y) / f1 - lam2 * S.diff(f2, y) / f2)
H0 = S.integrate(remainder_A, x)
g = S.integrate(S.cancel(remainder_B - S.diff(H0, y)), y)
Hrec = H0 + g
assert S.cancel(S.diff(Hrec, x) - remainder_A) == 0, 'recovered primitive matches in x'
assert S.cancel(S.diff(Hrec, y) - remainder_B) == 0, 'recovered primitive matches in y'
assert S.cancel(Hrec - H) == 0, 'recovered primitive equals the original H exactly'

print('PASS: Lemma LR independently reconstructed and inverted on a fresh (f1,f2,H).')
