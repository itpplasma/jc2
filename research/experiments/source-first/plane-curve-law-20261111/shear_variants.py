"""Shear depth m: alpha_m: y -> y + x^(-m), 1 <= m <= n <= c, applied to the seed
h0 = y^c x^a0 (x^n - 1), T0 = x (x^n - 1) y, a0 = c + (c-1) n.

h1 = (x^m y + 1)^c x^(a0 - c m) (x^n - 1),  T1 = q(h1) * (x^n - 1)(x^m y + 1) / x^(m-1),
q(h) = h^N (a0 > c m) or h + 1 (a0 = c m, i.e. c = n = m).  J(h1,T1) = -(c-1) n h1 q(h1).
At the c places over x = oo the coordinates have v(x) = -1, v(y) = min(m, n+1) = m and T has
ramification e = n, so (M,a,e) = (1,m,n): monomial-free for every m <= n, sharp iff m = n,
balanced (excluded for Keller pairs by row C1) iff m = 1.  Exact checks in Sage over QQ.
"""
import json
from sage.all import QQ, FunctionField, PolynomialRing


def run(c, n, m, t0=2):
    P = PolynomialRing(QQ, 'u,v')
    u, v = P.gens()
    a0 = c + (c - 1) * n
    assert a0 - c * m >= 0
    h1 = (u ** m * v + 1) ** c * u ** (a0 - c * m) * (u ** n - 1)
    if a0 - c * m == 0:
        q = h1 + 1
        qt = t0 + 1
    else:
        N = -(-(m - 1) // (a0 - c * m)) if m > 1 else 0
        q = h1 ** N
        qt = t0 ** N
    num = q * (u ** n - 1) * (u ** m * v + 1)
    assert num % (u ** (m - 1)) == 0
    T1 = P(num / u ** (m - 1))
    J = h1.derivative(u) * T1.derivative(v) - h1.derivative(v) * T1.derivative(u)
    assert J == -(c - 1) * n * h1 * q
    Kx = FunctionField(QQ, 'x')
    xx = Kx.gen()
    R = PolynomialRing(Kx, 'Y')
    Yv = R.gen()
    f = R(h1(xx, Yv) - t0)
    L = Kx.extension(f / f.leading_coefficient(), names=('y',))
    y = L.gen()
    x = L(xx)
    T = L(T1(x, y))
    omega = (~L(h1.derivative(v)(x, y))) * x.differential()
    assert T.differential() == L((c - 1) * n * t0 * qt) * omega
    rows = []
    for p in (x.divisor_of_poles() + y.divisor_of_poles()).support():
        vT = T.valuation(p)
        e = -vT if vT < 0 else T.differential().valuation(p) + 1
        rows.append(('W' if vT < 0 else 'E', int(p.degree()), int(x.valuation(p)), int(y.valuation(p)), int(e)))
    einf = [r_ for r_ in rows if r_[0] == 'E' and r_[2] < 0]
    assert len(einf) == 1 and einf[0][1] == c and einf[0][2] == -1 and einf[0][3] == m and einf[0][4] == n
    return dict(c=c, n=n, m=m, genus=int(L.genus()), places=rows, E_inf=(1, m, n))


if __name__ == '__main__':
    out = []
    for (c, n, m) in [(3, 3, 1), (3, 3, 2), (3, 3, 3), (4, 3, 2), (4, 3, 3), (5, 4, 3)]:
        res = run(c, n, m)
        out.append(res)
        tag = 'sharp' if m == n else ('balanced' if m == 1 else 'e >= a-M+2')
        print('c=%d n=%d m=%d  g=%d  E_inf (M,a,e)=(1,%d,%d) [%s]  places(kind,deg,v(x),v(y),e)=%s' % (
            c, n, m, res['genus'], m, n, tag, res['places']))
    json.dump(out, open('shear_variants.json', 'w'), indent=1)
    print('ALL SHEAR-VARIANT CHECKS PASSED')
