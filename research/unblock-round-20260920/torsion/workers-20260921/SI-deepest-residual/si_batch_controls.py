#!/usr/bin/env python3
"""Batch: exact certificates + tool data for s=5 family members and mutations.
Worker SI-deepest-residual, 21 Sep 2026.  Evidence only."""
import sys, os, time
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', 'sage'))
import sympy
from sympy import Rational, Poly, gcd, diff, factor_list, symbols
from deepest_separation_directions import analyse, T
from si_residual_folds import residual_member, profile, P
from si_corridor_certificate import certify, chord_norm, s as S, RHO_UB

def crossing_detail(q, k):
    """For a failing ray: isolate real roots of the cofactor of N in [-2,-rho] and
    report the numeric chord parameter lambda_j at each root (Re in (0,1) = crossing)."""
    import numpy as np
    N, _ = chord_norm(q, k)
    num, den = sympy.fraction(N)
    Np = Poly(num, S, domain=sympy.QQ)
    while Np.eval(-2) == 0: Np = Poly(sympy.quo(Np.as_expr(), S + 2), S, domain=sympy.QQ)
    roots = [r for r in Np.intervals(inf=-2, sup=RHO_UB)]
    out = []
    ZETA = np.exp(2j*np.pi/3)
    qc = [float(c) for c in Poly(q, T).all_coeffs()]
    for (lo, hi), mult in roots:
        sv = float((lo + hi) / 2)
        dd = np.sqrt(-(sv**3 + 8) / sv); bb = np.sqrt((sv**3 - 8) / (4*sv))
        u = -((sv**3 + 4) / (2*sv)) * ((sv**3 - 4) / (2*sv))
        Y = lambda zz: np.polyval(qc, ZETA**k * zz)
        Yp, Ym = Y((sv + dd)/2), Y((sv - dd)/2)
        lam = [(Y(-sv/2 + sg*1j*bb) - Ym) / (Yp - Ym) for sg in (1, -1)]
        out.append((f"s in [{float(lo):.6f},{float(hi):.6f}]", f"u={u:.5f}", [f"{l:.6f}" for l in lam]))
    return out

def run(name, q, detail=False):
    t0 = time.time()
    print(f"=== {name}\n   q = {q}")
    pr = profile(P, q)
    print(f"   profile: gcd(p',q')={pr['gcd_pq']} cusp-res-exp={pr['res_factor_at_cusp']} nodes={pr['nodes']} R sqfree={pr['R_squarefree']} R coprime p'={pr['R_coprime_pprime']} birational={pr['birational']}")
    res = analyse(P, q, verbose=False)
    print(f"   tool: e_d={res['e_d']} bad={res['bad']} dimV_inf={res['dimVinf']} dimV={res['dimV']} shears={res['shears']} nonshear(V)={res['nonshearV']}")
    out = certify(q, verbose=False)
    print("   " + " ".join(f"{k}={v}" for k, v in out.items()))
    if detail and not out['CERTIFIED']:
        for k in (1, 2):
            if out[f'C4_ray{k}_roots_in_[-2,-1.5874]'] > 0:
                print(f"   ray {k} root detail:", crossing_detail(q, k))
    print(f"   time {time.time()-t0:.1f}s")
    sys.stdout.flush()

if __name__ == '__main__':
    which = sys.argv[1:] or ['lam-1', 'lam1', 'lam3', 'lam10', 'nu1zero', 'nondeepest']
    for w in which:
        if w.startswith('lam'):
            lam = Rational(w[3:])
            q, Qt, k, free, top = residual_member(5, lam=lam)
            run(f"s=5 residual family, a3=lam={lam}, Qt={Qt}, top[v^3]={top.subs(free[0], lam) if free else top}", q, detail=True)
        elif w == 'nu1zero':
            q, Qt, *_ = residual_member(5, lam=Rational(10, 3))
            run(f"MUTATION nu_1=0: s=5, lam=10/3, Qt={Qt}", q, detail=True)
        elif w == 'nondeepest':
            q, *_ = residual_member(5, lam=0)
            run("MUTATION non-deepest: s=5 lam=0 member + (t+1)^2", q + (T + 1)**2, detail=True)
