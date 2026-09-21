#!/usr/bin/env python3
"""Exact crossing analysis on ray k for p = t^4 + 4t, real q (single bad point
at t = -1).  On ray k, G_j = Im[(Y_j - Y_-) conj(Y_+ - Y_-)] satisfies
    G_3 = d (alpha + b beta),   G_4 = d (alpha - b beta),   alpha, beta in Q(sqrt3)(s),
(d, b > 0 on the open interval), so G_3 G_4 = d^2 (alpha^2 - b^2 beta^2).
For each real root s_c of the cofactor of N in (-2, -rho]:
  * refine an isolating interval [lo, hi] (rational endpoints);
  * certify alpha, beta have constant nonzero sign on [lo, hi] (norm root count);
  * decide G_3(s_c) = 0 (crossing by Y_3) iff sign(alpha) = -sign(beta);
  * report the chord parameter lambda at the crossing (mpmath, 50 digits at the
    interval midpoint; numerical, error < width * Lipschitz);
  * certify the sign of alpha^2 - b^2 beta^2 on (s_c, -rho] (exact evaluation
    at a rational point plus root-freeness): negative = Y_3, Y_4 on opposite
    sides of the chord line after the crossing.
Recall (02-result.md section 1): on ray 1, Y_3 -> Y(-rho) (cusp-spine endpoint,
acquired) and Y_4 -> Y(-rho zeta^2); on ray 2 the roles are exchanged.
Worker SI-deepest-residual, 21 Sep 2026.  Evidence only."""
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', 'sage'))
import sympy
from sympy import Poly, QQ, Rational, expand, sqrt
from deepest_separation_directions import T
from si_corridor_certificate import reduce_poly, zeta_pow, s, b, d, w3, ii, RHO_UB, B2

def G3_parts(q, k):
    zk, zkc = zeta_pow(k), zeta_pow(-k)
    zp, zm = (s + d)/2, (s - d)/2
    Ym, Ypc, Ymc = q.subs(T, zk*zm), q.subs(T, zkc*zp), q.subs(T, zkc*zm)
    Y3 = q.subs(T, zk*(-s/2 + ii*b))
    red = reduce_poly(expand((Y3 - Ym) * (Ypc - Ymc)))
    im = {kk: v for kk, v in red.items() if kk[0] == 1}
    assert all(kk[3] == 1 for kk in im), im.keys()          # G_3 = d * (...)
    alpha = sympy.cancel(im.get((1, 0, 0, 1), 0) + sqrt(3) * im.get((1, 1, 0, 1), 0))
    beta = sympy.cancel(im.get((1, 0, 1, 1), 0) + sqrt(3) * im.get((1, 1, 1, 1), 0))
    return alpha, beta

def sign_Qsqrt3(expr, sval):
    """Exact sign of a0 + a1*sqrt3 (a0,a1 rational) at rational s."""
    v = sympy.nsimplify(sympy.expand(expr.subs(s, sval)))
    a0, a1 = v.as_independent(sqrt(3))[0], v.coeff(sqrt(3))
    a0 = Rational(a0); a1 = Rational(a1)
    if a1 == 0: return int(sympy.sign(a0))
    if a0 == 0: return int(sympy.sign(a1))
    if sympy.sign(a0) == sympy.sign(a1): return int(sympy.sign(a0))
    return int(sympy.sign(a0)) if a0**2 > 3*a1**2 else int(sympy.sign(a1))

def norm_poly(expr):
    """Norm_{Q(sqrt3)/Q} of a0(s)+a1(s)sqrt3 as a Poly numerator in s."""
    e = sympy.expand(expr)
    a1 = e.coeff(sqrt(3)); a0 = sympy.expand(e - a1*sqrt(3))
    num, den = sympy.fraction(sympy.cancel(a0**2 - 3*a1**2))
    return Poly(num, s, domain=QQ), Poly(den, s, domain=QQ)

def analyse_ray(q, k, verbose=True):
    import mpmath
    alpha, beta = G3_parts(q, k)
    Nn, Nd = norm_poly(alpha**2 - B2*beta**2)               # numerator of Norm(G3 G4 / d^2)
    Np = Nn
    m = 0
    while Np.eval(-2) == 0:
        Np = Poly(sympy.quo(Np.as_expr(), s + 2), s, domain=QQ); m += 1
    roots = Np.intervals(inf=-2, sup=RHO_UB, eps=Rational(1, 10**14))
    out = []
    an, _ = norm_poly(alpha); bn, _ = norm_poly(beta)
    for (lo, hi), mult in roots:
        rec = dict(interval=(lo, hi), mult=mult)
        rec['alpha_roots_in_interval'] = an.count_roots(lo, hi)
        rec['beta_roots_in_interval'] = bn.count_roots(lo, hi)
        sa, sb = sign_Qsqrt3(alpha, lo), sign_Qsqrt3(beta, lo)
        rec['sign_alpha'], rec['sign_beta'] = sa, sb
        rec['vanishing'] = 'G_3 (Y_3 crosses)' if sa == -sb else 'G_4 (Y_4 crosses)'
        # chord parameter numerically at midpoint
        mpmath.mp.dps = 50
        sv = mpmath.mpf((lo + hi) / 2)
        dd = mpmath.sqrt(-(sv**3 + 8) / sv); bb = mpmath.sqrt((sv**3 - 8) / (4*sv))
        zeta = mpmath.exp(2j*mpmath.pi*k/3)
        qc = [mpmath.mpf(sympy.Rational(c)) for c in Poly(q, T).all_coeffs()]
        Y = lambda zz: mpmath.polyval(qc, zeta*zz)
        Yp, Ym = Y((sv + dd)/2), Y((sv - dd)/2)
        lam = [(Y(-sv/2 + sg*1j*bb) - Ym) / (Yp - Ym) for sg in (1, -1)]
        rec['u_at_crossing'] = float((16 - sv**6) / (4*sv**2))
        rec['lambda_3'] = mpmath.nstr(lam[0], 12); rec['lambda_4'] = mpmath.nstr(lam[1], 12)
        # sign after the crossing up to -rho: exact at s1 = -1.5875 (> hi required)
        s1 = Rational(-15875, 10000)
        rec['roots_between_hi_and_-1.5874'] = Np.count_roots(hi, RHO_UB)
        rec['sign_G3G4_after'] = sign_Qsqrt3(sympy.cancel(alpha**2 - B2*beta**2), s1) if hi < s1 else 'n/a'
        rec['sign_G3G4_before(-1.9)'] = sign_Qsqrt3(sympy.cancel(alpha**2 - B2*beta**2), Rational(-19, 10)) if lo > Rational(-19, 10) else 'n/a'
        out.append(rec)
    if verbose:
        print(f"  ray {k}: fold order {m}, cofactor degree {Np.degree()}, roots in (-2,-1.5874]: {len(roots)}")
        for rec in out:
            for kk, v in rec.items(): print(f"     {kk}: {v}")
    return out

if __name__ == '__main__':
    from si_residual_folds import residual_member
    lam = Rational(sys.argv[1]) if len(sys.argv) > 1 else Rational(3)
    q, Qt, *_ = residual_member(5, lam=lam)
    print(f"s=5 member lam={lam}: q = {q}")
    for k in (1, 2):
        analyse_ray(q, k)
