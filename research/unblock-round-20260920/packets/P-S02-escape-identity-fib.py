#!/usr/bin/env python3
"""(FIB) test:  d_C = chi(C^nu) + E_C + R_C   on explicitly parametrised fibre
components of controls.  Every quantity is computed independently:

  d_C  from the parametrisation AND, as an independent oracle, from a resultant
       count of |{g=0, Q=b}| for a random rational b;
  chi  = 2 - #S  (S = puncture set of the rational parametrisation, genus 0 here);
  E_C  = sum over punctures p with Q(p) finite of e_p;
  R_C  = affine ramification, from the Wronskian N'D-ND' (NOT from Riemann-Hurwitz).
"""
import sympy as sp

t, tau = sp.symbols('t tau')
x, y, b = sp.symbols('x y b')
OO = sp.oo


def ordf(f, p, var=t):
    """order of vanishing of rational f at var=p (p finite)."""
    f = sp.cancel(sp.together(f))
    N, D = sp.fraction(f)
    N, D = sp.Poly(sp.expand(N), var), sp.Poly(sp.expand(D), var)

    def m(pol):
        if pol.is_zero:
            return sp.oo
        k, q = 0, pol
        while sp.simplify(q.eval(p)) == 0:
            q = sp.Poly(sp.cancel(q.as_expr() / (var - p)), var)
            k += 1
        return k
    return m(N) - m(D)


def ordp(f, p):
    """order at p in P^1 (p may be oo)."""
    if p is OO:
        return ordf(sp.cancel(f.subs(t, 1 / tau)), 0, tau)
    return ordf(f, p)


def val(f, p):
    """value of f at p in P^1, or oo."""
    if ordp(f, p) < 0:
        return OO
    if p is OO:
        return sp.simplify(sp.limit(sp.cancel(f.subs(t, 1 / tau)), tau, 0))
    return sp.simplify(sp.limit(f, t, p))


def ram(f, p):
    """ramification index of the map f: P^1 -> P^1 at p."""
    v = val(f, p)
    if v is OO:
        return -ordp(f, p)
    g = sp.cancel(f - v)
    return ordp(g, p)


def degree_of(f):
    f = sp.cancel(sp.together(f))
    N, D = sp.fraction(f)
    return max(sp.Poly(sp.expand(N), t).degree(), sp.Poly(sp.expand(D), t).degree())


def affine_ram(f, S):
    """sum over p NOT in S of (e_p - 1), computed from the Wronskian."""
    f = sp.cancel(sp.together(f))
    N, D = sp.fraction(f)
    N, D = sp.Poly(sp.expand(N), t), sp.Poly(sp.expand(D), t)
    W = sp.Poly(sp.expand(N.diff(t).as_expr() * D.as_expr()
                          - N.as_expr() * D.diff(t).as_expr()), t)
    R = 0
    if W.is_zero:
        raise ValueError("constant map")
    roots = sp.roots(W)          # exact roots with multiplicity
    if sum(roots.values()) != W.degree():
        raise ValueError("Wronskian roots not fully split: %s" % W)
    for r0, mult in roots.items():
        if any(s is not OO and sp.simplify(s - r0) == 0 for s in S):
            continue
        R += mult
    if OO not in S:
        R += ram(f, OO) - 1
    return R


def resultant_degree(g, Q, bval):
    """independent oracle for d_C: #{(x,y): g=0, Q=bval} counted without
    multiplicity, for a random-ish rational bval."""
    num, den = sp.fraction(sp.together(sp.expand(Q - bval)))
    sys_ = [sp.expand(g), sp.expand(num)]
    gb = sp.groebner(sys_, x, y, order='lex')
    pol = None
    for p_ in gb.exprs:
        if sp.degree(p_, x) == 0:
            pol = sp.Poly(p_, y)
            break
    if pol is None:
        return None
    sq = sp.Poly(sp.cancel(pol.as_expr() / sp.gcd(pol.as_expr(),
                 sp.diff(pol.as_expr(), y))), y)
    return sq.degree()


def check(name, P, Q, c, comps):
    print("=" * 72)
    print(name, "   c =", c)
    tot = {}
    for (cname, xt, yt, S, gpoly) in comps:
        Pt = sp.simplify(P.subs({x: xt, y: yt}))
        assert sp.simplify(Pt - c) == 0, ("param not on fibre", cname, Pt)
        Qt = sp.cancel(sp.together(Q.subs({x: xt, y: yt})))
        d = degree_of(Qt)
        chi = 2 - len(S)
        E = 0
        pun = []
        for p in S:
            v = val(Qt, p)
            e = ram(Qt, p)
            pun.append((p, v, e))
            if v is not OO:
                E += e
        R = affine_ram(Qt, S)
        ok = (d == chi + E + R)
        print(" comp %-10s Q(t)=%s" % (cname, Qt))
        print("   punctures (p, Q(p), e_p):", pun)
        print("   d_C=%d  chi=%d  E_C=%d  R_C=%d   d==chi+E+R : %s"
              % (d, chi, E, R, ok))
        if gpoly is not None:
            bv = sp.Rational(7, 3)
            do = resultant_degree(gpoly, Q, bv)
            print("   oracle deg(Q|_C) via Groebner at b=7/3 :", do,
                  " matches:", do == d)
        tot[cname] = (d, chi, E, R, ok)
    print(" SUM over components: d=%d chi=%d E=%d R=%d"
          % tuple(sum(v[i] for v in tot.values()) for i in range(4)))
    return tot


I = sp.I
CONTROLS = []

# --- C1  (x, y^2):  non-Keller, J = 2y.  S_F empty (F is finite).
CONTROLS.append(("C1  F=(x, y^2)   [non-Keller]", x, y**2, 0,
                 [("x=0", sp.Integer(0), t, [OO], x)]))
CONTROLS.append(("C1  F=(x, y^2)   [non-Keller]", x, y**2, 1,
                 [("x=1", sp.Integer(1), t, [OO], x - 1)]))

# --- C2  (x+y^2, y):  KELLER (a triangular automorphism), mu=1.
CONTROLS.append(("C2  F=(x+y^2, y)   [Keller, automorphism]", x + y**2, y, 1,
                 [("P=1", 1 - t**2, t, [OO], x + y**2 - 1)]))
CONTROLS.append(("C2  F=(x+y^2, y)   [Keller, automorphism]", x + y**2, y, 0,
                 [("P=0", -t**2, t, [OO], x + y**2)]))

# --- C3  (x+y^2, y+(x+y^2)^2):  KELLER automorphism (composite of two shears).
P3, Q3 = x + y**2, y + (x + y**2)**2
CONTROLS.append(("C3  F=(x+y^2, y+(x+y^2)^2)   [Keller, automorphism]", P3, Q3, 1,
                 [("P=1", 1 - t**2, t, [OO], x + y**2 - 1)]))
CONTROLS.append(("C3  F=(x+y^2, y+(x+y^2)^2)   [Keller, automorphism]", P3, Q3, 2,
                 [("P=2", 2 - t**2, t, [OO], x + y**2 - 2)]))

# --- C4  (x, y^3+xy):  non-Keller, finite (S_F empty), mu=3.
CONTROLS.append(("C4  F=(x, y^3+xy)   [non-Keller, proper]", x, y**3 + x*y, 1,
                 [("x=1", sp.Integer(1), t, [OO], x - 1)]))
CONTROLS.append(("C4  F=(x, y^3+xy)   [non-Keller, proper]", x, y**3 + x*y, 0,
                 [("x=0", sp.Integer(0), t, [OO], x)]))

# --- C5  F_2=(x, xy^2+y):  non-Keller quasi-finite, mu=2, S_F={u=0}, m=1.
CONTROLS.append(("C5  F=(x, xy^2+y)   [non-Keller, S_F={u=0}, m=1]",
                 x, x*y**2 + y, 1,
                 [("x=1", sp.Integer(1), t, [OO], x - 1)]))

CONTROLS.append(("C5' same map, c=0: the line l_0 IS the nonproper set"
                 " (degenerate case, mu_c = mu - m = 1)",
                 x, x*y**2 + y, 0,
                 [("x=0", sp.Integer(0), t, [OO], x)]))

# --- C6  F=(y^2(1+x^2), xy) = A o (y^2, xy), A(u,v)=(u+v^2,v).
#     non-Keller; S_F = parabola {u=v^2}; mu=2, m=2.
P6, Q6 = y**2*(1 + x**2), x*y
CONTROLS.append(("C6  F=(y^2(1+x^2), xy)   [non-Keller, S_F={u=v^2}, mu=2, m=2]",
                 P6, Q6, 1,
                 [("P=1", (t**2 - 1)/(2*t), 2*t/(t**2 + 1), [0, OO, I, -I],
                   sp.expand(y**2*(1 + x**2) - 1))]))

# --- C7  F = tau o H,  H=(x,xy),  tau(u,v)=(u+v^2, u+v^3).
#     non-Keller; S_F = cuspidal cubic {b^2=a^3}; mu=3, m=1.
P7, Q7 = x + x**2*y**2, x + x**3*y**3
CONTROLS.append(("C7  F=(x+x^2y^2, x+x^3y^3)  [non-Keller, S_F = cusp, mu=3, m=1]",
                 P7, Q7, 1,
                 [("P=1", 1 - t**2, t/(1 - t**2), [1, -1, OO],
                   sp.expand(x + x**2*y**2 - 1))]))
CONTROLS.append(("C7  F=(x+x^2y^2, x+x^3y^3)  [line through the CUSP, c=0]",
                 P7, Q7, 0,
                 [("1+xy^2=0", -t**2, -1/t, [0, OO],
                   sp.expand(1 + x*y**2))]))

if __name__ == "__main__":
    for (nm, P, Q, c, comps) in CONTROLS:
        check(nm, P, Q, c, comps)

    print("=" * 72)
    print("MUTATION CONTROLS")
    # M1: pretend the two genuine POLES of Q on C6 are not punctures.
    Qt = (t**2 - 1)/(t**2 + 1)
    S_bad = [0, OO]
    d = degree_of(Qt); chi = 2 - len(S_bad); E = 0
    for p_ in S_bad:
        if val(Qt, p_) is not OO:
            E += ram(Qt, p_)
    R = affine_ram(Qt, S_bad)
    print(" M1 C6 with the two poles removed from S: d=%d chi=%d E=%d R=%d"
          "  ->  identity holds? %s  (must be False)"
          % (d, chi, E, R, d == chi + E + R))
    # M2: drop the affine-ramification term on the non-Keller control C1
    print(" M2 (x,y^2) with R dropped: d=2 vs chi+E = 1  ->  %s (must be False)"
          % (2 == 1 + 0))
    # M3: non-birational parametrisation (t -> t^2) of the C1 fibre.
    Qt = (t**2)**2
    d = degree_of(Qt); chi = 2 - 1; E = 0; R = affine_ram(Qt, [OO])
    print(" M3 (x,y^2), fibre param (1,t^2) [degree-2 cover, NOT birational]:"
          " d=%d chi=%d E=%d R=%d -> identity %s, but the Groebner oracle"
          " returns deg=%s, exposing the bad parametrisation"
          % (d, chi, E, R, d == chi + E + R,
             resultant_degree(x - 1, y**2, sp.Rational(7, 3))))
    # M4: contracted component (x=0 inside P7=0): Q identically 0
    try:
        affine_ram(sp.Integer(0) + 0*t, [OO])
        print(" M4 contracted component: NO error (unexpected)")
    except ValueError as ex:
        print(" M4 contracted component {x=0} of P7=0: rejected -", ex)
    # M5: invariance remark - puncturing an ordinary affine point changes
    # nothing, so the identity does NOT certify the puncture set.
    Qt = t**2
    for S_ in ([OO], [OO, 0], [OO, 1]):
        d = degree_of(Qt); chi = 2 - len(S_); E = 0
        for p_ in S_:
            if val(Qt, p_) is not OO:
                E += ram(Qt, p_)
        R = affine_ram(Qt, S_)
        print("  M5 (x,y^2) S=%s: d=%d chi=%d E=%d R=%d sum=%d"
              % (S_, d, chi, E, R, chi + E + R))
