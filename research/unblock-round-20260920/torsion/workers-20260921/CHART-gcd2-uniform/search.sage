# search.sage -- Lemma E box search for constant-leading pairs of Z-degrees (d,N) with prescribed
# top face A_0 = H_0^{d'} (H_0 given as a polynomial in Z,u) at weight w, all lower coefficients of A
# free within the weight bounds (deg a_i <= floor((d-i) w) minus the top-face part), constants c_k
# (d ∤ k) free, c_N = 1. Conditions: K_1..K_{d-2} in C. Saturate by rho != 0 (coefficients of J) or by a
# nondegeneracy product. Reports minimal primes, dims, J on each, and a rational member when available.
# Usage: sage search.sage CASE   (cases defined in CASES below; see receipt.txt for the runs)
import sys
from sage.all import *
load("kengine.sage")
load("kengine2.sage")

CASES = {
 # name: (d, N, w, H0 as lambda (Z,u), extra degree caps {i: deg cap} or None, saturation mode, translation-kill index)
 '46w2':  (4, 6,  2, lambda Z, u: Z**2 + u**4, None, 'rho', (2, 3)),   # control: Theorem 46 family (t4_reduced 3 superset)
 '46w1':  (4, 6,  1, lambda Z, u: Z**2 + u**2, None, 'rho', (2, 1)),   # control: empty (parity)
 '410w1': (4, 10, 1, lambda Z, u: Z**2 + u**2, None, 'rho', (2, 1)),
 '410w2': (4, 10, 2, lambda Z, u: Z**2 + u**4, None, 'rho', (2, 3)),
 '68w1':  (6, 8,  1, lambda Z, u: Z**2 + u**2, None, 'rho', (4, 1)),
 '610w1': (6, 10, 1, lambda Z, u: Z**2 + u**2, None, 'rho', (4, 1)),
 '69w1a': (6, 9,  1, lambda Z, u: (Z - u)**2 * (Z + 2*u), None, 'rho', (4, 1)),  # Heitmann-admissible face
 '69w1b': (6, 9,  1, lambda Z, u: Z**3 - u**2 * Z, None, 'rho', (4, 1)),      # squarefree H (3 clusters); h_0 = 0
 '69w1c': (6, 9,  1, lambda Z, u: Z**3 + u**3, None, 'rho', (3, 2)),          # squarefree H, h_1 = 0
 '812w1': (8, 12, 1, lambda Z, u: (Z**2 + u**2)**2, None, 'rho', (6, 1)),   # H = (Z^2+u^2)^2 (two 4-clusters)
 '812w1b':(8, 12, 1, lambda Z, u: (Z - u)**3 * (Z + 3*u), None, 'rho', (6, 1)),
}

def run(case, timeout_note=''):
    d, N, w, H0f, caps, satmode, (tk_i, tk_deg) = CASES[case]
    g = gcd(d, N); dp = d // g
    w = QQ(w)
    # top face
    S = PolynomialRing(QQ, ['Z', 'u']); Zs, us = S.gens()
    H0 = H0f(Zs, us)
    assert H0.degree(Zs) == g
    A0 = H0**dp
    # unknown coefficients: a_i(u) = (top-face part) + sum_{n <= floor((d-i)w) - 1 ... } free
    names = []; spec = {}
    for i in range(d - 1):          # a_{d-1} = 0 (depressed) -- check top face is depressed
        top = A0.coefficient({Zs: i})   # polynomial in u
        cap = ceil((d - i) * w) - 1     # strictly below the top weight (d-i) w
        if caps and i in caps:
            cap = min(cap, caps[i])
        spec[i] = (top, cap)
        for n in range(cap + 1):
            if (i, n) == (tk_i, tk_deg):
                continue            # killed by u-translation
            names.append('a%d_%d' % (i, n))
    assert A0.coefficient({Zs: d - 1}) == 0
    cks = [k for k in range(1, N) if k % d != 0]
    names += ['c%d' % k for k in cks]
    P = PolynomialRing(QQ, names); gd = dict(zip(names, P.gens()))
    Pu = PolynomialRing(P, 'u'); u = Pu.gen()
    a = {}
    for i in range(d - 1):
        top, cap = spec[i]
        ai = Pu(sum(QQ(top.coefficient({us: n})) * u**n for n in range(top.degree(us) + 1))) if top != 0 else Pu(0)
        for n in range(cap + 1):
            if (i, n) == (tk_i, tk_deg):
                continue
            ai += gd['a%d_%d' % (i, n)] * u**n
        a[i] = ai
    a[d - 1] = Pu(0)
    c = {k: gd['c%d' % k] for k in cks}; c[N] = P(1)
    print("case %s: (d,N)=(%d,%d) w=%s H0=%s  #vars=%d" % (case, d, N, w, H0, len(names)))
    t0 = cputime()
    R, gsym, csym, Kgen, pw = K_formulas(d, N)
    K = substitute(R, gsym, d, N, Kgen, a, c)
    eqs = []
    for j in range(1, d - 1):
        eqs += nonconst_coeffs(K[j])
    eqs = [e for e in eqs if e != 0]
    print("  K computed (cpu %.1fs); #eqs=%d" % (cputime() - t0, len(eqs)))
    PZ = PolynomialRing(Pu, 'Z'); Z = PZ.gen()
    A = Z**d + sum(a[i] * Z**i for i in a)
    B = B_from(R, gsym, d, N, pw, a, c, Z)
    J = jac(A, B, Z, PZ(u))
    rho = J[0]                       # Z^0 coefficient, in Pu
    I = P.ideal(eqs)
    if satmode == 'rho':
        sat = P.ideal([rho[n] for n in range(rho.degree() + 1) if rho[n] != 0])
    else:
        sat = P.ideal([satmode(gd)])
    t0 = cputime()
    Isat = I.saturation(sat)[0]
    print("  saturated by %s (cpu %.1fs): trivial: %s" % ('rho!=0' if satmode == 'rho' else 'nondeg', cputime() - t0, P(1) in Isat))
    if P(1) in Isat:
        return
    comps = Isat.minimal_associated_primes()
    print("  minimal primes: %d" % len(comps))
    for ci, Q in enumerate(comps):
        gb = Q.groebner_basis()
        print("  --- component %d: dim %d, %d generators" % (ci, Q.dimension(), len(gb)))
        print("      J has Z-degree 0 mod component:", all(Q.reduce(cf[n]) == 0 for cf in J.list()[1:] for n in range(cf.degree() + 1)))
        rr = [Q.reduce(rho[n]) for n in range(rho.degree() + 1)]
        degs = [n for n in range(len(rr)) if rr[n] != 0]
        print("      deg_u rho on component: %s (nonzero coefficient indices %s)" % (max(degs) if degs else None, degs))
        if len(gb) <= 40:
            for gg in gb:
                print("      ", gg)
        else:
            print("       (generators omitted, see log)")

run(sys.argv[1])
