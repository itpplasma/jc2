# R6(b) mu=10 cells via braid-monodromy small presentations: feasibility wall moved from index 3 to index 6, index 10 still unreached

- CLAIM: none of AUTHOR-PROOF/exclusion/survivor form. This is a computational-mechanism checkpoint:
  replacing the raw Wirtinger presentation by the braid-MONODROMY (Artin-action) presentation shrinks
  the group presentation by an order of magnitude (31 gens / 27 crossing relators -> 4 gens / 4 short
  relators) and moves the `LowIndexSubgroupsFpGroup` feasibility wall from index 3 (bb4) to index 6, but
  index 10 (needed for mu=10) is still not reached inside a 115s budget. No class data, no (*)/(Lambda1)
  or H_1/S^3 verdict was obtained for either target cell.
- STATUS: OPEN (no-progress on the checkpoint verdict; positive progress on the feasibility diagnosis).
- BASE: 3a5be80d (clean tree; only this directory written).
- CELL: FA/08 R6(b) (i) special (4,10), I=1, a_2=17, e=5, mu=10 [worked below]; (ii) generic-infinity
  (4,6), I=1, one (2,9) cusp, e=5, mu=10 (audit H1) [NOT reached, see s.4].
- MECHANISM: for a closed n-strand braid word beta, the knot group has the braid-monodromy presentation
  `<x_1..x_n | x_i = phi_beta(x_i)>` (Artin action of B_n on the free group F_n: sigma_j: x_j -> x_j
  x_{j+1} x_j^{-1}, x_{j+1} -> x_j), which for n=4 gives 4 generators and 4 relators (one redundant,
  deficiency 1) instead of Wirtinger's n + 4*(#crossings) generators. This is the ZvK/braid-monodromy
  route named in the task, computed independently of bb3/bb4's `wirtinger_cable.py` (fresh Artin-action
  code, `braid_presentation.py`, cross-checked only by agreeing that the braid closure permutation is a
  single 4-cycle, i.e. a knot, via `sage`'s `Braid.permutation()`).
- DEPENDS-ON: bb3-r6b-lemma-w-all-types proof.md s.3 (source of a_2=17, e=5, the (*) test and the
  target cells); bb4-r6b-4-10-gap proof.md (the presentation this route replaces, and its timing
  baseline: index<=2 in 4ms, index 3 unreached in 115s on 31 generators).
- CONTROL C*xC: fails at the entrance (chi=0); n/a to this feasibility question.
- CONTROL Danielewski A2->Y_(l+1) (review-luna): n/a, no M-sheet torsor for this SP-composition end.
- CONTROL fold cusp W=(z^3+wz,w): n/a, no end.
- CONTROL Briancon: no mate, n/a.
- CONTROL 3D (control-normalization): n/a to the group-theoretic feasibility question.
- CONTROL RK maps: n/a.
- FIRST GAP: `LowIndexSubgroupsFpGroup(G,6)` does not return inside 115s even on the 4-generator
  presentation (s.2, table). The cost of low-index coset enumeration is dominated by the SEARCH INDEX
  (branching depth ~ index, degree ~4 per level here), not by presentation size once generators are
  already few; shrinking 31 generators to 4 only pushed the wall from index 3 to index 6, roughly the
  gain expected from a ~8x smaller per-level branching factor (31 vs 4), not enough to reach index 10.

## 1. Small presentation from the braid monodromy (independent of bb3/bb4's Wirtinger code)

For the (2,a)-cable of T(2,s) as a 4-braid, word = (sigma_2 sigma_1 sigma_3 sigma_2)^s * sigma_1^(a-2s)
(same braid word bb3/bb4 use, but consumed only through its PERMUTATION and its ARTIN ACTION, never
through Wirtinger arc expansion). `braid_presentation.py` composes the elementary Artin automorphisms
of F_4 along the word and outputs `<x1,x2,x3,x4 | x_i = phi(x_i)>`. For s=5, a=17 (the (4,10), e=5,
a_2=17 cell): word length 27 (matches bb4's crossing count), and the four relators, fully reduced in
the free group, have lengths 27, 27, 25, 25 (`presentation_410_e5.g`) versus bb4's single 651,951-letter
reduced relator. `sage`'s `Braid([2,1,3,2]*5+[1]*7).permutation()` = `(1 3 2 4)`, a single 4-cycle, so
the closure is a knot (consistency check on the word, independent of bb3/bb4).

## 2. LowIndexSubgroupsFpGroup timing on the small presentation

Each index run separately under `timeout 115` (`li_k*.g`, logs `k*out.log`):

| index k | classes | time |
|---|---|---|
| 2 | 2 | 2 ms |
| 3 | 3 | 6 ms |
| 4 | 4 | 172 ms |
| 5 | 34 | 13.6 s |
| 6 | — | did not return in 115 s |

bb4's baseline on the 31-generator raw Wirtinger presentation: index 2 in 4 ms, index 3 unreached in
115 s. So the small presentation buys three extra levels (3 -> 6) before the same wall, consistent with
coset-enumeration cost scaling roughly exponentially in index with a base close to the generator count
(here 4, there effectively larger because of the auxiliary crossing generators), not with relator
length. Index 10 needs several more levels than index 6 gave; extrapolating the 4x-5x per-level growth
seen from k=4 to k=5 (172 ms -> 13.6 s, x79) makes index 7-8 already far outside a 115 s budget and
index 10 outside any budget in this task's 120 s-per-computation rule without a different algorithm.

## 3. Why this stops here: the real bottleneck is unrestricted enumeration, not presentation size

`LowIndexSubgroupsFpGroup` enumerates EVERY conjugacy class of subgroups of index <= k; the assigned
filter (meridian = pure 5-cycle on 10 points) is applied only AFTER the classes exist, so the algorithm
does the combinatorial work for the whole poset of degree-<=10 permutation representations before any
filtering. The presentation shrink (31 -> 4 generators) reduces per-level branching but the residual
cost is still index-driven, so it was never going to reach index 10 by itself; the branching factor at
each Todd-Coxeter node is (generator count), so 4 generators vs 31 should in principle be a much larger
win than 3 extra levels — the actual gain (only 3 levels) suggests the group's coset graphs remain
dense at these small indices regardless of generator count, i.e. index-10 enumeration for this class of
knot groups is genuinely expensive, not merely an artifact of the Wirtinger blow-up. This is new
information beyond bb4: bb4 could not tell whether reducing generator count would fix the wall; it
does help, by 3 levels, but that is not enough, and the return curve (x30-80 per level) makes "just
optimize the presentation further" an unpromising route to index 10 without also constraining the
search (e.g. building the coset table directly with x1's action pinned to a 5-cycle from the start,
rather than filtering after `LowIndexSubgroupsFpGroup` completes).

## 4. Generic-infinity (4,6), (2,9) cusp: not reached

The (4,6) generic-infinity cell needs its own concrete curve (a birational (4,6) source curve with one
(2,9) cusp at a GENERIC, not the coordinate, point of L_infinity; bb3 s.1's Lemma W derivation is
type-independent, so the peripheral identity carries over, but the actual a_2 value and braid word for
the generic-infinity family were not derived here) and, ideally, an actual sirocco/Zariski-van-Kampen
run on its defining polynomial rather than a reused torus-cable braid word, per the task's mechanism.
Time budget was exhausted reaching and diagnosing s.1-3 on cell (i); cell (ii) was not started. This is
an honest gap, not a claimed result: no computation was run for the generic-(4,6) case.

## 5. What would actually close the checkpoint

Either (a) a targeted search that builds the coset table for a degree-10 transitive action with x1
constrained to a 5-cycle from the outset (skipping the full index-10 enumeration), for instance via
GAP's `MakeStabChain`/backtrack machinery on `Sym(10)` seeded by the relator words rather than
`LowIndexSubgroupsFpGroup`; or (b) an a priori argument, independent of GAP, for whether `rho(h)|M=1`
holds structurally at mu=2e (bb3 s.3's open observation) so that (*) becomes decidable without
enumerating classes at all. Neither was attempted here (out of the 30-minute budget); (b) looks like
the higher-reach next step since bb3 already isolates it as the one unproved structural fact the whole
R6(b) e>=5 sector needs.

No graph node, no route-ledger change, no results-registry entry: this is a feasibility record only.
