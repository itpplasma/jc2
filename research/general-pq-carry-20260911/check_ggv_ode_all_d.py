#!/usr/bin/env python3
"""Exact regressions for ggv-ode-all-d-astra-20260914.md; terminal status OPEN.

Predictions recorded before computation:
P1. Direct (3.8) gives the factorisation and the single residue identity.
    Residue at infinity is its negative, not an additional condition.
P2. The infinity coefficient is alpha_k=12(a-1/4)-4a(4d-k) for ALL k.
    Full Laurent resonances: d=3t^2, k=6t(2t-1) or 6t(2t+1).
    Thus d=12 has k=36,60; the polynomial-window statement is not extended.
P3. Both origin recurrences admit formal solutions with mu0=1/3 at every d;
    arbitrary finite jets are NOT polynomial solutions of the target system.
P4. Polynomial weights give a support-semigroup necessary condition:
    both 2d-2 and 2d-1 must be generated when mu0!=0.
    The A1 coefficient gamma of mu2 is never 1 (all d).
P5. The homogeneous first integral has logarithmic derivative -t*E/(y*U*V).
    At d=12, a=-1/12, the Laurent tail begins c*y^-12+(9/2)c^2*y^-48.
P6. Dense support does NOT force mu2=0 using A1 alone: at d=3,
    q=y^3+y^2+1, a=-1/4, it gives mu2=-393/3125, not zero.
P7. GGV 3.5 and homogeneous controls survive. GGV 3.1 has mu0=2 and fails
    A(0)=-mu3^2/4. The Abhyankar, automorphism, and composition brackets hold.

Independent oracle: starts with the displayed square equation (3.8),
extracts its coefficients, and differentiates the actual P,Q controls.
No imports from earlier checkers; no Groebner bases, solver, or external CAS.
The universal proofs are in the note; finite tests do not certify all d.
"""
from __future__ import annotations

import signal
import sys
import time

import sympy as s

Q = s.Rational
y, x, z, u = s.symbols("y x z u")
mu0, mu1, mu2, mu3 = s.symbols("mu0 mu1 mu2 mu3")
RESULTS: list[bool] = []
START = time.monotonic()


def report(name: str, ok: bool, detail: str = "") -> None:
    RESULTS.append(bool(ok))
    print(f"{'PASS' if ok else 'FAIL'} {name}" + (f": {detail}" if detail else ""), flush=True)


def equation(A: s.Expr, q: s.Expr, mus: tuple[s.Expr, ...]) -> s.Expr:
    """LHS minus RHS of the actual square equation (3.8)."""
    m0, m1, m2, m3 = mus
    B = m3*q/4 - m2*y/6
    return s.expand(6*(A-q**2/4+B)**2 - 4*y*A*s.diff(A, y)
                    - 6*B**2 + m2*y*q**2 - 3*m1*y**2*q + 6*m0*y**3)


def bracket(P: s.Expr, Q_: s.Expr) -> s.Expr:
    return s.expand(s.diff(P, x)*s.diff(Q_, y)-s.diff(P, y)*s.diff(Q_, x))


def linear_root(expr: s.Expr, variable: s.Symbol) -> s.Expr:
    p = s.Poly(expr, variable)
    if p.degree() != 1 or p.nth(1) == 0:
        raise ValueError(f"Not an invertible linear equation in {variable}: {expr}")
    return s.cancel(-p.nth(0)/p.nth(1))


def reachable(weights: set[int], bound: int) -> set[int]:
    values = {0}
    for n in range(1, bound+1):
        if any(n-w in values for w in weights if w <= n):
            values.add(n)
    return values


def main() -> int:
    # P1: generic definitions, not a re-expression used as the oracle.
    A = s.Function("A")(y)
    q = s.Function("q")(y)
    E = equation(A, q, (mu0, mu1, mu2, mu3))
    L = 3*q**2-3*mu3*q+2*mu2*y
    V = Q(3, 8)*q**4-Q(3, 4)*mu3*q**3+Q(3, 2)*mu2*y*q**2-3*mu1*y**2*q+6*mu0*y**3
    report("factorisation from (3.8)", s.expand(E+A*(4*y*s.diff(A, y)-6*A+L)-V) == 0)
    report("exact form, with residual retained", s.cancel(s.diff(A**2/y**3, y)
           -(V-L*A)/(2*y**4)+E/(2*y**4)) == 0)

    # P2: differentiate the defining equation in a perturbation, with symbolic d,k.
    d, k = s.symbols("d k", integer=True, positive=True)
    a = s.symbols("a")
    perturb = a*y**(2*d)+u*y**(2*d-k)
    linear = s.diff(equation(perturb, y**d, (0, 0, 0, 0)), u).subs(u, 0)
    alpha = 12*(a-Q(1, 4))-4*a*(4*d-k)
    report("all-k coefficient from direct differentiation", s.simplify(linear/y**(4*d-k)-alpha) == 0)
    top = (6-8*d)*a**2-3*a+Q(3, 8)
    report("leading equation from (3.8)", s.simplify(equation(a*y**(2*d), y**d,
           (0, 0, 0, 0))/y**(4*d)-top) == 0)
    report("gamma-1 numerator is nonzero on either root",
           s.rem(((6-8*d)*a-Q(3, 2))**2-3*d, top, a) == 0)
    forcing = s.diff(equation(a*y**(2*d), y**d, (0, 0, mu2, 0)), mu2).subs(mu2, 0)
    report("mu2 forcing from the square equation", s.simplify(forcing/y**(2*d+1)-(Q(3, 2)-2*a)) == 0)
    denom = k+3-4*d
    report("resonance discriminant, symbolic d,k", s.cancel(top.subs(a, 3/(4*denom))
           -Q(3, 8)*((k-4*d)**2-12*d)/denom**2) == 0)
    gamma = (2*a-Q(3, 2))/alpha.subs(k, 2*d-1)
    report("A1 forcing coefficient and gamma",
           s.simplify(alpha.subs(k, 2*d-1)*gamma+Q(3, 2)-2*a) == 0)

    full_resonances = []
    for degree in range(2, 9):
        for sign in (-1, 1):
            lead = s.radsimp((3+sign*2*s.sqrt(3*degree))/(12-16*degree))
            for j in range(1, 4*degree+2*int(s.sqrt(3*degree))+3):
                value = s.expand(alpha.subs({d: degree, k: j, a: lead}))
                if value == 0:
                    full_resonances.append((degree, lead, j))
    report("full Laurent resonances d=2..8",
           full_resonances == [(3, Q(1, 12), 18), (3, -Q(1, 4), 6)], str(full_resonances))
    for t0 in (2, 3):
        degree = 3*t0*t0
        cases = [(-Q(1, 4*(2*t0-1)), 6*t0*(2*t0-1)),
                 (Q(1, 4*(2*t0+1)), 6*t0*(2*t0+1))]
        ok = True
        for lead, j in cases:
            ep = equation(lead*y**(2*degree)+u*y**(2*degree-j), y**degree, (0, 0, 0, 0))
            ok &= s.expand(s.diff(ep, u).subs(u, 0)) == 0
        report(f"negative-tail resonances d={degree} from (3.8)", ok, str(cases))

    # P3: low coefficient identities and both nonzero-mu0 recurrences.
    m, b, c, h = s.symbols("m b c h")
    aa = s.symbols("a4:9")
    qq = s.symbols("q2:5")
    Al = -m**2/4+b*y+c*y**2+h*y**3+sum(aa[j-4]*y**j for j in range(4, 9))
    ql = m+sum(qq[j-2]*y**j for j in range(2, 5))
    El = s.Poly(equation(Al, ql, (b*c/3, -m*c/3, b, m)), y)
    report("origin coefficients 0..3 after corrected IC/residue", all(El.nth(j) == 0 for j in range(4)))
    report("nonzero-mu3 origin recurrence", all(s.diff(El.nth(j), aa[j-4]) == (j-3)*m**2
           for j in range(4, 9)))
    cc = s.symbols("c1:7")
    B = b+sum(cc[j-1]*y**j for j in range(1, 7))
    R = s.symbols("R")
    reduced = s.Poly(s.cancel(equation(y*B, y**2*R, (mu0, 0, b, 0))/y**2), y)
    report("zero-mu3 origin recurrence", all(s.diff(reduced.nth(j), cc[j-1]) == -(4*j-2)*b
           for j in range(1, 7)))
    for degree in range(2, 9):
        for m0 in (0, 1):
            qp = s.Integer(m0)+y**degree
            mus = (Q(1, 3), -Q(m0, 3), s.Integer(1), s.Integer(m0))
            if m0:
                jet = -Q(1, 4)+y+y**2+2*y**3
                for j in range(4, 10):
                    term = s.expand(equation(jet+u*y**j, qp, mus)).coeff(y, j)
                    jet += linear_root(term, u)*y**j
                bound = 9
            else:
                jet = y
                for j in range(2, 10):
                    term = s.expand(equation(jet+u*y**j, qp, mus)).coeff(y, j+1)
                    jet += linear_root(term, u)*y**j
                bound = 10
            residual = s.Poly(equation(jet, qp, mus), y)
            ok = all(residual.nth(j) == 0 for j in range(bound+1))
            report(f"formal jet only: d={degree}, mu3={m0}, mu0=1/3", ok)

    # P4: every monomial of the original residual has its claimed weight.
    for degree in range(2, 9):
        av = s.symbols(f"a0:{2*degree+1}")
        qv = s.symbols(f"q2:{degree}")
        A0 = sum(av[i]*y**i for i in range(2*degree+1))
        q0 = mu3+y**degree+sum(qv[i-2]*y**i for i in range(2, degree))
        variables = [*av, *qv, mu0, mu1, mu2, mu3]
        weights = [*[2*degree-i for i in range(2*degree+1)],
                   *[degree-i for i in range(2, degree)], 4*degree-3, 3*degree-2, 2*degree-1, degree]
        ep = s.Poly(equation(A0, q0, (mu0, mu1, mu2, mu3)), y, *variables)
        homogeneous = all(mon[0]+sum(e*w for e, w in zip(mon[1:], weights)) == 4*degree
                          for mon, _ in ep.terms())
        report(f"defining-equation weight oracle d={degree}", homogeneous)
        for r in range(2, degree+1):
            if degree % r == 0:
                support_weights = {degree-i for i in range(0, degree, r)}
                report(f"cyclic support control d={degree}, r={r}",
                       2*degree-1 not in reachable(support_weights, 2*degree-1))
        if degree >= 6:
            report(f"sparse support control d={degree}",
                   2*degree-1 not in reachable({degree-2, degree}, 2*degree-1))

    # Residues from the definitions for dense, arbitrary polynomials, not solutions.
    for degree in range(2, 9):
        q0 = 2+y**degree+sum((j+1)*y**j for j in range(2, degree))
        A0 = sum(Q(j+1, j+2)*y**j for j in range(2*degree+1))
        L0 = 3*q0**2-6*q0+6*y
        V0 = Q(3, 8)*q0**4-Q(3, 2)*q0**3+Q(9, 2)*y*q0**2-15*y**2*q0+42*y**3
        H = s.expand((V0-L0*A0)/(2*y**4))
        at_zero = H.coeff(y, -1)
        at_infinity = s.expand(-H.subs(y, 1/z)/z**2).coeff(z, -1)
        report(f"no second residue equation d={degree}", at_zero == -at_infinity)

    # P5: first-integral logarithmic derivative; symbolic in the integer t.
    t = s.symbols("t", integer=True, positive=True)
    X, Y, YA = s.symbols("X Y YA")  # A, y^(2d), y*A'
    an, ap = -1/(4*(2*t-1)), 1/(4*(2*t+1))
    U, V_ = X-an*Y, X-ap*Y
    lognum = ((2*t+1)*(YA-6*t**2*an*Y)*V_
              +(2*t-1)*(YA-6*t**2*ap*Y)*U-6*t*U*V_)
    original = 6*(X-Y/4)**2-4*X*YA
    report("homogeneous first integral, symbolic t", s.cancel(lognum+t*original) == 0)
    for t0 in (1, 2, 3):
        degree = 3*t0*t0
        an0, ap0 = -Q(1, 4*(2*t0-1)), Q(1, 4*(2*t0+1))
        fun = s.Function("A")(y)
        U0, V0 = fun-an0*y**(2*degree), fun-ap0*y**(2*degree)
        logarithmic = (2*t0+1)*s.diff(U0, y)/U0+(2*t0-1)*s.diff(V0, y)/V0-Q(6*t0)/y
        report(f"first-integral direct derivative t={t0}", s.cancel(logarithmic*y*U0*V0
               +t0*equation(fun, y**degree, (0, 0, 0, 0))) == 0)
    tail = -y**24/12+c*y**(-12)+Q(9, 2)*c**2*y**(-48)
    tail_residual = equation(tail, y**12, (0, 0, 0, 0))
    report("d=12 nonunique Laurent germ, first two tail terms",
           all(term.as_powers_dict().get(y, 0) <= -60 for term in tail_residual.as_ordered_terms()))

    # P6: a deliberately insufficient high-row control, never called a solution.
    dense_q = y**3+y**2+1
    dense_A = -y**6/4
    for j in range(1, 6):
        term = equation(dense_A+u*y**(6-j), dense_q, (0, 0, b, 1)).coeff(y, 12-j)
        dense_A += linear_root(term, u)*y**(6-j)
    A1 = s.expand(dense_A).coeff(y, 1)
    report("dense support can have mu2!=0 at A1", linear_root(A1-b, b) == -Q(393, 3125), str(s.factor(A1)))

    # Common-root consequence retains the nonzero-mu0 hypothesis.
    r, a0, a1, q0, q1 = s.symbols("r a0 a1 q0 q1")
    local = equation(a0+a1*(y-r), q0+q1*(y-r), (mu0, mu1, mu2, mu3))
    report("A and q cannot share a nonzero root when mu0!=0",
           s.expand(local.subs({y: r, a0: 0, q0: 0})) == 6*mu0*r**3)

    # P7: actual source brackets and exact non-solution controls.
    P35 = x**3*y+x**2*(2*y**3+t)+x*(y**5+t*y**2)+y**7/7+t*y**4/4
    Q35 = x**2*y+x*(y**3+t)+y**5/5+t*y**2/2
    report("GGV 3.5 bracket", bracket(P35, Q35) == x**4*y+t*x**3)
    A35 = -(y**3+t)**2/4
    report("GGV 3.5 equation and corrected IC", equation(A35, y**3+t, (0, 0, 0, t)) == 0
           and A35.subs(y, 0) == -t**2/4 and s.diff(A35, y).subs(y, 0) == 0
           and t*s.diff(A35, y, 2).subs(y, 0) == 0)
    A31, q31 = 1-y**3-y**6/4, y**3+2
    P31 = x**3*y+2*x**2*(y**3+1)+x*(y**5+2*y**2+2/y)+y**7/7+y**4/2+1/y**2
    Q31 = x**2*y+x*(y**3+2)+y**5/5+y**2+2/y
    report("GGV 3.1 corrected mu0=2", bracket(P31, Q31) == x**4*y+2*x**3+2
           and equation(A31, q31, (2, 0, 0, 2)) == 0)
    report("GGV 3.1 fails normalized IC and printed mu0", A31.subs(y, 0) != -1
           and equation(A31, q31, (1, 0, 0, 2)) == -6*y**3)
    C, D = x**2*y*(y+1)**3, x*y*(y+1)
    report("Abhyankar bracket, no perfect-power inference", s.expand(bracket(C, D)-C) == 0)
    for n, power in ((2, 3), (3, 2), (5, 3)):
        P = x+y**n
        report(f"automorphism bracket n={n}, k={power}", bracket(P, y+P**power) == 1)
    H0 = x+y**2
    report("Jacobian-zero composition control", bracket(H0**2, H0**3) == 0)

    failures = sum(not ok for ok in RESULTS)
    print(f"{len(RESULTS)} checks, {failures} FAIL, {time.monotonic()-START:.3f}s")
    print("Terminal all-degree emptiness: OPEN. No fixed-degree decisions performed.")
    return int(bool(failures))


if __name__ == "__main__":
    if hasattr(signal, "SIGALRM"):
        def timeout_handler(_signum: int, _frame: object) -> None:
            raise TimeoutError("55-second checker budget exceeded")
        signal.signal(signal.SIGALRM, timeout_handler)
        signal.alarm(55)
    try:
        sys.exit(main())
    except Exception as exc:
        print(f"FAIL checker exception: {type(exc).__name__}: {exc}", file=sys.stderr)
        sys.exit(1)
