#!/usr/bin/env python3
"""Exact controls for R27-A packet 04.

Checks:
  * the local A<B symplectic family has dP^dQ=kappa dx^dy;
  * its Liouville residue vanishes while the selected simple trace coefficient
    remains a freely chosen p-derivative;
  * the Kummer orbit simple-pole formula has the stated residues and a
    polynomial numerator for a range of coprime (r,s).

This is scoped control algebra, not an RNS exclusion or JC2 proof.
"""

from math import gcd
import sympy as sp


def assert_zero(expr, label):
    got = sp.factor(sp.cancel(expr))
    if got != 0:
        raise AssertionError(f"{label}: {got}")


def local_freedom_checks():
    p, sig, kappa, alpha = sp.symbols("p sig kappa alpha", nonzero=True)
    checked = 0

    for A, B in ((1, 2), (1, 3), (2, 5), (3, 7)):
        gap = B - A
        for k in (1, 2):
            m0 = gap + 1
            m = (k + 1) * B - A
            c0 = p**2 + p + 1
            ck = p**3 + 2*p + 3
            X = alpha + c0*sig**m0 + ck*sig**m
            x = sig**A * X
            y = sig**(-B)
            P = p
            Q = p**2 + p
            for mm, cc in ((m0, c0), (m, ck)):
                Q += -kappa*B*sp.diff(cc, p)/(mm + A - B) * sig**(mm + A - B)

            wedge_PQ = sp.diff(P, p)*sp.diff(Q, sig) - sp.diff(P, sig)*sp.diff(Q, p)
            wedge_xy = sp.diff(x, p)*sp.diff(y, sig) - sp.diff(x, sig)*sp.diff(y, p)
            assert_zero(wedge_PQ - kappa*wedge_xy, f"local Keller A={A} B={B} k={k}")
            checked += 1

            # Res(x dy) is the sigma^-1 coefficient.
            liouville = sp.expand(x*sp.diff(y, sig)).coeff(sig, -1)
            assert_zero(liouville, f"Liouville A={A} B={B} k={k}")
            checked += 1

            # The simple-pole coefficient is Res(y^k dQ), and packet 03
            # predicts -kappa B d_p X_{(k+1)B-A}.
            simple = sp.expand(y**k * sp.diff(Q, sig)).coeff(sig, -1)
            target = -kappa*B*sp.diff(ck, p)
            assert_zero(simple-target, f"simple trace A={A} B={B} k={k}")
            checked += 1

    return checked


def kummer_orbit_checks():
    p, d, kappa, b = sp.symbols("p d kappa b", nonzero=True)
    checked = 0

    for r in range(2, 9):
        for s in range(r+1, 13):
            if gcd(r, s) != 1:
                continue
            u = pow(s, -1, r)  # 1 <= u <= r-1
            v = (1 - s*u)//r
            t = s + v - 1
            if t < 1:
                raise AssertionError(f"nonpositive numerator exponent r={r} s={s}: {t}")
            checked += 1

            G = d**r - p**s
            H = -kappa * p**t * d**(u-1)

            # At a root b^r=p^s, the residue H/G_d must equal
            # a=-(kappa/r) p^(v-1) b^u.  Clear b^r-p^s explicitly.
            residue_H = -kappa * p**t * b**(u-1) / (r*b**(r-1))
            a = -kappa * p**(v-1) * b**u / r
            cleared = sp.together(residue_H-a) * r * b**r / (-kappa*b**u)
            # cleared = p^t - p^(v-1)b^r = p^(v-1)(p^s-b^r).
            expected = p**(v-1) * (p**s-b**r)
            assert_zero(cleared-expected, f"Kummer residue r={r} s={s}")
            checked += 1

            # Verify the partial-fraction base identity modulo b^r=p^s:
            # sum b_i^u/(d-b_i) = r p^s d^(u-1)/G.
            # The proposed right side decays at infinity and its residue at b
            # differs from b^u by a multiple of p^s-b^r.
            base_num = r*p**s*d**(u-1)
            base_res = sp.cancel(base_num.subs(d, b)/(r*b**(r-1)))
            base_cleared = sp.cancel((base_res-b**u) * b**(r-u))
            assert_zero(base_cleared-(p**s-b**r), f"orbit base residue r={r} s={s}")
            checked += 1
            if sp.degree(base_num, d) >= sp.degree(G, d):
                raise AssertionError(f"orbit base does not decay r={r} s={s}")
            checked += 1

            # H really is polynomial: t>=1 and 0<=u-1<r.
            if sp.degree(H, d) >= r:
                raise AssertionError(f"Kummer numerator d-degree too large r={r} s={s}")
            checked += 1

    return checked


def main():
    c1 = local_freedom_checks()
    c2 = kummer_orbit_checks()
    print(f"R27 trace/orbit controls: PASS; {c1+c2} exact checks ({c1}+{c2})")


if __name__ == "__main__":
    main()
