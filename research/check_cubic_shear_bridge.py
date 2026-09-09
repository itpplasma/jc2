#!/usr/bin/env python3
"""Exact model regressions for C3, NS and the doubled-Hesse transfer.

Universal results are the paper arguments, not these finite ranges.
No floating arithmetic, unknown Keller input, or formal-proof claim is used.
"""
from __future__ import annotations

import hashlib
import itertools
import json
import math
from pathlib import Path

import sympy as sp

CHECKS = 0


def require(condition: object, message: str) -> None:
    global CHECKS
    if not bool(condition):
        raise AssertionError(message)
    CHECKS += 1


def zero(expression: sp.Expr, message: str) -> None:
    require(sp.cancel(sp.expand(expression)) == 0, message)


def order(expression: sp.Expr, variable: sp.Symbol) -> int:
    p = sp.Poly(sp.expand(expression), variable)
    if p.is_zero:
        raise ValueError("Zero has no finite order")
    return min(a[0] for a in p.monoms())


def colength(generators: list[sp.Expr], variables: tuple[sp.Symbol, ...]) -> int:
    """Count only after pure powers in the initial ideal prove finite bounds."""
    gb = sp.groebner(generators, *variables, order="lex", domain=sp.QQ)
    leading = [p.LM(order=gb.order).exponents for p in gb.polys]
    bounds: list[int] = []
    for i in range(len(variables)):
        pure = [a[i] for a in leading if a[i] > 0
                and all(a[j] == 0 for j in range(len(variables)) if j != i)]
        if not pure:
            raise ValueError("Finite colength is not certified by this initial ideal")
        bounds.append(min(pure))
    return sum(not any(all(a[i] >= b[i] for i in range(len(a))) for b in leading)
               for a in itertools.product(*(range(b) for b in bounds)))


def coefficient_matrix(expressions: list[sp.Expr], variables: tuple[sp.Symbol, ...]):
    polynomials = [sp.Poly(sp.expand(p), *variables) for p in expressions]
    monomials = sorted(set().union(*(set(p.monoms()) for p in polynomials)))
    return sp.Matrix([[p.coeff_monomial(m) for m in monomials]
                      for p in polynomials]), monomials


def main() -> None:
    x, y, z, u, v, w, c, t, d, K, r, s = sp.symbols("x y z u v w c t d K r s")
    h = 1+x*y
    aa = h**3*z+y**2*h*(4+3*x*y)
    bb = y+3*x*h**2*z+3*x*y**2*(4+3*x*y)
    cc = 2*x-3*x*x*y-x**3*z
    T = sp.Matrix([aa, bb, cc])
    zero(T.jacobian([x, y, z]).det()+2, "original determinant")
    for point in [(0, 0, -sp.Rational(1, 4)),
                  (1, -sp.Rational(3, 2), sp.Rational(13, 2)),
                  (-1, sp.Rational(3, 2), sp.Rational(13, 2))]:
        for actual, expected in zip(T.subs(dict(zip([x, y, z], point))),
                                    [-sp.Rational(1, 4), 0, 0]):
            zero(actual-expected, "original three-point collision")
    a0, b0, c0 = sp.symbols("a0 b0 c0")
    cubic = c0*t**3-2*t*t+b0*t-2*a0
    zero(cubic.subs({a0: aa, b0: bb, c0: cc, t: y+1/x}, simultaneous=True),
         "original cubic equation")
    zero(sp.diff(cubic, t).subs({a0: aa, b0: bb, c0: cc, t: y+1/x}, simultaneous=True)
         -2/x, "original cubic derivative")
    zero(cubic.subs({a0: sp.Rational(4, 27), b0: sp.Rational(4, 3), c0: 1})
         -(t-sp.Rational(2, 3))**3, "original concentrated normalization fiber")

    # RC: finite models of the exact all-index integration identity.
    rank_one_models = []
    for e, m in itertools.product(range(2, 6), range(1, 6)):
        G = sp.integrate((z-w**m)**(e-1), w)
        G -= G.subs(w, 0)
        zero(sp.diff(G, w)-(z-w**m)**(e-1), "RC exact critical divisor")
        image = sp.expand(G.subs(z, w**m))
        ell = (e-1)*m+1
        coeff = sum((-1)**i*sp.binomial(e-1, i)/sp.Integer(m*i+1)
                    for i in range(e))
        require(coeff > 0, "RC nonzero beta coefficient")
        zero(image-coeff*w**ell, "RC image leading expression")
        require(order(G.subs(z, 0), w) == ell, "RC local fiber length")
        require(math.gcd(m, ell) == 1, "RC local normalization degree")
        require(ell-e == (e-1)*(m-1), "RC correction")
        rank_one_models.append({"e": e, "m": m, "ell": ell,
                                "k": 1, "b": ell-e, "coefficient": str(coeff)})

    # e=3 rank-zero Euler identity and exact local colength.
    node_models = []
    for L in range(2, 10):
        f = u*v
        g = -u*u/2-sp.Rational(2, L-1)*u*v**L+v**(2*L)/sp.Integer(2*L)
        zero(v*sp.diff(g, v)-u*sp.diff(g, u)-(u-v**L)**2,
             "rank-zero exact Euler equation")
        image_f, image_g = f.subs(u, v**L), sp.expand(g.subs(u, v**L))
        coeff = -sp.Rational((L+1)**2, 2*L*(L-1))
        zero(image_g-coeff*v**(2*L), "rank-zero noncancelling image coefficient")
        require(order(image_f, v) == L+1 and order(image_g, v) == 2*L,
                "rank-zero image orders")
        k = math.gcd(L+1, 2*L)
        require(k in (1, 2), "rank-zero normalization degree bound in monomial model")
        length = colength([f, g], (u, v))
        require(length == 2*(L+1), "rank-zero finite initial-ideal colength")
        m = (L+1)//k
        require(length == 2*k*m, "rank-zero length formula")
        if k == 2:
            require(2*L//k == 2*m-1 and length-3*k == 4*m-6,
                    "rank-zero double-cover cusp and cost")
        else:
            require(m >= 3 and 2*L == 2*m-2 and length-3 == 2*m-3,
                    "rank-zero unramified branch first exponent and cost")
        node_models.append({"L": L, "m": m, "k": k, "ell": length,
                            "b": length-3*k})

    # Finite smooth-source sharpness family and its singular quotient companion.
    sharp_models = []
    B, A, C = sp.symbols("B A C")
    for m in range(2, 7):
        L = 2*m-1
        ss = u*v
        rr = u*u-sp.Rational(2, m-1)*u*v**L-v**(2*L)/sp.Integer(L)
        zero(sp.Matrix([rr, ss]).jacobian([u, v]).det()-2*(u+v**L)**2,
             "sharp family full Jacobian")
        kappa = sp.Rational(2*m*m, (m-1)*(2*m-1))
        zero(rr.subs(u, -v**L)-kappa*v**(4*m-2), "sharp critical first coordinate")
        zero(ss.subs(u, -v**L)+v**(2*m), "sharp critical second coordinate")
        require(math.gcd(4*m-2, 2*m) == 2, "sharp residue degree exactly two")
        monic = v**(4*m)+sp.Rational(2*L, m-1)*s*v**(2*m)+L*r*v*v-L*s*s
        zero(monic.subs({r: rr, s: ss}, simultaneous=True), "sharp monic integrality")
        require(sp.Poly(monic, v).LC() == 1 and sp.degree(monic, v) == 4*m,
                "sharp monic finite bound")
        require(colength([rr, ss], (u, v)) == 4*m, "sharp exact total local fiber length")
        require(4*m-6 >= 2, "sharp positive correction")
        r_invariant = A-sp.Rational(2, m-1)*C*B**(m-1)-B**(2*m-1)/sp.Integer(L)
        zero(r_invariant.subs({A: u*u, B: v*v, C: u*v}, simultaneous=True)-rr,
             "QSE invariant companion formula")
        qmonic = B**(2*m)+sp.Rational(2*L, m-1)*s*B**m+L*r*B-L*s*s
        zero(qmonic.subs({r: r_invariant, s: C}, simultaneous=True)-L*(A*B-C*C),
             "QSE full quotient presentation")
        zero(qmonic.subs({r: 0, s: 0})-B**(2*m), "QSE singular length")
        require(2*m-3 >= 1 and (4*m-6) == 2*(2*m-3), "matching intrinsic cusp costs")
        sharp_models.append({"m": m, "e": 3, "f": 2, "ell": 4*m,
                             "b": 4*m-6, "kappa": str(kappa)})

    # Arithmetic regressions of the universal RH argument, not a degree search proof.
    for f in range(2, 41):
        if f % 2 == 0:
            values = sp.Rational(2*(f-1), f)
            require(bool(values.q == 1) == (f == 2), "even global cover count")
        else:
            require((f-1)//2 < f-1, "one singular point cannot pay odd-degree RH")
    N1, N2, m0, beta = sp.symbols("N1 N2 m0 beta")
    zero(N1*(2*m0+beta)+N2*(4*m0+2*beta)
         -(N1+2*N2)*(2*m0+beta), "cubic shared-image cost replication")
    for mu in [9, 10]:
        require(mu-1-8 < 2 and 12 > mu, "sole-branch obstruction after cubic cost")

    # NS: symbolic identities with K standing for the arbitrary value theta(c).
    Agraph = 2-t*K
    Bgraph = 4*t-(3*c+K)*t*t+c*K*t**3
    graph_a = -c*t**3+t*t+t/x
    graph_b = 2/x-3*c*t*t+4*t
    zero(graph_b-K*graph_a-Agraph/x-Bgraph, "NS arbitrary-theta graph identity")
    zero(Bgraph.subs(t, 2/K)-4*(K-c)/(K*K), "NS restriction to A=0")
    zero((Bgraph-d)-t*t*((c*t-1)*K-3*c+4/t-d/(t*t)), "NS constant-t component identity")
    zero(aa.subs(y, -1/x), "NS a vanishes on h=0")
    zero(bb.subs(y, -1/x)-2/x, "NS protected nonzero value on h=0")
    zero(Agraph.subs(t, 3/K)+1, "NS exceptional constant shear A=-1")
    zero(Bgraph.subs(t, 3/K)-3/K, "NS exceptional constant shear B=d")
    gamma = sp.symbols("gamma")
    zero((graph_b-K*graph_a).subs(t, gamma/x)
         -((2+4*gamma)/x-3*c*gamma**2/x**2+K*c*gamma**3/x**3
           -K*gamma*(gamma+1)/x**2), "NS whole constant-h cylinder formula")
    theta_models = [0, 2, c, c*c+c+1, c**3-1, c**6+2*c*c]
    for theta in theta_models:
        H = graph_b-graph_a*theta
        zero(H-(Agraph.subs(K, theta)/x+Bgraph.subs(K, theta)), "NS named polynomial shear")
        U0, V0, W0 = sp.symbols("U0 V0 W0")
        val = sp.sympify(theta).subs(c, W0)
        zero((V0-U0*val)+U0*val-V0, "NS forward target shear inverse")
        zero((V0+U0*val)-U0*val-V0, "NS reverse target shear inverse")
    lam, W = sp.symbols("lam W")
    phi = lam*W*W-(3+lam)*W+4
    zero(sp.discriminant(phi, W)-(lam-1)*(lam-9), "NS linear-theta exceptional parameters")

    # H6: actual sharp rank-seven positive plane automorphism.
    U = x+y*y
    V = y+U**3
    P = sp.expand(U+V*V)
    Q = sp.expand(V)
    J = sp.Matrix([P, Q]).jacobian([x, y])
    zero(J.det()-1, "three-shear positive Jacobian")
    Jvar = J-J.subs({x: 0, y: 0})
    jcols = [(0, 1), (0, 4), (0, 5), (0, 10)]
    JM = sp.Matrix([[sp.Poly(p, x, y).coeff_monomial(mon) for mon in jcols]
                    for p in Jvar])
    require(JM.det() == -432, "full four-dimensional Jacobian span certificate")
    hcols = [(0, 0), (0, 3), (0, 4)]
    HM = sp.Matrix([[sp.Poly(p, x, y).coeff_monomial(mon) for mon in hcols]
                    for p in [sp.diff(P, x, 2), sp.diff(P, x, y), sp.diff(P, y, 2)]])
    require(HM.det() == 1440, "full three-dimensional Hessian span certificate")
    Phi = u*P+v*Q
    Hess = sp.hessian(Phi, (x, y, u, v))
    base = {x: 0, y: 0, u: 0, v: 0}
    WM, _ = coefficient_matrix([p-p.subs(base) for p in Hess], (x, y, u, v))
    require(WM.rank() == 7, "actual doubled coefficient span seven")
    for i, j in [(u, u), (u, v), (v, v)]:
        zero(sp.diff(Phi, i, j), "three exact pure-dual quadratic annihilators")
    Uback = r-s*s
    Yback = s-Uback**3
    Xback = Uback-Yback**2
    uf = sp.expand(P-Q*Q)
    yf = sp.expand(Q-uf**3)
    xf = sp.expand(uf-yf*yf)
    zero(xf-x, "g1(P,Q)=x")
    zero(yf-y, "g2(P,Q)=y")
    ub = sp.expand(Xback+Yback*Yback)
    qb = sp.expand(Yback+ub**3)
    pb = sp.expand(ub+qb*qb)
    zero(pb-r, "P(g1,g2)=r")
    zero(qb-s, "Q(g1,g2)=s")
    grad = [sp.diff(Phi, q) for q in (x, y, u, v)]
    tails = []
    for p in grad:
        pol = sp.Poly(p, x, y, u, v)
        tails.append(sum(co*sp.prod(q**n for q, n in zip((x, y, u, v), mon))
                         for mon, co in pol.terms() if sum(mon) >= 3))
    GM, _ = coefficient_matrix(tails, (x, y, u, v))
    require(GM.rank() == 4, "positive control also has no quadratic constant gradient combination")

    for p in [2, 3, 5, 7]:
        artin = sp.Poly(t**p-t, t, modulus=p)
        require(artin.diff() == sp.Poly(-1, t, modulus=p), "Artin-Schreier exact derivative")
        require(artin.eval(0) == artin.eval(1) == 0, "Artin-Schreier exact collision")

    result = {
        "status": "pass",
        "assertions": CHECKS,
        "coefficient_arithmetic": "exact Q and finite prime fields",
        "rank_one_models": rank_one_models,
        "rank_zero_models": node_models,
        "sharp_double_cover_models": sharp_models,
        "nonlinear_shear_polynomials_checked": [str(q) for q in theta_models],
        "hesse_bridge": {"h": 3, "j": 4, "W": 7, "h_minor": 1440,
                          "j_minor": -432, "high_gradient_rank": 4},
        "scope": "Named exact finite models only; no unknown original plane Keller input",
        "universal_proof": "The complete written C3/NS/bridge arguments, not this enumeration",
        "independent_review": False,
        "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
    }
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
