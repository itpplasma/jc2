#!/usr/bin/env python3
"""CX / family lane.  Parts 1 and 3: generic degree, escaping sheets over the
discriminant and deeper coincidence loci, local monodromy, and the Euler
characteristic of the two-dimensional target sections.

All algebraic counts are exact (Groebner / resultant).  The monodromy is
computed by numerical analytic continuation of the roots and then MATCHED
against the exact combinatorial prediction; the proof in report.md is not
numerical.
"""
import itertools, json, math, cmath
from math import comb
import sympy as sp

OUT = []


def rec(s):
    OUT.append(s)
    print(s)


def check(name, cond):
    assert cond, "FAILED: " + name
    rec("PASS  " + name)


X, Y, u = sp.symbols('X Y u')


def sylvester_res(pc, qc, a, b):
    n = a + b
    M = sp.zeros(n, n)
    for r in range(b):
        for i in range(a + 1):
            M[r, r + i] = pc[i]
    for r in range(a):
        for i in range(b + 1):
            M[b + r, r + i] = qc[i]
    return sp.expand(M.det())


# ---------------------------------------------------------------------------
# 1.  Generic degree of  M_{a,b} restricted to {Res = 1}:  |b-a| * C(a+b,a)
# ---------------------------------------------------------------------------
def generic_degree(a, b, roots):
    """Exact number of points of {(L,Q) : LQ = C0, Res(L,Q)=1} where C0 is the
    binary form with the given (distinct) roots and leading coefficient 1."""
    s = a + b
    lc = sp.symbols('L0:%d' % (a + 1))
    qc = sp.symbols('Q0:%d' % (b + 1))
    L = sum(lc[i] * X ** (a - i) * Y ** i for i in range(a + 1))
    Q = sum(qc[j] * X ** (b - j) * Y ** j for j in range(b + 1))
    C0 = sp.expand(sp.prod([X - sp.Integer(r) * Y for r in roots]))
    prod = sp.expand(L * Q)
    eqs = []
    for k in range(s + 1):
        eqs.append(sp.expand(prod.coeff(X, s - k).coeff(Y, k)
                             - C0.coeff(X, s - k).coeff(Y, k)))
    eqs.append(sylvester_res(list(lc), list(qc), a, b) - 1)
    gb = sp.groebner(eqs, *(list(lc) + list(qc)), order='grevlex')
    return gb


for (a, b, roots) in [(1, 2, [0, 1, 3]), (2, 1, [0, 1, 3]),
                      (1, 3, [0, 1, 3, 7]), (2, 3, [0, 1, 3, 7, 11])]:
    gb = generic_degree(a, b, roots)
    dim = sp.polys.orderings  # placeholder
    # count solutions: the quotient is finite; its C-dimension counts points
    # with multiplicity.  Use the number of standard monomials.
    lead = [sp.LT(p, order='grevlex') for p in gb.polys]
    # brute force standard-monomial count via sympy's is_zero_dimensional
    gens = gb.gens
    assert gb.is_zero_dimensional
    # dimension of the quotient ring
    from sympy.polys.orderings import grevlex
    lms = [tuple(sp.Poly(p, *gens).LM(order='grevlex').exponents) for p in gb.polys]

    def divisible(mon, lm):
        return all(mon[i] >= lm[i] for i in range(len(mon)))

    bound = 12
    std = 0
    for mon in itertools.product(range(bound), repeat=len(gens)):
        if not any(divisible(mon, lm) for lm in lms):
            std += 1
            if std > 400:
                break
    pred = abs(b - a) * comb(a + b, a)
    check("generic fibre of M_(%d,%d)|_{Res=1} has |b-a|*C(a+b,a) = %d points"
          % (a, b, pred), std == pred)

# ---------------------------------------------------------------------------
# 2.  Escape over the discriminant and over deeper coincidence loci, (a,b)=(1,2)
# ---------------------------------------------------------------------------
A, B, Cc, Dd, Ee = sp.symbols('A B C D E')
Lf = A * X + B * Y
Qf = Cc * X**2 + Dd * X * Y + Ee * Y**2
prod = sp.expand(Lf * Qf)
Res12 = A**2 * Ee - A * B * Dd + B**2 * Cc


def fibre_count(rootmult):
    """number of points of {LQ = C0, Res = 1} for a cubic with the given root
    multiplicities (roots taken as 0,1,3,... with the listed multiplicities)"""
    pts = [0, 1, 3][:len(rootmult)]
    C0 = sp.Integer(1)
    for r, m in zip(pts, rootmult):
        C0 *= (X - sp.Integer(r) * Y) ** m
    C0 = sp.expand(C0)
    eqs = [sp.expand(prod.coeff(X, 3 - k).coeff(Y, k) - C0.coeff(X, 3 - k).coeff(Y, k))
           for k in range(4)]
    eqs.append(Res12 - 1)
    gb = sp.groebner(eqs, A, B, Cc, Dd, Ee, order='grevlex')
    return gb


gb_d = fibre_count([2, 1])
check("over a cubic with a double root the Res=1 fibre is a single point",
      (not gb_d.is_zero_dimensional) is False and len(sp.solve(
          [p.as_expr() for p in gb_d.polys], [A, B, Cc, Dd, Ee], dict=True)) == 1)
gb_t = fibre_count([3])
check("over a cubic with a triple root the Res=1 fibre is EMPTY",
      list(gb_t.exprs) == [sp.Integer(1)])
gb_s = fibre_count([1, 1, 1])
sol_s = sp.solve([p.as_expr() for p in gb_s.polys], [A, B, Cc, Dd, Ee], dict=True)
check("over a cubic with three distinct roots the Res=1 fibre has 3 points",
      len(sol_s) == 3)
rec("INFO  the three factorisations of (X)(X-Y)(X-3Y) with Res=1: "
    + str([{str(k): v for k, v in d.items()} for d in sol_s]))

# the surviving factorisation over a double root has L = the SIMPLE root
sol_d = sp.solve([p.as_expr() for p in gb_d.polys], [A, B, Cc, Dd, Ee], dict=True)[0]
rootL = sp.simplify(-sol_d[B] / sol_d[A])
check("the surviving sheet over the double-root cubic X^2 (X-Y) has L rooted at "
      "the SIMPLE root u=1", sp.simplify(rootL - 1) == 0)

# ---------------------------------------------------------------------------
# 3.  Escaping sheet counts for general (a,b): support of the generic inertia
# ---------------------------------------------------------------------------
def inertia_support(a, b):
    """the transposition (1 2) of the roots acts on a-subsets of {1..a+b};
    its support is 2*C(a+b-2, a-1)."""
    s = a + b
    subs = list(itertools.combinations(range(s), a))
    moved = 0
    for S in subs:
        T = set(S)
        if (0 in T) != (1 in T):
            moved += 1
    return moved, 2 * comb(s - 2, a - 1), comb(s, a)


for (a, b) in [(1, 2), (1, 3), (1, 4), (2, 3), (2, 5), (3, 4), (2, 4), (3, 5)]:
    mv, pred, tot = inertia_support(a, b)
    check("generic inertia support for (a,b)=(%d,%d) is 2*C(s-2,a-1)=%d out of "
          "C(s,a)=%d" % (a, b, pred, tot), mv == pred)

rec("INFO  support ratio 2ab/(s(s-1)) per (a,b), a!=b, a,b>=1, s=a+b<=9:")
for s in range(3, 10):
    for a in range(1, s):
        b = s - a
        if a == b or a > b:
            continue
        r = sp.Rational(2 * a * b, s * (s - 1))
        rec("      (a,b)=(%d,%d): support/deg = %s  %s 1/2"
            % (a, b, r, '>' if r > sp.Rational(1, 2) else
               ('=' if r == sp.Rational(1, 2) else '<')))

# ---------------------------------------------------------------------------
# 4.  Local monodromy around the discriminant: numerical continuation
# ---------------------------------------------------------------------------
# family C_eps(u) = (u^2 - eps)(u - 1); the three sheets of the Res=1 slice are
# labelled by which root of C_eps is the root of L.  Continue eps around 0.
def sheets(eps):
    """returns the three (A,B) of the linear factor, ordered by the root of L"""
    rts = [cmath.sqrt(eps), -cmath.sqrt(eps), 1.0 + 0j]
    out = []
    for r in rts:
        # L = A(u - r) with A = 1/C'(r);  Res=1 <=> Q(r) = 1/A^2 <=> A=1/C'(r)
        dC = (2 * r) * (r - 1) + (r * r - eps)
        A = 1.0 / dC
        out.append((A, -A * r))
    return out, rts


eps0 = 0.09 + 0.0j
N = 400
rts = [cmath.sqrt(eps0), -cmath.sqrt(eps0), 1.0 + 0j]
cur = list(rts)
for k in range(1, N + 1):
    th = 2 * math.pi * k / N
    e = eps0 * cmath.exp(1j * th)
    newr = [cmath.sqrt(e), -cmath.sqrt(e), 1.0 + 0j]
    # continue: match each current root to the nearest new root
    matched = []
    for c in cur:
        j = min(range(3), key=lambda i: abs(newr[i] - c))
        matched.append(newr[j])
    cur = matched
perm = [min(range(3), key=lambda i: abs(rts[i] - cur[j])) for j in range(3)]
check("local monodromy around the discriminant permutes the sheets by the "
      "transposition (1 2), fixing the third", perm == [1, 0, 2])
rec("INFO  monodromy permutation computed: %s (sheet j -> perm[j])" % perm)

# and the escaping sheets are exactly the two whose |A| -> infinity
Amod = [abs(1.0 / ((2 * r) * (r - 1) + (r * r - 1e-8)))
        for r in [cmath.sqrt(1e-8), -cmath.sqrt(1e-8), 1.0 + 0j]]
check("as eps -> 0 exactly the two colliding sheets have |A| -> infinity",
      Amod[0] > 1e3 and Amod[1] > 1e3 and Amod[2] < 10)
rec("INFO  |A| on the three sheets at eps=1e-8: %s" % [round(v, 3) for v in Amod])

# ---------------------------------------------------------------------------
# 5.  Euler characteristics of two-dimensional target sections
# ---------------------------------------------------------------------------
def nu(mults, a):
    """number of subsets of the multiplicity multiset summing to a"""
    n = 0
    for sel in itertools.product(*[[0, 1]] * len(mults)):
        if sum(m for m, t in zip(mults, sel) if t) == a:
            n += 1
    return n


def chi_W(a, b):
    s = a + b
    d = abs(b - a)
    m = 2 * (s - 1)                      # degree of the discriminant
    delta = 2 * (s - 2) * (s - 3)        # nodes  (= deg of two-double-root locus)
    kappa = 3 * (s - 2)                  # cusps  (= deg of triple-root locus)
    chiD = 2 - delta - m                 # D = generic plane section, affine part
    nu0 = comb(s, a)
    nu1 = nu([2] + [1] * (s - 2), a)
    nu2 = nu([2, 2] + [1] * (s - 4), a) if s >= 4 else 0
    nu3 = nu([3] + [1] * (s - 3), a)
    chi = d * (nu0 * (1 - chiD) + nu1 * (chiD - delta - kappa)
               + nu2 * delta + nu3 * kappa)
    return chi, dict(d=d, m=m, delta=delta, kappa=kappa, chiD=chiD,
                     nu0=nu0, nu1=nu1, nu2=nu2, nu3=nu3)


rec("INFO  chi_c(W) for W = preimage of a GENERIC affine 2-plane:")
tab = {}
for s in range(3, 12):
    for a in range(1, s):
        b = s - a
        if a >= b:
            continue
        c, info = chi_W(a, b)
        tab["%d,%d" % (a, b)] = int(c)
        rec("      (a,b)=(%d,%d)  chi(W)=%d   [d=%d deg=%d delta=%d kappa=%d "
            "chi(D)=%d nu=(%d,%d,%d,%d)]"
            % (a, b, c, info['d'], info['m'], info['delta'], info['kappa'],
               info['chiD'], info['nu0'], info['nu1'], info['nu2'], info['nu3']))
check("chi_c(W) != 1 = chi(C^2) for every a<b with a+b<=11",
      all(v != 1 for v in tab.values()))
check("chi_c(W) = 4 for (a,b)=(1,2), matching the independent count "
      "chi = 1 + N (N=3) of docs/all-affine-target-sections.md",
      tab["1,2"] == 4)

with open("family_escape_out.txt", "w") as fh:
    fh.write("\n".join(OUT) + "\n")
with open("family_chi_table.json", "w") as fh:
    json.dump(tab, fh, indent=1, sort_keys=True)
print("TOTAL CHECKS:", sum(1 for o in OUT if o.startswith("PASS")))
