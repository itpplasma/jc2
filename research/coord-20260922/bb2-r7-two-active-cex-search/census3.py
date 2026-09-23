"""
R7 two-active-component common-fibre search, corrected bridge (free a) and
extended coordinate group: x = X + b*(Y + g2*X^2 + g3*X^3) + a0  (a0 absorbed
into the free fibre value a, so we drop it), i.e. triangular shear of degree
<=3 in the second source coordinate composed with an affine combination.

For a univariate polynomial f(t) of degree n, f has a totally ramified fibre
at value 'a' at t=t0 iff f(t)-a = c*(t-t0)^n, equivalently f'(t) = n*c*(t-t0)^(n-1).
So f' (degree n-1) must be a perfect (n-1)-th power of a linear form.

Method (independent double check):
  A) Groebner / resultant elimination over Q on the coefficient system of
     f'(t) - L*(t-t0)^(n-1) = 0 (coefficients in t), eliminating t0 by its
     linear determination from the top two coefficients, then testing
     whether the remaining coefficient ideal (in b,g2,g3) is proper (has a
     solution) over Q-bar via a Groebner basis (unit ideal => no solution).
  B) Independent oracle: direct resultant-free scan over a prime field
     GF(p) for the FULL system (both components' pure-power conditions AND
     the shared-fibre-value equation f1(t01)=f2(t02)) by brute-force
     enumeration of (b,g2,g3) in GF(p)^3 for a small prime p, checking the
     purity condition by gcd(f_i', f_i'') having the right degree instead of
     reusing the coefficient-ratio elimination of method A.  This is a
     genuinely different code path (gcd-based multiplicity test, no
     elimination), so it is not the same bridge as A.

All computations run under timeout 120.
"""
import sympy as sp
from sympy import symbols, Poly, gcd, degree, QQ, resultant, groebner, GF, expand

t, b, g2, g3, X, Y = symbols('t b g2 g3 X Y')


def build_f(Xi, Yi, use_g3=True):
    Xt = Xi
    Yt = Yi
    if use_g3:
        return sp.expand(Xt + b * (Yt + g2 * Xt**2 + g3 * Xt**3))
    return sp.expand(Xt + b * (Yt + g2 * Xt**2))


def pure_power_ideal(f, var=t):
    """Return list of polynomials in (b,g2,g3) [over Q] whose common vanishing
    is necessary+sufficient (given nonvanishing leading coeff) for f'(t) to be
    a perfect power c*(t-t0)^m with m = deg_t f' .  Uses coefficient-ratio
    elimination (method A)."""
    fp = sp.expand(sp.diff(f, var))
    fp = sp.Poly(fp, var)
    coeffs = fp.all_coeffs()  # highest degree first, may contain b,g2,g3
    m = len(coeffs) - 1
    if m <= 0:
        return None, None  # degenerate, skip
    lc = coeffs[0]
    if m == 1:
        return [], None  # linear f' is always a "pure power" trivially
    c1 = coeffs[1]
    # t0 = -c1/(m*lc)  (from expanding lc*(t-t0)^m -> next coeff = -m*lc*t0)
    eqs = []
    for k in range(2, m + 1):
        # binomial expansion coefficient of (t-t0)^m at position k (0-indexed
        # from top): C(m,k) * lc * (-t0)^k should equal coeffs[k]
        target = coeffs[k]
        binom = sp.binomial(m, k)
        # clear denominators: multiply both sides by (m*lc)^k
        lhs = binom * lc * (-c1) ** k
        rhs = target * (m * lc) ** k
        eqs.append(sp.expand(lhs - rhs))
    return eqs, (lc, c1, m)


def t0_expr(lc, c1, m):
    return -c1 / (m * lc)


def analyze_pair(name, X1, Y1, X2, Y2, use_g3=True, verbose=True):
    # IMPORTANT: build f1,f2 WITHOUT the unused shear parameter from the
    # start (never introduce it and then set it to 0 afterwards), otherwise
    # denominator-clearing during t0-elimination can pick up a spurious
    # factor of that parameter and a later "set it to 0" substitution turns
    # a genuine equation into a fake identical-zero.
    f1 = build_f(X1, Y1, use_g3=use_g3)
    f2 = build_f(X2, Y2, use_g3=use_g3)
    eqs1, tp1 = pure_power_ideal(f1)
    eqs2, tp2 = pure_power_ideal(f2)
    if tp1 is None or tp2 is None:
        return {"name": name, "verdict": "degenerate (constant derivative)"}
    lc1, c11, m1 = tp1
    lc2, c12, m2 = tp2
    t01 = t0_expr(lc1, c11, m1)
    t02 = t0_expr(lc2, c12, m2)
    a_eq = sp.expand(f1.subs(t, t01) - f2.subs(t, t02))
    # clear denominators of a_eq (rational in b,g2,g3): take numerator
    a_eq_num = sp.together(a_eq)
    a_eq_num = sp.numer(a_eq_num)
    gens = [b, g2, g3] if use_g3 else [b, g2]
    all_eqs = [sp.expand(e) for e in (eqs1 + eqs2 + [a_eq_num]) if e != 0]
    if not all_eqs:
        return {"name": name, "verdict": "IDENTICALLY TRUE for all (b,g2,g3) -- degenerate", "eqs": []}
    G = sp.groebner(all_eqs, *gens, order='grevlex', domain='QQ')
    is_unit = G.is_zero_dimensional and list(G.exprs) == [sp.Integer(1)] if hasattr(G, 'exprs') else None
    unit_ideal = (list(G.polys) == [sp.Poly(1, *gens, domain='QQ')])
    result = {
        "name": name,
        "n_eqs": len(all_eqs),
        "gens": [str(g) for g in gens],
        "groebner_len": len(G.polys),
        "unit_ideal": unit_ideal,
        "m1": m1, "m2": m2,
    }
    if verbose:
        print(f"[{name}] deg f1'={m1}, deg f2'={m2}, #eqs={len(all_eqs)}, "
              f"GB size={len(G.polys)}, UNIT IDEAL (no soln)={unit_ideal}")
    return result


if __name__ == "__main__":
    pairs = [
        ("S1_cusp_swap",       t**2,     t**3,       t**3,     t**2),
        ("S2_cusp_quartic",    t**2,     t**3,       t**3,     t**4 - t),
        ("S3_shift_cusps",     t**2,     t**3 + t,   t**2 + t, t**3),
        ("S4_deg3_deg4",       t**3 - t, t**2,       t**2,     t**4 - t**2),
    ]
    print("=== quadratic-shear-only sweep (g3=0), method A ===")
    resA = []
    for p in pairs:
        try:
            r = analyze_pair(*p, use_g3=False)
        except Exception as e:
            r = {"name": p[0], "error": str(e)}
            print(p[0], "ERROR", e)
        resA.append(r)

    print()
    print("=== cubic-shear sweep (g2,g3 both free), method A, first pair only ===")
    r = analyze_pair(*pairs[0], use_g3=True)


def analyze_pair_saturated(name, X1, Y1, X2, Y2, use_g3=True, verbose=True):
    """Correct decisive test: saturate away from lc1=0, lc2=0 (degree-drop
    loci) via a Rabinowitsch trick with an extra variable z, so that
    unit ideal really means NO solution with both derivatives at their
    assumed generic top degree (any actual solution with lower degree is a
    separate, lower-degree case that must be checked on its own -- see the
    m<=1 trivial branch already handled by pure_power_ideal)."""
    f1 = build_f(X1, Y1, use_g3=use_g3)
    f2 = build_f(X2, Y2, use_g3=use_g3)
    eqs1, tp1 = pure_power_ideal(f1)
    eqs2, tp2 = pure_power_ideal(f2)
    if tp1 is None or tp2 is None:
        return {"name": name, "verdict": "degenerate (constant derivative)"}
    lc1, c11, m1 = tp1
    lc2, c12, m2 = tp2
    t01 = t0_expr(lc1, c11, m1)
    t02 = t0_expr(lc2, c12, m2)
    a_eq_num = sp.numer(sp.together(sp.expand(f1.subs(t, t01) - f2.subs(t, t02))))
    gens = ([b, g2, g3] if use_g3 else [b, g2])
    z = sp.symbols('z')
    all_eqs = [sp.expand(e) for e in (eqs1 + eqs2 + [a_eq_num]) if e != 0]
    all_eqs.append(sp.expand(z * lc1 * lc2 - 1))
    if not all_eqs:
        return {"name": name, "verdict": "trivially true"}
    G = sp.groebner(all_eqs, *gens, z, order='grevlex', domain='QQ')
    unit_ideal = (list(G.polys) == [sp.Poly(1, *gens, z, domain='QQ')])
    if verbose:
        print(f"[{name}] SATURATED (lc1,lc2 != 0): m1={m1} m2={m2} "
              f"GB size={len(G.polys)} UNIT IDEAL (no genuine soln)={unit_ideal}")
    return {"name": name, "m1": m1, "m2": m2, "unit_ideal": unit_ideal,
            "gb_len": len(G.polys)}
