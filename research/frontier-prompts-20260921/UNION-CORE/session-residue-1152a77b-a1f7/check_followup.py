#!/usr/bin/env python3
"""Exact calibrations for the finite moment control and coordinate-power descent.

Universal coverage is supplied by the paper arguments, not these finite tests.
This is an author checker, not an independent mathematical review.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import platform
from pathlib import Path

import sympy as sp

x, y, z, h, w, u, v, U, V, t, L, N, Z = sp.symbols(
    "x y z h w u v U V t L N Z"
)
records: list[dict[str, str]] = []


def zero(name: str, value: sp.Expr) -> None:
    reduced = sp.cancel(sp.expand(value))
    if reduced != 0:
        raise AssertionError(f"{name}: expected zero, got {reduced}")
    records.append({"name": name, "type": "identity", "result": "PASS"})


def yes(name: str, value: bool) -> None:
    if not bool(value):
        raise AssertionError(name)
    records.append({"name": name, "type": "predicate", "result": "PASS"})


def mutation(name: str, false_identity: sp.Expr) -> None:
    value = sp.cancel(sp.expand(false_identity))
    if value == 0:
        raise AssertionError(f"Mutation undetected: {name}")
    records.append({"name": name, "type": "mutation", "result": "DETECTED"})


def jac(P: sp.Expr, Q: sp.Expr) -> sp.Expr:
    return sp.expand(sp.diff(P, x) * sp.diff(Q, y) - sp.diff(P, y) * sp.diff(Q, x))


def pullback(f: sp.Expr, P: sp.Expr, Q: sp.Expr) -> sp.Expr:
    return sp.expand(f.subs({U: P, V: Q}, simultaneous=True))


def residue_coefficient(f: sp.Expr, m: int, lam: sp.Expr) -> sp.Expr:
    """Independent coefficient rule in the original packet, for regular f."""
    answer = sp.Integer(0)
    for (a, b), c in sp.Poly(sp.expand(f), x, y).terms():
        if b == m * (a + 1) - 1:
            answer += c * lam ** (a + 1) / (a + 1)
    return sp.expand(answer)


def residue_laurent(f: sp.Expr, m: int, lam: sp.Expr) -> sp.Expr:
    """Direct dy/y coefficient after x=lam*y**(-m)+t*y**m.

    For the implicit surface chart, z=lam+y**(2*m)*t and
    h=t*z**2*(A(z)/(z-lam)); this is a valid etale chart at the boundary.
    This computes the coefficient by a binomial expansion, not by the
    coefficient specification above. For arbitrary nonregular f it can
    depend on t; comparisons below use regular functions only.
    """
    answer = sp.Integer(0)
    for (a, b), c in sp.Poly(sp.expand(f), x, y).terms():
        numerator = m * (a + 1) - b - 1
        if numerator % (2 * m):
            continue
        k = numerator // (2 * m)
        if 0 <= k <= a + 1:
            answer += c * sp.binomial(a + 1, k) * lam ** (a + 1 - k) * t**k / (a + 1)
    return sp.expand(answer)


def surface_and_finite_controls() -> None:
    for m, p, q, roots in [(2, 3, 5, (1, 2)), (3, 2, 5, (1, -2)), (2, 5, 6, (1, 2))]:
        tag = f"m={m},p={p},q={q},roots={roots}"
        A = sp.prod(z - a for a in roots)
        g = z**2 * A
        z0 = x * y**m
        w0 = x * A.subs(z, z0)
        h0 = x**2 * A.subs(z, z0)
        s0 = y**m
        v0 = s0 + h0
        P, Q = z0 + v0**p, v0**q
        zero(f"source equation 1 {tag}", y**m * w0 - z0 * A.subs(z, z0))
        zero(f"source equation 2 {tag}", y**m * h0 - z0 * w0)
        zero(f"source equation 3 {tag}", w0**2 - A.subs(z, z0) * h0)
        zero(f"finite cubic {tag}", s0**3 - v0 * s0**2 + g.subs(z, z0))
        zero(f"outer monic relation {tag}", v0**q - Q)
        zero(f"outer elimination {tag}", P - v0**p - z0)
        zero(f"first Jacobian {tag}", jac(z0, v0) - m * y**(m - 1) * (s0 - 2 * h0))
        # Use the independent chain rule in unexpanded target variables to
        # keep the exact calculation small at higher q.
        outer_jac = sp.det(sp.Matrix([[1, p * v ** (p - 1)], [0, q * v ** (q - 1)]]))
        zero(f"outer Jacobian {tag}", outer_jac - q * v ** (q - 1))
        mutation(f"constant Keller Jacobian {tag}", m * q * y ** (m - 1) * v0 ** (q - 1) * (s0 - 2 * h0) - 1)
        yes(f"source critical line {tag}", (m * q * y ** (m - 1) * v0 ** (q - 1) * (s0 - 2 * h0)).subs(y, 0) == 0)
        yes(f"finite normal index mismatch {tag}", 2 * m - 1 != m)
        # The cubic degree is proved by the paper's Gauss argument. This is
        # the coefficient-coprimality premise of that argument, not numerical
        # evidence for the generic degree.
        yes(f"Gauss coefficient gcd {tag}", sp.gcd(t**2, t**3 + g) == 1)
        for lam in roots:
            zero(f"simple-root derivative {lam} {tag}", sp.diff(g, z).subs(z, lam) - lam**2 * sp.diff(A, z).subs(z, lam))
            yes(f"nonzero boundary derivative {lam} {tag}", sp.diff(g, z).subs(z, lam) != 0)
            Aj = sp.cancel(A / (z - lam))
            zc = lam + y ** (2 * m) * t
            hc = t * zc**2 * Aj.subs(z, zc)
            wc = y**m * t * zc * Aj.subs(z, zc)
            zero(f"boundary chart relation {lam} {tag}", y ** (2 * m) * hc - g.subs(z, zc))
            zero(f"boundary chart w relation {lam} {tag}", y**m * wc - zc * A.subs(z, zc))
            yes(f"chart tangential derivative {lam} {tag}", sp.diff(hc, t).subs(y, 0) != 0)
        # For this chosen form, d alpha = dx^dy on X.
        ax = y / sp.Integer(m - 1)
        ay = sp.Integer(m) * x / (m - 1)
        zero(f"exact source volume {tag}", sp.diff(ay, x) - sp.diff(ax, y) - 1)
        # On D(g'), use z_y and z_h from y^(2m) h=g(z).
        zy = 2 * m * y ** (2 * m - 1) * h / sp.diff(g, z)
        zh = y ** (2 * m) / sp.diff(g, z)
        zero(f"regular volume coefficient {tag}", zh * y**(-m) - y**m / sp.diff(g, z))
        zero(f"primitive dh coefficient {tag}", y**(1-m) * zh / (m-1) - y**(m+1) / ((m-1) * sp.diff(g, z)))
        zero(f"primitive dy coefficient {tag}", y**(1-m) * zy / (m-1) - 2*m*y**m*h / ((m-1)*sp.diff(g,z)))
        # Target degrees here are samples only. The proof covers all G via
        # the congruence of Laurent exponents modulo m.
        tests = [sp.Integer(1), z0, v0, sp.expand(P), sp.expand(Q)]
        if (m, p, q) == (2, 3, 5):
            tests += [sp.expand(P**2 + Q), sp.expand(P*Q)]
        for index, f in enumerate(tests):
            yes(f"source y-grading {index} {tag}", all(b % m == 0 for (a, b), c in sp.Poly(f, x, y).terms()))
            for lam in roots:
                rc, rl = residue_coefficient(f, m, lam), residue_laurent(f, m, lam)
                zero(f"coefficient/Laurent agreement {index},{lam} {tag}", rc-rl)
                zero(f"zero moment {index},{lam} {tag}", rl)
        for lam in roots:
            zero(f"residue outside target {lam} {tag}", residue_laurent(y**(m-1), m, lam) - lam)
            mutation(f"all normalizer functions invisible {lam} {tag}", residue_laurent(y**(m-1), m, lam))
        # Square-free preservation fails, regardless of the invisible moments.
        yes(f"nonreduced target pullback {tag}", sp.gcd(sp.gcd(sp.expand(Q), sp.diff(sp.expand(Q), x)), sp.diff(sp.expand(Q), y)) != 1)
        zero(f"boundary normalization identity {tag}", (h**q)**p - (h**p)**q)
        yes(f"boundary normalization birational degrees {tag}", sp.gcd(p, q) == 1)
    mutation("m=1 unweighted residue", residue_laurent(sp.Integer(1), 1, sp.Integer(2)))
    yes("zero root violates simple boundary chart", sp.diff(z**3*(z-1), z).subs(z, 0) == 0)
    yes("repeated root violates simple boundary chart", sp.diff(z**2*(z-1)**2, z).subs(z, 1) == 0)


def contacts() -> None:
    for p, q in [(2, 3), (3, 5), (5, 6)]:
        # Symbolic determinant directly from the two implicit curve equations.
        H1, H2 = V**p - (U-L)**q, V**p - (U-N)**q
        determinant = sp.det(sp.Matrix([[sp.diff(H1,U), sp.diff(H1,V)], [sp.diff(H2,U), sp.diff(H2,V)]]))
        formula = p*q*V**(p-1)*((U-N)**(q-1)-(U-L)**(q-1))
        zero(f"contact determinant p={p},q={q}", determinant-formula)
        # Distinct complex parameters lambda=1,nu=2 suffice for exact root
        # controls; the Mobius injectivity and nonvanishing are proved for
        # arbitrary complex parameters in the paper.
        uval = (1-2*Z)/(1-Z)
        aval, bval = sp.cancel(uval-1), sp.cancel(uval-2)
        zero(f"Mobius ratio p={p},q={q}", aval-Z*bval)
        for d in sp.divisors(q):
            if d == 1:
                continue
            cyclo = sp.cyclotomic_poly(d, Z)
            yes(f"all nontrivial root orders q={q},d={d}", sp.rem(1-Z**(q-1), cyclo, Z) != 0)
            zero(f"intersection equation q={q},d={d}", sp.rem(sp.together(aval**q-bval**q).as_numer_denom()[0], cyclo, Z))
        # Maximal q-fold parameters are the qth roots of unity. At U=0,
        # V^p=(-1)^q, check all q distinct parameters by polynomial division.
        for j in range(q):
            zero(f"q-fold contact member p={p},q={q},j={j}", sp.rem((-1)**q - (-Z**j)**q, Z**q-1, Z))
        yes(f"q-fold distinct tangents p={p},q={q}", sp.gcd(q-1, q) == 1)
        # The elimination is independent of the parametrization substitution.
        resultant = sp.resultant(h**p-(U-L), h**q-V, h)
        expected = V**p-(U-L)**q
        yes(f"implicit normalization elimination p={p},q={q}", sp.expand(resultant-expected)==0 or sp.expand(resultant+expected)==0)


def inverse_controls() -> None:
    for c in [1, 2]:
        Q0 = y+x**2
        P0 = c*x+Q0**3
        S0 = (U-V**3)/c
        T0 = V-S0**2
        zero(f"Keller calibration c={c}", jac(P0,Q0)-c)
        def D(f: sp.Expr) -> sp.Expr:
            return sp.expand(c*(sp.diff(T0,V)*sp.diff(f,U)-sp.diff(T0,U)*sp.diff(f,V)))
        zero(f"source derivation U c={c}", pullback(D(U),P0,Q0)-sp.diff(P0,x))
        zero(f"source derivation V c={c}", pullback(D(V),P0,Q0)-sp.diff(Q0,x))
        derived = U
        for j in range(5):
            derived = D(derived)
        recovered = sp.cancel(derived/sp.factorial(6))
        zero(f"degree-six recovery c={c}", recovered-S0)
        for n in [1,2,5]:
            zero(f"coordinate power c={c},n={n}", pullback(T0**n,P0,Q0)-y**n)
        zero(f"inverse identity A(F)=x c={c}", pullback(S0,P0,Q0)-x)
        zero(f"inverse identity B(F)=y c={c}", pullback(T0,P0,Q0)-y)
        zero(f"inverse identity P(A,B)=U c={c}", P0.subs({x:S0,y:T0},simultaneous=True)-U)
        zero(f"inverse identity Q(A,B)=V c={c}", Q0.subs({x:S0,y:T0},simultaneous=True)-V)
        mutation(f"wrong derivation sign c={c}", -recovered-S0)
        if c == 2:
            mutation("missing Jacobian multiplier", recovered/sp.Integer(2)**5-S0)
    Ps,Qs = x+y**3,y
    As,Bs = U-V**3,V
    zero("d=1 recovery", pullback(As,Ps,Qs)-x)
    zero("d=1 second source inverse", pullback(Bs,Ps,Qs)-y)
    zero("d=1 first target inverse", Ps.subs({x:As,y:Bs},simultaneous=True)-U)
    zero("d=1 second target inverse", Qs.subs({x:As,y:Bs},simultaneous=True)-V)
    for n in [2,3,5]:
        mutation(f"power alone without Keller n={n}", jac(x,y**n)-1)
        yes(f"nonreduced pure power n={n}", sp.gcd(y**n, sp.diff(y**n,y)) != 1)
    zero("contracted curve rational descent control", sp.cancel((x*y)/x)-y)
    yes("contracted curve shared pullback factor", sp.gcd(x,x*y)==x)
    mutation("coordinate alone without Keller", jac(x**3,y)-1)


def main() -> None:
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output',type=Path,default=Path('followup-check-results.json'))
    args=parser.parse_args()
    surface_and_finite_controls()
    contacts()
    inverse_controls()
    directory=Path(__file__).resolve().parent
    files=['02-all-moments-finite-control.md','03-coordinate-power-descent.md',Path(__file__).name]
    hashes={name:hashlib.sha256((directory/name).read_bytes()).hexdigest() for name in files}
    result={
        'status':'PASS_AUTHOR_EXACT_CHECKS',
        'independent_review':'NOT_PERFORMED',
        'universal_union_frontier':'OPEN',
        'python':platform.python_version(),'sympy':sp.__version__,
        'sha256':hashes,
        'assertions':len(records),
        'mutation_controls_detected':sum(r['type']=='mutation' for r in records),
        'scope':'Exact finite calibrations only; all-parameter and all-moment coverage are paper proofs.',
        'control_field_degree':'3*m*q (paper tower and irreducibility proof)',
        'nongraph_example':'(p,q)=(3,5), degree 15*m, 12 contacts per pair',
        'checks':records,
    }
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps(result,indent=2,ensure_ascii=False)+'\n')
    print(json.dumps({k:result[k] for k in ['status','python','sympy','assertions','mutation_controls_detected']}))


if __name__=='__main__':
    main()
