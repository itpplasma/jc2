#!/usr/bin/env python3
"""ACQ-no-stalling: finite permutation models of the acquisition theorem.

Checks (each prints PASS/FAIL; exit status 1 on any FAIL):
  L1  NS-frame lemma:  h in N(K).H  =>  <H, h^-1 K h> = <H, K>   (random S_n)
      and a mutation: h notin N(K).H can change the generated group.
  L2  exact overlap identity |cap A_j| = mu - sum|Omega\\A_j| + Ovl, both
      forms of Ovl agree (random set systems).
  L3  forest credit: shared E_i blocks give Ovl >= sum (c_i-1) e_i, and
      |cap A| >= 1 + sum_{S\\T} Delta when the ledger holds; independent
      rewhiskering of the blocks (C/300 s5 mutation) can empty cap A.
  L4  two-point cycle: |A_1 cap A_2'| = 1 + r - eps_1 (W3 identity) is the
      Ovl identity with credit e_2 - eps.
  C1  C/285 s5 S3 control: NS-frame fails for the rewhiskering h=(13).
  C2  C/295 S5 control: rewhiskered tube cores share (12) (W1 satisfied),
      joint image S_{1234} intransitive => W1 is not a valid no-stalling
      condition; ledger (B) fails for this non-Keller model; some tube
      choices generate S5 (EXISTS not refuted at finite level).
  C3  C/302 normal-closure control G_n: H_n normally generates but is
      intransitive; hypothesis H_T = G of the theorem fails.
Only sympy.combinatorics is used.  Run: python3 acq_finite_models.py
"""
import itertools
import random
import sys

from sympy.combinatorics import Permutation, PermutationGroup
from sympy.combinatorics.named_groups import SymmetricGroup

random.seed(20260921)
FAILS = []


def report(name, ok, info=""):
    print(("PASS" if ok else "FAIL") + f": {name}" + (f"  [{info}]" if info else ""))
    if not ok:
        FAILS.append(name)


def gen(perms, n):
    perms = [p for p in perms if p.size == n] or [Permutation(list(range(n)))]
    return PermutationGroup(perms)


def normalizer_times(G, K, H):
    """Set N_G(K).H as a set of group elements (G small)."""
    N = []
    for g in G.elements:
        Kg = PermutationGroup([g * k * g**-1 for k in K.generators])
        if Kg.order() == K.order() and Kg.is_subgroup(K):
            N.append(g)
    return {n * h for n in N for h in H.elements}


def conj(K, h):
    return PermutationGroup([h**-1 * k * h for k in K.generators])


# ---------------- L1: NS-frame lemma --------------------------------------
def check_L1():
    n = 5
    G = SymmetricGroup(n)
    ok = True
    changed = 0
    for _ in range(60):
        H = gen([G.random() for _ in range(2)], n)
        K = gen([G.random() for _ in range(1)], n)
        NH = normalizer_times(G, K, H)
        h = random.choice(list(NH))
        lhs = PermutationGroup(H.generators + conj(K, h).generators)
        rhs = PermutationGroup(H.generators + K.generators)
        if lhs.order() != rhs.order() or not lhs.is_subgroup(rhs):
            ok = False
        # mutation: h outside N(K).H
        others = [g for g in G.elements if g not in NH]
        if others:
            h2 = random.choice(others)
            lhs2 = PermutationGroup(H.generators + conj(K, h2).generators)
            if lhs2.order() != rhs.order():
                changed += 1
    report("L1 NS-frame lemma <H,h^-1Kh>=<H,K> for h in N(K)H", ok)
    report("L1 mutation: h notin N(K)H changes <H,h^-1Kh> in some cases", changed > 0, f"{changed} changes")


# ---------------- L2: exact overlap identity ------------------------------
def ovl_pointwise(Omega, As):
    return sum(max(sum(1 for A in As if w not in A) - 1, 0) for w in Omega)


def ovl_sequential(Omega, As):
    tot = 0
    seen = set()
    for A in As:
        comp = Omega - A
        tot += len(comp & seen)
        seen |= comp
    return tot


def check_L2():
    ok = True
    for _ in range(300):
        mu = random.randint(1, 9)
        Omega = set(range(mu))
        m = random.randint(1, 5)
        As = [set(random.sample(sorted(Omega), random.randint(0, mu))) for _ in range(m)]
        cap = set.intersection(*As)
        rhs = mu - sum(mu - len(A) for A in As) + ovl_pointwise(Omega, As)
        if len(cap) != rhs or ovl_pointwise(Omega, As) != ovl_sequential(Omega, As):
            ok = False
    report("L2 exact identity |cap A| = mu - sum|Omega\\A| + Ovl (two forms agree)", ok)


# ---------------- L3: forest credit ---------------------------------------
def check_L3():
    ok = True
    emptied = 0
    for _ in range(300):
        h = random.randint(1, 3)            # components
        e = [random.randint(1, 3) for _ in range(h)]
        m = random.randint(1, 4)            # charged points
        # each charged point y: I_y subset components (component-simple),
        # Delta_y >= 0; ledger: sum e + sum_S Delta = mu-1 with S = T u {extra}
        I = [set(random.sample(range(h), random.randint(1, h))) for _ in range(m)]
        Delta = [random.randint(0, 2) for _ in range(m)]
        r = random.randint(0, 2)            # sum_{S\T} Delta
        mu = sum(e) + sum(Delta) + r + 1
        Omega = set(range(mu))
        # forest frame: fixed disjoint blocks E_i
        pool = list(Omega)
        random.shuffle(pool)
        E = []
        pos = 0
        for i in range(h):
            E.append(set(pool[pos:pos + e[i]]))
            pos += e[i]
        rest = pool[pos:]
        As = []
        for y in range(m):
            comp = set().union(*[E[i] for i in I[y]])
            V = set(random.sample(rest, Delta[y]))
            As.append(Omega - comp - V)
        c = [sum(1 for y in range(m) if i in I[y]) for i in range(h)]
        credit = sum((c[i] - 1) * e[i] for i in range(h))
        cap = set.intersection(*As)
        if ovl_pointwise(Omega, As) < credit or len(cap) < 1 + r:
            ok = False
        # mutation: rewhisker each occurrence of E_i independently
        As2 = []
        for y in range(m):
            comp = set()
            for i in I[y]:
                comp |= set(random.sample(sorted(Omega), e[i]))
            V = set(random.sample(rest, Delta[y]))
            As2.append(Omega - comp - V)
        if len(set.intersection(*As2)) == 0:
            emptied += 1
    report("L3 forest credit Ovl >= sum(c_i-1)e_i and |cap A| >= 1 + sum_{S\\T}Delta", ok)
    report("L3 mutation: independent rewhiskering of blocks can empty cap A", emptied > 0, f"{emptied}/300")


# ---------------- L4: two-point cycle --------------------------------------
def check_L4():
    ok = True
    pos_eps = 0
    for _ in range(300):
        e1, e2, r = random.randint(1, 3), random.randint(1, 3), random.randint(0, 2)
        mu = e1 + e2 + r + 1
        Omega = set(range(mu))
        pool = list(Omega)
        random.shuffle(pool)
        E1, E2 = set(pool[:e1]), set(pool[e1:e1 + e2])
        A1 = Omega - E1 - E2                       # n_{y1} = 1 + r
        # second node in the C_1 tube frame: E_1 identical, E_2' = pi(E_2)
        # with pi a permutation fixing E_1 setwise (holonomy preserves R_1)
        others = [w for w in Omega if w not in E1]
        random.shuffle(others)
        E2p = set(others[:e2])
        A2p = Omega - E1 - E2p
        eps1 = len(A1 & E2p)
        lhs = len(A1 & A2p)
        As = [A1, A2p]
        rhs = mu - sum(mu - len(A) for A in As) + ovl_pointwise(Omega, As)
        credit = e1 + (e2 - eps1)
        if lhs != 1 + r - eps1 or lhs != rhs or ovl_pointwise(Omega, As) != credit:
            ok = False
        if eps1 > 0:
            pos_eps += 1
    report("L4 two-point cycle: |A1 cap A2'| = 1+r-eps_1 = Ovl identity with credit e_2-eps", ok)
    report("L4 datum with eps_1>0 exists (second attachment costs eps)", pos_eps > 0, f"{pos_eps}/300")


# ---------------- C1: C/285 S3 control -------------------------------------
def check_C1():
    n = 3
    S3 = SymmetricGroup(3)
    L1 = gen([Permutation(0, 1, size=3)], 3)
    L2 = gen([Permutation(1, 2, size=3)], 3)
    both = PermutationGroup(L1.generators + L2.generators)
    h = Permutation(0, 2, size=3)
    L2h = conj(L2, h)
    aligned = PermutationGroup(L1.generators + L2h.generators)
    NH = normalizer_times(S3, L2, L1)
    report("C1 C/285: L1,L2 generate S3; rewhiskered by (13) they give <(12)>",
           both.order() == 6 and aligned.order() == 2)
    report("C1 C/285: NS-frame fails, (13) notin N(L2).L1", h not in NH,
           f"N(L2).L1 has {len(NH)} elements")
    A1, A2, A2h = {2}, {0}, {2}
    rhs = 3 - (3 - len(A1)) - (3 - len(A2h)) + ovl_pointwise({0, 1, 2}, [A1, A2h])
    report("C1 C/285: overlap identity, aligned frame |A1 cap A2h| = 3-2-2+2 = 1",
           len(A1 & A2h) == rhs == 1)
    rhs0 = 3 - (3 - len(A1)) - (3 - len(A2)) + ovl_pointwise({0, 1, 2}, [A1, A2])
    report("C1 C/285: unaligned frame |A1 cap A2| = 3-2-2+1 = 0 (credit lost)",
           len(A1 & A2) == rhs0 == 0)


# ---------------- C2: C/295 S5 control -------------------------------------
def check_C2():
    n = 5
    S5 = SymmetricGroup(5)
    cusp = gen([Permutation(0, 1, size=5), Permutation(1, 2, size=5)], 5)      # S_{123}
    node = gen([Permutation(0, 1, size=5), Permutation(2, 3, size=5)], 5)      # <(12),(34)>
    cores = [cusp, cusp, cusp, node, node, node]
    joint = PermutationGroup([g for K in cores for g in K.generators])
    m12 = Permutation(0, 1, size=5)
    shared = all(K.contains(m12) for K in cores)
    report("C2 C/295: every rewhiskered core contains the base meridian (12) (W1 hypothesis holds)", shared)
    report("C2 C/295: joint image is S_{1234}, intransitive, so W1 is refuted",
           joint.order() == 24 and not joint.is_transitive())
    Omega = set(range(5))
    As = [{3, 4}] * 3 + [{4}] * 3
    cap = set.intersection(*As)
    rhs = 5 - sum(5 - len(A) for A in As) + ovl_pointwise(Omega, As)
    report("C2 C/295: overlap identity |cap A| = 1 (sheet 5) matches", len(cap) == rhs == 1)
    # ledger (B) for this non-Keller model: e=2 (meridian moves {1,2}), d=3
    e, mu = 2, 5
    Delta = [mu - e - len(A) for A in As]
    report("C2 C/295: ledger (B) e + sum Delta = mu-1 FAILS (not a Keller source)",
           e + sum(Delta) != mu - 1, f"e+sumDelta={e + sum(Delta)}")
    # tube group Gamma = S_{12} x S_{345}; EXISTS at finite level
    Gamma = gen([Permutation(0, 1, size=5), Permutation(2, 3, size=5), Permutation(3, 4, size=5)], 5)
    found = False
    for g1, g2 in itertools.product(Gamma.elements, repeat=2):
        K1 = conj(cusp, g1)
        K2 = conj(cusp, g2)
        if PermutationGroup(cusp.generators + K1.generators + K2.generators).order() == 120:
            found = True
            break
    report("C2 C/295: some same-tube rewhiskering of three cusps generates S5 (EXISTS not refuted)", found)


# ---------------- C3: C/302 normal closure control -------------------------
def check_C3():
    # G_n = {(sigma,z): sign(sigma) = (-1)^z}; model z mod 2 only for the
    # permutation content: H_n = Stab(n) acts intransitively while its
    # normal closure in S_n is transitive (n=4).
    n = 4
    S4 = SymmetricGroup(4)
    Hn = gen([Permutation(0, 1, size=4), Permutation(1, 2, size=4)], 4)   # Stab(4) = S_3
    ncl = S4.normal_closure(Hn)
    report("C3 C/302 model: Stab(n) intransitive, normal closure transitive; theorem needs H_T = G",
           (not Hn.is_transitive()) and ncl.is_transitive() and Hn.order() < S4.order())


if __name__ == "__main__":
    check_L1()
    check_L2()
    check_L3()
    check_L4()
    check_C1()
    check_C2()
    check_C3()
    print("SUMMARY:", "ALL PASS" if not FAILS else f"{len(FAILS)} FAIL: {FAILS}")
    sys.exit(1 if FAILS else 0)
