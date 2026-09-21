#!/usr/bin/env python3
"""ACQ-repair: finite permutation / finite-set replays for the REPAIRED
acquisition package (02-result.md).  Every check names the lemma or the
numbered hypothesis (H1-H10) it tests.  PASS lines are evidence only.

  L1   exact overlap identity (two forms of Ovl agree)          [Lemma 1]
  L2F  forest credit WITH the disjoint-incident-block step        [Lemma 2(F)]
  L2Fm mutation: overlapping incident blocks break the credit      [Lemma 2(F)]
  L2Cy two-point cycle credit e_2-eps, count 1+r-eps               [Lemma 2(Cy)]
  L3   multibranch fixed set: C/31 formula vs the dropped equality [Lemma 3]
  L4   NS-frame lemma h in N(K)H => <H,h^-1Kh>=<H,K>; mutation     [Lemma 4, H8]
  M1   C/285 S3: (13) notin N(L2)L1, generation lost               [H8]
  M8   C/302: normal closure transitive, Stab(n) intransitive      [Theorem A0 certificate]
  M11  C/295: shared based meridian (12) is not an NS certificate  [H8]
  M7   C/300 s5 independent rewhiskering empties cap A             [H10 frame]
Run: python3 acq_repair_finite.py   (sympy.combinatorics only)
"""
import itertools
import random
import sys

from sympy.combinatorics import Permutation, PermutationGroup
from sympy.combinatorics.named_groups import SymmetricGroup

random.seed(2026092102)
FAILS = []


def report(name, ok, info=""):
    print(("PASS" if ok else "FAIL") + f": {name}" + (f"  [{info}]" if info else ""))
    if not ok:
        FAILS.append(name)


def ovl_pointwise(Omega, As):
    return sum(max(sum(1 for A in As if w not in A) - 1, 0) for w in Omega)


def ovl_sequential(Omega, As):
    tot, seen = 0, set()
    for A in As:
        comp = Omega - A
        tot += len(comp & seen)
        seen |= comp
    return tot


def check_L1():
    ok = True
    for _ in range(400):
        mu = random.randint(1, 9)
        Omega = set(range(mu))
        As = [set(w for w in Omega if random.random() < 0.6) for _ in range(random.randint(1, 5))]
        lhs = len(set.intersection(*As))
        rhs = mu - sum(mu - len(A) for A in As) + ovl_pointwise(Omega, As)
        if lhs != rhs or ovl_pointwise(Omega, As) != ovl_sequential(Omega, As):
            ok = False
    report("L1 exact identity |cap A| = mu - sum|Omega\\A| + Ovl, both Ovl forms agree (400 systems)", ok)


def forest_datum(disjoint=True):
    """Random forest-frame datum: blocks E_i, points y with incident sets I_y
    whose blocks are pairwise disjoint (disjoint=True: the C/300 (1) datum)."""
    mu = random.randint(3, 9)
    Omega = set(range(mu))
    h = random.randint(1, 3)
    E = []
    for _ in range(h):
        e = random.randint(1, max(1, mu // 2))
        E.append(set(random.sample(sorted(Omega), e)))
    pts = []
    for _ in range(random.randint(1, 4)):
        for _try in range(30):
            I = sorted(random.sample(range(h), random.randint(1, h)))
            if not disjoint or all(E[i].isdisjoint(E[j]) for i, j in itertools.combinations(I, 2)):
                break
        else:
            I = [random.randrange(h)]
        blocks = set().union(*[E[i] for i in I])
        rest = sorted(Omega - blocks)
        V = set(random.sample(rest, random.randint(0, max(0, len(rest) - 1)))) if rest else set()
        pts.append((I, V))
    As = [Omega - set().union(*[E[i] for i in I]) - V for I, V in pts]
    c = [sum(1 for I, _ in pts if i in I) for i in range(h)]
    return Omega, E, pts, As, c


def check_L2F():
    ok_bound = ok_point = True
    for _ in range(400):
        Omega, E, pts, As, c = forest_datum(True)
        # pointwise: k(w) >= sum_{i in J(w)} c_i, needs disjoint incident blocks
        for w in Omega:
            k = sum(1 for A in As if w not in A)
            J = [i for i in range(len(E)) if w in E[i]]
            if k < sum(c[i] for i in J):
                ok_point = False
        if ovl_pointwise(Omega, As) < sum((c[i] - 1) * len(E[i]) for i in range(len(E))):
            ok_bound = False
    report("L2F pointwise k(w) >= sum_{i in J(w)} c_i under disjoint incident blocks (400 data)", ok_point)
    report("L2F forest credit Ovl >= sum (c_i-1) e_i under disjoint incident blocks (400 data)", ok_bound)
    # ledger consequence: |cap A| >= 1 + sum_{S\T} Delta when sum e + sum_S Delta = mu-1
    ok_led = True
    tested = 0
    for _ in range(400):
        Omega, E, pts, As, c = forest_datum(True)
        mu = len(Omega)
        e_tot = sum(len(Ei) for Ei in E)
        DeltaT = sum(len(V) for _, V in pts)
        rest = mu - 1 - e_tot - DeltaT      # = sum_{S\T} Delta, must be >= 0 for a ledger
        if rest < 0:
            continue
        tested += 1
        if len(set.intersection(*As)) < 1 + rest:
            ok_led = False
    report("L2F with ledger (B): |cap_T A| >= 1 + sum_{S\\T} Delta", ok_led, f"{tested} ledger data")
    # mutation: overlapping incident blocks (C/300 (1) disjointness dropped)
    bad = 0
    for _ in range(400):
        Omega, E, pts, As, c = forest_datum(False)
        if ovl_pointwise(Omega, As) < sum((c[i] - 1) * len(E[i]) for i in range(len(E))):
            bad += 1
    Omega = {0, 1}
    E = [{0}, {0}]
    As = [Omega - {0}, Omega - {0}]        # two points, both incident to C_1 and C_2, blocks overlap
    exact = ovl_pointwise(Omega, As) == 1 and sum((2 - 1) * 1 for _ in E) == 2
    report("L2Fm mutation: overlapping incident blocks break Ovl >= sum(c_i-1)e_i (exact 2-sheet model: Ovl=1 < 2)",
           exact and bad > 0, f"{bad}/400 random violations")


def check_L2Cy():
    ok, pos, zero_cap = True, 0, 0
    for _ in range(300):
        e1, e2, r = random.randint(1, 3), random.randint(1, 3), random.randint(0, 2)
        mu = e1 + e2 + r + 1
        Omega = set(range(mu))
        pool = list(Omega)
        random.shuffle(pool)
        E1, E2 = set(pool[:e1]), set(pool[e1:e1 + e2])
        A1 = Omega - E1 - E2                       # n_{y1} = 1 + r
        others = [w for w in Omega if w not in E1]
        random.shuffle(others)
        E2p = set(others[:e2])                      # C_2 block at y_2 in the C_1 frame
        A2p = Omega - E1 - E2p
        eps1 = len(A1 & E2p)
        As = [A1, A2p]
        rhs = mu - sum(mu - len(A) for A in As) + ovl_pointwise(Omega, As)
        if len(A1 & A2p) != 1 + r - eps1 or len(A1 & A2p) != rhs or ovl_pointwise(Omega, As) != e1 + e2 - eps1:
            ok = False
        pos += eps1 > 0
        zero_cap += len(A1 & A2p) == 0
    report("L2Cy two-point cycle: |A1 cap A2'| = 1+r-eps_1 = Lemma 1 with credit e_1+(e_2-eps_1)", ok)
    report("L2Cy data with eps_1>0 exist; data with EMPTY common set exist (H10 not automatic)",
           pos > 0 and zero_cap > 0, f"eps>0: {pos}/300, empty: {zero_cap}/300")


def check_L3():
    # ordinary node of one component C, mu=3, d=2: branch meridians m1=m2=id
    # (order-one missing sheets), R1={0,1}, R2={1,2}.
    Omega = {0, 1, 2}
    R1, R2 = {0, 1}, {1, 2}
    FixK = Omega                      # local group <m1,m2> trivial here
    A_c31 = FixK & R1 & R2            # C/31 (1) with BOTH branch labels
    dropped = FixK & R1               # the dropped "Fix(K) cap R" equality
    report("L3 node model: C/31 set = {1}, |A| = 2d-mu = 1; dropped equality Fix(K) cap R gives {0,1} != A",
           A_c31 == {1} and len(A_c31) == 2 * 2 - 3 and dropped != A_c31)
    # complements of R_b pairwise disjoint (C/126 (L)) => |R1 cap R2| = 2d - mu
    report("L3 C/126 (L) count |R1 cap R2| = 2d-mu with disjoint complements", (Omega - R1).isdisjoint(Omega - R2)
           and len(R1 & R2) == 2 * 2 - 3)
    # a non-node multibranch model: an extra local generator moves a sheet of R1 cap R2
    K = PermutationGroup([Permutation(1, 2, size=3)])   # moves sheet 1 and 2
    fixK = {w for w in Omega if all(g(w) == w for g in K.generators)}
    report("L3 general multibranch: A = Fix(K) cap R1 cap R2 can be strictly smaller than R1 cap R2",
           (fixK & R1 & R2) == set() and (R1 & R2) == {1})


def normalizer_times(G, K, H):
    N = []
    for g in G.elements:
        Kg = PermutationGroup([g * k * g**-1 for k in K.generators])
        if Kg.order() == K.order() and Kg.is_subgroup(K):
            N.append(g)
    return {n * h for n in N for h in H.elements}


def conj(K, h):
    return PermutationGroup([h**-1 * k * h for k in K.generators])


def check_L4():
    G = SymmetricGroup(5)
    ok, changed = True, 0
    for _ in range(60):
        H = PermutationGroup([G.random(), G.random()])
        K = PermutationGroup([G.random()])
        NH = normalizer_times(G, K, H)
        h = random.choice(list(NH))
        lhs = PermutationGroup(H.generators + conj(K, h).generators)
        rhs = PermutationGroup(H.generators + K.generators)
        if lhs.order() != rhs.order() or not lhs.is_subgroup(rhs):
            ok = False
        others = [g for g in G.elements if g not in NH]
        if others:
            h2 = random.choice(others)
            if PermutationGroup(H.generators + conj(K, h2).generators).order() != rhs.order():
                changed += 1
    report("L4 NS-frame: h in N(K)H => <H,h^-1Kh> = <H,K> (60 random S5 replays)", ok)
    report("L4 mutation (H8 dropped): h notin N(K)H changes <H,h^-1Kh> in some replays", changed > 0, f"{changed}")


def check_M1():
    S3 = SymmetricGroup(3)
    L1 = PermutationGroup([Permutation(0, 1, size=3)])
    L2 = PermutationGroup([Permutation(1, 2, size=3)])
    h = Permutation(0, 2, size=3)
    both = PermutationGroup(L1.generators + L2.generators)
    aligned = PermutationGroup(L1.generators + conj(L2, h).generators)
    NH = normalizer_times(S3, L2, L1)
    report("M1 C/285 S3: <L1,L2>=S3 but <L1,(13)^-1 L2 (13)> has order 2; (13) notin N(L2)L1 => H8 fails",
           both.order() == 6 and aligned.order() == 2 and h not in NH, f"|N(L2)L1|={len(NH)}")


def check_M8():
    S4 = SymmetricGroup(4)
    Hn = PermutationGroup([Permutation(0, 1, size=4), Permutation(1, 2, size=4)])   # Stab(4)
    ncl = S4.normal_closure(Hn)
    report("M8 C/302: Stab(n) intransitive with transitive normal closure; A0 needs the actual generated image",
           (not Hn.is_transitive()) and ncl.is_transitive())


def check_M11():
    cusp = PermutationGroup([Permutation(0, 1, size=5), Permutation(1, 2, size=5)])
    node = PermutationGroup([Permutation(0, 1, size=5), Permutation(2, 3, size=5)])
    cores = [cusp] * 3 + [node] * 3
    joint = PermutationGroup([g for K in cores for g in K.generators])
    m12 = Permutation(0, 1, size=5)
    report("M11 C/295: all six tube cores contain (12) yet joint image S_{1234} is intransitive: a shared meridian is no H8",
           all(K.contains(m12) for K in cores) and joint.order() == 24 and not joint.is_transitive())
    As = [{3, 4}] * 3 + [{4}] * 3
    Omega = set(range(5))
    rhs = 5 - sum(5 - len(A) for A in As) + ovl_pointwise(Omega, As)
    e, mu = 2, 5
    ledger = e + sum(mu - e - len(A) for A in As)
    report("M11 C/295: Lemma 1 count 1 matches; ledger (B) fails (not a Keller source)", rhs == 1 and ledger != mu - 1,
           f"e+sumDelta={ledger}")


def check_M7():
    lost = 0
    for _ in range(300):
        Omega, E, pts, As, c = forest_datum(True)
        mu = len(Omega)
        if mu - 1 - sum(len(Ei) for Ei in E) - sum(len(V) for _, V in pts) < 0:
            continue
        # independent rewhiskering: each occurrence of E_i replaced by a random image
        As2 = []
        for I, V in pts:
            blocks = set()
            for i in I:
                blocks |= set(random.sample(sorted(Omega), len(E[i])))
            As2.append(Omega - blocks - V)
        if len(set.intersection(*As2)) == 0:
            lost += 1
    report("M7 C/300 s5: independently rewhiskered blocks can empty cap A (H10 frame alignment is load-bearing)",
           lost > 0, f"{lost}/300")


if __name__ == "__main__":
    for f in (check_L1, check_L2F, check_L2Cy, check_L3, check_L4, check_M1, check_M8, check_M11, check_M7):
        f()
    print("SUMMARY:", "ALL PASS" if not FAILS else f"FAIL {FAILS}")
    sys.exit(1 if FAILS else 0)
