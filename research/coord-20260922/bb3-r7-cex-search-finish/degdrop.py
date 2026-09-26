"""
Part (a): degree-drop loci b=0 and g2=0, decided as their own lower-degree
systems (not read off the g2/g3-generic saturated ideal, which discards them).
Reuses census3.pure_power_ideal / t0_expr for the algebra, called with the
ACTUAL reduced polynomial (parameter literally absent), never a substituted
generic-case expression.
"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "bb2-r7-two-active-cex-search"))
import sympy as sp
from census3 import t, b, g2, g3, pure_power_ideal, t0_expr

pairs = [
    ("S1_cusp_swap",       t**2,     t**3,       t**3,     t**2),
    ("S2_cusp_quartic",    t**2,     t**3,       t**3,     t**4 - t),
    ("S3_shift_cusps",     t**2,     t**3 + t,   t**2 + t, t**3),
    ("S4_deg3_deg4",       t**3 - t, t**2,       t**2,     t**4 - t**2),
]

def check_literal(name, f1, f2, label):
    """f1,f2 have NO free parameters (b=0 case) or ONE free parameter b
    (g2=g3=0 case): decide directly, no saturation needed since the pure
    power condition + matching fibre value is a closed condition in the
    remaining generators (or none)."""
    eqs1, tp1 = pure_power_ideal(f1)
    eqs2, tp2 = pure_power_ideal(f2)
    # pure_power_ideal returns tp=None both for m<=0 (truly constant
    # derivative, degenerate) AND for m==1 (linear derivative: ALWAYS a
    # trivial pure 1st power, not degenerate). Disambiguate directly.
    def resolve(f, tp, eqs):
        if tp is not None:
            return tp, eqs
        fp = sp.Poly(sp.expand(sp.diff(f, t)), t)
        cf = fp.all_coeffs()
        m = len(cf) - 1
        if m == 1:
            return (cf[0], cf[1], 1), []
        return None, eqs  # truly constant derivative, genuinely degenerate
    tp1, eqs1 = resolve(f1, tp1, eqs1)
    tp2, eqs2 = resolve(f2, tp2, eqs2)
    if tp1 is None or tp2 is None:
        print(f"[{name}/{label}] degenerate (constant derivative) tp1={tp1} tp2={tp2}")
        return
    lc1, c11, m1 = tp1
    lc2, c12, m2 = tp2
    # free SYSTEM parameters only (b,g2,g3,...), never the curve variable t:
    # t is eliminated via t0 below, not a generator of the ideal.
    consts = [lc1, c11, lc2, c12]
    free = sorted(set().union(*[sp.sympify(c).free_symbols for c in consts]) - {t}, key=str)
    if not free:
        # fully numeric: eqs1,eqs2 must all vanish identically (m<=1 trivial
        # cases return [] already); check numerically
        ok = all(sp.simplify(e) == 0 for e in eqs1) and all(sp.simplify(e) == 0 for e in eqs2)
        if not ok:
            print(f"[{name}/{label}] NOT pure power at all (numeric): eqs1={eqs1} eqs2={eqs2}")
            return
        t01 = t0_expr(lc1, c11, m1)
        t02 = t0_expr(lc2, c12, m2)
        a1 = sp.simplify(f1.subs(t, t01))
        a2 = sp.simplify(f2.subs(t, t02))
        same = sp.simplify(a1 - a2) == 0
        print(f"[{name}/{label}] fully numeric: m1={m1} m2={m2} a1={a1} a2={a2} "
              f"COMMON FIBRE={same}")
        return
    # one or more free params: build ideal and Groebner (no saturation needed,
    # lc1,lc2 here are either constants or genuinely nonzero on this locus by
    # construction, e.g. b itself for the g2=0,b!=0 branch is handled
    # separately below with an explicit b!=0 saturation)
    t01 = t0_expr(lc1, c11, m1)
    t02 = t0_expr(lc2, c12, m2)
    a_eq = sp.numer(sp.together(sp.expand(f1.subs(t, t01) - f2.subs(t, t02))))
    allq = [sp.expand(e) for e in (eqs1 + eqs2 + [a_eq]) if e != 0]
    if not allq:
        print(f"[{name}/{label}] IDENTICALLY common fibre for all params (m1={m1},m2={m2})")
        return
    G = sp.groebner(allq, *free, order='grevlex', domain='QQ')
    unit = (list(G.polys) == [sp.Poly(1, *free, domain='QQ')])
    print(f"[{name}/{label}] params={free} m1={m1} m2={m2} GBsize={len(G.polys)} "
          f"UNIT IDEAL (no soln)={unit}")

print("=== b=0 locus: x=X (identity in y), f_i = X_i(t) literally, no params ===")
for name, X1, Y1, X2, Y2 in pairs:
    check_literal(name, sp.expand(X1), sp.expand(X2), "b=0")

print()
print("=== g2=0 (=g3=0) locus, b free, b!=0 forced by saturation: f_i = X_i + b*Y_i ===")
z = sp.symbols('z')
for name, X1, Y1, X2, Y2 in pairs:
    f1 = sp.expand(X1 + b * Y1)
    f2 = sp.expand(X2 + b * Y2)
    eqs1, tp1 = pure_power_ideal(f1)
    eqs2, tp2 = pure_power_ideal(f2)
    if tp1 is None or tp2 is None:
        print(f"[{name}/g2=0] degenerate")
        continue
    lc1, c11, m1 = tp1
    lc2, c12, m2 = tp2
    t01 = t0_expr(lc1, c11, m1)
    t02 = t0_expr(lc2, c12, m2)
    a_eq = sp.numer(sp.together(sp.expand(f1.subs(t, t01) - f2.subs(t, t02))))
    allq = [sp.expand(e) for e in (eqs1 + eqs2 + [a_eq]) if e != 0]
    allq.append(sp.expand(z * b - 1))  # saturate away b=0 (already covered above)
    if not allq:
        print(f"[{name}/g2=0] IDENTICALLY true for all b!=0")
        continue
    G = sp.groebner(allq, b, z, order='grevlex', domain='QQ')
    unit = (list(G.polys) == [sp.Poly(1, b, z, domain='QQ')])
    print(f"[{name}/g2=0,b!=0] m1={m1} m2={m2} GBsize={len(G.polys)} UNIT IDEAL (no soln)={unit}")
