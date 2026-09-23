"""Checkpoint C1 checks (sympy, exact over Q).
Oracle 1: generic linear solve of J(S,rho) = x*S^2, rho a form of degree k+3.
Oracle 2: closed form rho = lam*y*(y-a x)*(y-theta a x)*S, theta=(2k-3p)/k,
          lam = k/((k-3p)(2k-3p) a^2)   (derived by hand in proof.md).
Controls: tangent sweep (i) at m=1 and m=3."""
import sympy as sp
x, y = sp.symbols('x y')
def J(f, g):
    return sp.expand(sp.diff(f, x)*sp.diff(g, y) - sp.diff(f, y)*sp.diff(g, x))
def solve_rho(S, k):
    cs = sp.symbols('r0:%d' % (k+4))
    rho = sum(cs[i]*x**i*y**(k+3-i) for i in range(k+4))
    eqs = sp.Poly(J(S, rho) - x*S**2, x, y).coeffs()
    sol = sp.solve(eqs, cs, dict=True)
    if not sol:
        return None, None
    r = sp.expand(rho.subs(sol[0]))
    free = [c for c in cs if c in r.free_symbols]
    return r, len(free)
a = sp.Rational(7, 5)   # random nonzero alpha
print("== two-root family S=y^p (y-a x)^q ==")
for (p, q) in [(1, 1), (1, 2), (2, 1), (1, 3), (2, 3), (3, 4), (3, 5), (3, 8)]:
    k = p + q
    S = y**p*(y - a*x)**q
    r, nfree = solve_rho(S, k)
    th = sp.Rational(2*k - 3*p, k)
    den = (k - 3*p)*(2*k - 3*p)
    if den != 0:
        lam = sp.Rational(k, den)/a**2
        rf = sp.expand(lam*y*(y - a*x)*(y - th*a*x)*S)
        ok_formula = sp.expand(J(S, rf) - x*S**2) == 0
        agree = (r is not None) and sp.expand(r - rf).free_symbols <= set(sp.symbols('r0:%d' % (k+4)))
        agree = agree and (nfree > 0 or sp.expand(r - rf) == 0)
    else:
        ok_formula, agree = None, None
    print(f"(p,q)=({p},{q}) k={k}: oracle1 solvable={r is not None} kernel_dim={nfree}"
          f" | formula_ok={ok_formula} agree={agree}")
print("== three or more distinct non-x roots ==")
for S, lab in [(y*(y-x)*(y+x)*(y-2*x), "y(y-x)(y+x)(y-2x)"),
               (y**2*(y-x)*(y+2*x), "y^2(y-x)(y+2x)"),
               (y**3*(y-x)**2*(y+3*x)**2, "y^3(y-x)^2(y+3x)^2"),
               (x*y**2*(y-x), "x y^2 (y-x)"), (x*y**3*(y-x)**2, "x y^3 (y-x)^2")]:
    k = sp.Poly(S, x, y).total_degree()
    r, nfree = solve_rho(sp.expand(S), k)
    print(f"S={lab} k={k}: solvable={r is not None}", "" if r is None else f"rho={sp.factor(r)}")
print("== control (i): A=w^2+2 a0 x, B3=w^3+3 a0 x w, w=y+b x^m ==")
a0, b = sp.Rational(3, 2), sp.Rational(-5, 7)
for m in [1, 3]:
    w = y + b*x**m
    A = sp.expand(w**2 + 2*a0*x); B = sp.expand(w**3 + 3*a0*x*w)
    c = sp.factor(J(A, B)/x)
    R = sp.expand(B**2 - A**3)
    PR = sp.Poly(R, x, y); dR = PR.total_degree()
    top = sum(t*x**i*y**j for (i, j), t in PR.terms() if i + j == dR)
    S = b*x**m if m > 1 else y + b*x
    JAR = sp.Poly(J(A, R), x, y)
    print(f"m={m}: J(A,B)={c}*x, deg R={dR}, top R={sp.factor(top)}, "
          f"J(A,R)==2cxB: {sp.expand(J(A,R)-2*c*x*B)==0}, deg J(A,R)={JAR.total_degree()}, "
          f"J(S,topR)-c x S^2 = {sp.expand(J(S, top) - c*x*S**2)}, J(S^2,topR)={J(S**2, top)}")
