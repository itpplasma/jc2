#!/usr/bin/env python3
"""S04 passport enumeration (exploratory bookkeeping, NOT a theorem).

Passport datum, for a hypothetical plane Keller counterexample F=(P,Q) with
deg P = K*r, deg Q = K*s, gcd(r,s)=1, r<s, K>=16 (Heitmann):

  k                  number of irreducible components h_1..h_k of S_F
  per component i:   m'_i >= 1             Chau 2004 Thm 1 integer
                     {(e_j,f_j)} multiset  missing sheets over h_i
                     m_i = sum_j e_j f_j   missing weight, d_i = mu - m_i
  W = sum_i m_i*m'_i escape weight of a generic P-line

Switchable constraints (so that the binding one can be measured):
  RET   d_i >= 1                              retained sheet on each component
  E2    sum_i m_i <= mu-1                     R30_Y2 missing-sheet Euler budget
  ESCP  r*W >= mu+3                           (ESC) with chi(F_gen)=2-2g-n_inf,
                                              g>=2 (Kaliman + Friedland99-C52),
                                              n_inf>=1
  ESCQ  s*W >= mu-1                           (ESC) Q side, g'>=0, n'_inf>=1
  JEL   s*sum_i m'_i <= (K^2*r*s-mu)/(K*r)    Jelonek93 Thm15 in Chau form
  SING  m'_i*r >= 2                           no component is a graph, hence
                                              none is isomorphic to C
                                              (Chau arXiv:0710.5212)
  MON   not all e_j = 1                       some meridian acts nontrivially

WARNING: JEL is the ONLY constraint bounding m'_i from above, and it depends on
K, which has no upper bound. Dropping JEL makes every cell INFINITE.
"""
import sys, itertools
from math import gcd
from fractions import Fraction

ESCP_OFFSET = 3      # mutation hook: (ESC)+g>=2+n_inf>=1 gives r*W >= mu+3

FLAGS = ["RET", "E2", "ESCP", "ESCQ", "JEL", "SING", "MON"]


def pairs(n):
    return [(e, n // e) for e in range(1, n + 1) if n % e == 0]


_dc = {}
def decomps(m, maxpair=None):
    key = (m, maxpair)
    if key in _dc:
        return _dc[key]
    if m == 0:
        _dc[key] = [()]
        return _dc[key]
    out = []
    for part in range(m, 0, -1):
        for p in pairs(part):
            if maxpair is not None and p > maxpair:
                continue
            for rest in decomps(m - part, p):
                out.append((p,) + rest)
    _dc[key] = out
    return out


def comps_of_m(m, mp_cap, r, flags):
    out = []
    for dec in decomps(m):
        for mp in range(1, mp_cap + 1):
            if "SING" in flags and mp * r < 2:
                continue
            out.append((m, dec, mp))
    return out


def enumerate_passports(mu, k, r, s, K, flags, mp_cap_override=None):
    jel_cap = Fraction(K * K * r * s - mu, K * r)   # bound on sum_i deg(h_i)
    if "JEL" in flags:
        mp_cap = int(jel_cap / s)
    else:
        mp_cap = mp_cap_override if mp_cap_override else int(jel_cap / s)
    if mp_cap < 1:
        return []
    mmax = mu - 1 if "RET" in flags else mu
    bym = {m: comps_of_m(m, mp_cap, r, flags) for m in range(1, mmax + 1)}
    surv = []

    def check(tup):
        ms = [c[0] for c in tup]
        mps = [c[2] for c in tup]
        if "E2" in flags and sum(ms) > mu - 1:
            return None
        W = sum(m * mp for m, _, mp in tup)
        if "ESCP" in flags and r * W < mu + ESCP_OFFSET:
            return None
        if "ESCQ" in flags and s * W < mu - 1:
            return None
        if "JEL" in flags and s * sum(mps) > jel_cap:
            return None
        if "MON" in flags and all(e == 1 for c in tup for (e, f) in c[1]):
            return None
        return W

    if k == 1:
        for m in range(1, mmax + 1):
            for c in bym[m]:
                W = check((c,))
                if W is not None:
                    surv.append(((c,), W))
    else:
        for m1 in range(1, mmax + 1):
            for m2 in range(m1, mmax + 1):
                if "E2" in flags and m1 + m2 > mu - 1:
                    continue
                if m1 == m2:
                    it = itertools.combinations_with_replacement(bym[m1], 2)
                else:
                    it = itertools.product(bym[m1], bym[m2])
                for tup in it:
                    W = check(tup)
                    if W is not None:
                        surv.append((tuple(tup), W))
    return surv


def rs_list(smax=6):
    return [(r, s) for s in range(2, smax + 1) for r in range(1, s)
            if gcd(r, s) == 1]


def fmt(tup):
    parts = []
    for m, dec, mp in tup:
        d = "+".join("%dx%d" % (e, f) for e, f in dec)
        parts.append("m=%d[%s] m'=%d" % (m, d, mp))
    return "{ " + " | ".join(parts) + " }"


def run_all(mu, k, K, flags):
    out = []
    for (r, s) in rs_list():
        for t, W in enumerate_passports(mu, k, r, s, K, flags):
            out.append((r, s, t, W))
    return out


def main():
    K = int(sys.argv[1]) if len(sys.argv) > 1 else 16
    full = set(FLAGS)
    print("=== S04 passport enumeration, K = %d (Heitmann minimum 16) ===" % K)
    print("(r,s):", rs_list())
    print()
    print("survivors summed over (r,s); Wmin = minimal escape weight")
    print("  mu      k=1      k=2   Wmin(k=1) Wmin(k=2)")
    store = {}
    for mu in range(5, 13):
        line = "%4d" % mu
        wm = []
        for k in (1, 2):
            a = run_all(mu, k, K, full)
            store[(mu, k)] = a
            line += " %8d" % len(a)
            wm.append(min((x[3] for x in a), default=None))
        print(line + "   %7s   %7s" % tuple(wm))
    print()
    print("=== minimal passports (min W; ties -> min sum m', then (r,s)) ===")
    for mu in range(5, 13):
        for k in (1, 2):
            a = store[(mu, k)]
            if not a:
                print("mu=%d k=%d : NONE" % (mu, k)); continue
            w = min(x[3] for x in a)
            best = [x for x in a if x[3] == w]
            best.sort(key=lambda x: (sum(c[2] for c in x[2]), x[0], x[1], str(x[2])))
            r, s, t, W = best[0]
            print("mu=%2d k=%d : %5d attain W=%d ; first: (r,s)=(%d,%d) %s"
                  % (mu, k, len(best), W, r, s, fmt(t)))
    print()
    print("=== binding analysis: survivors when ONE constraint is dropped ===")
    print("(JEL column uses the K-derived m'-cap anyway; the true drop-JEL cell "
          "is INFINITE)")
    print("  mu  k    full " + "".join("  drop-%-5s" % f for f in FLAGS))
    for mu in range(5, 13):
        for k in (1, 2):
            if k == 2 and mu > 8:
                continue
            base = len(store[(mu, k)])
            cells = [len(run_all(mu, k, K, set(FLAGS) - {f})) for f in FLAGS]
            print("%4d %2d %7d " % (mu, k, base)
                  + "".join("%11d" % c for c in cells))


if __name__ == "__main__":
    main()
