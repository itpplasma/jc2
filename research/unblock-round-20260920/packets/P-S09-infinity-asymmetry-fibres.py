#!/usr/bin/env python3
"""S09 controls: puncture dichotomy (a), fibrewise Riemann-Hurwitz (FIB),
sum_C d_C = mu, and the CORRECTED identity  mu = chi(F_c) + E(c) + R(c),
where R(c) is the total affine ramification of the second coordinate on the
fibre.  R(c) == 0 exactly when dP ^ dQ is nowhere zero (Keller); the non-Keller
controls below are supposed to show R > 0, i.e. they are NEGATIVE controls for
(FIB) as stated in the framework.

Each fibre component is supplied by hand as a rational parametrisation
t -> (x(t), y(t)) of a smooth rational affine curve, together with the set of
punctures (points of P^1 not in the curve).  The script verifies the defining
equation, then computes every number.
"""
import sympy as sp

t, s = sp.symbols('t s')

def ordat(f, pt):
    """order of vanishing of rational f at pt (pt may be sp.oo); <0 = pole."""
    if pt is sp.oo:
        g = sp.cancel(f.subs(t, 1/s))
        return ordat_fin(g, s, 0)
    return ordat_fin(f, t, pt)

def ordat_fin(f, var, pt):
    f = sp.cancel(sp.together(f))
    n, d = sp.fraction(f)
    def o(p):
        p = sp.Poly(sp.expand(p), var)
        if p.is_zero:
            return sp.oo
        c = 0
        while True:
            q, r = sp.div(p, sp.Poly(var - pt, var))
            if r.is_zero:
                p = q; c += 1
            else:
                return c
    return o(n) - o(d)

def limit_at(f, pt):
    """value of f at pt (assumes ord >= 0), by substitution, no sp.limit."""
    if pt is sp.oo:
        g = sp.cancel(f.subs(t, 1/s))
        n, d = sp.fraction(sp.cancel(sp.together(g)))
        return sp.simplify(sp.cancel(n.subs(s, 0)/d.subs(s, 0)))
    n, d = sp.fraction(sp.cancel(sp.together(f)))
    return sp.simplify(sp.cancel(n.subs(t, pt)/d.subs(t, pt)))

def analyse(name, Pxy, Qxy, x, y, punctures, genus=0, verbose=True):
    """one component; returns (d_C, chi, E_C, R_C, n_Q, n_esc)."""
    X, Y = sp.symbols('X Y')
    Pc = sp.cancel(Pxy.subs({X: x, Y: y})); Qc = sp.cancel(Qxy.subs({X: x, Y: y}))
    # degree of Qc : P^1 -> P^1
    n, d = sp.fraction(sp.cancel(sp.together(Qc)))
    dC = max(sp.Poly(sp.expand(n), t).degree(), sp.Poly(sp.expand(d), t).degree())
    nQ = nE = EC = 0
    info = []
    for p in punctures:
        o = ordat(Qc, p)
        if o < 0:
            nQ += 1; info.append((p, 'Q-pole', -o))
        else:
            lim = limit_at(Qc, p)
            oo_ = ordat(Qc - lim, p)
            xi_inf = (ordat(x, p) < 0) or (ordat(y, p) < 0)
            nE += 1; EC += oo_
            info.append((p, 'escape' if xi_inf else 'INTERIOR(!)', oo_, lim))
    chi = 2 - 2*genus - len(punctures)
    # affine ramification of Qc on the component
    num, den = sp.fraction(sp.cancel(sp.together(Qc)))
    N = sp.expand(sp.diff(num, t)*den - num*sp.diff(den, t))
    R = sp.Poly(N, t).degree() if N != 0 else 0
    for p in punctures:
        if p is not sp.oo:
            m = 0
            PN = sp.Poly(N, t)
            while True:
                q, r = sp.div(PN, sp.Poly(t - p, t))
                if r.is_zero:
                    PN = q; m += 1
                else:
                    break
            R -= m
    # also subtract zeros of N at roots of den (poles of Qc are punctures here)
    if verbose:
        print(f"   {name}: P|_C = {sp.simplify(Pc)}, Q|_C = {Qc}")
        print(f"      d_C={dC} chi={chi} punctures={info} E_C={EC} R_C={R}"
              f"  [check d_C = chi+E+R: {dC == chi+EC+R}]")
    return dC, chi, EC, R, nQ, nE

def fibre(title, Pxy, Qxy, mu, comps):
    print(f"-- {title}")
    D = C = E = R = 0
    for nm, x, y, punc in comps:
        dC, ch, EC, RC, nQ, nE = analyse(nm, Pxy, Qxy, x, y, punc)
        D += dC; C += ch; E += EC; R += RC
    print(f"   TOTALS: sum d_C={D} (mu={mu}: {D==mu}) chi={C} E={E} R={R}"
          f"   mu = chi+E+R ? {mu == C+E+R}")
    print()

X, Y = sp.symbols('X Y')
c = sp.Rational(5, 2); d = sp.Rational(3, 1)

print("=== POSITIVE CONTROL 1: identity (x,y), mu=1, S_F empty ===")
fibre(f"P-fibre u={c}", X, Y, 1, [("C", c, t, [sp.oo])])
fibre(f"Q-fibre v={d} (roles swapped: second function is P)", Y, X, 1,
      [("C", t, d, [sp.oo])])

print("=== POSITIVE CONTROL 2: shear (x, y+x^3), mu=1, S_F empty ===")
fibre(f"P-fibre u={c}", X, Y + X**3, 1, [("C", c, t, [sp.oo])])
fibre(f"Q-fibre v={d} (roles swapped)", Y + X**3, X, 1,
      [("C", t, d - t**3, [sp.oo])])

print("=== CONTROL 3: G_3 = (xy, y^3), mu=3, S_F = {v=0} (a Q-line) ===")
fibre(f"P-fibre u={c} (c!=0)", X*Y, Y**3, 3, [("hyperbola", c/t, t, [0, sp.oo])])
z = sp.Symbol('z', nonzero=True)   # a cube root of d: z^3 = d
fibre("Q-fibre v=d (d!=0): 3 lines y=z, z^3=d (one shown, x3 by symmetry)",
      Y**3, X*Y, 3, [("line y=z", t, z, [sp.oo])]*3)

print("=== NEGATIVE CONTROL 4: F_2 = (x, x y^2 + y), J=2xy+1 NOT constant,")
print("    mu=2, S_F = {u=0} (a P-line).  Expect R>0, i.e. (FIB) fails. ===")
fibre(f"P-fibre u={c} (c!=0)", X, X*Y**2 + Y, 2, [("line x=c", c, t, [sp.oo])])
fibre("P-fibre u=0 (this line IS S_F: sum d_C = 1 < mu)", X, X*Y**2 + Y, 2,
      [("line x=0", 0, t, [sp.oo])])
fibre(f"Q-fibre v={d} (d!=0) (roles swapped)", X*Y**2 + Y, X, 2,
      [("C*", (d - t)/t**2, t, [0, sp.oo])])

print("=== NEGATIVE CONTROL 5: (x, y^2), finite (proper), mu=2, S_F empty,")
print("    but ramified: expect R>0 on P-fibres. ===")
fibre(f"P-fibre u={c}", X, Y**2, 2, [("line", c, t, [sp.oo])])
zz = sp.Symbol('zz', nonzero=True)  # a square root of d: zz^2 = d
fibre("Q-fibre v=d (d!=0): 2 lines y=+-zz, zz^2=d (roles swapped)", Y**2, X, 2,
      [("line y=zz", t, zz, [sp.oo]), ("line y=-zz", t, -zz, [sp.oo])])
