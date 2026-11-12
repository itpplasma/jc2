"""Family II: one missing prime, sharp unequal mixed place, no other missing place.

m0 >= 1.  R(x) = sum r_j x^j with r_1 = 1, r_(N+1) = (N - 3 m0)/(N+1) r_(N-2) (N = 3,6,...),
a polynomial of degree 3 m0 - 2, solves 3 R'(x^3-1) - (3 m0 - 2) 3 x^2 R = -3.
Seed:   h0 = y^3 (x^3-1)^(3 m0 + 1),  T0 = R(x)(x^3-1) y,   J(h0,T0) = 3 h0   (Lemma 1).
Shear:  y -> y + (x^3-1)^(-m0):
        h1 = ((x^3-1)^m0 y + 1)^3 (x^3-1),  T1 = R(x) ((x^3-1)^m0 y + 1)^(3 m0 - 2),
        J(h1,T1) = 3 h1^m0.
Frame:  X = x + y^2, Y = y:  h2(X,Y) = h1(X - Y^2, Y), T2 likewise, same J.
Checks (exact, Sage over QQ): Jacobian identities; on the fibre h1 = 2: genus, all places at
infinity, valuations of x,y,X,Y,T, indices, exactness dT = -phi(t) dx/h_y, Hurwitz,
sum m_p = d and plane adjunction in both frames, the Keller conductor rule at every place.
"""
import json, sys, time
from sage.all import QQ, FunctionField, PolynomialRing

T_START = time.time()


def pair(m0, K=2):
    P = PolynomialRing(QQ, 'u,v')
    u, v = P.gens()
    r = {1: QQ(1)}
    N = 3
    while True:
        nxt = QQ(N - 3 * m0) / (N + 1) * r[N - 2]
        if nxt == 0:
            break
        r[N + 1] = nxt
        N += 3
    R = sum(c * u ** k for k, c in r.items())
    assert R.degree() == 3 * m0 - 2
    L = 3 * R.derivative(u) * (u ** 3 - 1) - (3 * m0 - 2) * 3 * u ** 2 * R
    assert L == -3
    h0 = v ** 3 * (u ** 3 - 1) ** (3 * m0 + 1)
    T0 = R * (u ** 3 - 1) * v
    jac = lambda f, g: f.derivative(u) * g.derivative(v) - f.derivative(v) * g.derivative(u)
    assert jac(h0, T0) == 3 * h0
    h1 = ((u ** 3 - 1) ** m0 * v + 1) ** 3 * (u ** 3 - 1)
    T1 = R * ((u ** 3 - 1) ** m0 * v + 1) ** (3 * m0 - 2)
    assert jac(h1, T1) == 3 * h1 ** m0
    h2 = h1(u - v ** K, v)
    T2 = T1(u - v ** K, v)
    assert jac(h2, T2) == 3 * h2 ** m0
    return R, h0, T0, h1, T1, h2, T2


def analyse(m0, t0=2, K=2):
    R, h0, T0, h1, T1, h2, T2 = pair(m0, K)
    P = h1.parent()
    u, v = P.gens()
    phi_t0 = 3 * t0 ** m0
    Kx = FunctionField(QQ, 'x')
    xx = Kx.gen()
    Rp = PolynomialRing(Kx, 'Y')
    Yv = Rp.gen()
    f = Rp(h1(xx, Yv) - t0)
    L = Kx.extension(f / f.leading_coefficient(), names=('y',))
    y = L.gen()
    x = L(xx)
    g = L.genus()
    T = L(T1(x, y))
    omega = (~L(h1.derivative(v)(x, y))) * x.differential()
    dT = T.differential()
    assert dT == L(-phi_t0) * omega
    Xe, Ye = x + y ** K, y
    assert L(T2(Xe, Ye)) == T and L(h2(Xe, Ye)) == L(t0)
    assert (~L(h2.derivative(v)(Xe, Ye))) * Xe.differential() == omega
    poles = (x.divisor_of_poles() + y.divisor_of_poles()).support()
    rows = []
    mu = B = r = 0
    for p in poles:
        deg = p.degree()
        ordw = omega.valuation(p)
        vT = T.valuation(p)
        if vT < 0:
            kind, e = 'W', -vT
            assert ordw == -e - 1
            mu += e * deg
        else:
            kind, e = 'E', ordw + 1
            B += e * deg
        r += deg
        row = dict(kind=kind, deg=int(deg), e=int(e), ord_omega=int(ordw))
        for fr, (a, b) in (('xy', (x, y)), ('XY', (Xe, Ye))):
            va, vb = a.valuation(p), b.valuation(p)
            row['v_' + fr] = (int(va), int(vb))
            row['m_' + fr] = int(max(-va, -vb))
        rows.append(row)
    assert 2 - 2 * g - r == mu - B
    res = dict(m0=int(m0), K=K, R=str(R), genus=int(g), r=int(r), mu=int(mu), B=int(B), places=rows)
    for fr, poly in (('xy', h1), ('XY', h2)):
        d = poly.total_degree()
        assert sum(p['m_' + fr] * p['deg'] for p in rows) == d
        sc = 0
        for p in rows:
            cp = (d - 3) * p['m_' + fr] - p['ord_omega']
            eps = p['e'] if p['kind'] == 'E' else -p['e']
            assert cp == (d - 3) * p['m_' + fr] + 1 - eps and cp >= 0
            p['c_' + fr] = int(cp)
            sc += cp * p['deg']
        assert sc == (d - 1) * (d - 2) - 2 * g
        res['d_' + fr] = int(d)
        res['Delta_inf_' + fr] = int(sc // 2)
    # profile checks for the flagship statements
    E = [p for p in rows if p['kind'] == 'E']
    assert len(E) == 1 and E[0]['deg'] == 3 and E[0]['v_xy'] == (-1, 3 * m0) and E[0]['e'] == 3 * m0
    assert E[0]['v_XY'] == (-1, 3 * m0)
    W = [p for p in rows if p['kind'] == 'W']
    res['mW_ge_2eW_plus_2_XY'] = all(p['m_XY'] >= 2 * p['e'] + 2 for p in W)
    res['d_XY_ge_2mu_plus_5'] = res['d_XY'] >= 2 * mu + 5
    res['seconds'] = round(time.time() - T_START, 1)
    return res


if __name__ == '__main__':
    cases = [int(a) for a in sys.argv[1:]] or [1, 2]
    out = []
    for m0 in cases:
        res = analyse(m0)
        out.append(res)
        print('m0=%d R=%s  g=%d r=%d mu=%d B=%d | d_xy=%d Delta_xy=%d | d_XY=%d Delta_XY=%d | '
              'm_W>=2e_W+2 (XY): %s, d_XY>=2mu+5: %s (%.1fs)' % (
                  m0, res['R'], res['genus'], res['r'], res['mu'], res['B'], res['d_xy'], res['Delta_inf_xy'],
                  res['d_XY'], res['Delta_inf_XY'], res['mW_ge_2eW_plus_2_XY'], res['d_XY_ge_2mu_plus_5'],
                  res['seconds']))
        for p in res['places']:
            print('   %s deg=%d e=%d ord(omega)=%d | xy: v=%s m=%d c=%d | XY: v=%s m=%d c=%d' % (
                p['kind'], p['deg'], p['e'], p['ord_omega'], p['v_xy'], p['m_xy'], p['c_xy'],
                p['v_XY'], p['m_XY'], p['c_XY']))
        sys.stdout.flush()
    json.dump(out, open('family2' + ''.join('_%d' % m for m in cases) + '.json', 'w'), indent=1)
    print('ALL FAMILY-II CHECKS PASSED')
