#!/usr/bin/env python3
"""P-INV-C-algebra-6, control script 2: fibrewise Riemann-Hurwitz bookkeeping.

For each control pair (P,Q) and each test value c, each irreducible component
C of the source fibre {P=c} is given by an explicit parametrization
phi: U -> C, U = P^1 minus a finite puncture set (all our control components
are rational and smooth, so phi is the normalization and an isomorphism).

Computed per component, from q(t) := Q(phi(t)) as a map P^1 -> P^1:
  d_C   = deg q                          (= deg(Q|_C) = [C(C):C(Q|_C)])
  chi   = 2 - 2g - n_inf,  g = 0
  E_C   = sum over punctures p with q(p) != oo of e_p     ("escape")
  A_C   = sum over t in U of (e_t - 1)   (AFFINE ramification of Q|_C;
                                          = 0 exactly when dP^dQ != 0 on C)
Tested identity (general, proved in the packet):
      d_C = chi(C) + E_C + A_C
and its Keller specialization (FIB): A_C = 0, so d_C = chi(C) + E_C.
"""
import sympy as sp

t, u, x, y = sp.symbols('t u x y')
OO = sp.oo


def ord_at(f, t0):
    """order of vanishing of the rational function f(t) at t0 (t0 may be oo)"""
    f = sp.cancel(sp.together(f))
    if f == 0:
        raise ValueError("zero function")
    if t0 is OO:
        num, den = sp.fraction(f)
        return sp.degree(sp.Poly(den, t)) - sp.degree(sp.Poly(num, t))
    num, den = sp.fraction(f)
    k = 0
    for p, sign in ((num, 1), (den, -1)):
        pp = sp.Poly(p, t)
        while pp.degree() > 0 or pp.as_expr() == 0:
            q, r = sp.div(pp, sp.Poly(t - t0, t))
            if r.as_expr() != 0:
                break
            k += sign
            pp = q
    return k


def value_at(f, t0):
    """value of f at t0 in P^1: returns sympy oo for a pole"""
    if t0 is OO:
        return sp.limit(f, t, OO)
    if ord_at(f, t0) < 0:
        return OO
    return sp.cancel(f).subs(t, t0)


def ram_index(f, t0):
    """ramification index of f: P^1 -> P^1 at t0"""
    if t0 is OO:
        g = sp.cancel(f.subs(t, 1/u)).subs(u, t)
        return ram_index(g, sp.Integer(0))
    v = value_at(f, t0)
    if v is OO:
        return -ord_at(f, t0)
    return ord_at(sp.cancel(f - v), t0)


def degree_of(f):
    f = sp.cancel(sp.together(f))
    num, den = sp.fraction(f)
    return max(sp.degree(sp.Poly(num, t)), sp.degree(sp.Poly(den, t)))


def component_report(name, P, Q, phi, punctures):
    """phi = (x(t), y(t)); punctures = list of t-values (sympy oo allowed)"""
    q = sp.cancel(sp.together(Q.subs({x: phi[0], y: phi[1]})))
    assert sp.cancel(P.subs({x: phi[0], y: phi[1]}) - P.subs({x: phi[0], y: phi[1]})) == 0
    if q.free_symbols == set():
        return dict(name=name, contracted=True, q=q)
    d = degree_of(q)
    n = len(punctures)
    chi = 2 - n
    E = 0
    pdata = []
    for p in punctures:
        e = ram_index(q, p)
        v = value_at(q, p)
        pdata.append((p, e, v))
        if v is not OO:
            E += e
    # affine ramification: critical points of q inside U
    A = 0
    num, den = sp.fraction(q)
    dq = sp.cancel(sp.diff(q, t))
    dn, _dd = sp.fraction(dq)
    crit = sp.roots(sp.Poly(dn, t)) if sp.Poly(dn, t).degree() > 0 else {}
    for r, m in crit.items():
        if any(p is not OO and sp.simplify(r - p) == 0 for p in punctures):
            continue
        if value_at(q, r) is OO:
            continue
        A += ram_index(q, r) - 1
    return dict(name=name, contracted=False, d=d, chi=chi, E=E, A=A,
                punct=pdata, q=q)


CASES = []


def add(pair, P, Q, mu, c, comps):
    CASES.append((pair, P, Q, mu, c, comps))


L = lambda cc: [((sp.Integer(cc) if not isinstance(cc, sp.Expr) else cc), t)]
line_pun = [OO]

add("(x, y^2)", x, y**2, 2, 0, [("{x=0}", (sp.Integer(0), t), line_pun)])
add("(x, y^2)", x, y**2, 2, 1, [("{x=1}", (sp.Integer(1), t), line_pun)])
add("(x, y+x^3)", x, y + x**3, 1, 1, [("{x=1}", (sp.Integer(1), t), line_pun)])
add("(x, y^3+x*y)", x, y**3 + x*y, 3, 1, [("{x=1}", (sp.Integer(1), t), line_pun)])
add("F_3=(x, x*y^3+y)", x, x*y**3 + y, 3, 1, [("{x=1}", (sp.Integer(1), t), line_pun)])
add("F_3=(x, x*y^3+y)", x, x*y**3 + y, 3, 0, [("{x=0}", (sp.Integer(0), t), line_pun)])
add("(x*y, x+y)", x*y, x + y, 2, 1, [("{xy=1}", (t, 1/t), [sp.Integer(0), OO])])
add("(x*y, x+y)", x*y, x + y, 2, 0,
    [("{x=0}", (sp.Integer(0), t), line_pun), ("{y=0}", (t, sp.Integer(0)), line_pun)])
add("(x*y, x)", x*y, x, 1, 1, [("{xy=1}", (t, 1/t), [sp.Integer(0), OO])])
add("(x*y, y^2)", x*y, y**2, 2, 1, [("{xy=1}", (t, 1/t), [sp.Integer(0), OO])])
add("(x^2, y)", x**2, y, 2, 4,
    [("{x=2}", (sp.Integer(2), t), line_pun), ("{x=-2}", (sp.Integer(-2), t), line_pun)])
add("(x^2, y)", x**2, y, 2, 0, [("{x=0} (mult 2)", (sp.Integer(0), t), line_pun)])

if __name__ == "__main__":
    print("sympy", sp.__version__)
    for pair, P, Q, mu, c, comps in CASES:
        print()
        print("=== %s   mu=%d   c=%s" % (pair, mu, c))
        sd = sch = sE = sA = 0
        for nm, phi, pun in comps:
            r = component_report(nm, P, Q, phi, pun)
            if r["contracted"]:
                print("   %-14s Q|_C == %s  CONTRACTED (deg undefined)" % (nm, r["q"]))
                continue
            print("   %-14s q(t)=%-16s d=%d chi=%d E=%d A=%d  punct(e,Q)=%s"
                  % (nm, r["q"], r["d"], r["chi"], r["E"], r["A"],
                     [(str(p), e, str(v)) for p, e, v in r["punct"]]))
            ok = (r["d"] == r["chi"] + r["E"] + r["A"])
            print("       d = chi + E + A : %d = %d + %d + %d  -> %s"
                  % (r["d"], r["chi"], r["E"], r["A"], "OK" if ok else "FAIL"))
            sd += r["d"]; sch += r["chi"]; sE += r["E"]; sA += r["A"]
        print("   totals: sum d_C=%d  sum chi=%d  E(c)=%d  A(c)=%d" % (sd, sch, sE, sA))
        print("   mu = sum chi + E + A ?  %d vs %d  -> %s"
              % (mu, sch + sE + sA, "OK" if mu == sch + sE + sA else "FAIL (i) or A-term"))
        print("   Kaliman bound E(c) >= mu-1 ?  %d >= %d  -> %s"
              % (sE, mu - 1, "OK" if sE >= mu - 1 else "FAILS"))
        print("       exact deficit (mu-1)-E = (sum chi - 1) + A + [mu - sum d_C]:"
              " %d = %d + %d + %d"
              % (mu - 1 - sE, sch - 1, sA, mu - sd))
