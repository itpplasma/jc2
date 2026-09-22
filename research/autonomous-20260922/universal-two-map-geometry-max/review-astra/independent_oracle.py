#!/usr/bin/env python3
"""Exact control checks, independent of the author and older pair resultants.

All polynomial arithmetic is over QQ. The cyclic-cover example is used on
the explicitly localized source t != 0; it is not an affine-plane Keller
map. These checks do not certify the universal geometric theorem.
"""

import sympy as sp


checks = 0


def check(condition, label):
    global checks
    if not condition:
        raise AssertionError(label)
    checks += 1
    print("PASS", label)


t, s, z, c = sp.symbols("t s z c")
p = t**4 + t**3
q = t**6 + sp.Rational(3, 2) * t**5 + sp.Rational(3, 8) * t**4 - t**3 / 16
t0 = sp.Rational(-3, 4)
check(sp.diff(p, t).subs(t, t0) == 0
      and sp.diff(p, t, 2).subs(t, t0) == sp.Rational(9, 4),
      "negative-margin control has a simple p-critical point at -3/4")
check(sp.diff(q, t).subs(t, t0) == sp.Rational(27, 128),
      "that parameter is immersive")
check(sp.gcd(sp.Poly(p - p.subs(t, t0), t, domain=sp.QQ),
             sp.Poly(q - q.subs(t, t0), t, domain=sp.QQ)).monic()
      == sp.Poly(t + sp.Rational(3, 4), t, domain=sp.QQ),
      "that target image has exactly one normalization preimage")
check(sp.Poly(p, t).degree() == 4
      and sp.gcd(sp.Poly(sp.diff(p, t), t),
                 sp.Poly(sp.diff(q, t), t)).monic().as_expr() == t**2,
      "projection degree is four and the cusp derivative factor is t^2")

# Nonplane calibration: retained X=A1_s x Gm_t inside Y=A2_(s,t).
# A nonlinear target shear (U,V)->(U+V^2,V) is also tested.
u = s + t**6
v = t**3
jacobian = sp.det(sp.Matrix([[sp.diff(u, s), sp.diff(u, t)],
                             [sp.diff(v, s), sp.diff(v, t)]]))
check(jacobian == 3 * t**2
      and sp.cancel(jacobian / (3 * t**2)) == 1,
      "cyclic-cover calibration stays etale on t!=0 after a target shear")
check(sp.expand(u.subs(s, c - t**6) - c) == 0
      and sp.Poly(v, t).degree() == 3
      and sp.Poly(sp.diff(v, t), t) == sp.Poly(3 * t**2, t),
      "its connected generic u-fibre has finite ramification two and degree three")
check(v.subs(t, 0) == 0 and sp.cancel(v.subs(t, 1 / z)) == z**(-3),
      "of the two retained Gm ends, only infinity is a v-polar end")

# Mutating to U=V makes the branch projection constant. Merely having an
# etale map on an open source no longer supplies generic primitivity.
roots = sp.roots(t**3 - 1, t)
check(len(roots) == 3 and set(roots.values()) == {1}
      and all(sp.simplify(root**3 - 1) == 0 for root in roots),
      "constant-branch-projection mutation has three smooth fibre components")

print(f"PASS {checks} exact directional controls")
