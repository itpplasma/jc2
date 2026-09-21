# gen_examples.py n s -- propose a generic no-fold pair (p,q) of type (n,s): p = t^n + t^2 + t (+ t^3 if n>3),
# q' = A p' with A = (s/n) t^(s-n) + lower terms; certify with W1's profile checks (sympy):
# p' squarefree, ordinary cusps, residual squarefree and coprime to p', distinct critical values.
import sys, sympy as sp
t, u = sp.symbols('t u')
n, s = int(sys.argv[1]), int(sys.argv[2])
seed = int(sys.argv[3]) if len(sys.argv) > 3 else 0
import random; random.seed(seed)
def check(p, q):
    pp, qp = sp.diff(p, t), sp.diff(q, t)
    if sp.rem(qp, pp, t) != 0: return "not no-fold"
    if sp.discriminant(pp, t) == 0: return "p' not squarefree"
    ppp, qpp = sp.diff(pp, t), sp.diff(qp, t)
    if sp.resultant(pp, ppp*sp.diff(qpp, t) - qpp*sp.diff(ppp, t), t) == 0: return "non-ordinary cusp"
    A = sp.cancel((p - p.subs(t, u)) / (t - u)); B = sp.cancel((q - q.subs(t, u)) / (t - u))
    if sp.gcd(sp.Poly(A, u), sp.Poly(B, u)).degree() != 0: return "not birational"
    R = sp.Poly(sp.resultant(A, B, u), t); pl = sp.Poly(pp, t)
    res = R; k = 0
    while res.degree() >= pl.degree():
        qq, rr = sp.div(res, pl)
        if rr.is_zero: res = qq; k += 1
        else: break
    if k != 2: return f"p'^{k} divides resultant (expected 2)"
    if res.degree() != (s-3)*(n-1): return f"residual degree {res.degree()} != 2N"
    if sp.discriminant(res.as_expr(), t) == 0: return "residual not squarefree"
    if sp.gcd(res.as_expr(), pp) != 1: return "node at cusp"
    # distinct critical values: cusp values p(r_i) and node values p(t_j): resultant conditions
    cv = sp.resultant(pp, p - sp.Symbol('X'), t)            # polynomial in X whose roots are the cusp values
    nv = sp.resultant(res.as_expr(), p - sp.Symbol('X'), t)  # node values (each twice)
    X = sp.Symbol('X')
    if sp.discriminant(cv, X) == 0: return "coincident cusp values"
    if sp.resultant(cv, nv, X) == 0: return "cusp value = node value"
    # node values: nv has each node value with multiplicity 2 (two parameters); check squarefree part
    nvs = sp.sqf_part(nv)
    if sp.degree(nvs, X) != (s-3)*(n-1)//2: return "coincident node values"
    return "OK"
for trial in range(40):
    p = t**n + t**2 + t + (t**3 if n > 3 else 0) + (random.randint(-2, 2) * t**(n-2) if trial > 0 else 0)
    A = sp.Rational(s, n) * t**(s-n) + sum(random.randint(-3, 3) * t**i for i in range(s-n)) if trial > 0 else sp.Rational(s, n) * t**(s-n) + 1
    q = sp.integrate(sp.expand(A * sp.diff(p, t)), t)
    # clear denominators in q by scaling y (an allowed coordinate change)
    q = sp.expand(q * sp.lcm([sp.fraction(c)[1] for c in sp.Poly(q, t).all_coeffs()]))
    r = check(p, q)
    if r == "OK":
        print(f"OK n={n} s={s} trial={trial}: p = {p} ; q = {q}")
        break
    else:
        print(f"trial {trial}: {r}")
