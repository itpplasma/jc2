#!/usr/bin/env python3
"""Exact regression checks for R12-12. No universal H9/H10 claim.

Run: python3 check_integral_marked_koszul.py
Dependencies: Python 3 and SymPy. All arithmetic is exact.
The coefficient compiler and direct differentiation are independent oracles.
"""
from __future__ import annotations

import itertools
import json
from collections import Counter
from typing import Callable

import sympy as sp

x, y, a, lam, kap = sp.symbols('x y a lam kappa')
COUNTS: Counter[str] = Counter()


def check_zero(value, label: str) -> None:
    entries = list(value) if isinstance(value, sp.MatrixBase) else [value]
    for entry in entries:
        if sp.expand(entry) != 0:
            raise AssertionError(f'{label}: {sp.expand(entry)}')
    COUNTS[label] += 1


def check_true(value: bool, label: str) -> None:
    if not value:
        raise AssertionError(label)
    COUNTS[label] += 1


def rect(nx: int, ny: int) -> list[tuple[int, int]]:
    return [(i, j) for i in range(nx + 1) for j in range(ny + 1)]


def coeff_vector(poly, basis: list[tuple[int, int]]) -> sp.Matrix:
    d = sp.Poly(sp.expand(poly), x, y).as_dict()
    if not set(d).issubset(set(basis)):
        raise ValueError(f'Envelope misses {set(d)-set(basis)}')
    return sp.Matrix([d.get(ij, 0) for ij in basis])


def jacobian_matrix(poly, source, target) -> sp.Matrix:
    """Compile (b*j-c*i) p_bc, without calling differentiation."""
    pos = {ij: k for k, ij in enumerate(target)}
    out = sp.zeros(len(target), len(source))
    for (b, c), p in sp.Poly(poly, x, y).as_dict().items():
        for col, (i, j) in enumerate(source):
            factor = b*j-c*i
            if factor:
                row = (b+i-1, c+j-1)
                if row not in pos:
                    raise ValueError(f'Jacobian envelope misses {row}')
                out[pos[row], col] += factor*p
    return out.applyfunc(sp.expand)


def select(indices: list[int], size: int) -> sp.Matrix:
    return sp.eye(size)[indices, :]


def kernel_data(poly, basis, corner: tuple[int, int], r: int):
    C = sp.Matrix.hstack(*[coeff_vector(poly**j, basis) for j in range(r+1)])
    piv = [basis.index((j*corner[0], j*corner[1])) for j in range(r+1)]
    nonpiv = [i for i in range(len(basis)) if i not in piv]
    J = select(piv, len(basis))
    S = J*C
    retract = S.inv()*J
    W = select(nonpiv, len(basis))
    project = (W*(sp.eye(len(basis))-C*retract)).applyfunc(sp.expand)
    return C, retract, nonpiv, W.T, project


def shift_matrix(basis, amount) -> sp.Matrix:
    return sp.Matrix.hstack(*[
        coeff_vector((x+amount)**i*y**j, basis) for i, j in basis
    ])


def test_split() -> None:
    M, F = rect(3, 3), rect(4, 4)
    P = x+x*x*y*y
    Pa = (x+a)+(x+a)**2*y*y
    D, Da = jacobian_matrix(P, M, F), jacobian_matrix(Pa, M, F)
    for j, (i, k) in enumerate(M):
        q = x**i*y**k
        oracle = sp.diff(Pa, x)*sp.diff(q, y)-sp.diff(Pa, y)*sp.diff(q, x)
        check_zero(Da[:, j]-coeff_vector(oracle, F), 'independent_jacobian_column')
    check_zero((1-2*(x+a)*y*y)*sp.diff(Pa, x)+2*y**3*sp.diff(Pa, y)-1,
               'smoothness_bezout')
    C0, R0, nonpiv, E, W0 = kernel_data(P, M, (2, 2), 1)
    Ca, Ra, _, _, Wa = kernel_data(Pa, M, (2, 2), 1)
    A0, Aa = D*E, Da*E
    rows = list(A0.T.rref()[1])
    check_true(len(rows) == 14, 'full_raw_rank')
    L0 = A0[rows, :].inv()*select(rows, len(F))
    SM, SF = shift_matrix(M, a), shift_matrix(F, a)
    SMi, SFi = shift_matrix(M, -a), shift_matrix(F, -a)
    B = (W0*SMi*E).applyfunc(sp.expand)
    Bi = (Wa*SM*E).applyfunc(sp.expand)
    La = (Bi*L0*SFi).applyfunc(sp.expand)
    check_zero(B*Bi-sp.eye(14), 'quotient_translation_inverse')
    check_zero(Bi*B-sp.eye(14), 'quotient_translation_inverse')
    check_zero(Da*SM-SF*D, 'translation_chain_identity')
    check_zero(Ra*Ca-sp.eye(2), 'power_retraction')
    check_zero(Da*Ca, 'complete_power_kernel')
    check_zero(E*Wa+Ca*Ra-sp.eye(16), 'literal_domain_splitting')
    check_zero(Da-Aa*Wa, 'full_image_from_complement')
    check_zero(La*Aa-sp.eye(14), 'all_ring_left_inverse')
    eta_projector = (sp.eye(25)-Aa*La).applyfunc(sp.expand)
    check_zero(eta_projector**2-eta_projector, 'source_projector_idempotent')
    e = coeff_vector(1, F)
    proj0 = sp.eye(25)-A0*L0
    eta0 = proj0*e
    j = next(i for i, c in enumerate(eta0) if c != 0)
    ell0 = proj0[j, :]/eta0[j]
    ell = (ell0*SFi).applyfunc(sp.expand)
    check_zero(ell*Da, 'calibration_separator_all_columns')
    check_zero((ell*e)[0]-1, 'calibration_separator_source')
    qs = sp.Matrix(sp.symbols('q0:16'))
    check_zero((-ell*(Da*qs-kap*e))[0]-kap, 'calibration_literal_kappa_certificate')
    # Nonflat base change is checked by reducing every matrix identity modulo a^2.
    mod = lambda z: sp.rem(sp.Poly(sp.expand(z), a), sp.Poly(a*a, a)).as_expr()
    Dan = Da.applyfunc(mod)
    Can = Ca.applyfunc(mod)
    Ran = Ra.applyfunc(mod)
    Lan = La.applyfunc(mod)
    Aan = Dan*E
    check_zero((Dan*Can).applyfunc(mod), 'dual_number_kernel')
    check_zero((Ran*Can-sp.eye(2)).applyfunc(mod), 'dual_number_retraction')
    check_zero((Lan*Aan-sp.eye(14)).applyfunc(mod), 'dual_number_left_inverse')
    # The unit-corner hypothesis is real; nilpotent top coefficients are not units.
    Pe = x+a*x*x*y*y
    Qe = y-sp.Rational(2, 3)*a*x*y**3
    Je = sp.diff(Pe, x)*sp.diff(Qe, y)-sp.diff(Pe, y)*sp.diff(Qe, x)
    check_zero(mod(Je-1), 'nonunit_corner_keller_dual_number_control')
    check_zero(mod(Pe**2)-(x*x+2*a*x**3*y*y), 'nonunit_corner_extra_power')
    check_zero(mod(sp.diff(Pe, x)*sp.diff(a*x**3, y)
                   -sp.diff(Pe, y)*sp.diff(a*x**3, x)), 'nonunit_corner_extra_torsion_mode')
    # Full marks are not silently killed by the power quotient.
    marks = select([M.index((0, 0)), M.index((3, 3))], len(M))
    check_zero(marks*(E*Wa+Ca*Ra)-marks, 'all_affine_marks_retained')


def test_vertical() -> None:
    P = x+x*x*y*y
    M, F = rect(3, 3), rect(4, 4)
    G, H = rect(5, 5), rect(6, 6)
    s = P-lam
    DM, DG = jacobian_matrix(P, M, F), jacobian_matrix(P, G, H)
    sM = sp.Matrix.hstack(*[coeff_vector(s*x**i*y**j, G) for i, j in M])
    sF = sp.Matrix.hstack(*[coeff_vector(s*x**i*y**j, H) for i, j in F])
    C = sp.Matrix.hstack(*[coeff_vector(P**j, G) for j in range(3)])
    B = select([M.index((0, 0)), M.index((3, 3))], len(M))
    dminus = (sM.row_join(C)).col_join(
        (-DM).row_join(sp.zeros(len(F), 3))).col_join(
        (-B).row_join(sp.zeros(2, 3)))
    dzero = DG.row_join(sF).row_join(sp.zeros(len(H), 2))
    check_zero(dzero*dminus, 'vertical_d_squared')
    check_zero(DG*sM-sF*DM, 'vertical_chain_square')
    check_zero(DG*C, 'all_bounded_horizontal_numerators')
    # A prescribed numerator and every actual homogeneous correction are retained.
    q = coeff_vector(1+x*y+y**3, M)
    c = sp.Matrix([a, lam, a*lam])
    check_zero(dzero*(dminus*q.col_join(c)), 'vertical_boundary_cycle')


def koszul_matrices(fs: list) -> dict[int, sp.Matrix]:
    """Homological differentials d_k: exterior^k -> exterior^(k-1)."""
    s = len(fs)
    bases = {k: list(itertools.combinations(range(s), k)) for k in range(s+1)}
    out = {}
    for k in range(1, s+1):
        where = {I: j for j, I in enumerate(bases[k-1])}
        mat = sp.zeros(len(bases[k-1]), len(bases[k]))
        for col, I in enumerate(bases[k]):
            for j, i in enumerate(I):
                J = I[:j]+I[j+1:]
                mat[where[J], col] += (-1)**j*fs[i]
        out[k] = mat
    return out


def test_koszul_and_total() -> None:
    w, b, f, g, s, t = sp.symbols('w b f g s t')
    fs = [w-a, w*w, a*b-kap, b*b]
    K = koszul_matrices(fs)
    for k in range(2, len(fs)+1):
        check_zero(K[k-1]*K[k], 'koszul_d_squared')
    check_zero(w*w-(w+a)*(w-a)-a*a, 'nonlinear_graph_shear')
    ideal = sp.groebner([w-a, w*w], w, a)
    check_zero(ideal.reduce(a*a)[1], 'nilpotent_square_is_zero')
    check_true(ideal.reduce(a)[1] != 0, 'nilpotent_linear_class_survives')
    # Total sign oracle on V[-1..1] tensor K(f,g)[-2..0].
    Vdims = {-1: 1, 0: 2, 1: 1}
    Vd = {-1: sp.Matrix([s, -t]), 0: sp.Matrix([[t, s]])}
    Kdims = {-2: 1, -1: 2, 0: 1}
    Kh = koszul_matrices([f, g])
    Kd = {-2: Kh[2], -1: Kh[1]}
    bases = {n: [(p, q, i, j) for p in Vdims for q in Kdims if p+q == n
                 for i in range(Vdims[p]) for j in range(Kdims[q])]
             for n in range(-3, 2)}
    Td = {}
    for n in range(-3, 1):
        pos = {v: k for k, v in enumerate(bases[n+1])}
        mat = sp.zeros(len(bases[n+1]), len(bases[n]))
        for col, (p, q, i, j) in enumerate(bases[n]):
            if p in Vd:
                for ii in range(Vdims[p+1]):
                    mat[pos[(p+1, q, ii, j)], col] += Vd[p][ii, i]
            if q in Kd:
                sign = -1 if p % 2 else 1
                for jj in range(Kdims[q+1]):
                    mat[pos[(p, q+1, i, jj)], col] += sign*Kd[q][jj, j]
        Td[n] = mat
    for n in range(-3, 0):
        check_zero(Td[n+1]*Td[n], 'three_layer_total_d_squared')
    # Raw marked source is a boundary in the complete incidence total complex.
    T = sp.Matrix([a, b])
    beta = sp.Matrix([kap, 1])
    residual = T*w-beta
    check_zero(T*w-residual-beta, 'tautological_source_nullhomotopy')


def test_graph_contraction() -> None:
    """Independent monomial implementation of Euler's Koszul contraction."""
    n = 2
    # Monomials have key (polynomial exponents, exterior-index tuple).
    def add(out, key, c):
        out[key] = out.get(key, 0)+c
        if out[key] == 0:
            del out[key]
    def d(obj):
        out = {}
        for (alpha, I), c in obj.items():
            for j, i in enumerate(I):
                aa = list(alpha); aa[i] += 1
                add(out, (tuple(aa), I[:j]+I[j+1:]), (-1)**j*c)
        return out
    def h(obj):
        out = {}
        for (alpha, I), c in obj.items():
            total = sum(alpha)+len(I)
            if total == 0:
                continue
            for i in range(n):
                if alpha[i] and i not in I:
                    aa = list(alpha); aa[i] -= 1
                    sign = (-1)**sum(j < i for j in I)
                    J = tuple(sorted((i,)+I))
                    add(out, (tuple(aa), J), c*sign*sp.Rational(alpha[i], total))
        return out
    for alpha in itertools.product(range(5), repeat=n):
        for k in range(n+1):
            for I in itertools.combinations(range(n), k):
                obj = {(alpha, I): sp.Integer(1)}
                value = d(h(obj))
                for key, c in h(d(obj)).items():
                    add(value, key, c)
                expected = obj if sum(alpha)+len(I) else {}
                check_true(value == expected, 'graph_euler_contraction')


def test_charts_and_nilpotents() -> None:
    u, t, z = sp.symbols('u t z')
    rho, h = 5, 3
    for i, j in rect(3, 3):
        chart = sp.expand((1+u*t**rho)**i*t**(-h*j))
        for term in sp.Add.make_args(chart):
            powers = term.as_powers_dict()
            k, ell = int(powers.get(u, 0)), int(powers.get(t, 0))
            check_true((ell-rho*k) % h == 0, 'literal_deck_character')
        for ii in range(4):
            recovered = sum((-1)**(k-ii)*sp.binomial(k, ii)*sp.binomial(i, k)
                            for k in range(ii, 4))
            check_zero(recovered-(1 if ii == i else 0), 'binomial_inverse_all_rows')
    P, Q = x+x*x*y*y, 1+x*y+y**3+x**3*y**3
    pull = lambda f: sp.expand(f.subs({x: 1+u*t**rho, y: t**(-h)}, simultaneous=True))
    PP, QQ = pull(P), pull(Q)
    direct = sp.diff(PP, u)*sp.diff(QQ, t)-sp.diff(PP, t)*sp.diff(QQ, u)
    plane = sp.diff(P, x)*sp.diff(Q, y)-sp.diff(P, y)*sp.diff(Q, x)
    check_zero(direct+h*t**(rho-h-1)*pull(plane), 'ramified_chart_chain_rule')
    for term in sp.Add.make_args(sp.expand(direct)):
        powers = term.as_powers_dict()
        k, ell = int(powers.get(u, 0)), int(powers.get(t, 0))
        check_true((ell-rho*k-(rho-1)) % h == 0, 'jacobian_source_character')
    # Complete nilpotent contact calibration; equality, not radical membership.
    hh, kk = z*z+1, z**3+sp.Rational(3, 2)*z
    AA = (2*z*z-1)/3
    FF, GG = t*t*hh+lam*AA, t**3*kk+lam*t*z**3
    JJ = sp.expand(sp.diff(FF, z)*sp.diff(GG, t)-sp.diff(FF, t)*sp.diff(GG, z))
    BB = sp.expand(kk**2-hh**3)
    Delta = sp.expand(GG**2-FF**3-(t**6*BB+lam*t**4))
    check_zero(sp.Poly(JJ+3*t**4, lam).coeff_monomial(lam**0), 'contact_source_mod_square')
    check_zero(sp.Poly(JJ+3*t**4, lam).coeff_monomial(lam), 'contact_source_mod_square')
    check_zero(sp.Poly(Delta, lam).coeff_monomial(lam**0), 'contact_defect_mod_square')
    check_zero(sp.Poly(Delta, lam).coeff_monomial(lam), 'contact_defect_mod_square')
    check_zero(JJ+3*t**4-sp.Rational(4, 3)*lam**2*z**4, 'contact_quadratic_source_retained')
    check_true(sp.expand(Delta) != 0, 'contact_not_mislabelled_exact_over_polynomial_base')



def test_all_degree_sparse_separator() -> None:
    mu = sp.symbols('mu', nonzero=True)
    for aa in range(2, 5):
        for bb in range(1, 4):
            P = x+mu*x**aa*y**bb
            def functional(poly):
                answer = 0
                for (i, j), c in sp.Poly(sp.expand(poly), x, y).as_dict().items():
                    if i % (aa-1):
                        continue
                    k = i//(aa-1)
                    if j != bb*k:
                        continue
                    weight = (-1)**k*mu**(-k)
                    for v in range(k):
                        weight *= sp.Rational(v*bb+1, v*bb+aa)
                    answer += c*weight
                return sp.expand(answer)
            check_zero(functional(1)-1, 'all_degree_separator_source')
            ux = 1-aa*mu*x**(aa-1)*y**bb
            vy = sp.Rational(aa*aa, bb)*mu*x**(aa-2)*y**(bb+1)
            check_zero(ux*sp.diff(P, x)+vy*sp.diff(P, y)-1,
                       'all_degree_sparse_smoothness')
            for i, j in rect(6, 6):
                mon = x**i*y**j
                derivative = sp.diff(P, x)*sp.diff(mon, y)-sp.diff(P, y)*sp.diff(mon, x)
                check_zero(functional(derivative), 'all_degree_separator_monomial')


def main() -> None:
    tests: list[Callable[[], None]] = [test_split, test_vertical, test_koszul_and_total,
                                      test_graph_contraction, test_charts_and_nilpotents,
                                      test_all_degree_sparse_separator]
    for fn in tests:
        fn()
    print(json.dumps({'status': 'PASS', 'assertions': sum(COUNTS.values()),
                      'groups': dict(sorted(COUNTS.items())),
                      'scope': 'Exact formula/calibration regressions; not universal H9/H10',
                      'sympy_version': sp.__version__}, indent=2))


if __name__ == '__main__':
    main()
