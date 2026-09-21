# gen_curves.py -- propose and certify generic no-fold pairs (p, q) of prescribed coprime type (n, s),
# q = int A p' (denominators cleared by a y-scaling), with pseudo-random integer or Gaussian-integer
# coefficients.  The certificate is W2's (U1)--(U4) (check_generic.py, blob c82872a5), reimplemented as a
# function; W2's script is also run on every accepted rational curve (receipt.txt).
# usage: gen_curves.py n s seed [complex]   -> prints "OK TAG | p | q" for the first accepted trial
import sys, random, sympy as sp
t, u, X = sp.symbols('t u X')

def certify(p, q):
    n, s = sp.degree(p, t), sp.degree(q, t); N = (n - 1) * (s - 3) // 2
    pp, qp = sp.diff(p, t), sp.diff(q, t)
    out = {"(n,s)": (n, s), "gcd": sp.gcd(n, s), "no-fold": sp.rem(qp, pp, t) == 0,
           "U1": sp.discriminant(pp, t) != 0}
    ppp, qpp = sp.diff(pp, t), sp.diff(qp, t)
    out["U2"] = sp.resultant(pp, ppp * sp.diff(qpp, t) - qpp * sp.diff(ppp, t), t) != 0
    A = sp.cancel((p - p.subs(t, u)) / (t - u)); B = sp.cancel((q - q.subs(t, u)) / (t - u))
    R = sp.Poly(sp.resultant(A, B, u), t); pl = sp.Poly(pp, t)
    qq, rr = sp.div(R, pl ** 2)
    out["U3"] = rr.is_zero and qq.degree() == 2 * N and sp.discriminant(qq.as_expr(), t) != 0 \
        and sp.degree(sp.gcd(qq.as_expr(), pp), t) == 0
    if not out["U3"]:
        out["U4"] = False
    else:
        res = qq.as_expr()
        cv = sp.resultant(pp, p - X, t); nv = sp.resultant(res, p - X, t)
        out["U4"] = sp.discriminant(cv, X) != 0 and sp.resultant(cv, nv, X) != 0 \
            and sp.degree(sp.sqf_part(nv), X) == N
    out["member"] = all(out[k] for k in ["U1", "U2", "U3", "U4", "no-fold"]) and out["gcd"] == 1
    return out

def propose(n, s, seed, cplx=False):
    random.seed(seed)
    def coef(lo, hi):
        c = random.randint(lo, hi)
        return c + sp.I * random.randint(lo, hi) if cplx else c
    for trial in range(60):
        p = t ** n + sum(coef(-3, 3) * t ** i for i in range(1, n))
        A = sp.Rational(s, n) * t ** (s - n) + sum(coef(-3, 3) * t ** i for i in range(s - n))
        q = sp.integrate(sp.expand(A * sp.diff(p, t)), t)
        den = sp.lcm([sp.fraction(sp.together(c))[1] for c in sp.Poly(q, t).all_coeffs()])
        q = sp.expand(q * den)
        if sp.degree(q, t) != s or sp.degree(p, t) != n:
            continue
        out = certify(p, q)
        if out["member"]:
            return trial, p, q, out
    return None

if __name__ == "__main__":
    n, s, seed = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
    cplx = len(sys.argv) > 4 and sys.argv[4] == "complex"
    r = propose(n, s, seed, cplx)
    if r is None:
        print(f"FAIL n={n} s={s} seed={seed}")
    else:
        trial, p, q, out = r
        tag = f"{'Z' if cplx else 'N'}{n}{s}s{seed}"
        print(f"OK {tag} | {p} | {q} | trial={trial} | {out}")
