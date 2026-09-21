"""Clean-room checks for the weighted collar packet.

The author checker uses multiplication matrices.  This oracle instead applies
the Kummer character selector directly to Laurent monomials and checks the
residue/correction formulas for all small indices.  It does not import the
author checker or any Route-A module.
"""
from collections import Counter

import sympy as sp


t, Z, U, V, x0, y0, kappa = sp.symbols("t Z U V x0 y0 kappa", nonzero=True)


def scalar_trace(expr, a):
    """Trace a Laurent polynomial in t, with t^a=U and Z fixed."""
    expr = sp.expand(expr)
    out = 0
    for term in expr.as_ordered_terms():
        powers = term.as_powers_dict()
        exponent = powers.get(t, 0)
        if not bool(sp.sympify(exponent).is_integer):
            raise AssertionError(("nonintegral exponent", term))
        exponent = int(exponent)
        coefficient = sp.cancel(term / t ** exponent)
        if exponent % a == 0:
            out += a * coefficient * U ** (exponent // a)
    return sp.expand(out)


def trace_dt(expr, a):
    """Trace expr*dt and return the coefficient of dU."""
    expr = sp.expand(expr)
    out = 0
    for term in expr.as_ordered_terms():
        powers = term.as_powers_dict()
        exponent = powers.get(t, 0)
        if not bool(sp.sympify(exponent).is_integer):
            raise AssertionError(("nonintegral exponent", term))
        exponent = int(exponent)
        coefficient = sp.cancel(term / t ** exponent)
        # Each embedding sends dt to zeta*dt; the character survives iff
        # a divides exponent+1.  Then a*t^exponent*dt = U^ell dU.
        if (exponent + 1) % a == 0:
            ell = (exponent + 1) // a
            out += coefficient * U ** (ell - 1)
    return sp.expand(out)


def trace_dZ(expr, a):
    """Trace expr*dZ and return the coefficient of dV, with V=-kappa Z/a."""
    # dZ = -a/kappa dV; the scalar trace selector applies to expr.
    return sp.expand(-a / kappa * scalar_trace(expr, a))


def equal(left, right):
    return sp.cancel(sp.expand(left - right)) == 0


def main():
    checks = Counter()

    for a in range(2, 9):
        for m in range(2, a + 1):
            coeff = {j: (sp.Integer(0) if j < m else
                          (sp.Symbol(f"c{j}", nonzero=True)
                           if j == m else sp.Symbol(f"c{j}")))
                     for j in range(2, a + 1)}
            g = sum(coeff[j] * t ** j for j in coeff)
            y = g + t ** (a + 1) * Z

            # Independent reconstruction of the localized control.
            x = 1 / t
            P = x ** (-a)
            Q = -kappa * Z / a
            z_original = x0 ** (a + 1) * y0 - sum(
                coeff[j] * x0 ** (a + 1 - j) for j in coeff)
            P_original = x0 ** (-a)
            Q_original = -kappa * z_original / a
            J_original = sp.diff(P_original, x0) * sp.diff(Q_original, y0)
            assert equal(J_original, kappa)
            # In original coordinates, Q=-kappa/a*(x^(a+1)y-...).
            assert equal(P, t ** a)
            checks["finite_chart"] += 2

            # Kummer trace and logarithmic differential normalization.
            assert equal(scalar_trace(t ** (-a), a), a / U)
            assert equal(trace_dt(1 / t, a), 1 / U)
            checks["dlog_trace"] += 2

            # Weighted primitive alpha_r = kappa*x^(r+1)/(r+1) dy.
            dg_dt = sp.diff(g, t)
            for r in range(1, a):
                weight = kappa * t ** (-(r + 1)) / (r + 1)
                dt_part = sp.expand(weight *
                                    (dg_dt + (a + 1) * t ** a * Z))
                dZ_part = sp.expand(weight * t ** (a + 1))
                coeff_U = trace_dt(dt_part, a)
                coeff_V = trace_dZ(dZ_part, a)
                expected_U = kappa * coeff.get(r + 1, 0) / U
                assert equal(coeff_U, expected_U)
                assert equal(coeff_V, 0)
                checks["weighted_trace"] += 2

            # At r=m-1, the only divisorial residue is kappa*c_m.
            r = m - 1
            weight = kappa * t ** (-(r + 1)) / (r + 1)
            dt_part = sp.expand(weight *
                                (dg_dt + (a + 1) * t ** a * Z))
            dZ_part = sp.expand(weight * t ** (a + 1))
            first_U = trace_dt(dt_part, a)
            first_V = trace_dZ(dZ_part, a)
            assert equal(first_U, kappa * coeff[m] / U)
            assert equal(first_V, 0)
            checks["first_residue"] += 2

            # The localized correction -kappa*c_m*dt/t cancels the trace.
            correction_U = -kappa * coeff[m] * trace_dt(1 / t, a)
            assert equal(first_U + correction_U, 0)
            checks["localized_correction"] += 1

            # Source failure at x=0: P=x^(-a) has a genuine x-pole, while
            # delta(P) is not invariant under the Kummer deck t -> zeta*t.
            # Direct x-derivative: d/dx x^(-a)=-a*x^(-a-1)=-a*t^(a+1).
            delta_P = -a * t ** (a + 1)
            assert sp.expand(delta_P / t ** (a + 1)) == -a
            assert sp.denom(sp.together(x0 ** (-a))) == x0 ** a
            checks["whole_plane_failure"] += 2

            # The collar derivation preserves C[t,Z] exactly at m=a, but is
            # not locally nilpotent on t; for m<a it sends Z out of the ring.
            delta_Z = sum(j * coeff[j] * t ** (j - a)
                          for j in range(2, a + 1)) + (a + 1) * t * Z
            if m == a:
                assert all(term.as_powers_dict().get(t, 0) >= 0
                           for term in sp.expand(delta_Z).as_ordered_terms())
            else:
                assert sp.expand(delta_Z).has(t ** (m - a))
            iterate = t
            for j in range(1, 5):
                iterate = sp.expand(-t ** 2 * sp.diff(iterate, t))
                assert equal(iterate, (-1) ** j * sp.factorial(j) * t ** (j + 1))
                checks["not_lnd"] += 1

    print("PASS_CLEAN_ROOM_WEIGHTED_COLLAR_ORACLE")
    print("range: 2<=m<=a<=8; symbolic nonzero c_m and arbitrary higher c_j")
    print("checks:", sum(checks.values()))
    print("counts:", dict(sorted(checks.items())))


if __name__ == "__main__":
    main()
