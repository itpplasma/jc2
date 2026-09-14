#!/usr/bin/env python3
"""check_t11_two_n_independence.py -- T11, 14 September 2026.

Closes review items B2 and B3 of
controller-uniform/review-uniform-two-n-opus.md against section 5
("Rational completion and all odd degrees") of
uniform-two-n-emptiness-author-proof.md:

  B2 (checker independence): the shipped check_uniform_two_n_emptiness.py
     imports solve_chart_system_two_five_seven and is a consistency check,
     not an independent oracle.
  B3 (coverage): the shipped checker exercises the uniform pole-order step
     only through its n=7 specialization.

This script imports nothing from the lane (only sympy and sys) and builds
M, N, B1, B0, T, D and R_h directly from the section-5 definitions -- not
from the note's closed-form pole-order formulas (n+1)(3-b0)+1 and 9-b0,
which are only used below as the stated prediction to be verified, never
assumed. It also uses a different computational route from
controller-uniform/review_oracle_uniform_two_n_opus.py's own pole_order()
(polynomial min-degree extraction via Poly.monoms()): here the exact pole
order p at v=0 of a rational function f is proved by an exact symbolic
limit, lim_{v->0} f(v) v^p, which is finite and nonzero iff p is exactly
the pole order (too small a guess diverges, too large gives zero). This is
a second, independently coded verification of the same fact, not a rerun
of the oracle.

GENERAL ODD n STEP (restated here; this is what B3 asks to extend beyond
n=7). For every odd n = 2h+1 >= 3: after M is forced to a triple root
M = -(w-alpha)^3 (note, section 5, "rational primitive forces a triple
root"), set v = w-alpha, b0 = ord_{v=0} B1 in {0,1,2} with leading B1
coefficient beta != 0. Completing the square gives
    T = N + B1/(2M),   D = B0 - N B1/M - B1^2/(4M^2),
and the odd part of equation (O) is D' R_h(D) = kappa (w/M - T/M^2), with
R_h a degree-h polynomial in D of leading coefficient C(n/2,h) != 0 and
every lower odd constant free. Then, for every choice of the remaining
free coefficients (alpha, H, the coefficients of B0 and of B1 beyond its
leading term, and every lower R_h constant),
    ord_{v=0}(D)           = 6 - 2 b0
    ord_{v=0}(D')          = 7 - 2 b0
    ord_{v=0}(D' R_h(D))   = (n+1)(3-b0) + 1
    ord_{v=0}(w/M - T/M^2) = 9 - b0.
Equality of the last two forces n(3-b0) = 5, whose only odd solution with
b0 in {0,1,2} is (n,b0) = (5,2) (checked by the shipped checker for
n in {3,5,7,9}; this script extends the from-the-definitions check to
n = 9, 11, 13).

Since a fully symbolic computation with all seven free parameters kept
abstract is too expensive to finish in the required time budget at
n = 11, 13 (the review's own oracle, run once for the record, takes
several minutes on this route), the free parameters below are
instantiated at two disjoint sets of small, distinct nonzero rational
witnesses rather than left as unevaluated symbols. This is an exact
rational-witness check (never floating point), in the sense the project's
evidence rules call a regression, not a symbolic-for-all-parameters proof;
the universal statement already rests on the written weight/pole argument
of the note plus the independent oracle's fully symbolic n=9 and n=11
replay. Two disjoint witnesses per case guard against an accidental
cancellation at one specific point being mistaken for the generic pattern.

PREDICTIONS (stated before running, from the closed-form pole-order
formulas above; the computation must reproduce every one of these from
the definitions or FAIL):
    n= 9 (h=4): pole pairs (31,9), (21,8), (11,7) for b0 = 0,1,2
    n=11 (h=5): pole pairs (37,9), (25,8), (13,7)
    n=13 (h=6): pole pairs (43,9), (29,8), (15,7)
All six pairs at n = 11, 13 are unequal (n(3-b0)=5 has no odd solution for
n in {11,13}); the n=9 pairs reproduce the note's own recorded
(31,9),(21,8),(11,7). Runtime target: well under one minute.
"""
import sys
import sympy as S

v = S.symbols('v')

NCHK = 0
FAILS = []


def chk(cond, label):
    global NCHK
    NCHK += 1
    print(('PASS ' if cond else 'FAIL ') + label)
    if not cond:
        FAILS.append(label)


def exact_order(expr, order, label):
    """Prove ord_{v=0}(expr) == order exactly by an exact symbolic limit:
    expr*v**order must be finite and nonzero at v=0. Independent of the
    Poly.monoms() degree-extraction technique used by the oracle's own
    pole_order()."""
    val = S.limit(S.together(expr) * v**order, v, 0)
    bad = {S.oo, -S.oo, S.zoo, S.nan}
    ok = (val not in bad) and (val != 0)
    chk(ok, label + ('  [limit = %s]' % val))
    return ok


def build(b0, alpha, H, C0, C1, beta, p1, p2):
    """M, N, B1, B0, T, D exactly from the section-5 definitions, at
    concrete rational values of the free coefficients."""
    M = -v**3
    N = -v**2 + alpha * v + H
    if b0 == 0:
        B1 = beta + p1 * v + p2 * v**2
    elif b0 == 1:
        B1 = beta * v + p1 * v**2
    else:
        B1 = beta * v**2
    B0 = C0 + C1 * v
    T = S.together(N + B1 / (2 * M))
    D = S.together(B0 - N * B1 / M - B1**2 / (4 * M**2))
    return M, N, B1, B0, T, D


def Rh(D, n, deltas):
    """R_h(D) = sum_{j=0}^h delta_{2j+1} C(j+1/2,j) D^j, delta_n = 1,
    exactly the note's section-5 definition (deltas holds the h free
    lower constants delta_1,...,delta_{2h-1})."""
    h = (n - 1) // 2
    val = S.binomial(S.Rational(n, 2), h) * D**h
    for j in range(h):
        val += deltas[j] * S.binomial(S.Rational(2 * j + 1, 2), j) * D**j
    return val


# Two disjoint exact-rational witnesses for (alpha, H, C0, C1, beta, p1, p2).
WITNESSES = [
    dict(alpha=S.Rational(2), H=S.Rational(3), C0=S.Rational(5),
         C1=S.Rational(7), beta=S.Rational(17), p1=S.Rational(11),
         p2=S.Rational(13)),
    dict(alpha=S.Rational(-3, 2), H=S.Rational(1, 4), C0=S.Rational(-2, 5),
         beta=S.Rational(9, 2), C1=S.Rational(4, 3), p1=S.Rational(-5, 6),
         p2=S.Rational(6, 7)),
]


def main():
    predictions = {
        9: [(31, 9), (21, 8), (11, 7)],
        11: [(37, 9), (25, 8), (13, 7)],
        13: [(43, 9), (29, 8), (15, 7)],
    }
    for n in (9, 11, 13):
        h = (n - 1) // 2
        for b0 in (0, 1, 2):
            pred_ORh, pred_rhs = predictions[n][b0]
            chk(pred_ORh == (n + 1) * (3 - b0) + 1 and pred_rhs == 9 - b0,
                'n=%d b0=%d: stated prediction matches the closed-form '
                'formula' % (n, b0))
            for wi, wparams in enumerate(WITNESSES):
                M, N, B1, B0, T, D = build(b0, **wparams)
                exact_order(D, 6 - 2 * b0,
                            'n=%d b0=%d witness=%d: ord(D)=%d' %
                            (n, b0, wi, 6 - 2 * b0))
                Dp = S.diff(D, v)
                exact_order(Dp, 7 - 2 * b0,
                            'n=%d b0=%d witness=%d: ord(D\')=%d' %
                            (n, b0, wi, 7 - 2 * b0))
                deltas = [S.Rational(1, j + 2) for j in range(h)]
                R = Rh(D, n, deltas)
                exact_order(S.together(Dp * R), pred_ORh,
                            'n=%d b0=%d witness=%d: ord(D\' R_%d(D))=%d' %
                            (n, b0, wi, h, pred_ORh))
                rhs = S.together((v + wparams['alpha']) / M - T / M**2)
                exact_order(rhs, pred_rhs,
                            'n=%d b0=%d witness=%d: ord(w/M-T/M^2)=%d' %
                            (n, b0, wi, pred_rhs))
            chk(pred_ORh != pred_rhs,
                'n=%d b0=%d: pole orders differ (%d != %d); kappa=0 forced, '
                'no solution' % (n, b0, pred_ORh, pred_rhs))
    extra = [(n, b0) for n in (9, 11, 13) for b0 in (0, 1, 2)
             if n * (3 - b0) == 5]
    chk(extra == [],
        'n in {9,11,13}: n(3-b0)=5 (the equality condition of (O)) has no '
        'solution -- extends the shipped checker\'s n in {3,5,7,9} '
        'arithmetic to n = 9, 11, 13')
    print('checks', NCHK, 'failures', len(FAILS))
    if FAILS:
        for f in FAILS:
            print('FAIL:', f)
        sys.exit(1)
    print('ALL CHECKS PASS', NCHK)
    sys.exit(0)


if __name__ == '__main__':
    main()
