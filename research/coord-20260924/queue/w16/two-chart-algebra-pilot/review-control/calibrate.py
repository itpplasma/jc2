"""Finite exact calibration for the q=1, n=3, beta(s)=s chart.

This is deliberately not an all-degree proof. It independently expands the
coordinate substitutions and computes bounded vector-space intersections.
"""
import sympy as sp

s, t, u, c, k = sp.symbols("s t u c k")


def source_basis(N):
    return [(a, b) for a in range(N + 1) for b in range(N + 1 - a)]


def bounded_intersection_dimension(N):
    """dim {F in S: total-degree(F)<=N and F(1/u,u^3*c-u^2) in T}."""
    basis = source_basis(N)
    negative_terms = set()
    for a, b in basis:
        for cj in range(b + 1):
            upower = 2 * b - a + cj
            if upower < 0:
                negative_terms.add((upower, cj))
    rows = sorted(negative_terms)
    row_index = {term: i for i, term in enumerate(rows)}
    constraints = sp.zeros(len(rows), len(basis))
    for col, (a, b) in enumerate(basis):
        for cj in range(b + 1):
            upower = 2 * b - a + cj
            if upower < 0:
                constraints[row_index[(upower, cj)], col] = (
                    (-1) ** (b - cj) * sp.binomial(b, cj)
                )
    return len(basis) - constraints.rank()


def generated_dimension(N):
    """Span dimension of generator monomials whose source degree is <=N."""
    gens = [t, s * t, s**2 * t, s**3 * t + s]
    basis = source_basis(N)
    basis_index = {mon: i for i, mon in enumerate(basis)}
    columns = []
    for et in range(N + 1):
        for eh in range(N // 2 + 1):
            for ej in range(N // 3 + 1):
                for eg in range(N // 4 + 1):
                    if et + 2 * eh + 3 * ej + 4 * eg > N:
                        continue
                    poly = sp.Poly(
                        sp.expand(gens[0]**et * gens[1]**eh
                                  * gens[2]**ej * gens[3]**eg), s, t
                    )
                    col = sp.zeros(len(basis), 1)
                    for mon, coeff in poly.terms():
                        col[basis_index[mon]] = coeff
                    columns.append(col)
    matrix = sp.Matrix.hstack(*columns) if columns else sp.zeros(len(basis), 0)
    return matrix.rank()


def family_polynomials(m):
    a = sp.Rational(-4, 27)
    v = k**2 * (k - 1)
    p = k * (3 * k - 2)
    Sm = (3 * k + 1) / 4 * sum((v / a) ** i for i in range(m))
    qm = (k - 1) * Sm
    ks = s**2 * t + 1
    vs = ks**2 * (ks - 1)
    Ps = (s**3 * t + s) * (3 * ks - 2)
    Qs = t * Sm.subs(k, ks)
    A = c * (3 * c * u - 2)
    B = u**2 * qm.subs(k, c * u)
    return a, v, p, Sm, qm, ks, vs, Ps, Qs, A, B


print("EXACT CALIBRATION ONLY; no bounded result is used as an all-degree proof")
print("SymPy", sp.__version__)
print("N  dim(intersection within S_total_degree<=N)  dim(generated span)")
for N in range(9):
    left = bounded_intersection_dimension(N)
    right = generated_dimension(N)
    print(f"{N}  {left}  {right}")
    assert left == right

print("m  source-member  chart-member  source-J  chart-J  jet  nonconstant-J")
for m in range(1, 5):
    a, v, p, Sm, qm, ks, vs, Ps, Qs, A, B = family_polynomials(m)
    j = s**2 * t
    source_member = sp.expand(Ps - (s**3 * t + s) * (3 * j + 1)) == 0
    source_member &= sp.expand(Qs - t * Sm.subs(k, j + 1)) == 0
    chart_member = sp.cancel(Ps.subs(
        {s: 1 / u, t: u**3 * c - u**2}, simultaneous=True
    ) - A) == 0
    chart_member &= sp.cancel(Qs.subs(
        {s: 1 / u, t: u**3 * c - u**2}, simultaneous=True
    ) - B) == 0
    expected_s = 1 - (m + 1) * (vs / a) ** m
    actual_s = sp.det(sp.Matrix([[sp.diff(Ps, s), sp.diff(Ps, t)],
                                 [sp.diff(Qs, s), sp.diff(Qs, t)]]))
    expected_c = u * (1 - (m + 1) * ((c**2 * u**2 * (c * u - 1)) / a) ** m)
    actual_c = sp.det(sp.Matrix([[sp.diff(A, c), sp.diff(A, u)],
                                 [sp.diff(B, c), sp.diff(B, u)]]))
    source_j = sp.expand(actual_s - expected_s) == 0
    chart_j = sp.cancel(actual_c - expected_c) == 0
    jet_poly = sp.Poly(sp.expand(actual_c / u - 1), u, c)
    jet = all(mon[0] >= 2 * m for mon, _ in jet_poly.terms())
    nonconstant = len(sp.Poly(expected_s, s, t).terms()) > 1
    print(f"{m}  {source_member}  {chart_member}  {source_j}  "
          f"{chart_j}  {jet}  {nonconstant}")
    assert all((source_member, chart_member, source_j, chart_j, jet, nonconstant))

den = 3 * s**2 * t + 1
print("retained-pole gcd(t, (3*s^2*t+1)^2) =",
      sp.gcd(t, den**2))
print("chart denominator at u=0 =", (3 * c * u - 2).subs(u, 0))
print("Logical nonintegrality step: C[A,B] subset C[s,t], u=1/s in Frac(C[s,t])\\C[s,t].")
