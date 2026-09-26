"""Bounded independent coefficient and image-membership oracles; not universal proof."""
import sympy as s

x, z = s.symbols('s z')
Q = s.QQ


def rat(a):
    return s.cancel(a)


def polynomial(a):
    return s.denom(rat(a)).has(x) is False


def divides(a, b):
    return s.rem(s.Poly(b, x, domain=Q), s.Poly(a, x, domain=Q)).is_zero


def packet(d, h, k, r, S, Z, A1, A2, kappa=None):
    kappa = -d if kappa is None else kappa
    p, q = d*h, d*k
    L = h*k-h-k
    w = d*L+2
    f, b, g = r**h, r**k, r**L*S
    t, c = s.Rational(k, h), s.Rational(w, p)
    B1 = rat(t*b*A1/f)
    G1 = rat(g*(Z+c*A1/f))
    B2 = rat(t*b*A2/f+t*(t-1)*b*A1**2/(2*f**2))
    G2 = rat(c*g*A2/f+s.Rational(w-1, p)*g*A1*Z/f
             +c*(c-1)*g*A1**2/(2*f**2))
    A = f+A1*z+A2*z**2
    B = b+B1*z+B2*z**2
    G = g+G1*z+G2*z**2
    # Independent raw product coefficients of the frozen full R and J identities.
    for m in range(3):
        rb = s.Poly(B, z)**h
        ra = s.Poly(A, z)**k
        assert rat(rb.nth(m)-ra.nth(m)) == 0
    Ap, Gp = s.Poly(A, z), s.Poly(G, z)
    raw = (s.Poly(s.diff(A, x), z)*(w*Gp-s.Poly(z, z)*Gp.diff(z))
           -(p*Ap-s.Poly(z, z)*Ap.diff(z))*s.Poly(s.diff(G, x), z)
           -h*kappa*s.Poly(z, z)*s.Poly(B, z)**(h-1))
    for m in range(3):
        assert rat(raw.nth(m)) == 0
    N = s.expand(f**2)
    U, X = s.expand(t*b*f), s.expand(c*g*f)
    V = s.expand(t*(t-1)*b*A1**2/2)
    Y = s.expand(s.Rational(w-1, p)*f*A1*G1
                 -s.Rational(w*(w+p-2), 2*p*p)*g*A1**2)
    assert polynomial(Y)
    g0 = s.gcd(N, s.gcd(U, X))
    image = divides(g0, V) and divides(g0, Y) and divides(N*g0, U*Y-X*V)
    return polynomial(B2), polynomial(G2), image


def module_oracle():
    # Solve congruences by coefficient linear algebra, independently of minors.
    cases = 0
    for N in (x**3, (x-1)**2*(x+2)):
        for U, X in ((0, 0), (x, 0), (1, x), (x*x, x), (N, x*x)):
            for V, Y in ((0, 0), (1, 0), (x, x*x), (x*x, x), (N, N)):
                n = s.degree(N, x)
                coefficients = s.symbols('a:'+str(n))
                a = sum(c*x**i for i, c in enumerate(coefficients))
                eqs = []
                for expr in (U*a+V, X*a+Y):
                    remainder = s.Poly(s.rem(expr, N, x), x)
                    eqs += [remainder.nth(i) for i in range(n)]
                M, rhs = s.linear_eq_to_matrix(eqs, coefficients)
                direct = M.rank() == M.row_join(rhs).rank()
                g0 = s.gcd(N, s.gcd(U, X))
                predicted = (divides(g0, V) and divides(g0, Y)
                             and divides(N*g0, U*Y-X*V))
                assert direct == predicted, (N, U, X, V, Y)
                cases += 1
    print('PASS: 50 independent coefficient-linear-system module controls')


if __name__ == '__main__':
    module_oracle()
    # Exceptional (2,3): R2 and all first rows pass, J2 has unavoidable pole.
    assert packet(3, 2, 3, x**6, x**4, -x**-3, x**5, 0) == (True, False, False)
    # r|A1 is necessary but A2 must still satisfy the exact congruence.
    assert packet(3, 2, 3, x**6, x**4, -x**-3, x**6, 0) == (True, False, True)
    assert packet(3, 2, 3, x**6, x**4, -x**-3, x**6, s.Rational(1, 12)) == (True, True, True)
    # d=2 is deliberately outside the corollary; c=1 cancels its quadratic term.
    assert packet(2, 2, 3, x**4, x**4, -x**-3, x**3, 0) == (True, True, True)
    print('PASS: (2,3) obstruction, A2 congruence, and d=2 exceptional mutation')
    # Reviewed square-resonance aligned controls, arbitrary resonance C specialized.
    for e in (2, 3):
        r, S = x**(3*e), x**(2*e)
        Z = x**(1-2*e)/s.Integer(1-e)+7/x**e
        assert packet(3, 2, 3, r, S, Z, 6*r**2/x**2,
                      15*r**2/x**4) == (True, True, True)
    # The general primitive also respects the reversed output exponents.
    assert packet(3, 3, 2, x**6, x**4, -x**-3,
                  9*x**16, 36*x**14) == (True, True, True)
    # For (3,4), the R2 condition r|A1 dominates J2.
    assert packet(3, 3, 4, x**6, x**4, -x**-3, x**6, 0) == (True, True, True)
    assert packet(3, 3, 4, x**6, x**4, -x**-3, x**5, 0) == (False, True, False)
    assert packet(3, 3, 5, x**6, x**4, -x**-3, x**3, 0) == (True, True, True)
    assert packet(3, 4, 5, x**6, x**4, -x**-3, x**9, 0) == (True, True, True)
    assert packet(3, 2, 3, s.Integer(1), s.Integer(1), x, x+1, x*x) == (True, True, True)
    print('PASS: reviewed square controls, reversed outputs, R2 dominance, constant r')
    # Same marked roots and first jet as the reviewed hostile fixed control.
    R = (x-2)**3*(x-5)**3
    Z = -4*(x-s.Rational(7, 2))/(9*(x-2)**2*(x-5)**2)
    fixed_A1 = 8*s.div(s.expand(R**4), x*x, x)[0]
    assert packet(4, 2, 5, R**2, R, Z, fixed_A1, 0) == (True, False, False)
    passing_A1 = 8*(x-2)**2*(x-5)**2*x**18
    assert packet(4, 2, 5, R**2, R, Z, passing_A1, 0) == (True, True, True)
    print('PASS: reviewed two-cubic hostile jet and exact J2-threshold survivor')
    print('LIMIT: finite arithmetic checks; universal statements require the written proof.')
