# ffjob.py -- one curve for the frame-free campaign: certified engine braid monodromy (far base value), ZvK
# presentation + local events -> GAP; G = Z detection (simplified presentation on one generator); otherwise the FF
# scan (ff.g) at increasing maximal index within the budget.  Every FLAG (transitive rho with the node rule and
# D >= 1) is replayed independently in Python on the ORIGINAL braid relators and local generators.
import os, time, json, math
from fractions import Fraction as Fr
import mono, basis, job, gapx
import paths  # noqa: F401
import freegrp as F

LEVELS = [6, 8, 10, 11, 12, 13, 14, 15, 16, 17, 18, 20, 22, 24]


def seed_basis(C, cv, cid):
    """far-point straight-arm basis; retries: smaller squares, other far directions, and (on an exact real-part
    tie of a symmetric fibre) a rotated y-frame (any fixed frame gives a valid ZvK presentation)."""
    errs = []
    for rot in (1.0 + 0j, complex(math.cos(0.3141), math.sin(0.3141))):
        mono.ROT = rot
        for x0 in list(job.far_points(cv))[:3]:
            for epsdiv in (6, 24, 96):
                try:
                    b = basis.straight_arm_basis(C, cv, x0, epsdiv=epsdiv, name=f"c{cid}")
                    b["rot"] = [rot.real, rot.imag]; mono.ROT = 1.0 + 0j
                    return b, errs
                except (mono.CertFail, AssertionError) as e:
                    errs.append(str(e)[:50])
                    if "tie" in str(e): break
    mono.ROT = 1.0 + 0j
    return None, errs


def perm_of_word(w, P, mu):
    """image of the free-group word w under generator permutations P (lists, 0-based images), GAP right action."""
    x = list(range(mu))
    for a in w:
        p = P[abs(a) - 1]
        if a < 0:
            inv = [0] * mu
            for i, v in enumerate(p): inv[v] = i
            p = inv
        x = [p[v] for v in x]
    return x


def replay_flag(seed, types, P):
    """independent check of a flagged action: all ZvK relators, transitivity, local relations, (*), D."""
    n = seed["n"]; mu = len(P[0]); ident = list(range(mu))
    for b in seed["words"]:
        for j in range(1, n + 1):
            if perm_of_word(F.act(n, [j], b), P, mu) != P[j - 1]: return dict(ok=False, why="relator")
    seen = {0}; st = [0]
    while st:
        v = st.pop()
        for p in P:
            if p[v] not in seen: seen.add(p[v]); st.append(p[v])
    if len(seen) != mu: return dict(ok=False, why="not transitive")
    supp = lambda Ls: {i for L in Ls for i in range(mu) if L[i] != i}
    M = P[0]; w = len(supp([M])); d = mu - w; S = 0; star = True
    for pc, t in zip(seed["pieces"], types):
        L = [perm_of_word(x, P, mu) for x in pc["X"]]
        if t == "node":
            if supp([L[0]]) & supp([L[1]]): star = False
        elif t == "uni":
            S += len(supp(L)) - w
    return dict(ok=True, mu=mu, d=d, S=S, D=d - S, star=star)


def run_curve(meta, budget=7200.0, workdir="/tmp", levels=None):
    T = time.time(); out = dict(meta)
    C = mono.Curve(meta["pc"], meta["qc"])
    try:
        cvl = C.critical_values()
    except ValueError:
        out["status"] = "non-reduced"; return out
    cv = [z for z, l, r in cvl]
    out["r"] = len(cv); out["degD"] = C.D.degree()
    if len(cv) > 1 and min(abs(a - b) for i, a in enumerate(cv) for b in cv[i + 1:]) < 1e-5:
        out["status"] = "skip-close-critical-values"; return out
    seed, errs = seed_basis(C, cv, meta["cid"])
    if seed is None:
        out["status"] = "seed-failed"; out["errors"] = errs[:4]; return out
    out.update({k: v for k, v in job.classify(seed, C, cvl).items() if k in ("generic", "nofold", "sig", "multi_piece_factors")})
    out["seed_s"] = round(time.time() - T, 1); out["seed_x0"] = [seed["x0re"], seed["x0im"]]; out["rot"] = seed["rot"]
    out["expsum_ok"] = seed["expsum"] == C.D.degree()
    gfile = os.path.join(workdir, f"c{meta['cid']}.g")
    types = gapx.export(seed, gfile, header=f"cid {meta['cid']} p={meta['pc']} q={meta['qc']}")
    out["types"] = {t: types.count(t) for t in set(types)}
    out["in_class"] = "multi" not in types
    o, dt, to = gapx.run_gap(gfile, "GroupInfo();", min(600, budget))
    g = gapx.parse(o)
    if "ngens" not in g:
        out["status"] = "gap-group-timeout" if to else "gap-error"; out["gap_tail"] = "\n".join(l for l in o.splitlines() if not l.startswith("#I"))[:600]; return out
    out.update(ngens=g["ngens"], nrels=g["nrels"], abinv=g["abinv"])
    if g["ngens"] == 1:
        out["status"] = "G-cyclic"; out["G"] = "Z"; out["total_s"] = round(time.time() - T, 1); return out
    out["levels"] = []; out["flags"] = []
    for L in (levels or LEVELS):
        left = budget - (time.time() - T)
        if left < 30: break
        o, dt, to = gapx.run_gap(gfile, f"ScanFF({L});", left, mem="6g")
        r = gapx.parse(o)
        for fl in r["flags"]:
            P = [[v - 1 for v in p] for p in json.loads(fl[fl.index("perms") + 6:].replace(" ", ""))]
            rep = replay_flag(seed, types, P)
            out["flags"].append(dict(gap=fl[:200], replay=rep))
        if to or "level" not in r:
            out["timeout_level"] = L; break
        lv = r["level"]; lv["triples"] = r.get("triples", "")
        out["levels"].append(lv)
    out["max_index_complete"] = out["levels"][-1]["maxind"] if out["levels"] else 0
    out["maxD_star"] = max([int(l["maxD_star"]) for l in out["levels"] if l["maxD_star"] not in ("-infinity",)] + [-99])
    out["nonabelian"] = any(int(l["nonabelian_images"]) > 0 for l in out["levels"])
    out["status"] = "scanned"; out["total_s"] = round(time.time() - T, 1)
    out["seed"] = dict(x0re=seed["x0re"], x0im=seed["x0im"], words=seed["words"],
                       pieces=[{k: pc[k] for k in ("braid", "strands", "expsum", "alpha", "gamma")} for pc in seed["pieces"]]) \
        if any(f["replay"].get("ok") and f["replay"].get("star") and f["replay"].get("D", 0) >= 1 for f in out["flags"]) else None
    return out
