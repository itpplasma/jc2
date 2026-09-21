#!/usr/bin/env python3
"""Independent reviewer checks for BP21-01 (missing-degree-one gate).

Written by the fresh reviewer (Fable), 21 September 2026.  This is NOT a
topology or source verifier: it models the local structure that the gate
actually uses and tests the elementary permutation facts plus deliberate
mutations.  What it models: over a generic smooth point p of an irreducible
component C, the finite normalization fibre is a list of points y, each
carrying a ramification index e_y>=1 and a retained/missing flag, with
retained => e_y=1 (etaleness of the original source).  The meridian acts on
the sum(e_y)=mu nearby sheets as a product of disjoint e_y-cycles.  The gate
needs only: R subset Fix, |supp| <= e = sum over missing y of e_y, and the
elementary fact that support <=1 forces identity.
"""
from __future__ import annotations
import itertools
from collections import Counter

counts: Counter[str] = Counter()


def require(ok: bool, label: str) -> None:
    if not ok:
        raise AssertionError(label)
    counts[label] += 1


def support(p):
    return {i for i, x in enumerate(p) if i != x}


def orbits(gens, n):
    parent = list(range(n))

    def root(i):
        while parent[i] != i:
            parent[i] = parent[parent[i]]
            i = parent[i]
        return i
    for g in gens:
        for i, j in enumerate(g):
            parent[root(i)] = root(j)
    return len({root(i) for i in range(n)})


def meridian_from_profile(profile):
    """profile: list of (e_y, retained). Returns (perm, retained_sheets, e)."""
    perm, retained, start = [], set(), 0
    e = 0
    for e_y, ret in profile:
        assert e_y >= 1
        assert not (ret and e_y != 1), 'retained points are etale: e_y=1'
        block = list(range(start, start + e_y))
        for k, s in enumerate(block):          # e_y-cycle on this germ
            perm.append(block[(k + 1) % e_y])
        if ret:
            retained.update(block)
        else:
            e += e_y
        start += e_y
    return tuple(perm), retained, e


# 1. Elementary permutation fact, exhaustive n<=7.
for n in range(1, 8):
    for p in itertools.permutations(range(n)):
        require(len(support(p)) != 1, 'no_permutation_moves_exactly_one_point')
        if len(support(p)) <= 1:
            require(p == tuple(range(n)), 'support_le_1_is_identity')

# 2. Local-structure model, exhaustive over all profiles with mu<=7 and
#    at least one missing point (complete-divisor hypothesis: e>=1).
def profiles(mu):
    # ordered lists of (e_y, retained) with sum e_y = mu
    if mu == 0:
        yield []
        return
    for e_y in range(1, mu + 1):
        for rest in profiles(mu - e_y):
            yield [(e_y, False)] + rest
            if e_y == 1:
                yield [(1, True)] + rest

seen_e1, seen_unramified_missing_e2 = 0, 0
for mu in range(1, 8):
    for prof in profiles(mu):
        perm, R, e = meridian_from_profile(prof)
        if e == 0:
            continue                                  # not a nonproper component
        d = mu - e
        require(len(R) == d, 'retained_degree_is_mu_minus_e')
        require(R.isdisjoint(support(perm)), 'retained_subset_of_fixed')
        moved = sum(ey for ey, ret in prof if not ret and ey >= 2)
        require(len(support(perm)) == moved, 'support_equals_sum_ramified_missing')
        require(len(support(perm)) <= e, 'support_at_most_e')
        if e == 1:
            seen_e1 += 1
            require(perm == tuple(range(mu)), 'e_equals_1_forces_identity')
            # the single missing sheet is FIXED but NOT retained:
            require(len(set(range(mu)) - support(perm)) == mu and d == mu - 1,
                    'e1_missing_unramified_sheet_is_fixed_not_retained')
        # sharper form: meridian trivial iff every missing e_y == 1
        triv = perm == tuple(range(mu))
        require(triv == all(ey == 1 for ey, ret in prof if not ret),
                'identity_iff_all_missing_unramified')
        if e >= 2 and triv:
            seen_unramified_missing_e2 += 1
            require(len(set(range(mu)) - support(perm)) > d,
                    'fixed_not_subset_retained_control')
require(seen_e1 > 0 and seen_unramified_missing_e2 > 0, 'controls_exercised')

# 3. Group level: normal closure of identity is trivial, transitivity needs mu=1.
for mu in range(2, 8):
    require(orbits([tuple(range(mu))], mu) == mu, 'trivial_action_intransitive_for_mu_gt_1')
require(orbits([tuple(range(1))], 1) == 1, 'trivial_action_transitive_only_at_mu_1')

# 4. Mutations.
# (A) reducible complete divisor, ONE component with e_1=1 (identity meridian),
#     other component e_2=2 (transposition): still transitive, no contradiction.
ident2, swap2 = (0, 1), (1, 0)
require(orbits([ident2, swap2], 2) == 1, 'mutation_A_one_killed_component_no_contradiction')
# (B) reducible, EVERY component e_i=1: all meridians identity, intransitive.
require(orbits([ident2, ident2], 2) == 2, 'mutation_B_all_e_i_le_1_contradiction')
# (C) non-complete: pretending C_1 alone is the divisor while C_2 carries a
#     missing prime; the actual complement group is that of C_1 u C_2 and its
#     other generator survives.  Same permutation data as (A).
require(orbits([swap2], 2) == 1, 'mutation_C_noncomplete_divisor_action_survives')
# (D) e=2 realized by two unramified missing points: meridian identity, so the
#     gate contradiction ALSO applies; e>=2 is necessary, not sufficient for
#     a nontrivial meridian.
perm, R, e = meridian_from_profile([(1, True), (1, False), (1, False)])
require(e == 2 and perm == (0, 1, 2), 'mutation_D_e2_all_unramified_is_identity')
# (E) e=2 realized by one missing point of index 2: transposition, no gate.
perm, R, e = meridian_from_profile([(1, True), (2, False)])
require(e == 2 and perm == (0, 2, 1), 'mutation_E_e2_ramified_transposition_survives')

# 5. 31/1728 ledger regression (irreducible, A1-normalized, b_y*=2):
#    n_y* = 1 - e + S_other, S_other = sum_{z != y*} Delta_z >= 0.
def residual_e_values(b_star, S_other, e_max=12):
    return [e for e in range(1, e_max + 1) if 1 - (b_star - 1) * e + S_other >= 0]
require(residual_e_values(2, 0) == [1], 'ledger_b2_S0_forces_e_1')
require(all(e >= 2 for e in residual_e_values(2, 1)) is False and
        residual_e_values(2, 1) == [1, 2], 'ledger_nonzero_other_defect_admits_e_2')
require(residual_e_values(1, 0) == list(range(1, 13)), 'ledger_unibranch_centre_no_constraint')
# composition: gate e>=2 and ledger e in {1} -> empty
require([e for e in residual_e_values(2, 0) if e >= 2] == [], 'gate_composed_with_ledger_is_empty')

for k, v in sorted(counts.items()):
    print(f'{k}: {v}')
print('TOTAL', sum(counts.values()))
print('STATUS PASS_FINITE_MODEL_ONLY (no topology, no source applicability verified)')
