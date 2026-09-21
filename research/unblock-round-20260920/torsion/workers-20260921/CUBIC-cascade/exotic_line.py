"""Exotic (1:1)-edge test for even N: can the line  L: c_{N-1} a_{N-1} F + a_N G = e  (the simple
point at infinity of R_N - delta) be a component of R_N - delta?  If yes, build the family
f = a_N t + f0, g = -c_{N-1} a_{N-1} t + g0 (t a free polynomial parameter), form (A,B),
check J in C[t] and the leading coefficient in t of Res_Z(A-X, B-Y).
Usage: python3 exotic_line.py N"""
import sys
from sympy import symbols, Poly, solve, expand, resultant, factor, S, Rational, groebner, simplify
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from cascade import cascade, F, G, fp, gp, Z
from formal_power import coeff_Zj_Akthird

N = int(sys.argv[1])
b, R, consts, J = cascade(N, verbose=False)
delta, e, t, X, Y, f0, g0 = symbols('delta e t X Y f0 g0')
PR = Poly(R, F, G)
# ordinary degree form
D = PR.total_degree()
top = sum(c * F**i * G**j for (i, j), c in PR.terms() if i + j == D)
print("N =", N, " ordinary degree", D, " top form:", factor(top))
aN = top.coeff(F, (N - 2) // 2).coeff(G, 1)
cN1 = consts[N - 1]
aN1 = top.coeff(F, N // 2).coeff(G, 0) / cN1
print("a_N =", aN, " a_{N-1} =", aN1)
# line: cN1*aN1*F + aN*G = e  ->  G = (e - cN1*aN1*F)/aN
Rline = expand((R - delta).subs(G, (e - cN1 * aN1 * F) / aN))
eqs = Poly(Rline, F).all_coeffs()
print("number of equations (all coefficients F^{D-1}..F^0):", len(eqs))
# weight scaling Z -> lambda Z normalizes c_{N-1} = 1; then the equations are linear in the
# remaining constants and delta, with e a free parameter.
eqs1 = [expand(q.subs(cN1, 1)) for q in eqs]
lin_unknowns = [consts[k] for k in sorted(consts, reverse=True) if k % 3 != 0 and 1 <= k <= N - 2] + [delta]
print("linear unknowns:", lin_unknowns, " parameter e free")
sols = solve(eqs1, lin_unknowns, dict=True)
print("solutions (parametric in e and free constants):")
for s in sols:
    for k, v in s.items():
        print("   ", k, "=", factor(v))
unknowns = lin_unknowns + [e]
# Build a member: choose free values, require cN1 != 0
for s in sols:
    s = dict(s); s[cN1] = S(1)
    free = [v for v in unknowns if v not in s]
    subs = dict(s)
    # generic-looking integer choice for free parameters
    vals = {}
    for i, v in enumerate(free):
        vals[v] = i + 2
    subs = {k: expand(v.subs(vals)) for k, v in subs.items()}
    subs.update(vals)
    # coefficients of B
    fam = {F: aN * t + f0, G: -subs[cN1] * aN1 * t + g0}
    # (f0,g0) on the line: cN1*aN1*f0 + aN*g0 = e
    g0v = solve(expand((subs[cN1] * aN1 * f0 + aN * g0 - subs[e])), g0)[0]
    fam[G] = fam[G].subs(g0, g0v)
    allsubs = dict(subs)
    for k in consts:
        allsubs.setdefault(consts[k], 0)
    A = Z**3 + fam[F] * Z + fam[G]
    Bp = Z**N + sum(b[k].subs(allsubs).subs(fam) * Z**k for k in range(N))
    A = expand(A); Bp = expand(Bp)
    Jzt = expand(A.diff(Z) * Bp.diff(t) - A.diff(t) * Bp.diff(Z))
    print("member parameters:", allsubs, " f0 free symbol kept")
    print("J_{Z,t} =", factor(Jzt))
    Rres = Poly(expand(resultant(A - X, Bp - Y, Z)), t)
    print("Res degree in t:", Rres.degree(), " leading coeff:", factor(Rres.LC()))
    # also the check of the R_N = delta identity along the family
    print("R_N(f,g) - delta along family:", expand((R - delta).subs(allsubs).subs(fam)))
    break
