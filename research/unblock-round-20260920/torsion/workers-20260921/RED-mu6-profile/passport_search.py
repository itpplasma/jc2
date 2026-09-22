#!/usr/bin/env python3
"""Exhaustive two-node H_C passport decision for one missing-prime index profile.

Finite permutation shadow only.  Nothing here asserts realization by a curve
complement or a Keller map.  Every condition is a toggle so that a drop-one
analysis records which conditions are load-bearing.

Profile = (mu, p1, p2): p_i = Kummer index partition of the missing primes
over C_i (all residue degrees 1, immersed components), e_i = sum(p_i).
Frame  = C_1 tube frame at y_1 (C/284 transports the C_1 missing SET along
the C_1 tube, so E_1(y_2) = E_1 as a set; the C_1 meridian at y_2 is a
conjugate of a_1 inside E_1).  The loose CC frame (any common frame, E_1(y_2)
arbitrary) is also provided to reproduce the CC mu=7 counterpassport.
"""
import itertools, json, sys, hashlib
from collections import Counter


def parts(n, lo=1):
    if n == 0:
        yield ()
    for a in range(lo, n + 1):
        for tail in parts(n - a, a):
            yield (a,) + tail


def compose(p, q):  # (p*q)(x) = p(q(x))
    return tuple(p[q[i]] for i in range(len(p)))


def perm_from_blocks(n, blocks):
    p = list(range(n))
    for b in blocks:
        for x, y in zip(b, b[1:] + b[:1]):
            p[x] = y
    return tuple(p)


def cycle_type(p):
    seen, ct = set(), []
    for i in range(len(p)):
        if i in seen:
            continue
        j, l = i, 0
        while j not in seen:
            seen.add(j); j = p[j]; l += 1
        ct.append(l)
    return tuple(sorted(ct, reverse=True))


def orbit(gens, start=0):
    seen, todo = {start}, [start]
    while todo:
        x = todo.pop()
        for g in gens:
            if g[x] not in seen:
                seen.add(g[x]); todo.append(g[x])
    return seen


def perms_of_type_on(support, shape):
    """All permutations with cycle type `shape` (parts >=1) supported in
    `support` (fixed points allowed inside the support for parts equal 1).
    Enumerated without duplicates: choose ordered blocks for parts >=2 as
    distinct cycles."""
    support = tuple(sorted(support))
    n_all = max(support) + 1 if support else 0
    big = [a for a in shape if a >= 2]
    out = set()

    def rec(rem, shape_left, blocks):
        if not shape_left:
            out.add(tuple(blocks)); return
        a = shape_left[0]
        for comb in itertools.combinations(rem, a):
            first = comb[0]
            for tail in itertools.permutations(comb[1:]):
                cyc = (first,) + tail
                rec(tuple(x for x in rem if x not in comb), shape_left[1:], blocks + [cyc])
    rec(support, tuple(big), [])
    return out


def signed_contains(weights, target):
    vals = {0}
    for a in weights:
        vals = {v + c * a for v in vals for c in (-1, 0, 1)}
    return target in vals


def enumerate_passports(mu, p1, p2, cond, frame="tube", want_leak=None):
    """Return list of passports (dicts) satisfying the enabled conditions."""
    e1, e2 = sum(p1), sum(p2)
    r = mu - 1 - e1 - e2
    n = 1 + r
    res = {"mu": mu, "p1": p1, "p2": p2, "e1": e1, "e2": e2, "r": r, "n": n,
           "killed_by": None, "passports": []}
    if cond.get("LEDGER", True) and r != 0:
        res["killed_by"] = "LEDGER (immersed: r must be 0)"; return res
    if r < 0:
        res["killed_by"] = "LEDGER (negative r)"; return res
    if cond.get("LEMMA4", True) and (2 * e1 > mu or 2 * e2 > mu):
        res["killed_by"] = "LEMMA4 (2e_i<=mu: each immersed component has an intrinsic node with n_z=mu-2e_i>=0)"
        return res
    if cond.get("SIGNED", True) and not (signed_contains(p1, n) and signed_contains(p2, n)):
        res["killed_by"] = "SIGNED (n not in B_1 cap B_2: bound holds in some frame)"; return res
    if cond.get("GP", True):
        # (G'): mu-1 = sum_i[(I_i+1)J_i + k_i] - B with I_i=0, J_i=sum(a-1), k_i=len(p_i)
        J1, J2 = sum(a - 1 for a in p1), sum(a - 1 for a in p2)
        B = (J1 + len(p1) + J2 + len(p2)) - (mu - 1)
        if B != 0 or n != 1:
            res["killed_by"] = f"GP ((G') needs B=0, got B={B}; (P') n_y={n})"; return res
    omega = frozenset(range(mu))
    E1 = tuple(range(e1)); E2 = tuple(range(e1, e1 + e2))
    a1 = perm_from_blocks(mu, [tuple(E1[k:k + a]) for k, a in zip(itertools.accumulate((0,) + p1[:-1]), p1) if a >= 2])
    b1 = perm_from_blocks(mu, [tuple(E2[k:k + a]) for k, a in zip(itertools.accumulate((0,) + p2[:-1]), p2) if a >= 2])
    A1 = omega - set(E1) - set(E2)
    if frame == "tube":      # C_1 tube is the connector for both nodes: E_1(y_2)=E_1
        pairs = [(E1, E2b) for E2b in itertools.combinations(sorted(omega - set(E1)), e2)]
    elif frame == "forest":  # C/300 tree edge through the C_2 tube: E_2(y_2)=E_2, closing holonomy moves E_1
        pairs = [(E1b, E2) for E1b in itertools.combinations(sorted(omega - set(E2)), e1)]
    else:                    # loose CC frame: both sets free
        pairs = [(E1b, E2b) for E1b in itertools.combinations(range(mu), e1)
                 for E2b in itertools.combinations(sorted(omega - set(E1b)), e2)]
    for (E1b, E2b) in pairs:
        if True:
            A2 = omega - set(E1b) - set(E2b)
            leak = n - len(A1 & A2)
            if want_leak is not None and leak != want_leak:
                continue
            for a2 in perms_of_type_on(E1b, p1):
                a2p = perm_from_blocks(mu, a2)
                for b2 in perms_of_type_on(E2b, p2):
                    b2p = perm_from_blocks(mu, b2)
                    gens = (a1, b1, a2p, b2p)
                    if cond.get("COMMUTE", True) and (compose(a1, b1) != compose(b1, a1) or compose(a2p, b2p) != compose(b2p, a2p)):
                        continue
                    if cond.get("TRANSITIVE", True) and len(orbit(gens)) != mu:
                        continue
                    res["passports"].append({"E1_y2": E1b, "E2_y2": E2b, "a2": a2, "b2": b2,
                                             "A1": sorted(A1), "A2": sorted(A2), "leak": leak})
    if not res["passports"]:
        res["killed_by"] = res["killed_by"] or "no passport (enabled: %s)" % ",".join(k for k, v in cond.items() if v)
    return res


ALL = {"LEDGER": True, "LEMMA4": True, "SIGNED": True, "GP": True, "COMMUTE": True, "TRANSITIVE": True}


def summary(res):
    c = Counter(p["leak"] for p in res["passports"])
    return {"killed_by": res["killed_by"], "count": len(res["passports"]), "by_leak": dict(sorted(c.items()))}


if __name__ == "__main__":
    out = {}
    targets = [(6, (2, 1), (1, 1)), (6, (1, 1), (2, 1))]
    controls = [(5, (1,), (2, 1)), (5, (2, 1), (1,)), (5, (2,), (2,)), (5, (3,), (1,)),
                (6, (2, 1), (2,)), (6, (2,), (2, 1)), (6, (3,), (2,)), (6, (1, 1, 1), (2,))]
    for (mu, p1, p2) in targets + controls:
        key = f"mu{mu}_{p1}_{p2}"
        row = {"all": summary(enumerate_passports(mu, p1, p2, ALL))}
        for drop in ALL:
            cond = dict(ALL); cond[drop] = False
            row["drop_" + drop] = summary(enumerate_passports(mu, p1, p2, cond))
        row["only_COMMUTE_SEPARATION"] = summary(enumerate_passports(mu, p1, p2, {k: False for k in ALL} | {"COMMUTE": True}))
        out[key] = row
        print(key, json.dumps(row, sort_keys=True))
    # CC positive control: loose frame, CC conditions only (ledger, signed, commute, transitive), mu=7 first hit
    cc = {"LEDGER": True, "LEMMA4": False, "SIGNED": True, "GP": False, "COMMUTE": True, "TRANSITIVE": True}
    hits = {}
    for mu in range(3, 8):
        for e1 in range(1, mu):
            e2 = mu - 1 - e1
            if e2 < 1: continue
            for p1 in parts(e1):
                for p2 in parts(e2):
                    res = enumerate_passports(mu, p1, p2, cc, frame="loose", want_leak=1)
                    if res["passports"]:
                        hits.setdefault(mu, []).append((p1, p2, len(res["passports"])))
    out["cc_control_loose_frame_leak1"] = {str(k): v for k, v in hits.items()}
    print("CC control (loose frame, CC conditions, leak=1>r):", json.dumps(out["cc_control_loose_frame_leak1"]))
    # tube-frame version of the same scan
    hits_t = {}
    for mu in range(3, 8):
        for e1 in range(1, mu):
            e2 = mu - 1 - e1
            if e2 < 1: continue
            for p1 in parts(e1):
                for p2 in parts(e2):
                    res = enumerate_passports(mu, p1, p2, cc | {"LEMMA4": True}, frame="tube", want_leak=1)
                    if res["passports"]:
                        hits_t.setdefault(mu, []).append((p1, p2, len(res["passports"])))
    out["tube_frame_leak1_with_lemma4"] = {str(k): v for k, v in hits_t.items()}
    print("tube frame + LEMMA4, leak=1 survivors by mu:", json.dumps(out["tube_frame_leak1_with_lemma4"]))
    hits_f = {}
    for mu in range(3, 9):
        for e1 in range(1, mu):
            e2 = mu - 1 - e1
            if e2 < 1: continue
            for p1 in parts(e1):
                for p2 in parts(e2):
                    res = enumerate_passports(mu, p1, p2, cc | {"LEMMA4": True}, frame="forest", want_leak=1)
                    if res["passports"]:
                        hits_f.setdefault(mu, []).append((p1, p2, len(res["passports"])))
    out["forest_frame_leak1_with_lemma4"] = {str(k): v for k, v in hits_f.items()}
    print("forest frame (C_2 tube tree edge) + LEMMA4, leak=1 survivors by mu<=8:", json.dumps(out["forest_frame_leak1_with_lemma4"]))
    for (mu,p1,p2) in targets:
        res = enumerate_passports(mu, p1, p2, ALL, frame="forest")
        out[f"forest_mu{mu}_{p1}_{p2}"] = summary(res)
        res2 = enumerate_passports(mu, p1, p2, ALL | {"TRANSITIVE": False}, frame="forest")
        out[f"forest_noTRANS_mu{mu}_{p1}_{p2}"] = summary(res2)
        print("forest frame target", (mu,p1,p2), summary(res), "| without TRANSITIVE:", summary(res2))
    payload = json.dumps(out, sort_keys=True, default=str)
    print("sha256", hashlib.sha256(payload.encode()).hexdigest())
    with open(sys.argv[1] if len(sys.argv) > 1 else "/dev/null", "w") as f:
        f.write(payload)
