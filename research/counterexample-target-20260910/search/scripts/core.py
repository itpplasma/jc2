"""Core toolkit: build P for a sector, resultant criterion, exact verification.

CRITERION (exact, exhaustive).  Write A=alpha*p, B=beta*p, S=B-A.
    P = x^A y^B + sum_{i=0}^{A-1} x^i col_i(y),  deg col_i <= min(B-1, i+S) = i+S.
For y != 0 the x-leading coefficients of P_x (= A y^B, on x^{A-1}) and of P_y
(= B y^{B-1}, on x^A) are both NONZERO, so the Sylvester resultant
    R(y) = Res_x(P_x, P_y)
is non-degenerate there and vanishes at y0 != 0 iff P_x, P_y have a common
root x for that y0.  Hence

    grad P vanishes nowhere on C^2
  <=>  (I)  P_x(x,0)=col_0'... and P_y(x,0) have no common root in x, AND
       (II) R(y) is a NONZERO MONOMIAL c*y^k.

(I) is the y=0 line, which the resultant cannot see.  This is exactly the case
the earlier note dropped.
"""
import sympy as sp

x, y = sp.symbols('x y')


def build(alpha, beta, p):
    A, B = alpha * p, beta * p
    S = B - A
    free = [(i, j) for i in range(A) for j in range(B) if j - i <= S]
    cs = {ij: sp.Symbol('c%d_%d' % ij) for ij in free}
    P = x**A * y**B + sum(cs[ij] * x**ij[0] * y**ij[1] for ij in free)
    return dict(alpha=alpha, beta=beta, p=p, A=A, B=B, S=S, free=free, cs=cs,
                P=sp.expand(P), N=len(free))


def derivs(d):
    return sp.expand(sp.diff(d['P'], x)), sp.expand(sp.diff(d['P'], y))


def resultant_y(d):
    """R(y) = Res_x(P_x,P_y), expanded, as a sympy Poly in y."""
    Px, Py = derivs(d)
    R = sp.resultant(sp.Poly(Px, x), sp.Poly(Py, x))
    return sp.Poly(sp.expand(R), y)


def has_critical_point(d, vals):
    """Exact decision for a SPECIFIC rational specialisation `vals`
    (dict (i,j)->Rational).  Returns (bool has_crit, witness_or_None).
    Uses Groebner basis over QQ: (Px,Py)=(1) iff GB=[1]."""
    subs = {d['cs'][k]: sp.Rational(v) for k, v in vals.items()}
    Px, Py = derivs(d)
    Px = sp.expand(Px.subs(subs)); Py = sp.expand(Py.subs(subs))
    G = sp.groebner([Px, Py], x, y, order='lex')
    unit = list(G.exprs) == [sp.Integer(1)]
    return (not unit), (None if unit else list(G.exprs))


def specialize_poly(expr, d, vals):
    return sp.expand(expr.subs({d['cs'][k]: sp.Rational(v) for k, v in vals.items()}))
