#!/usr/bin/env python3
"""Cascade with NONCONSTANT leading coefficient, coprime bidegree (d, N).

A = h^d Z^d + sum_{i<d} a_i Z^i, a_i symbolic polynomials in u (degree <= D,
or an explicit ansatz), h in C[u] nonconstant.  The general solution of the
Z^{>= d-1} Jacobian equations with b_N = h^N is
    B = [ sum_{k<=N, d !| k} c_k A^{k/d} ]_+ ,  c_N = 1, c_k in C,
over C(u) (denominators are powers of h).  Conditions imposed, top-down with
factor-and-branch: polynomiality of b_j (j = N-1..0), then vanishing of the
Z^m coefficients (m >= 1) of J(A,B).  For every terminal branch: whether
h^i | a_i for all i (reduction A in C[hZ,u], Theorem 2 of 02-result.md), rho,
h | rho, and whether u is integral over C[A,B] (Lemma R: constant leading
u-coefficient of Res_Z(A-X, B-Y)).  Branching: factor-and-branch on the
smallest equation; a linear solve x = -p/q also spawns the q = 0 branch;
branches containing zoo/nan (vanishing denominators) are discarded.

Usage:
  python3 cascade_nonconstant.py d N D h_expr
  python3 cascade_nonconstant.py d N ansatz h_expr 'a2=u**2*(p0+p1*u);a1=q0+q1*u;a0=r0'
Flags: --integral (Lemma R check on a random integer specialisation of each branch),
       --polyonly (stop after the polynomiality stage of the Z^{>=d-1} equations; this
       is only a NECESSARY-condition filter: for d >= 4 it admits branches violating
       h^i | a_i that the remaining Z^1..Z^{d-2} Jacobian conditions kill, see
       check_reduction.py C11. The full pipeline uses a heuristic nonlinear branching
       that can lose branches with algebraic parameters; the independent oracle
       check_reduction.py is the exact instrument).
"""
import sys
import sympy as sp
from sympy import Rational, binomial, symbols, Poly, expand, S

u, Z, T, X, Y = symbols('u Z T X Y')


def setup(d, N, D=None, ansatz=None):
    params = []
    a = {}
    if ansatz is None:
        for i in range(d - 1, -1, -1):
            cs = symbols(f'a{i}_0:{D+1}')
            params += list(cs)
            a[i] = sum(c * u**k for k, c in enumerate(cs))
    else:
        for item in ansatz.split(';'):
            name, expr = item.split('=')
            i = int(name.strip()[1:])
            e = sp.sympify(expr)
            a[i] = e
            params += sorted((s for s in e.free_symbols if s != u), key=str)
        for i in range(d):
            a.setdefault(i, S(0))
    ks = [k for k in range(1, N + 1) if k % d != 0]
    cks = {k: symbols(f'c{k}') for k in ks}
    cks[N] = S(1)
    cparams = [cks[k] for k in ks if k != N]
    return a, params, cks, cparams


def series_Apow(d, kd, a, h, maxneg=2):
    """[Z^j] of A^{k/d}, j >= -maxneg, as dict j -> rational function in u."""
    eps = sum(a[i] * T**(d - i) for i in range(d)) / h**d
    tmax = kd + maxneg
    ser = S(0)
    epsm = S(1)
    for m in range(0, tmax + 1):
        if m > 0:
            epsm = expand(epsm * eps)
            epsm = sum((t for t in sp.Add.make_args(epsm)
                        if Poly(t, T).degree() <= tmax), S(0))
        ser += binomial(Rational(kd, d), m) * epsm
    ser = expand(ser)
    out = {}
    for t in sp.Add.make_args(ser):
        j = kd - Poly(t, T).degree()
        if j >= -maxneg:
            out[j] = out.get(j, 0) + t.subs(T, 1) * h**kd
    return out


def bhat_coeffs(d, N, a, h, cks):
    coeff = {}
    for k, ck in cks.items():
        for j, v in series_Apow(d, k, a, h).items():
            coeff[j] = coeff.get(j, 0) + ck * v
    return coeff


def poly_conditions(expr, subs):
    num, den = sp.fraction(sp.together(expr.subs(subs)))
    num = Poly(expand(num), u)
    den = Poly(expand(den), u)
    if den.degree() == 0:
        return []
    q, r = sp.div(num, den)
    return [sp.expand(c) for c in r.all_coeffs() if sp.expand(c) != 0]


def jac_conditions(A, Bcoeff, N, subs):
    """Z^m (m>=1) coefficients of J(A,B) after subs; B from Bcoeff dict."""
    Bs = sum(sp.cancel(Bcoeff[j].subs(subs)) * Z**j for j in range(N + 1))
    As = A.subs(subs)
    J = expand(sp.diff(As, Z) * sp.diff(Bs, u) - sp.diff(As, u) * sp.diff(Bs, Z))
    P = Poly(J, Z)
    out = []
    for (m,), c in P.terms():
        if m >= 1:
            out += [sp.expand(cc) for cc in Poly(expand(c), u).all_coeffs()
                    if sp.expand(cc) != 0]
    return out


def solve_one(eq, unknowns, subs):
    out = []
    eq = sp.fraction(sp.together(eq))[0]  # denominators are earlier nonzero choices
    try:
        facs = sp.factor_list(eq)[1]
    except sp.PolynomialError:  # algebraic numbers from an earlier nonlinear branch
        facs = sp.factor_list(eq, extension=True)[1]
    for fac, _ in facs:
        if fac.is_number:
            continue
        free = [x for x in unknowns if x not in subs and fac.has(x)]
        if not free:
            continue
        lin = [x for x in free if Poly(fac, x).degree() == 1]
        x = lin[0] if lin else free[0]
        for v in sp.solve(fac, x):
            ns = dict(subs)
            ns[x] = v
            ns = {k: sp.expand(w.subs(ns)) for k, w in ns.items()}
            if any(w.has(sp.zoo) or w.has(sp.nan) for w in ns.values()):
                continue  # division by a vanishing denominator: covered by the q = 0 branch below
            out.append(ns)
        if lin:
            # the generic solution x = -p/q assumed q != 0; also explore q = 0
            q = Poly(fac, x).LC()
            if not q.is_number:
                out += solve_one(q, unknowns, subs)
    return out


def branches(steps, unknowns, subs=None, depth=0, maxbr=200):
    subs = subs or {}
    if depth == len(steps):
        return [subs]
    eqs = [e for e in steps[depth](subs) if e != 0]
    if not eqs:
        return branches(steps, unknowns, subs, depth + 1, maxbr)
    if any(e.is_number for e in eqs):
        return []
    eqs.sort(key=lambda e: len(sp.Add.make_args(e)))
    out = []
    for ns in solve_one(eqs[0], unknowns, subs)[:maxbr]:
        out += branches(steps, unknowns, ns, depth, maxbr)
    return out


def u_integral(A, B):
    """Lemma R: u integral over C[A,B] iff lc_u Res_Z(A-X,B-Y) is constant."""
    R = sp.resultant(A - X, B - Y, Z)
    lc = Poly(expand(R), u).LC()
    return sp.simplify(lc), lc.free_symbols <= set()


def main():
    import random
    random.seed(20260922)
    d = int(sys.argv[1]); N = int(sys.argv[2])
    if sys.argv[3] == 'ansatz':
        h = sp.sympify(sys.argv[4]); a, params, cks, cparams = setup(d, N, ansatz=sys.argv[5])
        tag = sys.argv[5]
    else:
        D = int(sys.argv[3]); h = sp.sympify(sys.argv[4]); a, params, cks, cparams = setup(d, N, D=D)
        tag = f"D={D}"
    coeff = bhat_coeffs(d, N, a, h, cks)
    A = expand(h**d * Z**d + sum(a[i] * Z**i for i in range(d)))
    unknowns = params + cparams
    steps = [(lambda s, j=j: poly_conditions(coeff[j], s)) for j in range(N - 1, -1, -1)]
    if '--polyonly' not in sys.argv:
        steps.append(lambda s: jac_conditions(A, coeff, N, s))
    terms = branches(steps, unknowns)
    print(f"d={d} N={N} {tag} h={h}: {len(terms)} terminal branches"
          + (" (polynomiality stage only; Jacobian stage skipped)" if '--polyonly' in sys.argv else ""))
    if '--polyonly' in sys.argv:
        for s in terms:
            red = all(sp.rem(Poly(expand(a[i].subs(s)), u, domain='EX'),
                             Poly(h**i, u, domain='EX')).is_zero for i in range(1, d))
            print("  branch:", {k: v for k, v in s.items() if v != 0}, " reduction h^i|a_i:", red)
        return
    seen = set()
    for s in terms:
        key = tuple(sorted((str(k), str(v)) for k, v in s.items()))
        if key in seen:
            continue
        seen.add(key)
        # random integer specialisation of the remaining free parameters
        free = [x for x in unknowns if x not in s]
        spec = {x: random.randint(-5, 5) or 1 for x in free}
        full = {k: sp.nsimplify(v.subs(spec)) for k, v in s.items()}
        full.update(spec)
        try:
            As = expand(A.subs(full))
            Bs = expand(sum(sp.cancel(coeff[j].subs(full)) * Z**j for j in range(N + 1)))
        except Exception as ex:  # division by a specialised zero denominator
            print("  branch:", {k: v for k, v in s.items() if v != 0}, " specialisation failed:", ex)
            continue
        red = all(sp.rem(Poly(expand(a[i].subs(full)), u), Poly(h**i, u)).is_zero
                  for i in range(1, d))
        Jc = expand(sp.diff(As, Z) * sp.diff(Bs, u) - sp.diff(As, u) * sp.diff(Bs, Z))
        print("  branch:", {k: v for k, v in s.items() if v != 0})
        print("    specialised A =", As)
        print("    reduction h^i|a_i:", red, " J =", sp.factor(Jc),
              " Z-free:", Jc == 0 or Poly(Jc, Z).degree() == 0)
        if Jc != 0:
            hdiv = sp.rem(Poly(Jc, u), Poly(h, u)).is_zero
            print("    h | rho:", hdiv)
            if '--integral' in sys.argv:
                lc, const = u_integral(As, Bs)
                print("    lc_u Res_Z(A-X,B-Y) =", lc, " constant:", const)


if __name__ == '__main__':
    main()
