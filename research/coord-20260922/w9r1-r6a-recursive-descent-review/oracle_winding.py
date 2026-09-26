#!/usr/bin/env python3
"""Independent behavioural oracle for Theorem E (recursive end descent).

Reviewer-written; shares no code with check_descent.py. Linking numbers on the
large face |Q|=R (an unknotted solid torus with product framing = Seifert
framing) are computed NUMERICALLY as braid windings: for two closed braids a,b
in S^1_Q x C_P, lk(a,b) = (1/2pi) * total change of arg prod_{k,l}(P_a,k-P_b,l)
as Q runs once counterclockwise, divided by the strand multiplicities.
Sign calibration: two curves {P^Nc = c Q^Mc}: lk must equal the affine
intersection number M*N (checked below).
Predictions come from the packet's formulas (recursion of proof.md s.1 E3,E4);
the oracle never uses orders of vanishing or the recursion.
"""
import cmath, math, sys
import numpy as np

STEPS = 20000

def roots_u(N, eps, theta):
    # all u with u^-N = eps^-N e^{i theta}
    k = np.arange(N)
    return eps * np.exp(-1j * (theta + 2 * np.pi * k) / N)

def model_strands(M, N, A, eps, theta, eta=0.0):
    u = roots_u(N, eps, theta)
    val = sum(c * u**e for e, c in A.items()) + eta
    return u**(-M) * val

def winding(fa, fb, mult):
    """fa, fb: theta -> arrays of P-values of strands (with repetitions)."""
    ths = np.linspace(0, 2 * np.pi, STEPS + 1)
    prev = None; total = None
    for th in ths:
        a = fa(th); b = fb(th)
        d = (a[:, None] - b[None, :]).ravel()
        if np.min(np.abs(d)) == 0:
            raise RuntimeError("curves meet")
        ang = np.angle(d)
        if prev is None:
            total = np.zeros_like(ang)
        else:
            dd = ang - prev
            dd = (dd + np.pi) % (2 * np.pi) - np.pi
            if np.max(np.abs(dd)) > 1.0:
                raise RuntimeError("step too coarse")
            total += dd
        prev = ang
    w = total.sum() / (2 * np.pi) / mult
    return w

def lk_models(M, N, A, B, eps, da, db, eta_a=0.0, eta_b=0.0):
    fa = lambda th: model_strands(M, N, A, eps, th, eta_a)
    fb = lambda th: model_strands(M, N, B, eps, th, eta_b)
    return winding(fa, fb, da * db)

def chain(M, N, A):
    d = math.gcd(M, N); ds = [d]; js = []
    sup = sorted(e for e, c in A.items() if c != 0)
    while d > 1:
        j = min(e for e in sup if e % d)
        js.append(j); d = math.gcd(d, j); ds.append(d)
    return ds, js

def predicted(M, N, ds, js):
    beta = [M * N // ds[0]**2]; a = []
    for i in range(1, len(ds)):
        p = ds[i-1] // ds[i]; t = js[i-1] // ds[i]
        a.append(p * beta[-1] - t); beta.append(p * a[-1] + t)
    return a, beta

def truncate(A, js, i):
    keep = {0} | set(js[:i])
    return {e: c for e, c in A.items() if e in keep}

# ---- t-form (actual polynomial parametrisations, no u-series reduction) ----
def tform_strands(p, q, N, R):
    """Return theta->P strands, tracked by Newton continuation of q(t)=Q."""
    P = np.poly1d(p); Qp = np.poly1d(q); dQ = Qp.deriv()
    cache = {}
    ths = np.linspace(0, 2 * np.pi, STEPS + 1)
    t = np.roots((Qp - R).coeffs)
    for th in ths:
        Qv = R * cmath.exp(1j * th)
        for _ in range(6):
            t = t - (Qp(t) - Qv) / dQ(t)
        cache[round(th, 12)] = t.copy()
    return P, cache

def tform_lk_vs_model(p, q, M, N, R, B, db, eta=0.0):
    P, cache = tform_strands(p, q, N, R)
    eps = R ** (-1.0 / N)
    def fa(th):
        t = cache[round(th, 12)]
        tau = t * (np.poly1d(q)(t) / t**N) ** (1.0 / N)
        return P(t) + eta * tau**M
    fb = lambda th: model_strands(M, N, B, eps, th)
    return winding(fa, fb, db)

def tform_lk_even(p, q, M, N, R):
    """Companion = midpoint of antipodal strands u,-u (tau,-tau): the even part
    of A, obtained without any series; requires M, N even."""
    P, cache = tform_strands(p, q, N, R)
    def strands(th):
        t = cache[round(th, 12)]
        tau = t * (np.poly1d(q)(t) / t**N) ** (1.0 / N)
        return P(t), tau
    def fa(th):
        return strands(th)[0]
    def fb(th):
        Pv, tau = strands(th)
        # partner of strand k is the strand whose tau is closest to -tau_k
        idx = np.argmin(np.abs(tau[:, None] + tau[None, :]), axis=1)
        return 0.5 * (Pv + Pv[idx])
    return winding(fa, fb, 2)

def tform_selflk(p, q, M, N, R, eta):
    P, cache = tform_strands(p, q, N, R)
    def fa(th):
        t = cache[round(th, 12)]
        tau = t * (np.poly1d(q)(t) / t**N) ** (1.0 / N)
        return P(t) + eta * tau**M
    fb = lambda th: P(cache[round(th, 12)])
    return winding(fa, fb, 1)

def report(tag, got, want):
    ok = abs(got - want) < 1e-6 * max(1, abs(want)) and abs(got - round(got)) < 1e-4
    print(f"{tag:48s} oracle={got:12.6f} packet={want:6d} {'OK' if ok else 'MISMATCH'}")
    return ok

def run_model(name, M, N, A, eps):
    ds, js = chain(M, N, A); a, beta = predicted(M, N, ds, js); g = len(js)
    print(f"== {name}: M={M} N={N} A={A} eps={eps} chain={ds} j={js} a={a} beta={beta}")
    ok = True
    for i in range(0, g + 1):
        Ki = truncate(A, js, i)
        sc = eps ** (js[i-1] if i else 0)
        ok &= report(f"beta_{i}=lk(eta-parallel K_{i},K_{i})",
                     lk_models(M, N, Ki, Ki, eps, ds[i], ds[i], eta_a=1e-2 * sc), beta[i])
        if i:
            ok &= report(f"a_{i}=lk(K_{i},K_{i-1})",
                         lk_models(M, N, Ki, truncate(A, js, i-1), eps, ds[i], ds[i-1]), a[i-1])
    # actual (untruncated, with non-characteristic terms) end vs A_* data (E2)
    sc = eps ** js[-1]
    # companion of the ACTUAL end = all terms below j_g (a function of u^d_{g-1});
    # the literal truncation A_{g-1} is the companion only at the A_* endpoint.
    Acomp = {e: c for e, c in A.items() if e < js[-1]}
    ok &= report("full A: lk(K, A_{<j_g} core) = a_g",
                 lk_models(M, N, A, Acomp, eps, 1, ds[g-1]), a[-1])
    info = lk_models(M, N, A, truncate(A, js, g - 1), eps, 1, ds[g-1])
    print(f"{'  info: lk(K, literal truncation A_{g-1})':48s} oracle={info:12.6f} (differs iff noise below j_g)")
    ok &= report("full A: lk(eta-parallel K,K) = beta_g",
                 lk_models(M, N, A, A, eps, 1, 1, eta_a=1e-2 * sc), beta[-1])
    # E4: cable-torus parallel (scaled last displacement) has lk p_g a_g = beta_g - j_g
    Kc = truncate(A, js, g - 1); jg = js[-1]
    Kc[jg] = 1.3 * A[jg]
    pg = ds[g-1] // ds[g]
    w = lk_models(M, N, Kc, truncate(A, js, g), eps, 1, 1)
    ok &= report("cable fibre lk = p_g a_g", w, pg * a[-1])
    ok &= report("  ... = beta_g - j_g (h_g=h_eta-j_g m)", w, beta[-1] - jg)
    closed = (M * N - sum((ds[l] - ds[l+1]) * js[l] for l in range(g))) // ds[g]**2
    ok &= report("closed-form beta_g (packet s.4)", w + jg, closed)
    return ok

if __name__ == "__main__":
    allok = True
    print("calibration: lk(P^3=Q^2, P^3=8Q^2) must be I_0 = 6")
    allok &= report("calibration", lk_models(2, 3, {0: 1}, {0: 2}, 0.5, 1, 1), 6)
    for eps in (0.3, 0.2):
        allok &= run_model("E1 packet s.5 (m'=4,j=2)", 8, 12, {0: 1, 2: 1, 3: 1}, eps)
        allok &= run_model("E2 m'=4,j=6, noise u^4,u^10", 8, 12,
                           {0: 1, 4: 3, 6: 1, 9: 1, 10: 1}, eps)
        allok &= run_model("E3 m'=6,j=3 (6->3->1), noise", 12, 18,
                           {0: 1, 3: 1, 6: 2, 8: 1, 9: 0.5}, eps)
        allok &= run_model("E4 depth 3 m'=8 (8->4->2->1)", 24, 40,
                           {0: 1, 4: 2, 8: 1, 10: 1, 13: -1}, eps)
    print("== t-form C/280 p=t^4+t, q=t^6+1.5t^3 (W's end; predicted a=3, beta=15)")
    R = 1e4
    p4 = [1, 0, 0, 1, 0]; q6 = [1, 0, 0, 1.5, 0, 0, 0]
    allok &= report("lk(K, even-part companion) = a_1", tform_lk_even(p4, q6, 4, 6, R), 3)
    print(f"{'  info: lk(K, monomial T(2,3) core)':48s} oracle="
          f"{tform_lk_vs_model(p4, q6, 4, 6, R, {0: 1}, 2):12.6f} (u^6 noise below j=9)")
    allok &= report("lk(eta-parallel K,K) = beta_1 (eta=1e-9)", tform_selflk(p4, q6, 4, 6, R, 1e-9), 15)
    print(f"{'  info: eta=1e-5 exceeds sheet separation':48s} oracle="
          f"{tform_selflk(p4, q6, 4, 6, R, 1e-5):12.6f}")
    print("== t-form depth 2, nonmonomial Q: p=t^8+t^6+t^5, q=t^12+t^7 (predicted 43, 89)")
    p8 = [1, 0, 1, 1, 0, 0, 0, 0, 0]; q12 = [1] + [0] * 4 + [1] + [0] * 7
    R = 1e7
    allok &= report("lk(K,K_1={1+u^2}) = a_2", tform_lk_vs_model(p8, q12, 8, 12, R, {0: 1, 2: 1}, 2), 43)
    allok &= report("lk(eta-parallel K,K) = beta_2", tform_selflk(p8, q12, 8, 12, R, 1e-4), 89)
    print("ALL-OK" if allok else "SOME-MISMATCH")
    sys.exit(0 if allok else 1)
