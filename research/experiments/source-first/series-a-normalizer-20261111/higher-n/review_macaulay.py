# Reviewer's Groebner-free check of the hypothesis of Proposition 2 (notes.md, section 1).
# usage: python3 review_macaulay.py p n w [w ...] [--planted]      output -> review_macaulay_*.log
# M_w: rows = mu * u_k (2n+2 <= k <= 4n+2, mu a monomial of weight w - 2k), columns = monomials of weight w,
# weights wt(b_i) = 2i+1, wt(lam) = 2.  rank(M_w mod p) = #columns means every monomial of weight w lies in J_p,
# which is the statement the proof of Proposition 2 lifts to QQ (a nonzero maximal minor mod p).
# --planted uses the planted control of review_singular.py; then rank < #columns is required at every w.
import sys, time
from sage.all import GF, matrix
from review_gen import conditions
from review_singular import planted

def monomials(wts, w):
    """exponent tuples e with sum e_i wts_i = w"""
    out = []
    def rec(i, rem, cur):
        if i == len(wts) - 1:
            if rem % wts[i] == 0: out.append(tuple(cur + [rem // wts[i]]))
            return
        for e in range(rem // wts[i] + 1):
            rec(i + 1, rem - e * wts[i], cur + [e])
    rec(0, w, [])
    return out

if __name__ == '__main__':
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    pl = '--planted' in sys.argv
    p = int(args[0]); n = int(args[1]); ws = [int(a) for a in args[2:]]
    F = GF(p)
    t0 = time.time()
    R, gens = conditions(n, F, delta=(planted(n)[1] if pl else None))
    terms = [[(tuple(e), c) for e, c in f.dict().items()] for f in gens]
    wts = [2 * i + 1 for i in range(1, n + 1)] + [2]
    print('n=%d p=%d%s: conditions generated (%.1fs)' % (n, p, ' PLANTED CONTROL' if pl else '', time.time() - t0)); sys.stdout.flush()
    for w in ws:
        t0 = time.time()
        cols = {e: i for i, e in enumerate(monomials(wts, w))}
        mus = [(j, monomials(wts, w - 2 * k)) for j, k in enumerate(range(2 * n + 2, 4 * n + 3)) if w >= 2 * k]
        nr = sum(len(ms) for j, ms in mus)
        M = matrix(F, nr, len(cols), sparse=False); row = 0
        for j, ms in mus:
            for mu in ms:
                for e, c in terms[j]:
                    M[row, cols[tuple(a + b for a, b in zip(e, mu))]] = c
                row += 1
        rk = M.rank()
        print('n=%d p=%d w=%d: %d rows x %d columns, rank %d, full column rank: %s (%.1fs)'
              % (n, p, w, nr, len(cols), rk, rk == len(cols), time.time() - t0)); sys.stdout.flush()
