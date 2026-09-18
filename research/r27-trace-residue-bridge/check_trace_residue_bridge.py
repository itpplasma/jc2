#!/usr/bin/env python3
"""R27-A step 1: exact check of the trace-residue identity on four controls.

Identity (packet 00). For a dominant polynomial map F=(P,Q), f in C[x,y],
generic c and d, on the compactified normalized fibre P=c:

    Tr(f)(c,d) := sum_{F(p)=(c,d)} f(p)
               = - sum_{punctures gamma} Res_gamma( f dQ/(Q-d) ).

Independent oracle (left side): a lex Groebner shape basis of (P-c, Q-d)
over Q(c,d), giving R(x) and y=S(x); Tr(f) is the trace of multiplication
by f(x,S(x)) on Q(c,d)[x]/(R), computed from Newton power sums.

Residue side (right side): each control fibre is given with an explicit
rational parametrization t -> (x(t),y(t)) whose punctures are t=0 (when the
parametrization lives on C*) and t=inf. The residues are Laurent
coefficients of f(t) Q'(t) dt/(Q(t)-d) in the local parameter. The two
sides never share code.

Predictions stated before running (packet 00, section 3):
  P1  all four controls: LHS - RHS == 0 for f in {x, y, x^2, x*y}.
  P2  automorphism controls: RHS has no pole in d; Tr(f) in C[c,d].
  P3  P=xy, Q=x: exactly one escaping branch (t->0, b=0), Tr(y)=c/d.
  P4  P=x+x^2 y, Q=y: escaping branch t->inf with b=0, Tr(x)=-1/d,
      polynomial part from the t->0 branch with e=2.
"""
import sys
import sympy as sp

x, y, c, d, t, tau = sp.symbols("x y c d t tau")


def trace_oracle(P, Q, f):
    """Tr(f)(c,d) from a lex shape basis over Q(c,d). Independent of any
    parametrization."""
    G = sp.groebner([P - c, Q - d], y, x, order="lex", domain=sp.QQ.frac_field(c, d))
    polys = list(G.exprs)
    R = [g for g in polys if not g.has(y)]
    assert len(R) == 1, polys
    R = sp.Poly(R[0], x)
    lin = [g for g in polys if g.has(y)]
    assert len(lin) == 1, polys
    lin = sp.Poly(lin[0], y)
    assert lin.degree() == 1, "not in shape position"
    a1, a0 = lin.all_coeffs()
    S = sp.cancel(-a0 / a1)
    mu = R.degree()
    fx = sp.Poly(sp.together(f.subs(y, S)).as_numer_denom()[0], x)
    den = sp.together(f.subs(y, S)).as_numer_denom()[1]
    assert not den.has(x), "denominator must be a constant in x"
    fx = sp.Poly(sp.rem(fx, R), x)
    # Newton power sums p_k = sum x_i^k of the roots of monic R.
    Rm = R.monic()
    e = Rm.all_coeffs()[1:]  # e_1..e_mu with signs: x^mu + e[0] x^(mu-1) + ...
    p = [sp.Integer(mu)]
    for k in range(1, mu):
        s = -k * e[k - 1]
        for i in range(1, k):
            s -= e[i - 1] * p[k - i]
        p.append(sp.cancel(s))
    coeffs = fx.all_coeffs()[::-1]  # coeff of x^j
    tr = sum(coeffs[j] * p[j] for j in range(len(coeffs))) / den
    return sp.cancel(tr), mu


def residue_at_zero(expr, var, order=12):
    ser = sp.series(expr, var, 0, order).removeO()
    return sp.cancel(ser.coeff(var, -1))


def residue_side(param, punctures, Q, f, order=12):
    """-(sum of residues of f dQ/(Q-d)) over the listed punctures.
    Returns (total, {puncture: contribution})."""
    xt, yt = param
    Qt = sp.cancel(Q.subs({x: xt, y: yt}))
    ft = sp.cancel(f.subs({x: xt, y: yt}))
    omega = sp.cancel(ft * sp.diff(Qt, t) / (Qt - d))  # coefficient of dt
    parts = {}
    for pt in punctures:
        if pt == 0:
            parts[pt] = residue_at_zero(omega, t, order)
        else:  # t = 1/tau, dt = -dtau/tau^2
            w = sp.cancel(omega.subs(t, 1 / tau) * (-1) / tau**2)
            parts[pt] = residue_at_zero(w, tau, order)
    total = sp.cancel(-sum(parts.values()))
    return total, parts


CONTROLS = {
    "shear automorphism P=x+y^3, Q=y": dict(
        P=x + y**3, Q=y, param=(c - t**3, t), punctures=[sp.oo]),
    "two-shear automorphism P=x+y^2, Q=y+P^2": dict(
        P=x + y**2, Q=y + (x + y**2) ** 2, param=(c - t**2, t), punctures=[sp.oo]),
    "non-Keller P=xy, Q=x (mu=1, escape at t->0)": dict(
        P=x * y, Q=x, param=(t, c / t), punctures=[0, sp.oo]),
    "non-Keller P=x+x^2y, Q=y (mu=2, escape at t->inf)": dict(
        P=x + x**2 * y, Q=y, param=(t, (c - t) / t**2), punctures=[0, sp.oo]),
}

FUNCS = {"x": x, "y": y, "x^2": x**2, "x*y": x * y}


def main():
    fails = 0
    checks = 0
    for name, ctl in CONTROLS.items():
        print(f"== {name}")
        for fname, f in FUNCS.items():
            lhs, mu = trace_oracle(ctl["P"], ctl["Q"], f)
            rhs, parts = residue_side(ctl["param"], ctl["punctures"], ctl["Q"], f)
            diff = sp.simplify(lhs - rhs)
            ok = diff == 0
            checks += 1
            fails += 0 if ok else 1
            pstr = ", ".join(f"{k}: {sp.factor(v)}" for k, v in parts.items())
            print(f"  f={fname:4s} mu={mu} Tr={sp.factor(lhs)}  residues[{pstr}]  {'PASS' if ok else 'FAIL diff='+str(diff)}")
    # Structural predictions P2-P4.
    lhs, _ = trace_oracle(x * y, x, y)
    assert sp.simplify(lhs - c / d) == 0, lhs
    lhs, _ = trace_oracle(x + x**2 * y, y, x)
    assert sp.simplify(lhs + 1 / d) == 0, lhs
    for name in list(CONTROLS)[:2]:
        for f in FUNCS.values():
            lhs, _ = trace_oracle(CONTROLS[name]["P"], CONTROLS[name]["Q"], f)
            assert sp.denom(sp.together(lhs)).is_constant(c, d), (name, lhs)
    print(f"{checks} identity checks, {fails} failures; predictions P2-P4 hold")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
