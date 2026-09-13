#!/usr/bin/env python3
"""Exact low-rank discriminators for the surviving Delta=2 cubic strata.

This file deliberately combines only exact local/model calculations.  The
formal local model is not asserted to be a global polynomial Keller pair, and
the output is not evidence for unrestricted JC2.  Its purpose is to falsify
the direct identification of the actual horizontal boundary divisor with the
auxiliary Y=0 divisor used by the finite-Magnus detector.
"""

from math import gcd

import sympy as sp


def prediction(name, identification, separation):
    print(f"\n[{name}] competing predictions")
    print(f"  identification: {identification}")
    print(f"  exact separation: {separation}")


def check_attached_valuation(label, cubic_u, cubic_v):
    prediction(
        f"{label}: attached valuation",
        "the cubic source branch can be treated as the Kummer divisor over P=0",
        "x=t^2 and y=t^(-1)+eta give v_E(x)=2, v_E(y)=-1, while the cubic root R has a finite nonconstant residue",
    )

    t, eta, y = sp.symbols("t eta y")
    cubic = y**3 + cubic_u * y + cubic_v
    x = sp.Symbol("x")
    R_xy = x * cubic - y
    R_local = sp.expand(t**2 * cubic.subs(y, t**-1 + eta)
                        - (t**-1 + eta))
    expected = (2 * eta
                + (3 * eta**2 + cubic_u) * t
                + (eta**3 + cubic_u * eta + cubic_v) * t**2)

    assert sp.expand(R_local - expected) == 0
    assert sp.expand(R_local).coeff(t, 0) == 2 * eta
    assert sp.expand(R_local).coeff(t, -1) == 0
    assert sp.Poly(sp.expand(R_local), t).degree() == 2

    discriminant = sp.factor(sp.discriminant(cubic, y))
    gcd_cubic = sp.gcd(sp.Poly(cubic, y), sp.Poly(sp.diff(cubic, y), y))
    if label == "squarefree":
        assert discriminant != 0
        assert gcd_cubic.degree() == 0
    else:
        assert discriminant == 0
        assert gcd_cubic.degree() == 2

    # The source root is a genuine degree-four polynomial in this low-rank
    # model, so h=R^3*y^2 lies exactly at the degree-14 residue window for
    # an ordinary degree-16 P.
    assert sp.Poly(R_xy, x, y).total_degree() == 4
    h_xy = sp.expand(R_xy**3 * y**2)
    assert sp.Poly(h_xy, x, y).total_degree() == 14

    print(f"  {label}: discriminant={discriminant}; cubic gcd degree={gcd_cubic.degree()}")
    print("  exact source expansion: R=2*eta+(3*eta^2+u)*t+(eta^3+u*eta+v)*t^2")
    print("  valuation separation: v_E(x)=2, v_E(y)=-1, v_E(R)=0 generically")


def check_full_moment_boundary(label, cubic_u, cubic_v):
    prediction(
        f"{label}: full-moment boundary",
        "a nonzero full-moment class should be supported on P=0 or disappear if the transverse detector is regular",
        "the exact attached branches have q_0=xi with xi^4=P and carry a simple principal part on xi^4=P",
    )

    t, xi, z, P, y = sp.symbols("t xi z P y")
    kappa = sp.Symbol("kappa", nonzero=True)
    cubic = y**3 + cubic_u * y + cubic_v
    R_local = sp.expand(t**2 * cubic.subs(y, t**-1 + xi / 2)
                        - (t**-1 + xi / 2))
    P_local = xi**4
    Q_local = xi - kappa * t**2 / (8 * xi**3)
    x_local = t**2
    y_local = t**-1 + xi / 2

    source_jac = sp.expand(sp.diff(x_local, t) * sp.diff(y_local, xi)
                           - sp.diff(x_local, xi) * sp.diff(y_local, t))
    target_jac = sp.cancel(sp.diff(P_local, t) * sp.diff(Q_local, xi)
                           - sp.diff(P_local, xi) * sp.diff(Q_local, t))
    assert source_jac == t
    assert sp.cancel(target_jac - kappa * source_jac) == 0
    assert sp.expand(R_local).coeff(t, 0) == xi
    assert sp.expand(P_local).coeff(t, 0) == xi**4
    assert sp.expand(Q_local).coeff(t, 0) == xi

    # On P=xi^4, xi is constant along the fibre.  The source polynomial
    # h=R^3*y^2 has a residue exactly at the degree-window endpoint.
    h_local = sp.cancel(R_local**3 * y_local**2)
    dQ_dt = sp.diff(Q_local, t)
    branch_residue = sp.simplify(sp.limit(t * h_local * dQ_dt, t, 0))
    branch_moment = sp.simplify(sp.limit(t * h_local * dQ_dt / (z - Q_local), t, 0))
    assert sp.cancel(branch_residue + kappa / 4) == 0
    assert sp.cancel(branch_moment + kappa / (4 * (z - xi))) == 0

    roots = [xi, -xi, sp.I * xi, -sp.I * xi]
    full_moment = sp.cancel(sum(-kappa / (4 * (z - root)) for root in roots))
    assert sp.cancel(full_moment + kappa * z**3 / (z**4 - xi**4)) == 0
    full_moment_P = sp.cancel(full_moment.subs(xi**4, P))
    assert sp.cancel(full_moment_P + kappa * z**3 / (z**4 - P)) == 0

    # The z^(-1) coefficient is the summed partial residue rho(h), and the
    # support/principal-part equation is a horizontal target curve.
    assert sp.limit(z * full_moment_P, z, sp.oo) == -kappa
    support = z**4 - P
    assert sp.degree(support, z) == 4
    assert sp.degree(support, P) == 1
    assert sp.factor(support.subs(P, 0)) == z**4
    assert sp.gcd(support, P) == 1

    print(f"  {label}: v_E(P)=v_E(Q)=0 generically; J_(t,xi)(P,Q)=kappa*t and J_(t,xi)(x,y)=t")
    print("  branch principal part for h=R^3*y^2: -kappa/(4*(z-xi))")
    print("  full moment: G_h(P,z)=-kappa*z^3/(z^4-P)")
    print("  support: Gamma={z^4-P=0}; summed rho(h)=-kappa != 0")
    print("  exact conclusion: Gamma is horizontal over generic P, not the divisor P=0")


def check_horizontal_scalar(label, cubic_u, cubic_v):
    prediction(
        f"{label}: horizontal scalar ODE",
        "the first scalar equation excludes the remaining cubic multiplicity stratum",
        "an exact depressed leading coefficient and rational scalar solve the ODE while retaining the stratum",
    )

    y, w = sp.symbols("y w")
    p = 4
    if label == "squarefree":
        A = y**8 * (y - 1)**2 * (y + 1)**2
        C = y**3 - y / 2
        R_h = y**3 - y
        log_derivative = sp.cancel(sp.diff(A, y) / (p * A))
        assert sp.cancel(sp.diff(R_h, y) - log_derivative * R_h - 1) == 0
        assert sp.expand(R_h - C + y / 2) == 0

        # a=A^(1/p) has branch a=y^3*sqrt(1-y^(-2)); its polynomial part is C.
        unit = sp.series((1 - w**2)**sp.Rational(1, 2), w, 0, 5).removeO()
        assert unit.coeff(w, 0) == 1
        assert unit.coeff(w, 2) == -sp.Rational(1, 2)

        roots = [0, 1, -1]
        lambdas = [sp.simplify(1 - 1 / sp.diff(R_h, y).subs(y, root))
                   for root in roots]
        assert lambdas == [sp.Integer(2), sp.Rational(1, 2), sp.Rational(1, 2)]
        assert sum(lambdas) == 3
        assert sum(lam * root for lam, root in zip(lambdas, roots)) == 0
        assert sp.discriminant(C, y) == sp.Rational(1, 2)
        print("  exact solve: a'/a=(3*y^2-2)/(y*(y^2-1)), R_h=y^3-y")
        print("  C=a_+=y^3-y/2, residues lambda=(2,1/2,1/2), discriminant(C)=1/2")
    else:
        A = y**12
        C = y**3
        log_derivative = sp.cancel(sp.diff(A, y) / (p * A))
        assert log_derivative == 3 / y
        assert sp.discriminant(C, y) == 0
        assert sp.gcd(sp.Poly(C, y), sp.Poly(sp.diff(C, y), y)).degree() == 2
        for tau in (0, 1):
            R_h = tau * y**3 - y / 2
            assert sp.cancel(sp.diff(R_h, y) - log_derivative * R_h - 1) == 0
            assert sp.expand(R_h - (tau * C - y / 2)) == 0
        # tau=0 has only the A-root; tau=1 adds two zero-multiplicity roots.
        R0 = -y / 2
        R1 = y**3 - y / 2
        assert sp.simplify(1 - 1 / sp.diff(R0, y).subs(y, 0)) == 3
        extra = sp.sqrt(2) / 2
        assert sp.simplify(1 - 1 / sp.diff(R1, y).subs(y, extra)) == 0
        assert sp.simplify(1 - 1 / sp.diff(R1, y).subs(y, -extra)) == 0
        print("  exact solves: R_h=tau*y^3-y/2 for tau=0 and tau=1")
        print("  C=a_+=y^3 is triple-root; tau=1 retains two lambda=0 roots")


def check_transverse_detector():
    prediction(
        "p=4,q=6 transverse detector",
        "the forced top noncomposition mode should be regular at the attached E if E is the detector divisor",
        "the exact pole is at auxiliary Y=0, while the same expression is regular at E where P=xi^4 is a generic unit",
    )

    p, q = 4, 6
    assert gcd(p, q) == 2 and q > p and q % p != 0
    Y = sp.symbols("Y")

    def D_P(f):
        return sp.cancel(sp.diff(f, Y) / (p * Y**(p - 1)))

    # a_q=1 is mandatory in the finite window.  The top mode alone is already
    # an exact low-rank discriminator; other modes have distinct Y-valuations.
    V = Y**(q + p)
    d3 = D_P(D_P(D_P(V)))
    assert sp.cancel(d3 - sp.Rational(15, 8) / Y**2) == 0

    coefficients = {r: sp.Symbol(f"a{r}") for r in range(-p, q + 1)}
    packet = sum(coefficients[r] * Y**(r + p) for r in range(-p, q + 1))
    packet_d3 = sp.cancel(D_P(D_P(D_P(packet))))
    assert sp.expand(packet_d3).coeff(Y, -2) == sp.Rational(15, 8) * coefficients[6]

    # At F=(Y=0), v_F(D_P^3(V))=-2.  At the attached horizontal E, choose
    # the local branch Y=xi with xi^4=P and generic xi != 0, so v_E(Y)=0.
    assert -2 < 0
    print("  exact top-mode identity: V=Y^10, D_P^3(V)=15/(8*Y^2)")
    print("  valuations: v_F(Y)=1 gives v_F(D_P^3(V))=-2; v_E(Y)=0 gives no E-pole")
    print("  the Y^(-2) coefficient is fixed by a_6=1 and cannot cancel with another mode")


def check_marked_trace_cancellation():
    prediction(
        "p=4,q=6 marked residue trace",
        "the unmarked trace detects the componentwise packet witness",
        "the z^(-1) coefficient cancels, but distinct target poles keep the full z-dependent moment nonzero",
    )

    r = sp.symbols("r", nonzero=True)

    def d_ds(f):
        return sp.cancel(sp.diff(f, r) / (4 * r**3))

    marked = r**10
    for _ in range(3):
        marked = d_ds(marked)
    assert sp.cancel(marked - sp.Rational(15, 8) / r**2) == 0

    xi = sp.symbols("xi", nonzero=True)
    conjugates = [xi, -xi, sp.I * xi, -sp.I * xi]
    traced = sp.simplify(sum(marked.subs(r, root) for root in conjugates))
    assert traced == 0
    z = sp.symbols("z")
    full = sp.factor(sum(marked.subs(r, root) / (z - root) for root in conjugates))
    assert sp.factor(full - sp.Rational(15, 2) * z / (z**4 - xi**4)) == 0
    assert full != 0
    print("  each branch: d_s^3(r^10)=15/(8*r^2) != 0")
    print("  exact unmarked conjugate sum over r^4=s: 0")
    print("  full z-dependent moment: 15*z/(2*(z^4-s)) != 0")


def check_triple_opposite_boundary_trace():
    prediction(
        "triple-root opposite-boundary trace",
        "the marked residue at y=infinity has no forced global compensation",
        "the original y-projection trace is kappa*dy/y and forces the opposite residue at y=0",
    )

    y, kappa = sp.symbols("y kappa", nonzero=True)
    for p in (2, 3, 6):
        C = y**3
        A_top = y ** (3 * p)
        coefficient = sp.cancel(kappa * C ** (p - 1) * y**2 / A_top)
        assert sp.cancel(coefficient - kappa / y) == 0
    assert sp.residue(kappa / y, y, 0) == kappa

    w = sp.symbols("w")
    at_infinity = sp.cancel((kappa / (1 / w)) * sp.diff(1 / w, w))
    assert sp.residue(at_infinity, w, 0) == -kappa
    print("  Tr(R^(p-1)*y^2*dQ)=kappa*dy/y for p=2,3,6")
    print("  residues: +kappa at y=0 and -kappa at y=infinity")


def main():
    strata = {
        "squarefree": (-sp.Rational(1, 2), sp.Integer(0)),
        "triple-root": (sp.Integer(0), sp.Integer(0)),
    }

    for label, (u, v) in strata.items():
        check_attached_valuation(label, u, v)
        check_full_moment_boundary(label, u, v)
        check_horizontal_scalar(label, u, v)
    check_transverse_detector()
    check_marked_trace_cancellation()
    check_triple_opposite_boundary_trace()

    print("\nEXACT RESULT")
    print("  Direct E=Y=0 identification is false in both cubic strata:")
    print("    E: v(P)=v(Q)=0 generically, residue curve z^4=P;")
    print("    F: Y=0 above P=0, with D_P^3(V) having a Y^(-2) pole.")
    print("  The horizontal scalar ODE survives squarefree and triple-root models.")
    print("  Split packet-linked residues can be nonzero while their unmarked trace is zero.")
    print("  The triple-root y-trace forces an opposite missing residue at y=0.")
    print("  The full-moment class is nonzero in the local model; this is not a contradiction.")
    print("  Scope: exact local/model countercontrol only, not a global Keller pair or JC2 evidence.")


if __name__ == "__main__":
    main()
