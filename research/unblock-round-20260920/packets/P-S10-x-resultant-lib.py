"""Shared helpers for the S10 x-resultant packet."""
import sympy as sp

x, y, U, V = sp.symbols('x y U V')

def coords_change(P, Q, M):
    """(P,Q) |-> (P o sigma, Q o sigma), sigma(x,y) = (a x + b y, c x + d y)."""
    a, b, c, d = M
    sub = {x: a*x + b*y, y: c*x + d*y}
    return sp.expand(P.subs(sub, simultaneous=True)), sp.expand(Q.subs(sub, simultaneous=True))

def jac(P, Q):
    return sp.expand(sp.diff(P, x)*sp.diff(Q, y) - sp.diff(P, y)*sp.diff(Q, x))

def resultant_data(P, Q):
    """Return dict with R, N=deg_x R, R_0, disc_x R."""
    f = sp.Poly(sp.expand(P - U), y)
    g = sp.Poly(sp.expand(Q - V), y)
    R = sp.expand(sp.resultant(f, g, y))
    Rp = sp.Poly(R, x)
    N = Rp.degree()
    R0 = sp.expand(Rp.nth(N)) if N >= 0 else sp.S.Zero
    D = sp.expand(sp.discriminant(sp.Poly(R, x), x)) if N >= 1 else sp.S.Zero
    return dict(R=R, N=N, R0=R0, D=D,
                degyP=sp.Poly(P, y).degree(), degyQ=sp.Poly(Q, y).degree(),
                degP=sp.Poly(P, x, y).total_degree(), degQ=sp.Poly(Q, x, y).total_degree())

def mu_generic(P, Q, trials=4, seed=11):
    """Count distinct affine solutions of P=u,Q=v for random rational (u,v)."""
    import random
    rnd = random.Random(seed)
    counts = []
    for _ in range(trials):
        u0 = sp.Rational(rnd.randint(-40, 40), rnd.randint(1, 7))
        v0 = sp.Rational(rnd.randint(-40, 40), rnd.randint(1, 7))
        G = sp.groebner([sp.expand(P - u0), sp.expand(Q - v0)], x, y, order='lex')
        try:
            sols = sp.solve([sp.expand(P - u0), sp.expand(Q - v0)], [x, y], dict=True)
        except Exception:
            sols = None
        n = len(sols) if sols is not None else None
        counts.append((u0, v0, n, G.is_zero_dimensional if hasattr(G, 'is_zero_dimensional') else None))
    return counts

def fac(e):
    e = sp.expand(e)
    if e == 0:
        return '0'
    return str(sp.factor(e))

def show(name, P, Q, maxlen=300):
    d = resultant_data(P, Q)
    print('='*62)
    print(name)
    print('  P =', P)
    print('  Q =', Q)
    print('  J =', jac(P, Q))
    print('  deg P,Q =', d['degP'], d['degQ'], '  deg_y P,Q =', d['degyP'], d['degyQ'])
    print('  N = deg_x R =', d['N'])
    print('  R_0 =', sp.factor(d['R0']))
    Ds = sp.factor(d['D'])
    s = str(Ds)
    print('  disc_x R =', s if len(s) <= maxlen else s[:maxlen] + ' ...[truncated]')
    return d
