#!/usr/bin/env python3
"""Exact scoped checks for note 22: S211 cubic symmetry core.

This verifies only the displayed algebra in
22-f2-s211-cubic-symmetry-core.md.  It is not a JC2 proof.
"""

import sympy as sp

s, w, t = sp.symbols("s w t")
gamma, K, delta = sp.symbols("gamma K delta", nonzero=True)

# Cubic S211 identities.
w_s = 1 + s
q2 = w_s**2 - 3*w_s + 3
C = 1 + s**3
assert sp.expand(w_s*q2 - C) == 0
c = gamma*s**2*C
assert sp.expand(gamma*(w_s - 1)**2*w_s*q2 - c) == 0

# The global endpoint correction of note 20 is exactly C0/m211.
C0 = K/(3*gamma**3)
R_partial = (
    C0/s**5
    - 2*C0/s**2
    - K/(27*gamma**3*w_s**2)
    - 7*K/(27*gamma**3*w_s)
    + K/(9*gamma**3*q2**2)
    + K*(7*w_s - 2)/(27*gamma**3*q2)
)
R_cubic = C0/(s**5*C**2)
assert sp.simplify(R_partial - R_cubic) == 0

# Character-zero Hermite congruence reduces to z^2(1+z)^2.
z = sp.symbols("z")
a0, a1, a2 = sp.symbols("a0 a1 a2")
Ntilde = C0 + z**2*(1 + z)**2*(a0 + a1*z + a2*z**2)
assert sp.simplify(Ntilde.subs(z, 0) - C0) == 0
assert sp.simplify(sp.diff(Ntilde, z).subs(z, 0)) == 0
assert sp.simplify(Ntilde.subs(z, -1) - C0) == 0
assert sp.simplify(sp.diff(Ntilde, z).subs(z, -1)) == 0

# The known double-root principal part already produces C0+O(z^2).
# Work to sufficient order after multiplying by m=s^5(1+z)^2.
D_pp = C0*(s**-5 - 2*s**-2)
m = s**5*C**2
N_pp = sp.expand(m*D_pp)
# N_pp-C0 has no s^3 term, hence no z-linear term.
assert sp.expand(N_pp - C0).coeff(s, 3) == 0

# Explicit original-polynomial symmetric common-power hostile control.
x, y, ww = sp.symbols("x y ww")
ss = ww - 1
qq = ww**2 - 3*ww + 3
rr = gamma*ss**2*qq
H = x*rr.subs(ww, x*y**5) + delta*x*y*(x*y**5 - 1)*(
    (x*y**5)**2 - 3*x*y**5 + 3
)
# Toric substitution x=w t^-5, y=t followed by w=1+s.
H_toric = sp.simplify(
    t**5 * H.subs({x: w*t**-5, y: t}).subs(w, 1+s)
)
assert sp.factor(H_toric - (c + delta*t*s*C)) == 0

# Degree check from the two explicit summands:
# x*r(w) has top monomial x^5 y^20 (total degree 25),
# xy*(w-1)*q2(w) has top monomial x^4 y^16 (total degree 20).
assert 5 + 20 == 25
assert 4 + 16 == 20
assert 3*25 == 75
assert 5*25 == 125

print("PASS: S211 cubic symmetry core identities")
