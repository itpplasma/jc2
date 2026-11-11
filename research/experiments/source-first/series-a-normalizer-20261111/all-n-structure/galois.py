# Galois structure of the solutions of (III) of exact degree d.
# w = eliminant of x = g_1 = U'(0) - K'(0) (msolve parametrization; exact for d <= 5, rational reconstruction
# for d = 6). The sign eps = (k_d/u_d) sqrt(3/(2(d+1))) in {+1,-1} splits the 2m solutions (m = Catalan(d-1))
# into two halves. rho := k_d/u_d is a polynomial in x modulo w with rho^2 = 2(d+1)/3 (checked exactly over Q
# for d <= 5, modulo every prime used for d = 6).
# For primes p (w squarefree of full degree mod p, parametrization p-integral, 2(d+1)/3 a square mod p) the
# irreducible factors phi of w mod p are sorted by the constant value +s or -s of rho mod phi: their degrees are
# the cycle type of Frob_p on each half (Dedekind). Frob_p then lies in the subgroup H fixing the sign field.
# Consequences checked, per half when the sign field is Q (d = 5; halves labelled by the rational value of rho),
# otherwise on the pooled types (an element outside H swaps the halves, so H acts on them by conjugate groups):
#   (T) an m-cycle occurs  => H is transitive on each half (w irreducible over the sign field);
#   (J) some type contains a cycle of prime length q, m/2 < q <= m-3, all other cycle lengths prime to q
#       => a power is a q-cycle; transitive + q-cycle with q > m/2 => primitive; Jordan => H|half >= A_m;
#   (O) an odd permutation (type with an odd number of even-length cycles) occurs => H|half = S_m.
#   For m = 5: transposition + 4-cycle + (T) => S_5.  For m <= 2 nothing to check.
#   (P) a Frobenius whose permutations of the two halves have different signs => the subgroup H fixing the sign
#       field, a subdirect product of S_m x S_m, is all of S_m x S_m (Goursat; S_m has only the quotients S_m, C_2, 1,
#       and a graph of an automorphism would give equal cycle types).
# For d = 4 also: w_4 divides the eliminant of g_1 on all 70 solutions of degree <= 4 exactly once (Groebner basis
# over Q), so its roots are all solutions of exact degree 4.
# usage: python3 galois.py dmin dmax msolve_dir nprimes
import sys, os
from collections import Counter
from sage.all import QQ, GF, PolynomialRing, catalan_number, Primes, is_prime
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from padic_clusters import load

def coords_mod(P, w, wp, names, prm, d, ring, wq):
    """g_j and U, K coefficients in ring = F[x] (or Q[x]) modulo wq"""
    x = ring.gen()
    inv = ring(wp).inverse_mod(wq)
    g = {'g1': x}
    for nm, (v, c) in zip(names[:-1], prm):
        g[nm] = (-ring(P(v[1])) * inv * ring.base_ring()(1 / QQ(c))) % wq
    gl = [ring(0)] + [g['g%d' % j] for j in range(1, d + 1)]
    u = [ring(1)]
    for k in range(1, d + 1):
        Sk = sum((u[i] * u[k - i] for i in range(1, k)), ring(0))
        Gk = sum((gl[i] * u[k - i] for i in range(1, k + 1)), ring(0))
        G2 = sum((gl[i] * gl[k - i] for i in range(1, k)), ring(0))
        rhs = 6 * Gk - 3 * gl[k] - 3 * G2 + (3 if k == 1 else 0) - (1 - k) * Sk
        u.append((rhs * ring.base_ring()(QQ(1) / (1 - 2 * k))) % wq)
    kd = (u[d] - gl[d]) % wq
    rho = (kd * u[d].inverse_mod(wq)) % wq
    return rho

dmin, dmax, wd, npr = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3], int(sys.argv[4])
for d in range(dmin, dmax + 1):
    P, w, wp, names, prm = load(d, wd)
    m = catalan_number(d - 1)
    fq = w.factor()
    line = 'd=%d: m = Catalan(d-1) = %d; w has degree %d, factor degrees over Q %s' % (d, m, w.degree(), [f.degree() for f, e in fq])
    if d == 4:   # completeness: w_4 divides the eliminant of g_1 on all 70 solutions (Groebner basis over Q) once
        sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'higher-n'))
        from common import conditions_g
        from sage.all import matrix
        Ra, wa, ua, gensa = conditions_g(d, QQ, homog=False)
        I = Ra.ideal(Ra.ideal(gensa).groebner_basis('libsingular:std')); Bn = I.normal_basis()
        idx = {mo: i for i, mo in enumerate(Bn)}; M = matrix(QQ, len(Bn), len(Bn))
        for i, mo in enumerate(Bn):
            f = I.reduce(Ra.gens()[0] * mo)
            for c, mon in zip(f.coefficients(), f.monomials()): M[i, idx[mon]] = c
        cp = P(M.charpoly('x'))
        print('d=4: all solutions: %d; w_4 divides their eliminant exactly once: %s' % (len(Bn), cp % w == 0 and (cp // w) % w != 0))
    if d <= 5:
        rho = coords_mod(P, w, wp, names, prm, d, P, w)
        line += '; rho^2 = 2(d+1)/3 mod w exactly over Q: %s' % (((rho * rho - QQ(2 * (d + 1)) / 3) % w) == 0)
    print(line)
    bad = w.denominator() * w.leading_coefficient().numerator() * 2 * 3
    for v, c in prm: bad *= QQ(c).numerator()
    qq = QQ(2 * (d + 1)) / 3
    rational = qq.is_square()   # sign field Q (d = 5): halves labelled consistently by rho = +sqrt(qq) / -sqrt(qq)
    types = {'+': Counter(), '-': Counter()}; n = 0; rho_ok = True; same = 0; sgnmis = 0
    for p in Primes():
        if n >= npr: break
        if p < 5 or bad % p == 0: continue
        if any(P(v[1]).denominator() % p == 0 for v, c in prm) or wp.denominator() % p == 0: continue
        Fp = GF(p); Pp = PolynomialRing(Fp, 'x')
        wpp = Pp(w)
        if wpp.degree() != w.degree() or not wpp.is_squarefree(): continue
        two = Fp(2 * (d + 1)) / 3
        if not two.is_square(): continue
        try:
            rp = coords_mod(P, w, wp, names, prm, d, Pp, wpp)
        except (ZeroDivisionError, ValueError, ArithmeticError):
            continue
        rho_ok = rho_ok and ((rp * rp - two) % wpp == 0)
        s = Fp(qq.sqrt()) if rational else two.sqrt()
        halves = {s: [], -s: []}
        for f, e in wpp.factor():
            val = rp % f
            halves[Fp(val[0]) if val != 0 else Fp(0)].append(f.degree())
        for key, lab in ((s, '+'), (-s, '-')):
            types[lab][tuple(sorted(halves[key], reverse=True))] += 1
        same += sorted(halves[s]) == sorted(halves[-s])
        par = lambda t: sum(c - 1 for c in t) % 2
        sgnmis += par(halves[s]) != par(halves[-s])
        n += 1
    if not rational:   # some Galois element swaps the halves: the two image groups are conjugate, pool the types
        pooled = types['+'] + types['-']; groups = {'both halves (pooled)': pooled}
    else:
        groups = {'half rho = +%s' % qq.sqrt(): types['+'], 'half rho = -%s' % qq.sqrt(): types['-']}
    allt = types['+'] + types['-']
    print('   %d primes used; rho^2 = 2(d+1)/3 modulo all of them: %s; halves of equal size m: %s' % (
        n, rho_ok, all(sum(t) == m for t in allt)))
    print('   primes with the same cycle type on both halves: %d; with different signs on the two halves: %d' % (same, sgnmis))
    ok_all = True
    for lab, ty in groups.items():
        T = ty[(m,)] > 0
        J = [t for t in ty if any(is_prime(q) and 2 * q > m and q <= m - 3 and t.count(q) == 1 and all(c % q != 0 for c in t if c != q) for q in t)]
        O = [t for t in ty if sum(1 for c in t if c % 2 == 0) % 2 == 1]
        tr = ty[tuple([2] + [1] * (m - 2))] > 0 if m >= 2 else False
        c4 = ty[(m - 1, 1)] > 0 if m >= 3 else False
        print('   %s: %d distinct types; (T) m-cycle: %s; (J) Jordan types: %s; (O) odd types: %s; transposition: %s; (m-1)-cycle: %s' % (
            lab, len(ty), T, [list(t) if len(t) < 8 else '%s...' % list(t[:4]) for t in J[:3]],
            [list(t) if len(t) < 8 else '%s...' % list(t[:4]) for t in O[:2]], tr, c4))
        if m <= 2: good = T
        else: good = T and ((J and O) or (m == 5 and tr and c4))
        ok_all = ok_all and bool(good)
    if not ok_all: concl = 'not decided with these primes'
    elif m <= 2: concl = 'each half is one orbit, image group S_%d' % m
    else: concl = 'Galois group of the sign field on each half = S_%d' % m
    if ok_all and sgnmis > 0:
        concl += '; the subgroup fixing the sign field acts on the two halves as S_%d x S_%d (Goursat: signs differ for some Frobenius)' % (m, m)
    print('   conclusion: %s' % concl)
    sys.stdout.flush()
