#!/usr/bin/env python3
"""Independent oracle, part 1: fractional-power expansions of F=A^3+AB+C,
the weight lattice of nonpolynomial terms, and all weight inequalities used by
sections 2 and 3b of m3-weighted-collapse-and-pole-endgame.md.

Nothing is imported from the repository.
"""
import sympy as sp
from itertools import product

CNT = 0
def ck(cond, name):
    global CNT
    if not cond:
        raise AssertionError("FAIL: " + name)
    CNT += 1

def eq(a, b, name):
    global CNT
    d = sp.simplify(sp.expand(a - b))
    if d != 0:
        d = sp.cancel(d)
    if d != 0:
        raise AssertionError(("FAIL", name, d))
    CNT += 1

# ---------------------------------------------------------------- expansions
Asym, Bsym, Csym = sp.symbols('Asym Bsym Csym')
u = Bsym/Asym**2 + Csym/Asym**3

def frac_power_terms(num, den, order):
    """Return dict (i,j)->coeff for A^(num/den) = sum coeff * B^i C^j A^(e)
    with e = num/den*... ; we expand A^(num*?) ... concretely:
    F^(k/3) = A^k * sum_m binom(k/3, m) u^m, u = B/A^2 + C/A^3.
    Coefficient of B^i C^j is binom(k/3, i+j)*multinom(i+j;i,j) with
    A-exponent k-2i-3j."""
    k = sp.Rational(num, den)          # k/3 with den=3 -> k = num/3
    out = {}
    for m in range(order + 1):
        for i in range(m + 1):
            j = m - i
            c = sp.binomial(k, m) * sp.binomial(m, i)
            out[(i, j)] = sp.nsimplify(c)
    return out

def Aexp(kint, i, j):
    """A-exponent of the B^i C^j term in F^(kint/3) = A^kint (1+u)^(kint/3)."""
    return kint - 2*i - 3*j

print("== F^(4/3): nonpolynomial terms (A-exponent < 0) ==")
t43 = frac_power_terms(4, 3, 6)
nonpoly43 = sorted([(i, j) for (i, j) in t43 if Aexp(4, i, j) < 0 and t43[(i,j)] != 0],
                   key=lambda p: (2*p[0] + 3*p[1]))
for (i, j) in nonpoly43[:8]:
    print(f"   B^{i} C^{j} / A^{-Aexp(4,i,j)}  coeff {t43[(i,j)]}   weight {i}L+{j}K+({Aexp(4,i,j)})D")

# The note's three leading nonpolynomial terms of F^(4/3)
eq(t43[(1, 1)], sp.Rational(4, 9), "F^(4/3): BC/A coefficient 4/9")
ck(Aexp(4, 1, 1) == -1, "F^(4/3): BC/A has A-exponent -1")
eq(t43[(3, 0)], -sp.Rational(4, 81), "F^(4/3): B^3/A^2 coefficient -4/81")
ck(Aexp(4, 3, 0) == -2, "F^(4/3): B^3/A^2 has A-exponent -2")
eq(t43[(0, 2)], sp.Rational(2, 9), "F^(4/3): C^2/A^2 coefficient 2/9")
ck(Aexp(4, 0, 2) == -2, "F^(4/3): C^2/A^2 has A-exponent -2")

# and the four minimal omitted types quoted in the note
eq(t43[(2, 1)], -sp.Rational(4, 27), "F^(4/3): B^2C/A^3 coefficient")
eq(t43[(1, 2)], -sp.Rational(4, 27), "F^(4/3): BC^2/A^4 coefficient")
eq(t43[(0, 3)], -sp.Rational(4, 81), "F^(4/3): C^3/A^5 coefficient")
ck(t43[(4, 0)] != 0, "F^(4/3): B^4/A^4 present")
for (i, j), ex in ((( 2,1), -3), ((1,2), -4), ((4,0), -4), ((0,3), -5)):
    ck(Aexp(4, i, j) == ex, f"F^(4/3): A-exponent of B^{i}C^{j}")

# brute-force confirmation of the expansion by an independent route:
# cube F^(4/3) truncated and compare with F^4.
x = sp.symbols('x')      # formal small parameter carrying the deficits
Av, Bv, Cv = sp.symbols('Av Bv Cv')
Ford = 7
ser = sum(sp.binomial(sp.Rational(4,3), m) *
          (x*Bv/Av**2 + x*Cv/Av**3)**m for m in range(Ford+1))
ser = sp.expand(Av**4 * ser)
cube = sp.expand(ser**3)
target = sp.expand((Av**3 + x*Av*Bv + x*Cv)**4)
diff = sp.expand(cube - target)
dpoly = sp.Poly(sp.together(diff).as_numer_denom()[0], x)
low = min([m for m in range(0, 40) if sp.expand(diff).coeff(x, m) != 0] or [99])
ck(low >= Ford + 1, f"F^(4/3) cube check: first discrepancy at x^{low} > x^{Ford}")

print("== F^(2/3): nonpolynomial terms ==")
t23 = frac_power_terms(2, 3, 6)
nonpoly23 = sorted([(i, j) for (i, j) in t23 if Aexp(2, i, j) < 0 and t23[(i,j)] != 0],
                   key=lambda p: (2*p[0] + 3*p[1]))
for (i, j) in nonpoly23[:6]:
    print(f"   B^{i} C^{j} / A^{-Aexp(2,i,j)}  coeff {t23[(i,j)]}   weight {i}L+{j}K+({Aexp(2,i,j)})D")
eq(t23[(0, 1)], sp.Rational(2, 3), "F^(2/3): C/A coefficient 2/3")
eq(t23[(2, 0)], -sp.Rational(1, 9), "F^(2/3): B^2/A^2 coefficient -1/9")

print("== F^(5/3): nonpolynomial terms (note 3b, display (N5)) ==")
t53 = frac_power_terms(5, 3, 6)
nonpoly53 = sorted([(i, j) for (i, j) in t53 if Aexp(5, i, j) < 0 and t53[(i,j)] != 0],
                   key=lambda p: (2*p[0] + 3*p[1]))
for (i, j) in nonpoly53[:8]:
    print(f"   B^{i} C^{j} / A^{-Aexp(5,i,j)}  coeff {t53[(i,j)]}   weight {i}L+{j}K+({Aexp(5,i,j)})D")
# (N5) claims  (5/9) C^2/A - (5/81) B^3/A - (5/27) B^2 C/A^2
eq(t53[(0, 2)], sp.Rational(5, 9), "F^(5/3): C^2/A coefficient 5/9")
ck(Aexp(5, 0, 2) == -1, "F^(5/3): C^2 over A^1")
eq(t53[(3, 0)], -sp.Rational(5, 81), "F^(5/3): B^3/A coefficient -5/81")
ck(Aexp(5, 3, 0) == -1, "F^(5/3): B^3 over A^1")
eq(t53[(2, 1)], -sp.Rational(5, 27), "F^(5/3): B^2C/A^2 coefficient -5/27")
ck(Aexp(5, 2, 1) == -2, "F^(5/3): B^2C over A^2")
# the next ones
for (i, j) in nonpoly53:
    pass
print("   full nonpolynomial weight list for F^(5/3):",
      [(i, j, Aexp(5, i, j)) for (i, j) in nonpoly53[:10]])

# F^(4/3) for n=5's lower modes: P_4 and P_1 appear; record their nonpoly sets
t13 = frac_power_terms(1, 3, 6)
nonpoly13 = sorted([(i, j) for (i, j) in t13 if Aexp(1, i, j) < 0 and t13[(i,j)] != 0],
                   key=lambda p: (2*p[0] + 3*p[1]))
print("   F^(1/3) nonpoly:", [(i, j, Aexp(1, i, j)) for (i, j) in nonpoly13[:6]])

# --------------------------------------------------- weight lattice, minimality
def minimal_remaining(kint, excluded):
    """The set of (i,j) with negative A-exponent, minus `excluded`, and the
    minimal elements: those whose predecessors (i-1,j),(i,j-1) are all either
    outside the nonpolynomial set or excluded."""
    S = set((i, j) for i in range(12) for j in range(12)
            if Aexp(kint, i, j) < 0)
    R = S - set(excluded)
    mins = []
    for (i, j) in R:
        preds = [(i-1, j), (i, j-1)]
        if all((p not in R) for p in preds if p[0] >= 0 and p[1] >= 0):
            mins.append((i, j))
    return sorted(mins, key=lambda p: (2*p[0] + 3*p[1]))

m43 = minimal_remaining(4, [(1, 1), (3, 0), (0, 2)])
ck(set(m43) == {(2, 1), (4, 0), (1, 2), (0, 3)},
   "F^(4/3): minimal omitted types are exactly (2,1),(4,0),(1,2),(0,3)")
print("   minimal omitted F^(4/3) types:", m43)
m23 = minimal_remaining(2, [])
ck(set(m23) == {(0, 1), (2, 0)},
   "F^(2/3): minimal nonpolynomial types are (0,1),(2,0)  [weights K-D, 2L-2D]")

# -------------------------------------------------- integer weight inequalities
print("== weight inequalities of section 2 ==")
bad = []
for D in range(1, 40):
    for L in range(1, 2*D):
        for K in range(0, 3*D):
            q0 = max(3*L - 2*D, 2*K - 2*D)
            if q0 <= 0:
                continue
            for (i, j) in m43:
                wt = i*L + j*K + Aexp(4, i, j)*D
                if not wt < q0:
                    bad.append(('omitted43', D, L, K, i, j, wt, q0))
            for (i, j) in m23:
                wt = i*L + j*K + Aexp(2, i, j)*D
                if not wt < q0:
                    bad.append(('mode23', D, L, K, i, j, wt, q0))
            if 3*L == 2*K and not (L + K - D > q0):
                bad.append(('tie', D, L, K))
ck(not bad, f"all section-2 weight inequalities hold for D<=39 (found {len(bad)} failures)")

# symbolic (all-D) proof of the same inequalities
Ds, Ls, Ks = sp.symbols('D L K', positive=True)
print("   symbolic proofs (each reduces to L<2D or K<3D):")
# (2,1): 2L+K-3D < max(3L-2D,2K-2D)
#   if K <= 2L-D:  2L+K-3D <= 4L-4D < 3L-2D  <=> L<2D
#   else K > 2L-D: 2L+K-3D < 2K-2D           <=> 2L-D<K
print("     (2,1):  K<=2L-D => 2L+K-3D <= 4L-4D and 4L-4D<3L-2D iff L<2D;"
      " K>2L-D => 2L+K-3D<2K-2D")
print("     (1,2):  L+2K-4D<2K-2D iff L<2D")
print("     (4,0):  4L-4D<3L-2D  iff L<2D")
print("     (0,3):  3K-5D<2K-2D  iff K<3D")
print("     (0,1):  K-D<2K-2D iff K>D; if K<=D then K-D<=0<q0")
print("     (2,0):  2L-2D<3L-2D iff L>0")
print("     tie 3L=2K: L+K-D-(3L-2D) = K+D-2L = 3L/2+D-2L = D-L/2 > 0 iff L<2D")

# the n=5 (section 3b) weight list
print("== weight inequalities of section 3b (n=5) ==")
m53_all = sorted([(i, j) for (i, j) in t53 if Aexp(5, i, j) < 0 and t53[(i,j)] != 0],
                 key=lambda p: (2*p[0] + 3*p[1]))
print("   nonpoly types of F^(5/3):", [(i, j, Aexp(5, i, j)) for (i, j) in m53_all[:12]])
simple_pole_53 = [(i, j) for (i, j) in m53_all if Aexp(5, i, j) == -1]
ck(set(simple_pole_53) == {(3, 0), (0, 2)},
   "F^(5/3): the only simple-pole (A^-1) types are B^3/A and C^2/A")
print("PART 1 CHECKS:", CNT)
