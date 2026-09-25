# smoke.py -- (A) replay of the frozen sirocco straight-arm bases of R1-straight-arm/data by the Sage-free engine
# (factor braids equal in B_n via the faithful Artin action; local pieces: same expsums and equal subgroups X;
# chain index per base sheet equal); (B) complete chamber enumerations T34, N37, N49 from engine-built far seeds.
import sys, os, json, glob, time, re
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "lib"))
from fractions import Fraction as Fr
import sympy as sp
import paths, mono, basis, chamb, chain
from basis import F, artin_equal

def coeffs(sx):
    t = sp.Symbol("t"); e = sp.sympify(sx.replace("^", "**"), locals={"t": t})
    return [int(c) for c in reversed(sp.Poly(e, t).all_coeffs())]

def load(f):
    s = open(f).read(); return json.loads(s[s.index("=") + 1:])

def _trim(adj):
    """cyclic core: remove degree-1 vertices (including the base) repeatedly; returns dict v -> {label: w}."""
    g = {v: dict(d) for v, d in enumerate(adj)}
    ch = True
    while ch:
        ch = False
        for v in list(g):
            if len(g[v]) <= 1:
                for a, w in g[v].items():
                    if w in g and w != v: g[w].pop(-a, None)
                del g[v]; ch = True
    return g

def same_subgroup(n, A, B):
    """equal up to conjugacy in F_n (the chain test only sees conjugacy classes): cyclic cores isomorphic."""
    ga, gb = _trim(F.core_graph(n, A)), _trim(F.core_graph(n, B))
    if len(ga) != len(gb): return False
    if not ga: return True
    v0 = next(iter(ga))
    for w0 in gb:
        m = {v0: w0}; st = [v0]; ok = True
        while st and ok:
            v = st.pop()
            if len(ga[v]) != len(gb[m[v]]): ok = False; break
            for a, u in ga[v].items():
                u2 = gb[m[v]].get(a)
                if u2 is None: ok = False; break
                if u in m:
                    if m[u] != u2: ok = False; break
                else:
                    m[u] = u2; st.append(u)
        if ok and len(set(m.values())) == len(m): return True
    return False

def replay(f):
    d = load(f); n = d["n"]
    if "I" in d["p"] + d["q"]: return "skip-gaussian"
    Cu = mono.Curve(coeffs(d["p"]), coeffs(d["q"]))
    cv = [z for z, l, r in Cu.critical_values()]
    # use the certified values in the order of the frozen file (same rounding / eps rule)
    mine = basis.straight_arm_basis(Cu, cv, (Fr(d["x0re"]), Fr(d["x0im"])))
    if abs(mine["eps"] - d["eps"]) > 1e-12: return f"eps {mine['eps']} vs {d['eps']}"
    wok = all(artin_equal(n, a, b) for a, b in zip(mine["words"], d["words"])) and len(mine["words"]) == len(d["words"])
    def pcs(D):
        return sorted((pc["braid"], pc["expsum"]) for pc in D["pieces"])
    pok = pcs(mine) == pcs(d)
    xok = True
    for k in range(len(d["words"])):
        A = [pc for pc in mine["pieces"] if pc["braid"] == k]; B = [pc for pc in d["pieces"] if pc["braid"] == k]
        for pa in A:
            if not any(pa["expsum"] == pb["expsum"] and same_subgroup(n, pa["X"], pb["X"]) for pb in B): xok = False
    ia = [chain.chain_config(n, chain.bad_pieces(mine), j)["index"] for j in range(1, n + 1)]
    ib = [chain.chain_config(n, chain.bad_pieces(d), j)["index"] for j in range(1, n + 1)]
    return f"words {'EQ' if wok else 'DIFF'} pieces {'EQ' if pok else 'DIFF'} X {'EQ' if xok else 'DIFF'} chain {ia} vs {ib} {'EQ' if ia == ib else 'DIFF'}"

if __name__ == "__main__":
    mode = sys.argv[1]
    if mode == "replay":
        for f in sys.argv[2:]:
            t0 = time.time()
            try: r = replay(f)
            except Exception as e: r = f"ERROR {type(e).__name__} {e}"
            print(f"{os.path.basename(f)}: {r} [{time.time() - t0:.1f}s]", flush=True)
    elif mode == "chambers":
        cur = {l.split("|")[0]: l.strip().split("|") for l in open(os.path.join(paths.R1SA, "curves.txt"))}
        for tag in sys.argv[2:]:
            t0 = time.time()
            _, ps, qs = cur[tag]; Cu = mono.Curve(coeffs(ps), coeffs(qs))
            cv = [z for z, l, r in Cu.critical_values()]
            fd = load(os.path.join(paths.R1SA, "data", f"{tag}_far_words.py"))
            seed = basis.straight_arm_basis(Cu, cv, (Fr(fd["x0re"]), Fr(fd["x0im"])), name=tag)
            t1 = time.time()
            summ, log = chamb.enumerate_all(seed)
            print(f"{tag}: seed {t1 - t0:.1f}s, chambers {summ['chambers']} clean {summ['clean']} dirty {summ['dirty']} "
                  f"[{time.time() - t1:.1f}s]; log: {[l for l in log.splitlines() if 'reached' in l]}", flush=True)

def arr_vs_chambers(tags):
    """scalable enumerator (arr.py) vs reviewed chambers.py on engine-built far seeds: identical counts required."""
    import job
    cur = {l.split("|")[0]: l.strip().split("|") for l in open(os.path.join(paths.R1SA, "curves.txt"))}
    for tag in tags:
        t0 = time.time()
        _, ps, qs = cur[tag]; Cu = mono.Curve(coeffs(ps), coeffs(qs))
        cvl = Cu.critical_values(); cv = [z for z, l, r in cvl]
        fd = load(os.path.join(paths.R1SA, "data", f"{tag}_far_words.py"))
        seed = basis.straight_arm_basis(Cu, cv, (Fr(fd["x0re"]), Fr(fd["x0im"])), name=tag)
        job.classify(seed, Cu, cvl)
        for compat in (True, False):
          t1 = time.time(); w = job.walk(seed, 1e9, compat=compat); t2 = time.time()
          print(f"{tag}: {'compat' if compat else 'full  '} arr chambers {w['chambers']} reached {w['reached']} cleanA {w['cleanA']} cleanB {w['cleanB']} "
              f"unbounded {w['unbounded']} dirtyA_unbounded {w['dirtyA_unbounded']} incons {w['inconsistent']}/{w['checks']} "
              f"[seed {t1 - t0:.1f}s walk {t2 - t1:.1f}s]", flush=True)

if __name__ == "__main__" and sys.argv[1] == "arr":
    arr_vs_chambers(sys.argv[2:])

def direct(tags, nclean=8):
    """independent check of the walk: at the representative point of every dirty chamber (rule A) and of a few
    clean chambers of the complete (full-mode) enumeration, build the straight-arm basis directly with the engine
    and run the chain test; the verdict must agree with the transported one."""
    import job, arr
    cur = {l.split("|")[0]: l.strip().split("|") for l in open(os.path.join(paths.R1SA, "curves.txt"))}
    for tag in tags:
        _, ps, qs = cur[tag]; Cu = mono.Curve(coeffs(ps), coeffs(qs))
        cvl = Cu.critical_values(); cv = [z for z, l, r in cvl]
        fd = load(os.path.join(paths.R1SA, "data", f"{tag}_far_words.py"))
        seed = basis.straight_arm_basis(Cu, cv, (Fr(fd["x0re"]), Fr(fd["x0im"])), name=tag)
        job.classify(seed, Cu, cvl)
        A = arr.Arr(seed); A.build(); w = A.walk(job.make_verdict(seed["n"]), 1e9, keep_points=10 ** 6, keep_clean=10 ** 6)
        import random as _r
        cl = w["cleanA_x0"]; _r.Random(1).shuffle(cl)
        pts = [(x, False) for x in w["dirtyA_x0"]] + [(x, True) for x in cl[:nclean]]
        agree = dis = fail = 0
        for (xr, xi), want_clean in pts:
            x0 = (Fr(xr).limit_denominator(10 ** 12), Fr(xi).limit_denominator(10 ** 12))
            try:
                b = basis.straight_arm_basis(Cu, cv, x0, den=10 ** 14)
            except Exception as e:
                fail += 1; continue
            idx = [chain.chain_config(Cu.n, chain.bad_pieces(b), j)["index"] for j in range(1, Cu.n + 1)]
            ok = all(i == 1 for i in idx) == want_clean
            agree += ok; dis += (not ok)
            if not ok: print(f"   DISAGREE at {xr} {xi}: direct {idx}", flush=True)
        print(f"{tag}: full-mode chambers {w['chambers']}, checked {len(pts)} (all {w['dirtyA']} dirty + {min(nclean, len(cl))} clean): direct engine agrees {agree}, disagrees {dis}, failed {fail}", flush=True)

if __name__ == "__main__" and sys.argv[1] == "direct":
    direct(sys.argv[2:])
