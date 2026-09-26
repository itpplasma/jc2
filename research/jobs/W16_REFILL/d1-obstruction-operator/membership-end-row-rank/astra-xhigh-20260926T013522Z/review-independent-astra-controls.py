"""Independent bounded exact controls; no source-existence or exclusion search."""
import itertools
import sympy as Z

s, t, u, c, a = Z.symbols('s t u c a')


def E(N):
    return [Z.expand((s+s**3*t)**(ell//3)*s**(ell % 3)*t**(j-ell//3))
            for j in range(N+1) for ell in range(3*j+1)]


def chart(F):
    return Z.expand(Z.sympify(F).subs({s: 1/u, t: u**3*c-u**2}, simultaneous=True))


def member(F):
    return all(v.as_powers_dict().get(u, 0) >= 0 for v in Z.Add.make_args(chart(F)))


def U(P, Q, h, k):
    return Z.expand(h*P*Z.diff(Q, t)-k*Z.diff(P, t)*Q)


def J(P, Q):
    return Z.expand(Z.diff(P, s)*Z.diff(Q, t)-Z.diff(P, t)*Z.diff(Q, s))


def high_matrix(P, q, h, k):
    columns = [Z.Poly(U(P, f, h, k), s, t).as_dict() for f in E(q-1)]
    keys = sorted({mon for col in columns for mon in col if mon[1] >= 2})
    return Z.Matrix([[col.get(mon, 0) for col in columns] for mon in keys])


def system(P, q, h, k, B0=Z.Integer(1), S=Z.Integer(1)):
    lower = E(q-1)
    lead = sum(val*(s+s**3*t)**(ell//3)*s**(ell % 3)*t**(q-ell//3)
               for (ell,), val in Z.Poly(B0, s).terms())
    xs = Z.symbols('x:'+str(len(lower)))
    tau, kap = Z.symbols('tau kap')
    Q = lead+sum(x*f for x, f in zip(xs, lower))
    wr, jac = U(P, Q, h, k), J(P, Q)
    eqs = [val for (i, j), val in Z.Poly(wr, s, t).terms() if j >= 2]
    eqs += Z.Poly(Z.Poly(wr, t).nth(1)-tau*S, s).all_coeffs()
    eqs += Z.Poly(Z.Poly(jac, t).nth(1), s).all_coeffs()
    eqs += Z.Poly(Z.Poly(jac, t).nth(0)-kap, s).all_coeffs()
    M, b = Z.linear_eq_to_matrix(eqs, (*xs, tau, kap))
    return M, b


def run():
    # The oracle here is the negative Laurent part of the literal chart map.
    # It is computed on all monomials in the proved envelope, not on the basis.
    for N in range(5):
        ambient = [s**i*t**j for j in range(N+1) for i in range(N+2*j+1)]
        negative = []
        for f in ambient:
            col = {}
            for term in Z.Add.make_args(chart(f)):
                power = term.as_powers_dict()
                i, j = power.get(u, 0), power.get(c, 0)
                if i < 0:
                    col[i, j] = Z.expand(term/u**i/c**j)
            negative.append(col)
        keys = sorted({key for col in negative for key in col})
        H = (Z.Matrix([[col.get(key, 0) for col in negative] for key in keys])
             if keys else Z.zeros(0, len(ambient)))
        expected = (N+1)*(3*N+2)//2
        B = Z.Matrix([[Z.Poly(f, s, t).coeff_monomial(mon) for f in E(N)]
                      for mon in ambient])
        assert len(ambient)-H.rank() == B.rank() == expected
        assert H*B == Z.zeros(H.rows, B.cols)
        print(f'literal membership N={N}: kernel and basis dimension {expected}')
    assert member(s+s**3*t) and not member(s)

    # Swapped h/k, nonunit alpha/beta, repeated leading root and strict support.
    X = s**3*t**2
    P, Q = 2*(X**3+Z.Rational(3, 2)*X), 3*(X**2+1)
    h, k, d, p, q, w, D = 3, 2, 2, 6, 4, 4, 8
    W = Z.expand(Q**h-Z.Rational(27, 4)*P**k)
    wr, jac = U(P, Q, h, k), J(P, Q)
    assert member(P) and member(Q) and jac == 0
    assert W == Z.Rational(81, 4)*X**2+27
    assert wr == -36*s**3*t
    A0, B0, G0 = 2*s**9, 3*s**6, Z.Poly(W, t).nth(w)
    assert Z.expand(B0**(h-1)*Z.Poly(wr, t).nth(1)+D*A0*G0) == 0
    assert -Z.Rational(3**2*(-36), D*2) == Z.Rational(81, 4)
    assert high_matrix(P, q, h, k).rank() == 22
    M, b = system(P, q, h, k, B0, s**3)
    assert M.rank() == M.row_join(b).rank() == 24
    sol = M.gauss_jordan_solve(b)[0]
    assert sol[-2:] == [-36, 0]
    Qbad = Q+1
    assert member(Qbad) and J(P, Qbad) == 0
    assert Z.degree(U(P, Qbad, h, k), t) > 1
    assert Z.degree(Z.expand(Qbad**h-Z.Rational(27, 4)*P**k), t) > w
    print('swapped h/k with alpha=2,beta=3: rank 22/24; tau=-36,kappa=0; mutation rejected')

    # Lowest permitted p, constant r, both b0=0 and b0!=0, and pivot switching.
    P = (t+a)**3
    M, b = system(P, 2, 3, 2)
    pivot0 = list(M.subs(a, 0).T.rref()[1])
    delta0 = Z.factor(M[pivot0, :].det())
    assert delta0 == -486
    switching = None
    for old, new in itertools.product(pivot0, range(M.rows)):
        if new in pivot0:
            continue
        rows = [new if row == old else row for row in pivot0]
        delta = Z.factor(M[rows, :].det())
        if delta != 0 and delta.subs(a, 0) == 0:
            switching = (rows, delta)
            break
    assert switching is not None and switching[1] == -486*a
    for av in (0, 1, -2):
        MM, bb = M.subs(a, av), b.subs(a, av)
        assert MM.rank() == MM.row_join(bb).rank() == 7
        assert list(MM.gauss_jordan_solve(bb)[0]) == [av**2, 2*av, 0, 0, 0, 0, 0]
        assert U((t+av)**3, (t+av)**2, 3, 2) == 0
    print(f'p=3 proper powers: pivots {pivot0} / {switching[0]}, determinants -486 / -486*a')
    # <a> localized at a is the unit ideal; keeping the open matters.
    e = Z.symbols('e')
    assert list(Z.groebner([a, e*a-1], e, a)) == [1]

    # Repeated root away from s=0 and a degenerate low tail: no rank drop.
    P = Z.expand((s+s**3*t+2*s**2*t+s*t)**3)
    assert member(P) and high_matrix(P, 2, 3, 2).rank() == 5
    M, b = system(t**3+s*t, 2, 3, 2)
    assert M.rank() == 7 and M.row_join(b).rank() == 8
    assert U(t**2, Z.Integer(1), 2, 3) == -6*t
    assert high_matrix(t**2, 3, 2, 3).rank() < 12
    print('shifted/repeated leading roots retain rank; p=2 constant direction lies in kernel')

    # Direct expansions, including the full derivative identity, independent of endpoints.
    P, Q = t**4+s, t**6+Z.Rational(3, 2)*s*t**2
    W = Z.expand(Q**2-P**3)
    assert Z.degree(W, t) == 4 and J(P, Q) == 3*s*t
    assert J(P, W) == Z.expand(2*Q*J(P, Q))
    assert Z.Poly(J(P, Q), t).nth(0) == 0
    P, Q = t**4, s*t**6
    assert member(P) and member(Q) and U(P, Q, 2, 3) == 0
    assert J(P, Q) == -4*t**9
    print('endpoint t-row and nonconstant leading-ratio mutations detected')
    print('PASS: exact bounded controls only; universal conclusions use the written proof')


if __name__ == '__main__':
    run()
