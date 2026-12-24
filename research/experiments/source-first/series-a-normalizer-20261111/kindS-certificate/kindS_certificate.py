# Certificate over QQ that mu1^N lies in the ideal I of the second-kind conditions of ../kindS_weighted.py.
# The conditions f_k are weighted homogeneous of weight k, so mu1^N (weight 2N) is in I if and only if
# mu1^N = sum_k h_k f_k with h_k weighted homogeneous of weight 2N - k. This is linear algebra at the single
# weight 2N: a matrix M (rows: monomials of weight 2N, columns: products m * f_k) and the target vector of
# mu1^N. Modulo a prime p the script selects independent columns and rows, solves the square integer system
# over QQ (IML Dixon lifting, d * mu1^N = sum h_k f_k with integral h_k and d != 0), and then verifies the
# polynomial identity exactly. The verified identity
# proves mu1 = 0 on every solution, i.e. no Keller-relevant solution (mu1 != 0) of the second kind.
# usage: sage -python kindS_certificate.py n N outdir [p] [--free-c2]
import sys, os, time, gzip, hashlib
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from kindS_weighted import conditions
from sage.all import QQ, ZZ, GF, matrix, vector, previous_prime


def monos(wts, w, i=0):
    if i == len(wts):
        if w == 0:
            yield ()
        return
    for e in range(w // wts[i] + 1):
        for rest in monos(wts, w - e * wts[i], i + 1):
            yield (e,) + rest


def main():
    free_c2 = '--free-c2' in sys.argv
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    n, N, out = int(args[0]), int(args[1]), args[2]
    p = int(args[3]) if len(args) > 3 else previous_prime(2 ** 23)   # fast dense linear algebra mod p
    os.makedirs(out, exist_ok=True)
    t0 = time.time()
    S, wts, names, conds = conditions(n, free_c2=free_c2)
    fs = [f * f.denominator() for f in conds]                      # integer coefficients, same ideal
    wf = [sum(w * e for w, e in zip(wts, f.exponents()[0])) for f in fs]
    W = 2 * N
    rows = list(monos(wts, W)); ridx = {e: i for i, e in enumerate(rows)}
    cols, ent = [], {}
    for k, (f, w) in enumerate(zip(fs, wf)):
        fd = f.dict()
        for m in monos(wts, W - w):
            j = len(cols); cols.append((k, m))
            for e, c in fd.items():
                ent[(ridx[tuple(a + b for a, b in zip(e, m))], j)] = ZZ(c)
    target = tuple(N if nm == 'mu1' else 0 for nm in names)
    t = ridx[target]
    print('n = %d, N = %d%s: %d conditions of weights %s, matrix %d x %d, %d nonzeros (%.0f s)' % (
        n, N, ', c2 free' if free_c2 else '', len(fs), wf, len(rows), len(cols), len(ent), time.time() - t0), flush=True)
    F = GF(p)
    Mp = matrix(F, len(rows), len(cols), {key: F(v) for key, v in ent.items()}, sparse=False)
    piv = Mp.pivots()
    bp = vector(F, len(rows)); bp[t] = 1
    r = len(piv)
    in_span = Mp.augment(bp).rank() == r
    print('mod %d: rank %d, mu1^%d in I mod p: %s (%.0f s)' % (p, r, N, in_span, time.time() - t0), flush=True)
    if not in_span:
        return
    Mc = Mp.matrix_from_columns(piv)
    prow = Mc.transpose().pivots()
    sq = matrix(ZZ, r, r, {(a, b): ent[(i, piv[b])] for a, i in enumerate(prow) for b in range(r)
                           if (i, piv[b]) in ent}, sparse=False)
    rhs = matrix(ZZ, r, 1, [1 if i == t else 0 for i in prow])
    # IML Dixon lifting: sq * X = d * rhs with X integral.  Sage's generic solve_right goes through a
    # rational echelon form, which exhausted 57 GiB at r = 7578 (job 4589104).
    X, d = sq._solve_iml(rhs, right=True)
    print('exact solve of the %d x %d subsystem: denominator %d digits, max numerator %d digits (%.0f s)' % (
        r, r, len(str(abs(d))), max(len(str(abs(c))) for c in X.column(0)), time.time() - t0), flush=True)
    h = [S(0)] * len(fs)
    for b, c in enumerate(X.column(0)):
        if c:
            k, m = cols[piv[b]]
            h[k] += c * S.monomial(*m)
    lhs = sum(hk * f for hk, f in zip(h, fs))
    mu1 = S.gens_dict()['mu1']
    ok = d != 0 and lhs == d * mu1 ** N
    print('identity d mu1^%d = sum h_k f_k verified exactly over ZZ: %s (%.0f s)' % (N, ok, time.time() - t0), flush=True)
    path = os.path.join(out, 'certificate_n%d_N%d%s.txt.gz' % (n, N, '_c2' if free_c2 else ''))
    with gzip.open(path, 'wt') as fh:
        fh.write('# ring QQ[%s], weights %s; f_k = denominator-cleared conditions of kindS_weighted.py\n' % (
            ','.join(names), wts))
        fh.write('d = %s\n' % d)
        for k, hk in enumerate(h):
            fh.write('h_%d = %s\n' % (k, hk))
    print('certificate %s sha256 %s' % (path, hashlib.sha256(open(path, 'rb').read()).hexdigest()), flush=True)


if __name__ == '__main__':
    main()
