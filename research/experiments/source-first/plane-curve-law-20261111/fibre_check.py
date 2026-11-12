"""Independent check of the generic fibre data with Sage function fields (exact, over QQ).

For each instance (c,n) and frame ('xy' = after the Laurent shear, 'XY' = after X=x+y^2),
take the fibre h = t0 (t0=2, generic: phi(t0) != 0) as the function field
L = QQ(x)[y]/(h(x,y)-t0) and compute: genus, every place at which x or y has a pole
(the places at infinity of the plane curve), their degrees, the valuations of the two
source coordinates, of the generic linear form and of dT, and the conductor exponent
c_p = (d-3) m_p - ord_p(omega), omega = dx/h_y (Poincare residue form).
Checks:  dT = phi(t0) * omega on the curve (exactness with polynomial primitive),
Hurwitz chi = mu - B, sum of m_p deg(p) = d, plane adjunction
sum c_p deg(p) = (d-1)(d-2) - 2g, and the Keller conductor rule c_p = (d-3)m_p + 1 - eps_p.
"""
import json, sys, time
from sage.all import QQ, FunctionField, PolynomialRing, ZZ

TIME = time.time()


def build(c, n, frame, K=2):
    Kx = FunctionField(QQ, 'x')
    x = Kx.gen()
    R = PolynomialRing(Kx, 'Y')
    Yv = R.gen()
    a0 = c + (c - 1) * n
    P2 = PolynomialRing(QQ, 'u,v')
    u, v = P2.gens()
    h1 = (u ** n * v + 1) ** c * u ** (c - n) * (u ** n - 1)
    if c == n:
        q = h1 + 1
    else:
        N = -(-(n - 1) // (c - n))
        q = h1 ** N
    num = q * (u ** n - 1) * (u ** n * v + 1)
    T1 = P2(num / u ** (n - 1)) if (num % (u ** (n - 1)) == 0) else None
    assert T1 is not None
    if frame == 'XY':
        # pair in coordinates (X,Y) with x = X - Y^K
        hF = h1(u - v ** K, v)
        TF = T1(u - v ** K, v)
    else:
        hF, TF = h1, T1
    return hF, TF, q


def analyse(c, n, t0=2, K=2):
    """Build the fibre h1 = t0 once (frame xy) and evaluate both frames on it.

    The frame XY is X = x + y^K, Y = y, an automorphism with Jacobian 1, so the
    affine curve, its places, T and the residue form are the same; only the
    coordinate valuations, the degree d and hence m_p and c_p change."""
    h1, T1, q = build(c, n, 'xy', K)
    h2, T2, _ = build(c, n, 'XY', K)
    P2 = h1.parent()
    u, v = P2.gens()
    phi_t0 = -(c - 1) * n * t0 * (t0 + 1 if c == n else t0 ** (-(-(n - 1) // (c - n))))
    Kx = FunctionField(QQ, 'x')
    xx = Kx.gen()
    R = PolynomialRing(Kx, 'Y')
    Yv = R.gen()
    f = R(h1(xx, Yv) - t0)
    f = f / f.leading_coefficient()
    L = Kx.extension(f, names=('y',))
    y = L.gen()
    x = L(xx)
    g = L.genus()
    hy = L(h1.derivative(v)(x, y))
    T = L(T1(x, y))
    omega = (~hy) * x.differential()
    dT = T.differential()
    # exactness with polynomial primitive: on h=t, dT = -J(h,T) dx/h_y = -phi(t) omega
    assert dT == L(-phi_t0) * omega, 'dT != -phi*omega'
    Xe = x + y ** K
    Ye = y
    # same residue form in the XY frame: omega = dX / (h2)_Y on the curve
    assert L(T2(Xe, Ye)) == T
    assert L(h2(Xe, Ye)) == L(t0)
    omega2 = (~L(h2.derivative(v)(Xe, Ye))) * Xe.differential()
    assert omega2 == omega, 'residue form not frame invariant?'
    poles = (x.divisor_of_poles() + y.divisor_of_poles()).support()
    poles2 = (Xe.divisor_of_poles() + Ye.divisor_of_poles()).support()
    assert set(poles) == set(poles2)
    res = dict(c=c, n=n, t0=t0, K=K, genus=int(g))
    B = mu = r = 0
    rows = []
    for p in poles:
        deg = p.degree()
        ordw = omega.valuation(p)
        assert dT.valuation(p) == ordw
        vT = T.valuation(p)
        if vT < 0:
            kind, e = 'W', -vT
            assert ordw == -e - 1
            mu += e * deg
            eps = -e
        else:
            kind, e = 'E', ordw + 1
            B += e * deg
            eps = e
        r += deg
        row = dict(kind=kind, deg=int(deg), e=int(e), ord_omega=int(ordw),
                   v_xn_minus_1=int((x ** n - 1).valuation(p)))
        for fr, (a, b) in (('xy', (x, y)), ('XY', (Xe, Ye))):
            va, vb = a.valuation(p), b.valuation(p)
            row['v_' + fr] = (int(va), int(vb))
            row['m_' + fr] = int(max(-va, -vb))
        rows.append(row)
    chi = 2 - 2 * g - r
    assert chi == mu - B, 'Hurwitz'
    res.update(r=int(r), mu=int(mu), B=int(B), chi=int(chi), places=rows)
    for fr, poly in (('xy', h1), ('XY', h2)):
        d = poly.total_degree()
        sum_m = sum(p['m_' + fr] * p['deg'] for p in rows)
        assert sum_m == d, ('sum m_p = d', fr, sum_m, d)
        sum_c = 0
        for p in rows:
            cp = (d - 3) * p['m_' + fr] - p['ord_omega']
            eps = p['e'] if p['kind'] == 'E' else -p['e']
            assert cp == (d - 3) * p['m_' + fr] + 1 - eps
            assert cp >= 0
            p['c_' + fr] = int(cp)
            sum_c += cp * p['deg']
        assert sum_c == (d - 1) * (d - 2) - 2 * g, ('plane adjunction', fr)
        res['d_' + fr] = int(d)
        res['Delta_inf_' + fr] = int(sum_c // 2)
    res['seconds'] = round(time.time() - TIME, 1)
    return res


if __name__ == '__main__':
    cases = [(2, 2), (3, 2), (3, 3), (4, 2), (4, 3)]
    if len(sys.argv) > 1:
        cases = [tuple(int(s) for s in a.split(',')) for a in sys.argv[1:]]
    out = []
    for (c, n) in cases:
        res = analyse(c, n)
        out.append(res)
        print('c=%d n=%d g=%d r=%d mu=%d B=%d chi=%d | d_xy=%d Delta_xy=%d | d_XY=%d Delta_XY=%d (%.1fs)' % (
            c, n, res['genus'], res['r'], res['mu'], res['B'], res['chi'], res['d_xy'], res['Delta_inf_xy'],
            res['d_XY'], res['Delta_inf_XY'], res['seconds']))
        for p in res['places']:
            print('   %s deg=%d e=%d ord(omega)=%d v(x^n-1)=%d | xy: v=%s m=%d c=%d | XY: v=%s m=%d c=%d' % (
                p['kind'], p['deg'], p['e'], p['ord_omega'], p['v_xn_minus_1'], p['v_xy'], p['m_xy'], p['c_xy'],
                p['v_XY'], p['m_XY'], p['c_XY']))
        sys.stdout.flush()
    name = 'fibre_check' + ('_' + '_'.join(a.replace(',', '') for a in sys.argv[1:]) if len(sys.argv) > 1 else '')
    with open(name + '.json', 'w') as fh:
        json.dump(out, fh, indent=1)
    print('ALL FUNCTION-FIELD CHECKS PASSED')
