# job.py -- one curve: certified critical values, engine-built far seed basis, stratum certificate, and the chamber
# walk of R1-straight-arm Theorem C (reviewed chambers.py methods: faces, walls, block-reversal transport) with the
# W2 chain test in every chamber under two bad-point rules:
#   rule A (chain.py as published): bad pieces = local pieces with exponent sum != 2;
#   rule B (true bad points, W1 3.1): unibranch singular pieces (one permutation cycle, exponent sum > strands - 1).
# Early exit is NOT used for the verdict: every reachable chamber is tested unless the time budget runs out
# (status "partial"); EXISTS-CLEAN is certified by one clean chamber, NO-CLEAN only by a complete walk.
import time, math, cmath, sys
from fractions import Fraction as Fr
from collections import Counter
import mono, basis, chamb, arr
import paths  # noqa: F401
import chain


def cycles(m, alpha, off):
    perm = list(range(m))
    for a in alpha:
        i = abs(a) - 1 - off; perm[i], perm[i + 1] = perm[i + 1], perm[i]
    seen, c = set(), 0
    for i in range(m):
        if i not in seen:
            c += 1; j = i
            while j not in seen: seen.add(j); j = perm[j]
    return c


def classify(seed, C, cvl):
    n, s = C.n, C.s
    N = (n - 1) * (s - 3) // 2 if (n - 1) * (s - 3) % 2 == 0 else None
    sig = Counter(); multi = 0
    for k in range(len(seed["words"])):
        ps = [pc for pc in seed["pieces"] if pc["braid"] == k]
        if len(ps) > 1: multi += 1
        for pc in ps:
            m = len(pc["strands"]); cy = cycles(m, pc["alpha"], pc["strands"][0] - 1)
            pc["cycles"] = cy
            pc["badB"] = (cy == 1 and pc["expsum"] > m - 1)
            sig[f"m{m}e{pc['expsum']}c{cy}"] += 1
    generic = (N is not None and len(cvl) == n - 1 + N and multi == 0 and sig == Counter({"m2e3c1": n - 1, "m2e2c2": N})
               and C.D.degree() == 3 * (n - 1) + 2 * N)
    nofold = all(pc["expsum"] != 1 for pc in seed["pieces"])
    return dict(generic=generic, nofold=nofold, multi_piece_factors=multi, sig=dict(sig), r=len(cvl),
                degD=C.D.degree(), coprime=math.gcd(n, s) == 1)


def far_points(cv):
    cen = sum(cv) / len(cv); diam = max([abs(a - b) for a in cv for b in cv] + [1.0])
    for ang in (0.7, 1.9, 3.3, 4.4, 5.6, 0.2):
        z = cen + 3 * diam * cmath.exp(1j * ang)
        yield (Fr(round(z.real * 1000), 1000), Fr(round(z.imag * 1000), 1000))


def make_verdict(n):
    def verdict(b):
        bA = [x for x in b.bad if x[2][0] != 2]; bB = [x for x in b.bad if x[2][1]]
        iA = [chain.chain_config(n, bA, j)["index"] for j in range(1, n + 1)]
        if [x[0] for x in bA] == [x[0] for x in bB] and len(bA) == len(bB):
            iB = iA
        else:
            iB = [chain.chain_config(n, bB, j)["index"] for j in range(1, n + 1)] if bB else [None] * n
        return (all(v == 1 for v in iA), all(v == 1 for v in iB), tuple(sorted(str(v) for v in iA)))
    return verdict


def walk(seed, budget, compat=False):
    A = arr.Arr(seed, compat=compat)
    T = time.time(); A.build()
    print(f"  lines {len(A.C.L)} faces {len(A.rep)} chambers {A.nchambers} build {time.time() - T:.1f}s", file=sys.stderr, flush=True)
    return A.walk(make_verdict(seed["n"]), budget)


def mono_arg(C, x):
    return sorted(range(len(C.cv)), key=lambda i: cmath.phase(C.cv[i] - x))


def run_curve(meta, budget=3600.0, max_lines=2000):
    T = time.time()
    out = dict(meta)
    C = mono.Curve(meta["pc"], meta["qc"])
    cvl = C.critical_values()
    cv = [z for z, l, r in cvl]
    out["crit_maxrad"] = max(r for z, l, r in cvl)
    out["spacing"] = min([abs(a - b) for i, a in enumerate(cv) for b in cv[i + 1:]] + [1e9])
    if out["spacing"] < 1e-5 or out["crit_maxrad"] > 1e-12:
        out["status"] = "skip-close-critical-values"; return out
    seed = None; errs = []
    for x0 in far_points(cv):
        try:
            seed = basis.straight_arm_basis(C, cv, x0, name=f"c{meta['cid']}"); break
        except (mono.CertFail, AssertionError) as e:
            errs.append(str(e)[:60])
    if seed is None:
        out["status"] = "seed-failed"; out["errors"] = errs; return out
    out["seed_x0"] = [seed["x0re"], seed["x0im"]]; out["seed_s"] = round(time.time() - T, 1)
    print(f"  [cid {meta['cid']}] r={len(cv)} seed {out['seed_s']}s pieces {C.npieces}", file=sys.stderr, flush=True)
    out["tracked_pieces"] = C.npieces
    out.update(classify(seed, C, cvl))
    out["expsum_ok"] = seed["expsum"] == C.D.degree()
    try:
        w = walk(seed, budget - (time.time() - T))
        out.update(w)
    except Exception as e:
        out["status"] = f"walk-error {type(e).__name__} {str(e)[:80]}"
        return out
    out["total_s"] = round(time.time() - T, 1)
    out["seed"] = dict(x0re=seed["x0re"], x0im=seed["x0im"], words=seed["words"],
                       pieces=[{k: pc[k] for k in ("braid", "strands", "expsum", "alpha", "gamma", "badB")} for pc in seed["pieces"]],
                       critical_values=seed["critical_values"]) if w["cleanA"] == 0 or w["cleanB"] == 0 else None
    return out
