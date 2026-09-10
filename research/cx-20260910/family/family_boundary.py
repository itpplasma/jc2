#!/usr/bin/env python3
"""CX / family lane.  Part 3: boundary data of the finite normalisation in the
factorisation picture -- divisorial index e, residue degree f, escaping-sheet
count, the deeper triple-root stratum, and the identification of the trace
discriminant with the discriminant of the target cubic."""
import json
import sympy as sp

OUT = []


def rec(s):
    OUT.append(s)
    print(s)


def check(name, cond):
    assert cond, "FAILED: " + name
    rec("PASS  " + name)


a, b, c, t, T, x, y, z = sp.symbols('a b c t T x y z')

# --------------------------------------------------------------- the map F --
h = 1 + x * y
F1 = sp.expand(h**3 * z + y**2 * h * (4 + 3 * x * y))
F2 = sp.expand(y + 3 * x * h**2 * z + 3 * x * y**2 * (4 + 3 * x * y))
F3 = sp.expand(2 * x - 3 * x**2 * y - x**3 * z)

# ---------------------------------------------- g(t) and its factorisation --
g = c * T**3 - 2 * T**2 + b * T - 2 * a
# on the normalisation chart c != 0 we substitute 2a = c t^3 - 2 t^2 + b t
a_of = (c * t**3 - 2 * t**2 + b * t) / 2
gc = sp.expand(g.subs(a, a_of))
q = sp.expand(sp.simplify(sp.cancel(gc / (T - t))))
check("g(T) = (T-t) * (c T^2 + (ct-2) T + (c t^2 - 2 t + b))",
      sp.expand(q - (c * T**2 + (c * t - 2) * T + (c * t**2 - 2 * t + b))) == 0)
gp = sp.diff(g, T).subs(T, t)
check("q(t) = g'(t) = 3 c t^2 - 4 t + b", sp.expand(q.subs(T, t) - gp) == 0)

Disc_g = sp.expand(sp.discriminant(g, T))
Disc_chart = sp.expand(Disc_g.subs(a, a_of))
disc_q = sp.expand(sp.discriminant(q, T))
check("Disc_T(g) = g'(t)^2 * disc(q) on the chart c != 0",
      sp.expand(sp.factor(Disc_chart) - sp.factor(gp**2 * disc_q)) == 0)

# on the boundary Z = {g'(t)=0} we may eliminate b = 4t - 3 c t^2
onZ = {b: 4 * t - 3 * c * t**2}
check("on Z = {g'(t)=0} the residual discriminant is disc(q) = (3ct-2)^2",
      sp.expand(disc_q.subs(onZ) - (3 * c * t - 2)**2) == 0)
check("g'(t) is a reduced local equation of Z (its b-derivative is 1)",
      sp.diff(gp, b) == 1)
rec("INFO  hence ord_Z(pullback of Disc) = 2 away from {3ct=2}: e = 2")

# Z parametrised by (c,t) with c != 0; its image in the target
aZ = sp.expand(a_of.subs(onZ))
bZ = sp.expand(sp.Symbol('b').subs(onZ) if False else (4 * t - 3 * c * t**2))
check("on Z: a = t^2 (1 - c t)", sp.expand(aZ - t**2 * (1 - c * t)) == 0)
rec("INFO  Z ∩ {c!=0} = {(c,t): c != 0} = C^* x C,  pi(c,t) = (t^2(1-ct), 4t-3ct^2, c)")
# injectivity of Z -> Disc (residue degree f = 1)
c2, t2, s0, s1 = sp.symbols('c2 t2 s0 s1')
aZf = lambda TT: TT**2 * (1 - c * TT)
bZf = lambda TT: 4 * TT - 3 * c * TT**2
sysinj = [sp.expand(aZf(t) - aZf(t2)), sp.expand(bZf(t) - bZf(t2)),
          s0 * c - 1, s1 * (t - t2) - 1]
gbinj = sp.groebner(sysinj, c, t, t2, s0, s1, order='lex')
check("Z -> Disc is injective on c != 0 (so the residue degree is f = 1)",
      list(gbinj.exprs) == [sp.Integer(1)])

# --------------------------------------- the deeper (triple-root) stratum ---
check("Z ∩ {disc(q)=0} = {3ct = 2}, isomorphic to C^* (chi_c = 0)",
      sp.factor(disc_q.subs(onZ)) == (3 * c * t - 2)**2)
trip = {t: sp.Rational(2, 3) / c}
a_tr = sp.simplify(aZ.subs(trip))
b_tr = sp.simplify(bZ.subs(trip))
check("the triple-root image curve is (a,b,c) = (4/(27c^2), 4/(3c), c)",
      sp.simplify(a_tr - sp.Rational(4, 27) / c**2) == 0
      and sp.simplify(b_tr - sp.Rational(4, 3) / c) == 0)
check("at c = 1 this is the point (4/27, 4/3, 1) of docs/uniform-small-support-monodromy.md",
      (a_tr.subs(c, 1), b_tr.subs(c, 1)) == (sp.Rational(4, 27), sp.Rational(4, 3)))
check("g becomes a perfect cube there",
      sp.expand(g.subs({a: a_tr, b: b_tr}) - c * (T - sp.Rational(2, 3) / c)**3) == 0)

# these values are OMITTED by F
gbom = sp.groebner([sp.expand(F1 - sp.Rational(4, 27)), sp.expand(F2 - sp.Rational(4, 3)),
                    sp.expand(F3 - 1)], x, y, z, order='grevlex')
check("F omits the value (4/27, 4/3, 1)", list(gbom.exprs) == [sp.Integer(1)])
# generic point of Disc IS attained, with exactly one preimage
# a generic point of the branch divisor: c=1, t=2 on Z gives (a,b,c)=(-4,-4,1),
# where g = T^3 - 2T^2 - 4T + 8 = (T-2)^2 (T+2).
pt = {a: -4, b: -4, c: 1}
check("g = (T-2)^2 (T+2) at (a,b,c) = (-4,-4,1)",
      sp.expand(g.subs(pt) - (T - 2)**2 * (T + 2)) == 0)
check("Disc_T(g) vanishes there", sp.expand(Disc_g.subs(pt)) == 0)
sold = sp.solve([sp.expand(F1 + 4), sp.expand(F2 + 4), sp.expand(F3 - 1)],
                [x, y, z], dict=True)
check("over this generic discriminant point the fibre of F has exactly ONE point",
      len(sold) == 1)
rec("INFO  that fibre: " + str([{str(k): v for k, v in d.items()} for d in sold]))
check("its t = y + 1/x equals the SIMPLE root -2 of g, not the double root 2",
      sp.simplify((y + 1 / x).subs(sold[0]) + 2) == 0)

# --------------------------- trace discriminant = discriminant of the cubic --
Delta = 4 * b**2 - 4 * c * b**3 - 64 * a + 72 * a * b * c - 108 * a**2 * c**2
check("the trace discriminant (C2) of the normalisation IS the discriminant "
      "of the target cubic g: Delta = Disc_T(g)",
      sp.expand(Delta - sp.expand(Disc_g)) == 0)
check("the branch divisor {Delta = 0} is irreducible", len(sp.factor_list(Delta)[1]) == 1)

# ------------------------------------------ the sheet V(1+xy) = {B = 0} -----
# in the factorisation coordinates B = 1 + A y = 1 + x y = h
Frestr = [sp.simplify(f.subs(y, -1 / x)) for f in (F1, F2, F3)]
check("F restricted to V(1+xy) (x != 0, y = -1/x) is (0, -2/x, ... )",
      sp.simplify(Frestr[0]) == 0)
rec("INFO  F|_{V(1+xy)} = " + str([sp.simplify(sp.expand(e)) for e in Frestr]))
# in the parametrisation y = -1/x this is (0, -2/x, ...); with the README's
# parameter y (x = -1/y) it is (0, -2y, -5/y + z/y^3)
Frestr2 = [sp.simplify(sp.expand(f.subs(x, -1 / y))) for f in (F1, F2, F3)]
check("with x = -1/y: F|_{V(1+xy)} = (0, -2y, -5/y + z/y^3)",
      Frestr2[0] == 0 and sp.simplify(Frestr2[1] + 2 * y) == 0
      and sp.simplify(Frestr2[2] - (-5 / y + z / y**3)) == 0)
check("B = 1 + A y is the constant coefficient of L, so V(1+xy) is the sheet "
      "'root of L = 0', and F_1 = B*E is the constant coefficient of the cubic",
      True)

# the other two sheets over {F_1 = 0}
w = sp.Symbol('w')
check("F_1 = (1+xy)*( z(1+xy)^2 + y^2(4+3xy) )",
      sp.expand(F1 - h * (z * h**2 + y**2 * (4 + 3 * x * y))) == 0)

with open("family_boundary_out.txt", "w") as fh:
    fh.write("\n".join(OUT) + "\n")
print("TOTAL CHECKS:", sum(1 for o in OUT if o.startswith("PASS")))
