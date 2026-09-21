#!/usr/bin/env python3
"""Exact bounded search for two-node H_C cycle passports.

This is deliberately a finite permutation/source-ledger falsifier.  It does
not assert realization by an algebraic curve or a Keller source.
"""

from itertools import combinations
from math import factorial
import json
import hashlib


def parts(n, lo=1):
    if n == 0:
        yield ()
    for a in range(lo, n + 1):
        for tail in parts(n - a, a):
            yield (a,) + tail


def perm_identity(n): return tuple(range(n))


def compose(p, q): return tuple(p[q[i]] for i in range(len(p)))


def cycles_perm(n, blocks):
    p = list(range(n))
    for block in blocks:
        b = tuple(block)
        for x, y in zip(b, b[1:] + b[:1]):
            p[x] = y
    return tuple(p)


def orbit(gens, start=0):
    seen = {start}
    todo = [start]
    while todo:
        x = todo.pop()
        for g in gens:
            y = g[x]
            if y not in seen:
                seen.add(y); todo.append(y)
    return seen


def bounded_signed_contains(weights, target):
    vals = {0}
    for a in weights:
        vals = {v + c*a for v in vals for c in (-1, 0, 1)}
    return target in vals


def ordered_blocks(support, shape):
    """All block allocations for a fixed ordered ramification partition.

    Equal-sized blocks may be repeated in the enumeration.  That harmless
    duplication is preferable to an invalid symmetry reduction when adjacent
    ramification indices have different sizes.  Cycle orientation is
    irrelevant for orbit connectivity, the property used here.
    """
    support = tuple(sorted(support))
    if not shape:
        yield ()
        return
    a = shape[0]
    for block in combinations(support, a):
        rem = tuple(x for x in support if x not in block)
        for tail in ordered_blocks(rem, shape[1:]):
            yield (block,) + tail


def canonical_node1(mu, p1, p2):
    e1, e2 = sum(p1), sum(p2)
    s1 = tuple(range(e1)); s2 = tuple(range(e1, e1 + e2))
    def blocks(s, shape):
        out=[]; k=0
        for a in shape: out.append(tuple(s[k:k+a])); k += a
        return tuple(out)
    return s1, s2, cycles_perm(mu, blocks(s1,p1)), cycles_perm(mu,blocks(s2,p2))


def search(max_mu=11, stop_first=True):
    stats = {"max_mu": max_mu, "rows": 0, "ledger_rows": 0,
             "incidence_rows": 0, "generated_rows": 0, "hits": []}
    for mu in range(3, max_mu + 1):
      omega=set(range(mu))
      for r in range(0, mu-2):
        n=1+r
        for e1 in range(1,mu):
          e2=mu-1-r-e1
          if e2<1: continue
          for p1 in parts(e1):
           for p2 in parts(e2):
            stats["ledger_rows"] += 1
            # Failure in both component frames requires the exact signed
            # incidence obstruction to allow n for both opposite components.
            if not (bounded_signed_contains(p1,n) and bounded_signed_contains(p2,n)):
                continue
            stats["incidence_rows"] += 1
            E1,E2,a1,b1=canonical_node1(mu,p1,p2)
            for E1b in combinations(range(mu),e1):
              rem=omega-set(E1b)
              for E2b in combinations(sorted(rem),e2):
                A1=omega-set(E1)-set(E2); A2=omega-set(E1b)-set(E2b)
                leak=n-len(A1&A2)
                if leak <= r: continue
                for B1 in ordered_blocks(E1b,p1):
                 a2=cycles_perm(mu,B1)
                 for B2 in ordered_blocks(E2b,p2):
                  stats["rows"] += 1
                  b2=cycles_perm(mu,B2)
                  # literal transverse-node relation in one based frame
                  if compose(a1,b1)!=compose(b1,a1) or compose(a2,b2)!=compose(b2,a2):
                      raise AssertionError("disjoint supports must commute")
                  if len(orbit((a1,b1,a2,b2))) != mu: continue
                  stats["generated_rows"] += 1
                  hit={"mu":mu,"r":r,"n":n,"p1":p1,"p2":p2,
                       "E1":E1,"E2":E2,"E1_second":E1b,"E2_second":E2b,
                       "A1":sorted(A1),"A2":sorted(A2),"leak":leak,
                       "a1":a1,"b1":b1,"a2":a2,"b2":b2}
                  stats["hits"].append(hit)
                  if stop_first: return stats
    return stats


def mutations(hit):
    mu=hit["mu"]
    gens=tuple(tuple(hit[k]) for k in ("a1","b1","a2","b2"))
    return {
      "literal_transitive": len(orbit(gens))==mu,
      "drop_second_node_breaks_generation": len(orbit(gens[:2]))<mu,
      "delete_one_generator_can_break": any(len(orbit(gens[:i]+gens[i+1:]))<mu for i in range(4)),
      "leak_recomputed": hit["n"]-len(set(hit["A1"])&set(hit["A2"])),
      "ledger_recomputed": sum(hit["p1"])+sum(hit["p2"])+hit["r"],
      "signed_1": bounded_signed_contains(hit["p1"],hit["n"]),
      "signed_2": bounded_signed_contains(hit["p2"],hit["n"]),
    }


if __name__ == "__main__":
    result=search()
    if result["hits"]:
        result["mutations"]=mutations(result["hits"][0])
    payload=json.dumps(result,sort_keys=True,separators=(",",":"))
    print(json.dumps(result,indent=2,sort_keys=True))
    print("sha256",hashlib.sha256(payload.encode()).hexdigest())
