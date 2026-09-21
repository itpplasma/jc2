# CI-03 worker (Fable/Claude, 21 Sep 2026): exact fibre counts and the general-source
# stratified identity   chi(X) = mu - sum_i l_i*chi(C~_i) - sum_{p in Sing D} (delta(p) - sum_beta l_beta)
# on etale controls with source X != A2, where l_i = generic escape number along the
# component C_i of the nonproper divisor and delta(p) = mu - #F^{-1}(p).
# (For a Keller map chi(X)=1 and this is the reviewed C/31 identity (2); the pencil
# derivation in 02-result.md reproduces it.  Controls here have chi(X)=0.)
import sympy as sp
x, y = sp.symbols('x y')

def count_preimages(P, Q, u0, v0, domain_restriction=None):
    """Exact number of distinct solutions of P=u0, Q=v0 in C^2 (via Groebner),
    optionally excluding points with domain_restriction(x,y)==0 (etale-locus removal)."""
    G = sp.groebner([sp.expand(P - u0), sp.expand(Q - v0)], x, y, order='lex')
    if list(G.exprs) == [1]:
        return 0
    # lex basis: last element is univariate in y (or a constant)
    sols = sp.solve(list(G.exprs), [x, y], dict=True)
    pts = set()
    for s in sols:
        xv, yv = sp.nsimplify(s.get(x, x)), sp.nsimplify(s.get(y, y))
        if xv.free_symbols or yv.free_symbols:
            # positive-dimensional component: admissible only if it lies entirely
            # outside the etale locus (restriction vanishes identically on it)
            if domain_restriction is not None and sp.simplify(domain_restriction.subs({x: xv, y: yv})) == 0:
                continue
            raise RuntimeError("positive-dimensional fibre")
        if domain_restriction is not None and sp.simplify(domain_restriction.subs({x: xv, y: yv})) == 0:
            continue
        pts.add((sp.simplify(xv), sp.simplify(yv)))
    return len(pts)

def mu_of(P, Q):
    vals = [count_preimages(P, Q, sp.Rational(7 + 13 * k, 5), sp.Rational(-3 + 11 * k, 7)) for k in range(3)]
    return max(vals), vals

report = []
for a in (2, 3):
    # L_a = (x^a, x y) on X = C* x C (etale there, Jac = a x^a); D = {u = 0}, D ~ A1 smooth.
    P, Q = x**a, x * y
    mu, vals = mu_of(P, Q)
    restr = x  # remove x = 0 (outside X)
    gen_on_D = [count_preimages(P, Q, 0, v0, restr) for v0 in (sp.Rational(3, 2), 5, -7)]
    at_origin = count_preimages(P, Q, 0, 0, restr)
    l1 = mu - gen_on_D[0]
    chiX = 0            # C* x C
    chiCt = 1           # D = {u=0} ~ A1, smooth: Sing D empty
    rhs = mu - l1 * chiCt
    ok = (rhs == chiX) and all(g == gen_on_D[0] for g in gen_on_D)
    report.append(("L_%d=(x^%d,xy) on C*xC" % (a, a), mu, vals, gen_on_D, at_origin, l1, chiX, rhs, ok))
    # W_a = (y, x^{a+1} y + x) on X' = C^2 \ {(a+1) x^a y + 1 = 0} (etale locus, chi(X')=1-0=1).
    P, Q = y, x**(a + 1) * y + x
    mu, vals = mu_of(P, Q)
    restr = (a + 1) * x**a * y + 1
    gen_on_D1 = [count_preimages(P, Q, 0, v0, restr) for v0 in (sp.Rational(3, 2), 5, -7)]   # D_1 = {u = 0}
    # D_2 = image of the fold curve: u = -1/((a+1) x^a), v = a x/(a+1); take x = 2
    xf = sp.Integer(2)
    u2, v2 = -1 / ((a + 1) * xf**a), a * xf / (a + 1)
    on_D2_all = count_preimages(P, Q, u2, v2)
    on_D2_X = count_preimages(P, Q, u2, v2, restr)
    l1 = mu - gen_on_D1[0]
    l2 = mu - on_D2_X
    chiX = 1            # C^2 minus the fold curve C* (chi = 1 - 0)
    chiC1, chiC2 = 1, 0  # D_1 ~ A1 ; D_2 = {u ((a+1)v/a)^a = -1/(a+1)} ~ C* ; D_1 cap D_2 = empty
    rhs = mu - l1 * chiC1 - l2 * chiC2
    ok = (rhs == chiX) and all(g == gen_on_D1[0] for g in gen_on_D1)
    report.append(("W_%d=(y,x^%dy+x) on C^2 minus fold" % (a, a + 1), mu, vals, gen_on_D1,
                   (on_D2_all, on_D2_X), (l1, l2), chiX, rhs, ok))

allok = True
for r in report:
    print(r)
    allok &= r[-1]
print("MUTATION: Keller identity (chi(X)=1) on L_a would read mu-1 = l_1*chi(D):",
      [(("L_%d" % a), (a - 1, a)) for a in (2, 3)], "-> fails (a-1 != a); general-X form holds above.")
print("ALL_STRATIFIED_CHECKS_PASS" if allok else "STRATIFIED_CHECK_FAILED")
