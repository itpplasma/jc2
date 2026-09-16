"""Independent oracle for R11-02 (Darboux rigidity of the Euler lift).

Predictions stated BEFORE running (see 02-darboux-rigidity-and-termination-nogo.md):
 P1 Solving V(f)=lambda*f for f a general polynomial of degree <= d returns a
    nonzero solution ONLY for lambda in S(m,n)={i*m+j*n}, and every solution is
    a C-combination of P^i Q^j with i*m+j*n=lambda.  (Theorem 1.1)
 P2 For every lambda < 0 (and for every gap of S(m,n) with 0<=lambda<=d*maxw)
    the only solution is f=0.                         (Corollary 1.3)
 P3 The weight expansion (8) of x and y at a zero of V consists of honest
    polynomials in P,Q with V(f_lambda)=lambda*f_lambda, and its truncation
    reproduces f to the expected order.
 P4 For an automorphism the expansion (8) is FINITE (x,y in C[P,Q]).
 P5 K := A/c - y satisfies K_lambda = -(1+lambda/c) y_lambda for every weight
    and every c != 0.                                 (Corollary 6.2)
 P6 Non-vacuousness: a polynomial vector field with a saddle
    W = a*x d/dx - c*y d/dy (a,c>0) DOES have the negative-cofactor Darboux
    polynomial y (W(y)=-c*y); so Corollary 1.3 genuinely uses the Keller frame.
FAIL on any line means the note is wrong.
Runs in well under a minute; no Groebner basis over Q, no msolve.
"""
import sympy as sp

x, y = sp.symbols('x y')

def J(f, g):
    return sp.expand(sp.diff(f, x)*sp.diff(g, y) - sp.diff(f, y)*sp.diff(g, x))

def setup(P, Q, m, n):
    kap = sp.simplify(J(P, Q))
    assert kap.is_number and kap != 0
    A = sp.expand((m*P*sp.diff(Q, x) - n*Q*sp.diff(P, x))/kap)
    B = sp.expand((m*P*sp.diff(Q, y) - n*Q*sp.diff(P, y))/kap)
    V = lambda f: sp.expand(B*sp.diff(f, x) - A*sp.diff(f, y))
    return kap, A, B, V

def eigensolve(V, lam, d):
    """All f of degree <= d with V(f)=lam*f; returns a basis."""
    cs, mons = [], []
    for i in range(d + 1):
        for j in range(d + 1 - i):
            c = sp.Symbol('c_%d_%d' % (i, j))
            cs.append(c); mons.append(x**i*y**j)
    f = sum(c*mm for c, mm in zip(cs, mons))
    eqs = sp.Poly(sp.expand(V(f) - lam*f), x, y).coeffs()
    sol = sp.solve(eqs, cs, dict=True)
    if not sol:
        return []
    s = sol[0]
    fs = sp.expand(f.subs(s))
    free = sorted(fs.free_symbols & set(cs), key=str)
    return [sp.expand(sp.diff(fs, c)) for c in free]

def in_span_PQ(f, P, Q, lam, m, n):
    """Is f a C-combination of P^i Q^j with i*m+j*n = lam?"""
    terms, co = [], []
    i = 0
    while i*m <= lam:
        if (lam - i*m) % n == 0:
            terms.append(sp.expand(P**i*Q**((lam - i*m)//n)))
            co.append(sp.Symbol('t_%d' % i))
        i += 1
    if not terms:
        return sp.simplify(f) == 0
    g = sum(t*u for t, u in zip(co, terms))
    eqs = sp.Poly(sp.expand(f - g), x, y).coeffs()
    return bool(sp.solve(eqs, co, dict=True))

fails = 0
def report(ok, name):
    global fails
    print(('PASS ' if ok else 'FAIL ') + name)
    if not ok:
        fails += 1

# ---------- fixture 1: P=x, Q=y+x^2, (m,n)=(2,3), zero of V at origin --------
for (P, Q, m, n, lab) in [(x, y + x**2, 2, 3, 'P=x,Q=y+x^2 (2,3)'),
                          (x + y**2, y, 3, 4, 'P=x+y^2,Q=y (3,4)')]:
    kap, A, B, V = setup(P, Q, m, n)
    d = 4
    S = set()
    for i in range(0, 5):
        for j in range(0, 5):
            if i*m + j*n <= 12:
                S.add(i*m + j*n)
    # P1/P2: sweep lambda
    bad_neg, bad_gap, bad_span = [], [], []
    for lam in range(-6, 13):
        basis = eigensolve(V, sp.Integer(lam), d)
        nz = [b for b in basis if sp.simplify(b) != 0]
        if lam < 0 and nz:
            bad_neg.append(lam)
        if 0 <= lam and lam not in S and nz:
            bad_gap.append(lam)
        if lam in S:
            for b in nz:
                if not in_span_PQ(b, P, Q, lam, m, n):
                    bad_span.append((lam, b))
    report(not bad_neg, 'P2 no negative-cofactor Darboux polynomial [%s] %s'
           % (lab, bad_neg))
    report(not bad_gap, 'P2b no cofactor in a semigroup gap [%s] %s'
           % (lab, bad_gap))
    report(not bad_span, 'P1 every eigenfunction lies in C[P,Q] [%s]' % lab)

# ---------- P3/P4/P5: weight expansion at a zero -----------------------------
def weight_expansion(f, P, Q, m, n, order):
    """Taylor-expand f in the local coordinates (P,Q) at a common zero,
    by formal inversion; return dict lambda -> polynomial in x,y."""
    u, v = sp.symbols('u v')
    # invert (P,Q) as power series: x = X(u,v), y = Y(u,v) with P(X,Y)=u etc.
    X = sp.Integer(0); Y = sp.Integer(0)
    for _ in range(order + 2):
        e1 = sp.expand(P.subs({x: X, y: Y}) - u)
        e2 = sp.expand(Q.subs({x: X, y: Y}) - v)
        Jm = sp.Matrix([[sp.diff(P, x), sp.diff(P, y)],
                        [sp.diff(Q, x), sp.diff(Q, y)]]).subs({x: X, y: Y})
        corr = Jm.inv()*sp.Matrix([e1, e2])
        X = sp.expand(sp.series(sp.expand(X - corr[0]), u, 0, order + 1).removeO())
        Y = sp.expand(sp.series(sp.expand(Y - corr[1]), u, 0, order + 1).removeO())
        X = sp.expand(sp.series(X, v, 0, order + 1).removeO())
        Y = sp.expand(sp.series(Y, v, 0, order + 1).removeO())
    g = sp.expand(f.subs({x: X, y: Y}))
    g = sp.Poly(g, u, v)
    out = {}
    for (i, j), c in zip(g.monoms(), g.coeffs()):
        if i + j > order:
            continue
        lam = i*m + j*n
        out[lam] = sp.expand(out.get(lam, 0) + c*P**i*Q**j)
    return out

P, Q, m, n = x, y + x**2, 2, 3
kap, A, B, V = setup(P, Q, m, n)
ex, ey = weight_expansion(x, P, Q, m, n, 4), weight_expansion(y, P, Q, m, n, 4)
report(all(sp.simplify(V(g) - lam*g) == 0 for lam, g in list(ex.items()) + list(ey.items())),
       'P3 V(f_lambda)=lambda f_lambda for the weight expansion of x and y')
report(sp.simplify(sum(ex.values()) - x) == 0 and sp.simplify(sum(ey.values()) - y) == 0,
       'P4 automorphism: weight expansion of x,y is finite and sums to x,y')
c = sp.Rational(5, 2)
K = sp.expand(A/c - y)
eK = weight_expansion(K, P, Q, m, n, 4)
lams = set(eK) | set(ey)
report(all(sp.simplify(eK.get(l, 0) + (1 + sp.Rational(l, 1)/c)*ey.get(l, 0)) == 0
           for l in lams),
       'P5 K_lambda = -(1+lambda/c) y_lambda  (Corollary 6.2)')

# ---------- P6: non-vacuousness (saddle admits a negative cofactor) ----------
a_, c_ = 3, 2
W = lambda f: sp.expand(a_*x*sp.diff(f, x) - c_*y*sp.diff(f, y))
report(sp.simplify(W(y) + c_*y) == 0,
       'P6 a saddle field DOES admit the negative cofactor -c on y')
print('TOTAL FAILS', fails)
print('SCOPE: exact regressions for R11-02; no H9/H10/JC2 claim.')
