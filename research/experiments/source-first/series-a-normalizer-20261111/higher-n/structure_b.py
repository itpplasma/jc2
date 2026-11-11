# Structure of the conditions u_k(b, lam), 2n+2 <= k <= 4n+2, over GF(p) (exact, Singular std).
# usage: python3 structure_b.py nmax [p] [nmax_hom] [nmax_windows]
import sys, time
from sage.all import GF, QQ, PolynomialRing, prod, ZZ
from common import conditions_beta
nmax = int(sys.argv[1]); p = int(sys.argv[2]) if len(sys.argv) > 2 else 65521
nmax_hom = int(sys.argv[3]) if len(sys.argv) > 3 else nmax
nmax_win = int(sys.argv[4]) if len(sys.argv) > 4 else nmax
F = GF(p)
def gb(R, gens): return R.ideal(R.ideal(gens).groebner_basis('libsingular:std'))
for n in range(1, nmax + 1):
    t0 = time.time()
    R, w, u, gens = conditions_beta(n, F, homog=True); lam = R.gens()[-1]
    Ra, wa, ua, gensa = conditions_beta(n, F, homog=False)
    ks = list(range(2 * n + 2, 4 * n + 3))
    print('n=%d  GF(%d)  conditions k=%d..%d' % (n, p, ks[0], ks[-1]))
    if n <= nmax_hom:
        J = gb(R, gens)
        hs = J.hilbert_series(grading=w)          # weighted
        num = hs.numerator(); den = hs.denominator()
        assert den == 1 or den.degree() == 0
        coeffs = (num / den).numerator().list() if den != 1 else num.list()
        coeffs = [ZZ(c) for c in coeffs]
        # nilpotency index of lam in the quotient
        N = 1
        while J.reduce(lam**N) != 0: N += 1
        print('  homogeneous quotient GF(p)[b,lam]/J: dim %d, vdim %d, top nonzero weight %d, smallest N with lam^N in J: %d'
              % (J.dimension(), sum(coeffs), len(coeffs) - 1, N))
        print('  Hilbert function by weight: %s' % coeffs)
    Tt = gb(R, [f.subs({lam: 0}) for f in gens] + [lam])
    print('  leading forms (lam=0): dim %d, vdim %s' % (Tt.dimension(), Tt.vector_space_dimension() if Tt.dimension() == 0 else None))
    # windows of n consecutive conditions (square subsystems)
    for s in (range(0, n + 2) if n <= nmax_win else []):
        sub = gensa[s:s + n]; subh = gens[s:s + n]
        I = gb(Ra, sub); d = I.dimension()
        vd = I.vector_space_dimension() if d == 0 else None
        top = gb(R, [f.subs({lam: 0}) for f in subh] + [lam]).dimension()
        bez = prod(2 * k for k in ks[s:s + n]) / prod(2 * i + 1 for i in range(1, n + 1))
        extra = ''
        if d == 0:
            # how many of its solutions (with multiplicity) satisfy each further single condition
            cnt = []
            for j, f in enumerate(gensa):
                if s <= j < s + n: continue
                Ij = gb(Ra, list(I.gens()) + [f]); dj = Ij.dimension()
                cnt.append((ks[j], 0 if dj < 0 else Ij.vector_space_dimension()))
            extra = '; common solutions with one more condition u_k: %s' % cnt
        print('  square subsystem k=%d..%d: affine dim %d, solutions with multiplicity %s; weighted Bezout number %s; leading forms only zero solution: %s%s'
              % (ks[s], ks[s + n - 1], d, vd, bez, top == 0, extra))
    # smallest number of first conditions that is inconsistent
    for m in (range(1, 2 * n + 2) if n <= nmax_win else []):
        if list(Ra.ideal(gensa[:m]).groebner_basis('libsingular:std')) == [Ra(1)]:
            print('  the first %d conditions (k=%d..%d) are already inconsistent' % (m, ks[0], ks[m - 1])); break
    for m in (range(1, 2 * n + 2) if n <= nmax_win else []):
        if list(Ra.ideal(gensa[-m:]).groebner_basis('libsingular:std')) == [Ra(1)]:
            print('  the last %d conditions (k=%d..%d) are already inconsistent' % (m, ks[-m], ks[-1])); break
    print('  (%.1fs)' % (time.time() - t0)); sys.stdout.flush()
