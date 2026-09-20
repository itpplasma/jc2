#!/usr/bin/env python3
"""INV-D-construction-8: transition determinant of {P^i Q^j} vs {x^a y^b} over B^p.

B = F_p[x,y], B^p = F_p[x^p,y^p] (F_p perfect).  B is B^p-free with basis
x^a y^b, 0<=a,b<p.  Write P^i Q^j = sum_{a,b} M[(i,j),(a,b)] x^a y^b with
M entries in B^p = F_p[X,Y], X=x^p, Y=y^p.  Compute det M and compare with
J^(p^2 (p-1)/2)  (claimed here)  and  J^(p^2)  (claimed in the idea sheet).
"""
import sys
from sympy import symbols, Poly, GF, expand, srepr
from sympy.polys.rings import ring
from sympy.polys.domains import GF as GFdom

x, y = symbols('x y')


def build_matrix(P, Q, p, R, X, Y):
    """R = F_p[X,Y] ring object; returns p^2 x p^2 list of PolyElement."""
    # expand P^i Q^j as sympy Poly in x,y with modulus p
    Pp = Poly(P, x, y, modulus=p)
    Qp = Poly(Q, x, y, modulus=p)
    n = p * p
    idx = [(i, j) for i in range(p) for j in range(p)]
    col = {(a, b): k for k, (a, b) in enumerate([(a, b) for a in range(p) for b in range(p)])}
    M = [[R.zero for _ in range(n)] for _ in range(n)]
    for rown, (i, j) in enumerate(idx):
        f = (Pp ** i) * (Qp ** j)
        for (e, g), c in f.terms():
            cc = int(c) % p
            if cc == 0:
                continue
            a, b = e % p, g % p
            M[rown][col[(a, b)]] += R.domain(cc) * X ** ((e - a) // p) * Y ** ((g - b) // p)
    return M


def bareiss_det(M, R):
    n = len(M)
    A = [row[:] for row in M]
    sign = 1
    prev = R.one
    for k in range(n - 1):
        if A[k][k] == R.zero:
            piv = None
            for t in range(k + 1, n):
                if A[t][k] != R.zero:
                    piv = t
                    break
            if piv is None:
                return R.zero
            A[k], A[piv] = A[piv], A[k]
            sign = -sign
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                num = A[i][j] * A[k][k] - A[i][k] * A[k][j]
                A[i][j] = num.exquo(prev) if num != R.zero else R.zero
            A[i][k] = R.zero
        prev = A[k][k]
    d = A[n - 1][n - 1]
    return d if sign == 1 else -d


def jac(P, Q):
    from sympy import diff
    return expand(diff(P, x) * diff(Q, y) - diff(P, y) * diff(Q, x))


def frob_power(J, e, p, R, X, Y):
    """J^e as element of R=F_p[X,Y], valid only if p^2 | e ... general: substitute."""
    Je = Poly(J, x, y, modulus=p) ** e
    out = R.zero
    for (a, b), c in Je.terms():
        cc = int(c) % p
        if cc == 0:
            continue
        if a % p or b % p:
            return None  # not in B^p
        out += R.domain(cc) * X ** (a // p) * Y ** (b // p)
    return out


def run(name, P, Q, p):
    R, X, Y = ring("X,Y", GFdom(p))
    M = build_matrix(P, Q, p, R, X, Y)
    d = bareiss_det(M, R)
    J = jac(P, Q)
    m1 = p * p * (p - 1) // 2
    m2 = p * p
    t1 = frob_power(J, m1, p, R, X, Y)
    t2 = frob_power(J, m2, p, R, X, Y)
    print(f"[{name}]  p={p}  P={P}  Q={Q}")
    print(f"   J = {J}")
    print(f"   det M                 = {d}")
    print(f"   J^(p^2(p-1)/2)=J^{m1:<4} = {t1}")
    print(f"   J^(p^2)      =J^{m2:<4} = {t2}")
    print(f"   det == J^(p^2(p-1)/2) : {d == t1}")
    print(f"   det == J^(p^2)        : {d == t2}")
    print(f"   det is a unit (in F_p*): {d != R.zero and d.is_ground}")
    print()

CONTROLS = [
    ("POS identity (x,y)",              x,            y),
    ("POS shear (x, y+x^3)",            x,            y + x**3),
    ("POS shear (x, y+x^7)",            x,            y + x**7),
    ("POS char-p Keller NON-automorphism (x+x^p, y)", None, y),  # P filled per p
    ("NEG (x, y^2)  J=2y",              x,            y**2),
    ("NEG (x, x*y^2+y)  J=2xy+1",       x,            x * y**2 + y),
    ("MUT J=0 common power (H^3,H^5), H=x+y^2", None, None),
]


def main():
    for p in [2, 3, 5]:
        for name, P, Q in CONTROLS:
            if name.startswith("POS char-p"):
                P = x + x**p
                Q = y
            if name.startswith("MUT"):
                H = x + y**2
                P, Q = expand(H**3), expand(H**5)
            run(name, P, Q, p)
    # p=7 only for the cheap monomial controls
    for name, P, Q in [("POS identity (x,y)", x, y), ("NEG (x, y^2)  J=2y", x, y**2)]:
        run(name, P, Q, 7)


if __name__ == "__main__":
    main()
