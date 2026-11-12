"""Submersion control: h = x + x^k y (k >= 3), T = (1 + x^(k-1) y)^(k-1).

Exact checks (Sage, over QQ):
  * J(h,T) = (k-1) h^(k-1);
  * h has no critical point in C^2 (Groebner basis of (h_x, h_y) is (1)), so every fibre
    of the pencil h = t is smooth: the pencil-level Keller property "dH never vanishes";
  * the special fibre h = 0 is {x=0} (T = 1) disjoint union {1 + x^(k-1) y = 0} (T = 0):
    J vanishes exactly there, and T is constant on each component;
  * generic fibre h = t0: genus, places, valuations, e, mu, exactness dT = -phi(t0) dx/h_y,
    the mixed place x -> oo, y -> 0 with (M,a,e) = (1,k-1,k-1).
"""
import json, sys
from sage.all import QQ, FunctionField, PolynomialRing, ideal


def run(k, t0=2):
    P = PolynomialRing(QQ, 'u,v')
    u, v = P.gens()
    h = u + u ** k * v
    T = (1 + u ** (k - 1) * v) ** (k - 1)
    J = h.derivative(u) * T.derivative(v) - h.derivative(v) * T.derivative(u)
    assert J == (k - 1) * h ** (k - 1)
    crit = ideal([h.derivative(u), h.derivative(v)]).groebner_basis()
    assert list(crit) == [1], 'h has a critical point'
    # special fibre h = 0 = u (1 + u^(k-1) v)
    assert h == u * (1 + u ** (k - 1) * v)
    assert T(0, v) == 1
    # T on the component 1 + u^(k-1) v = 0 is 0 (T is a power of that factor)
    # generic fibre
    Kx = FunctionField(QQ, 'x')
    xx = Kx.gen()
    R = PolynomialRing(Kx, 'Y')
    Yv = R.gen()
    f = R(h(xx, Yv) - t0)
    f = f / f.leading_coefficient()
    L = Kx.extension(f, names=('y',))
    y = L.gen()
    x = L(xx)
    g = L.genus()
    Tl = L(T(x, y))
    omega = (~L(h.derivative(v)(x, y))) * x.differential()
    phi_t0 = (k - 1) * t0 ** (k - 1)
    assert Tl.differential() == L(-phi_t0) * omega
    poles = (x.divisor_of_poles() + y.divisor_of_poles()).support()
    rows = []
    mu = B = r = 0
    for p in poles:
        vT = Tl.valuation(p)
        ordw = omega.valuation(p)
        if vT < 0:
            kind, e = 'W', -vT
            mu += e * p.degree()
        else:
            kind, e = 'E', ordw + 1
            B += e * p.degree()
        r += p.degree()
        rows.append(dict(kind=kind, deg=int(p.degree()), v_x=int(x.valuation(p)), v_y=int(y.valuation(p)), e=int(e)))
    assert 2 - 2 * g - r == mu - B
    return dict(k=k, genus=int(g), r=int(r), mu=int(mu), B=int(B), places=rows)


if __name__ == '__main__':
    out = []
    for k in (3, 4, 5, 6):
        res = run(k)
        out.append(res)
        print('k=%d  J=(k-1)h^(k-1), no critical points, g=%d r=%d mu=%d B=%d places=%s' % (
            k, res['genus'], res['r'], res['mu'], res['B'],
            ['%s deg%d v=(%d,%d) e=%d' % (p['kind'], p['deg'], p['v_x'], p['v_y'], p['e']) for p in res['places']]))
    with open('submersion_control.json', 'w') as fh:
        json.dump(out, fh, indent=1)
    print('ALL SUBMERSION-CONTROL CHECKS PASSED')
