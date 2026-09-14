#!/usr/bin/env python3
"""U4 exact checks. Terminal all-degree nontermination remains OPEN.

Predictions recorded before computation:
P1. Laurent-weighted residues are exactly coefficient rows, not new equations.
    A normalized high-row match has E=y^4 R, deg R<=2d-5.
P2. The displayed dense d=3 control has nonzero mu0, all corrected IC and
    all rows >=6, but E=-6*y^4*(2255*y+538)/47265625.
    Its infinity coefficient a[-1] is -246/859375; its origin a[4]
    differs from the polynomial control by 3228/87025.
P3. At d=4, mu3=0, both leading roots give a quartic p(v). Each root
    yields a dense high-row/IC match with bc!=0 and nonzero rows 4 and 7.
    Verify this with exact polynomial Bezout identities, not sampled roots.
P4. The finite-jet first-integral proof uses F[q^4]=3/(32*y*A) and an
    invertible jet matrix: det((y^(j+2))^(i))=prod(i!)*y^(2n).
    Tests are regressions; the proof for arbitrary jet order is in the note.
P5. On mu3=0, a3=-c^2/(3b), a4=4c^3/(15b^2)-3q2^2/20.
    Even with b=c=1, a4 can be positive, zero or negative.
P6. The square-remainder discriminant is y^3 times the stated affine
    polynomial. No root-parity exclusion is inferred from this identity.
P7. Both origin germs exist at d=2..8 with mu0=1/3. The d=3 family,
    both homogeneous leading roots, and constant-q affine-A controls survive.
    The equation-only GGV 3.1 control fails the normalized initial condition.
    The specialized homogeneous first integral and d=12,27 Laurent resonances
    survive: the no-go does not apply after imposing q=y^d.

Independent oracle: expand the original square equation (3.8); extract
actual coefficients (including the perturbation coefficient in the cascade);
verify Bezout identities; differentiate the actual source P,Q controls.
No imports from other checkers, Groebner bases, numerical roots, or CAS jobs.
"""
from __future__ import annotations

import math
import signal
import sys
import time

import sympy as s

Q = s.Rational
y, x, z, u = s.symbols("y x z u")
RESULTS: list[bool] = []
START = time.monotonic()


def report(name: str, ok: bool, detail: str = "") -> None:
    RESULTS.append(bool(ok))
    print(f"{'PASS' if ok else 'FAIL'} {name}" + (f": {detail}" if detail else ""), flush=True)


def equation(A: s.Expr, q: s.Expr, mus: tuple[s.Expr, ...]) -> s.Expr:
    """Actual LHS minus RHS of (3.8), not the factored identity."""
    m0, m1, b, m = map(s.sympify, mus)
    A, q = s.sympify(A), s.sympify(q)
    B = m*q/4-b*y/6
    return s.expand(6*(A-q*q/4+B)**2-4*y*A*s.diff(A, y)-6*B*B
                    +b*y*q*q-3*m1*y*y*q+6*m0*y**3)


def bracket(P: s.Expr, Q_: s.Expr) -> s.Expr:
    return s.expand(s.diff(P, x)*s.diff(Q_, y)-s.diff(P, y)*s.diff(Q_, x))


def linear_root(row: s.Expr, variable: s.Symbol) -> s.Expr:
    p = s.Poly(row, variable)
    if p.degree() != 1 or p.nth(1) == 0:
        raise ValueError(f"not an invertible linear row in {variable}")
    return s.cancel(-p.nth(0)/p.nth(1))


def initial_conditions(A: s.Expr, q: s.Expr, mus: tuple[s.Expr, ...]) -> bool:
    m0, m1, b, m = map(s.sympify, mus)
    differences = [q.subs(y, 0)-m, s.diff(q, y).subs(y, 0),
                   A.subs(y, 0)+m*m/4, s.diff(A, y).subs(y, 0)-b,
                   m*s.diff(A, y, 2).subs(y, 0)+6*m1]
    return all(s.expand(value) == 0 for value in differences)


def zero_branch_controls(sign: int) -> None:
    """Exact algebraic d=4 controls, defined without printing giant radicals."""
    b, v = s.symbols("b v")
    rt = s.sqrt(3)
    field = s.QQ.algebraic_field(rt)
    ring = field.poly_ring(b, v)

    def normal(expr: s.Expr) -> s.Expr:
        return ring.to_sympy(ring.from_sympy(s.expand(expr)))

    a = (-3+sign*4*rt)/52
    q = y**4+y**3+v*y**2
    A = a*y**8
    linear_ok = True
    for j in range(7, -1, -1):
        row = s.Poly(equation(A+u*y**j, q, (0, 0, b, 0)), y).nth(8+j)
        rp = s.Poly(row, u)
        alpha = rp.nth(1)  # independently extracted, not supplied by the note
        predicted = 12*(a-Q(1, 4))-4*a*(8+j)
        linear_ok &= rp.degree() == 1 and normal(alpha-predicted) == 0 and alpha != 0
        A += normal(-rp.nth(0)*s.radsimp(1/alpha))*y**j
    report(f"d4 mu3=0 sign={sign}: direct cascade coefficients", linear_ok)
    row = normal(A.coeff(y, 1)-b)
    bs = normal(linear_root(row, b))
    cs = normal(A.coeff(y, 2).subs(b, bs))
    g = normal(A.coeff(y, 0).subs(b, bs))
    p = s.Poly(g, v, domain=field).monic()
    Astar = s.expand(A.subs(b, bs)-g)  # constant term zero identically
    mus = (bs*cs/3, s.Integer(0), bs, s.Integer(0))
    residual = s.Poly(equation(Astar, q, mus), y)

    def reduced(expr: s.Expr) -> s.Poly:
        return s.Poly(normal(expr), v, domain=field).rem(p)

    report(f"d4 mu3=0 sign={sign}: quartic defining polynomial", p.degree() == 4)
    report(f"d4 mu3=0 sign={sign}: corrected IC and mu0=bc/3",
           initial_conditions(Astar, q, mus)
           and normal(s.Poly(Astar, y).nth(2)-cs) == 0)
    report(f"d4 mu3=0 sign={sign}: low and high rows vanish modulo p",
           all(reduced(residual.nth(j)).is_zero for j in [*range(4), *range(8, 17)]))
    for label, value in [("dense q2", v), ("bc", bs*cs),
                         ("middle row 4", residual.nth(4)),
                         ("middle row 7", residual.nth(7))]:
        f = reduced(value)
        uu, vv, gg = s.gcdex(f, p)
        # Re-expand the actual Bezout identity, not just inspect the gcd result.
        ok = gg == s.Poly(1, v, domain=field) and (uu*f+vv*p-gg).is_zero
        report(f"d4 mu3=0 sign={sign}: {label} nonzero at EVERY root", ok)


def main() -> int:
    m0, m1, b, m, c = s.symbols("mu0 mu1 b m c")
    A, q = s.Function("A")(y), s.Function("q")(y)
    E = equation(A, q, (m0, m1, b, m))
    L = 3*q*q-3*m*q+2*b*y
    V = Q(3, 8)*q**4-Q(3, 4)*m*q**3+Q(3, 2)*b*y*q*q-3*m1*y*y*q+6*m0*y**3
    F = A*A/y**3
    report("factor/exact-form oracle", s.expand(E-V+L*A+2*y**4*s.diff(F, y)) == 0)
    h = s.Function("h")(y)
    report("weighted identity with residual retained",
           s.expand(h*(V-L*A)/(2*y**4)+s.diff(h, y)*F
                    -h*E/(2*y**4)-s.diff(h*F, y)) == 0)

    # P1: the low vanishing uses the full corrected data, not a degree sample.
    h0, q2, q3 = s.symbols("h0 q2 q3")
    lowA = -m*m/4+b*y+c*y*y+h0*y**3
    lowq = m+q2*y*y+q3*y**3
    lowE = equation(lowA, lowq, (b*c/3, -m*c/3, b, m))
    report("generic corrected IC/residue kill precisely the four low rows",
           all(lowE.coeff(y, i) == 0 for i in range(4)))

    # P1: residues from arbitrary dense polynomial definitions, not solutions.
    for d in range(2, 9):
        qp = 2+y**d+sum((i+1)*y**i for i in range(2, d))
        Ap = sum(Q(i+2, i+3)*y**i for i in range(2*d+1))
        Ep = equation(Ap, qp, (7, 5, 3, 2))
        Lp = 3*qp*qp-6*qp+6*y
        Vp = Q(3, 8)*qp**4-Q(3, 2)*qp**3+Q(9, 2)*y*qp*qp-15*y*y*qp+42*y**3
        fp = s.expand(Ap*Ap/y**3)
        ok = True
        for k in (-2*d, 4-2*d, -1, 0, 1, 3, 4):
            form = s.expand(y**k*(Vp-Lp*Ap)/(2*y**4)+k*y**(k-1)*fp)
            at0 = form.coeff(y, -1)
            atinf = s.expand(-form.subs(y, 1/z)/z**2).coeff(z, -1)
            ok &= at0 == Q(1, 2)*Ep.coeff(y, 3-k) and atinf == -at0
        report(f"d={d}: weighted residues equal precisely the selected rows", ok)
        report(f"d={d}: finite parts of a Laurent polynomial coincide",
               fp.coeff(y, 0) == s.expand(fp.subs(y, 1/z)).coeff(z, 0))

    # P2: independently verify the symbolic construction leading to the control.
    highA = (-y**6/4-Q(3, 5)*y**5-Q(39, 100)*y**4
             +(-m/2-Q(1, 125))*y**3+(Q(3, 250)-9*m/10)*y*y
             +(-2*b-9*m/25-Q(54, 3125))*y)
    highE = equation(highA, y**3+y*y+m, (0, 0, b, m))
    report("d3 symbolic cascade solves rows 7..12",
           all(s.expand(highE).coeff(y, i) == 0 for i in range(7, 13)))
    report("d3 resonant row after A1=b",
           s.expand(highE.coeff(y, 6).subs(b, -3*m/25-Q(18, 3125))
                    +Q(3, 15625)*(1375*m+59)) == 0)

    # P2: hard-coded rational control, checked by the defining equation.
    mc, bc, cc = -Q(59, 1375), -Q(21, 34375), Q(348, 6875)
    qc = y**3+y**2+mc
    Ac = (-y**6/4-Q(3, 5)*y**5-Q(39, 100)*y**4+Q(37, 2750)*y**3
          +cc*y*y+bc*y-Q(3481, 7562500))
    mus = (bc*cc/3, -mc*cc/3, bc, mc)
    Ec = equation(Ac, qc, mus)
    target = -Q(6, 47265625)*y**4*(2255*y+538)
    report("d3 dense control: all corrected IC, mu0!=0", initial_conditions(Ac, qc, mus) and mus[0] != 0)
    report("d3 dense control: exact two-row residual", s.expand(Ec-target) == 0)
    report("d3 dense control: complete high window and low rows",
           all(Ec.coeff(y, j) == 0 for j in [*range(4), *range(6, 13)]))
    tailrow = equation(Ac+u/y, qc, mus).coeff(y, 5)
    originrow = equation(Ac+u*y**4, qc, mus).coeff(y, 4)
    report("d3 infinity: first negative coefficient is forced nonzero",
           linear_root(tailrow, u) == -Q(246, 859375))
    report("d3 origin: first unmatched coefficient is forced different",
           linear_root(originrow, u) == Q(3228, 87025))

    # P3: both conjugate leading branches; these are NONsolutions, not closures.
    zero_branch_controls(1)
    zero_branch_controls(-1)

    # P4: equation-level local first-integral obstruction.
    av, qv = s.symbols("av qv")
    local = equation(av+u*(y-1), qv, (m0, m1, b, m)).subs(y, 1)
    slope = linear_root(local, u)
    report("ordinary-point slope has unavoidable quartic q term",
           s.expand(slope).coeff(qv, 4) == 3/(32*av))
    # Generic y proof coefficient from the direct equation's A' coefficient.
    yy, ap = s.symbols("yy ap")
    general = E.subs({s.diff(A, y): ap, A: av, q: qv, y: yy})
    fslope = linear_root(general, ap)
    report("generic q4 coefficient in A'", s.expand(fslope).coeff(qv, 4) == 3/(32*yy*av))
    for n in range(2, 7):  # jet order N=n-2, smallest degree d=N+4=n+2
        matrix = s.Matrix([[s.diff(y**(j+2), y, i) for j in range(n)] for i in range(n)])
        predicted = math.prod(math.factorial(i) for i in range(n))*y**(2*n)
        report(f"jet independence at d={n+2}, N={n-2}", s.expand(matrix.det()-predicted) == 0)

    # Specialized first integrals and negative-tail resonances are retained.
    d, k = s.symbols("d k", integer=True, positive=True)
    aa = s.symbols("aa")
    perturbed = aa*y**(2*d)+u*y**(2*d-k)
    elin = s.diff(equation(perturbed, y**d, (0, 0, 0, 0)), u).subs(u, 0)
    alpha = 12*(aa-Q(1, 4))-4*aa*(4*d-k)
    report("all-k infinity coefficient from the defining equation",
           s.simplify(elin/y**(4*d-k)-alpha) == 0)
    for tt in (2, 3):
        degree = 3*tt*tt
        cases = [(-Q(1, 4*(2*tt-1)), 6*tt*(2*tt-1)),
                 (Q(1, 4*(2*tt+1)), 6*tt*(2*tt+1))]
        report(f"d={degree}: both negative-tail resonances retained",
               all(alpha.subs({d: degree, aa: a0, k: kk}) == 0 for a0, kk in cases))
    U, W = A+y**6/4, A-y**6/12
    integral = U**3*W/y**6
    report("specialized d3 homogeneous first integral survives",
           s.cancel(y**7*s.diff(integral, y)+equation(A, y**3, (0, 0, 0, 0))*U**2) == 0)

    # P5: first adjustable coefficient; neither zero nor a fixed sign is forbidden.
    t, a3, a4 = s.symbols("t a3 a4")
    shortA = b*y+c*y*y+a3*y**3+a4*y**4
    low = equation(shortA, t*y*y+y**3, (b*c/3, 0, b, 0))
    a3s = linear_root(low.coeff(y, 4), a3)
    a4s = linear_root(low.coeff(y, 5).subs(a3, a3s), a4)
    report("mu3=0 cubic origin coefficient", s.cancel(a3s+c*c/(3*b)) == 0)
    report("mu3=0 quartic origin coefficient", s.cancel(a4s-4*c**3/(15*b*b)+3*t*t/20) == 0)
    report("real positive b,c do not fix a4 sign",
           [a4s.subs({b: 1, c: 1, t: val}) for val in (1, Q(4, 3), 2)]
           == [Q(7, 60), 0, -Q(1, 3)])

    # P6: low-degree discriminant does not imply root parity or emptiness.
    B = m*qv/4-b*y/6
    remainder = s.expand(6*B*B-b*y*qv*qv-m*c*y*y*qv-2*b*c*y**3)
    discriminant = s.discriminant(remainder, qv)
    target_disc = y**3*((2*b**3+12*b*c*m*m)/3+(c*c*m*m-8*b*b*c)*y)
    report("square-remainder discriminant, all parameter strata", s.expand(discriminant-target_disc) == 0)

    # P7: actual dense formal origin jets for both mu3 branches at d=2..8.
    for d in range(2, 9):
        for mv in (0, 1):
            qp = mv+y**d+sum((i+1)*y**i for i in range(2, d))
            mus0 = (Q(1, 3), -Q(mv, 3), s.Integer(1), s.Integer(mv))
            jet = -Q(1, 4)+y+y*y+2*y**3 if mv else y+y*y
            first = 4 if mv else 3
            lastrow = 9 if mv else 10
            for j in range(first, 10):
                rowno = j if mv else j+1
                row = equation(jet+u*y**j, qp, mus0).coeff(y, rowno)
                jet += linear_root(row, u)*y**j
            residual = s.Poly(equation(jet, qp, mus0), y)
            report(f"d={d}, mu3={mv}: dense formal jet with mu0=1/3",
                   initial_conditions(jet, qp, mus0) and all(residual.nth(j) == 0 for j in range(lastrow+1)))
        for sign in (-1, 1):
            lead = s.radsimp((3+sign*2*s.sqrt(3*d))/(12-16*d))
            report(f"d={d}, sign={sign}: homogeneous family survives",
                   s.simplify(equation(lead*y**(2*d), y**d, (0, 0, 0, 0))) == 0)

    t = s.symbols("t")
    A35, q35 = -(y**3+t)**2/4, y**3+t
    P35 = x**3*y+x*x*(2*y**3+t)+x*(y**5+t*y*y)+y**7/7+t*y**4/4
    Q35 = x*x*y+x*(y**3+t)+y**5/5+t*y*y/2
    report("d3 GGV family: full equation and corrected IC",
           equation(A35, q35, (0, 0, 0, t)) == 0 and initial_conditions(A35, q35, (0, 0, 0, t)))
    report("d3 GGV family: actual source bracket", bracket(P35, Q35) == x**4*y+t*x**3)
    A31, q31 = 1-y**3-y**6/4, y**3+2
    report("GGV 3.1 equation-only control remains excluded by IC",
           equation(A31, q31, (2, 0, 0, 2)) == 0 and not initial_conditions(A31, q31, (2, 0, 0, 2)))
    report("constant q allows affine A; no mu0!=0",
           equation(-m*m/4+b*y, m, (0, 0, b, m)) == 0)
    report("A=0 and corrected IC force mu0=0 at row 3",
           equation(0, y*y*s.Function('R')(y), (m0, 0, 0, 0)).coeff(y, 3) == 6*m0)
    C, D = x*x*y*(y+1)**3, x*y*(y+1)
    report("Abhyankar control", s.expand(bracket(C, D)-C) == 0)
    for n, k in ((2, 3), (5, 2)):
        P = x+y**n
        report(f"automorphism control n={n}, k={k}", bracket(P, y+P**k) == 1)
    H = x+y*y
    report("Jacobian-zero composition control", bracket(H**2, H**3) == 0)
    failures = sum(not value for value in RESULTS)
    print(f"{len(RESULTS)} checks, {failures} FAIL, {time.monotonic()-START:.3f}s")
    print("Terminal all-degree polynomial exclusion: OPEN. Controls are not solutions.")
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
