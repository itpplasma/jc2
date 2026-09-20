#!/usr/bin/env python3
"""Exact check of the global escape identity (GLOB) and of Euler additivity.

(GLOB)   sum_{c in C} ( E_gen - E(c) ) = E_gen - mu + 1,
         E(c) := sum_{d in C} ( mu - |F^{-1}(c,d)| ).

Equivalently  1 = (1-a) chi(F_gen) + sum_{l} chi(F_{c_l})  with
chi(F_c) = mu - E(c) (Theorem A) and a = number of atypical values.

Control 1: F = (x^2-y^2, y).  Proper, S_F empty, mu = 2.
Control 2: F = B o G with G = (x, x y^2 + y) and B(u,v) = (u+v^2, v) a target
           automorphism, i.e. F = (x + (x y^2 + y)^2, x y^2 + y).  mu = 2,
           S_F = B({u=0}) = the parabola {u = v^2}: a genuinely NON-PROPER
           control whose non-properness set is a curve on which P is NOT
           constant, so every target line {P=c} is admissible for Theorem A.
Everything below is exact root counting in sympy; no floating point.
"""
import sympy as sp

x, y, d, c = sp.symbols('x y d c')


def dedup(vals, tol=sp.Rational(1, 10**20)):
    """Remove duplicates among algebraic numbers written in different radical
    forms.  Comparison is done at 60 digits of precision and then confirmed
    symbolically with simplify(a-b) == 0."""
    out = []
    for v in vals:
        vv = sp.nsimplify(sp.expand(v))
        dup = False
        for w in out:
            if abs(complex(sp.N(vv - w, 60))) < 1e-25:
                if sp.simplify(sp.expand(vv - w)) == 0:
                    dup = True
                    break
        if not dup:
            out.append(vv)
    return out


# ---------- control 1: F = (x^2 - y^2, y) -------------------------------
def E_of_c_control1(cval):
    """E(c) = sum_d (mu - #{x : x^2 - y^2 = c, y = d}), mu = 2."""
    mu = 2
    tot = 0
    # x^2 = c + d^2 ; one distinct root iff c + d^2 = 0, else two
    bad = sp.solve(sp.Eq(cval + d**2, 0), d)
    for dv in set(bad):
        n = len(set(sp.solve(sp.Eq(x**2, cval + dv**2), x)))
        tot += mu - n
    return tot


# ---------- control 2: F = (x + (xy^2+y)^2, xy^2+y) ---------------------
def E_of_c_control2(cval):
    """F^{-1}(c,d) = {(c-d^2, y) : (c-d^2) y^2 + y - d = 0}; mu = 2."""
    mu = 2
    tot = 0
    raw = list(sp.solve(sp.Eq(cval - d**2, 0), d))           # fibre line meets S_F
    raw += list(sp.solve(sp.Eq(4*d**3 - 4*cval*d - 1, 0), d))  # discriminant = 0
    cand = dedup(raw)
    for dv in cand:
        a2 = sp.simplify(cval - dv**2)
        poly = sp.Poly(sp.expand(a2*y**2 + y - dv), y)
        n = len(set(sp.roots(poly).keys()))
        tot += mu - n
    return tot


def report(name, E_of_c, mu, atypical, generic_c):
    E_gen = E_of_c(generic_c)
    print(f"-- {name}:  mu = {mu},  generic c = {generic_c},  E_gen = {E_gen}")
    drops = []
    for cv in atypical:
        Ec = E_of_c(cv)
        print(f"     c = {sp.nsimplify(cv)!s:>22s}   E(c) = {Ec}   "
              f"chi(F_c) = mu - E(c) = {mu - Ec}")
        drops.append(E_gen - Ec)
    lhs = sum(drops)
    rhs = E_gen - mu + 1
    print(f"   (GLOB)  sum_c (E_gen - E(c)) = {lhs}   vs   E_gen - mu + 1 = {rhs}"
          f"   -> {'OK' if lhs == rhs else 'FAIL'}")
    # Euler additivity cross-check
    a = len(atypical)
    chi_gen = mu - E_gen
    lhs2 = (1 - a)*chi_gen + sum(mu - E_of_c(cv) for cv in atypical)
    print(f"   Euler:  (1-a)chi_gen + sum chi_l = {lhs2}  vs chi(A^2) = 1"
          f"   -> {'OK' if lhs2 == 1 else 'FAIL'}")
    print(f"   chi(F_c) <= 0 for every listed c and for generic c ? "
          f"{all(mu - E_of_c(cv) <= 0 for cv in list(atypical)+[generic_c])}")
    print(f"   E(c) >= mu for every listed c and for generic c ? "
          f"{all(E_of_c(cv) >= mu for cv in list(atypical)+[generic_c])}")
    return E_gen, rhs, lhs


print("== control 1: F = (x^2-y^2, y), mu = 2, S_F empty ==")
# atypical values: those where the fibre topology changes -> c = 0 only
report("F=(x^2-y^2,y)", E_of_c_control1, 2, [sp.Integer(0)], sp.Integer(-1))

print()
print("== control 2: F = (x+(xy^2+y)^2, xy^2+y), mu = 2, S_F = {u=v^2} ==")
# atypical: c = 0 and the three roots of c^3 = 27/64 (cubic 4d^3-4cd-1 degenerate)
cubic_deg = sp.solve(sp.Eq(c**3, sp.Rational(27, 64)), c)
aty = [sp.Integer(0)] + dedup(cubic_deg)
report("F=B o G", E_of_c_control2, 2, aty, sp.Integer(5))

print()
print("== MUTATION A: claim sum_c (E_gen - E(c)) = E_gen - mu  (drop the +1) ==")
for name, f, mu, aty2, gc in [("ctrl1", E_of_c_control1, 2, [sp.Integer(0)], sp.Integer(-1)),
                              ("ctrl2", E_of_c_control2, 2, aty, sp.Integer(5))]:
    Eg = f(gc)
    lhs = sum(Eg - f(cv) for cv in aty2)
    print(f"   {name}: {lhs} vs {Eg - mu}  -> "
          f"{'OK (mutation NOT caught)' if lhs == Eg - mu else 'FAILS as required'}")

print("== MUTATION B: claim E(c) >= mu - 1 is sharp, i.e. some c attains mu-1 ==")
for name, f, mu, aty2, gc in [("ctrl1", E_of_c_control1, 2, [sp.Integer(0)], sp.Integer(-1)),
                              ("ctrl2", E_of_c_control2, 2, aty, sp.Integer(5))]:
    vals = sorted(set(int(f(cv)) for cv in list(aty2) + [gc]))
    print(f"   {name}: E-values = {vals}; min = {min(vals)}; mu = {mu}; "
          f"min == mu-1 ? {min(vals) == mu - 1}")
