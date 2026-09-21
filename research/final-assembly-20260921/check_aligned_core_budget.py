#!/usr/bin/env python3
"""Finite-set replay of inequality (3.1) of 02-multibranch-consumer.md.

Model (counting only, no geometry): Omega of size mu; components i with
missing sets E_i of size e_i; selected points y with branches (i, aligned?);
at each y the branch missing sets are pairwise disjoint, aligned ones equal
E_i, unaligned ones are arbitrary of size e_i; V_y disjoint from them of size
Delta_y; A_y = complement. Ledger (B): sum e_i + sum_S Delta = mu-1.
Checks: (3.1) holds on every instance; the bound is attained on some.
Mutation control: dropping the "aligned = E_i" rule breaks (3.1).
"""
import random, itertools, sys

def instance(rng, aligned_rule=True):
    h = rng.randint(1, 3)
    e = [rng.randint(1, 3) for _ in range(h)]
    slack_total = rng.randint(0, 4)
    mu = sum(e) + slack_total + 1
    Omega = list(range(mu))
    # component missing sets (aligned frames)
    E = []
    for i in range(h):
        E.append(set(rng.sample(Omega, e[i])))
    k = rng.randint(1, 3)          # selected points
    n_unsel = rng.randint(0, 2)    # unselected points carrying slack
    # distribute slack among selected and unselected points
    pts = k + n_unsel
    deltas = [0]*pts
    for _ in range(slack_total):
        deltas[rng.randrange(pts)] += 1
    A_sets, cost_u, a_count = [], [0]*h, [0]*h
    for y in range(k):
        # branches: list of (i, aligned flag); at most one aligned per comp
        brs = []
        for i in range(h):
            b = rng.randint(0, 2)
            for t in range(b):
                brs.append((i, t == 0 and rng.random() < 0.7))
        if not brs:
            brs = [(0, True)]
        used = set()
        ok = True
        for (i, al) in brs:
            if al and aligned_rule:
                M = E[i]
            else:
                free = [x for x in Omega if x not in used]
                if len(free) < e[i]:
                    ok = False; break
                M = set(rng.sample(free, e[i]))
            if M & used:
                ok = False; break
            used |= M
            if al: a_count[i] += 1
            else: cost_u[i] += 1
        if not ok:
            return None
        free = [x for x in Omega if x not in used]
        if len(free) < deltas[y]:
            return None
        V = set(rng.sample(free, deltas[y]))
        A_sets.append(set(Omega) - used - V)
    unsel_slack = sum(deltas[k:])
    cost = sum(cost_u[i]*e[i] for i in range(h)) - sum(e[i] for i in range(h) if a_count[i] == 0)
    bound = 1 + unsel_slack - cost
    inter = set(Omega)
    for A in A_sets:
        inter &= A
    return len(inter), bound

def run(seed, aligned_rule, N=20000):
    rng = random.Random(seed)
    viol = attained = tested = 0
    for _ in range(N):
        r = instance(rng, aligned_rule)
        if r is None: continue
        tested += 1
        size, bound = r
        if size < bound: viol += 1
        if size == bound and bound >= 1: attained += 1
    return tested, viol, attained

t, v, a = run(1, True)
print(f"aligned rule: tested={t} violations={v} bound_attained_positive={a}")
t2, v2, a2 = run(2, False)
print(f"mutation (aligned sets not shared): tested={t2} violations={v2}")
sys.exit(0 if (v == 0 and a > 0 and v2 > 0) else 1)
