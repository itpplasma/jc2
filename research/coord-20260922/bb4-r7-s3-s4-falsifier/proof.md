# R7 multi-active falsifier: S4 pi_1, and the meridian cycle-type filter on S3/S4's mu<=8 rho count

- Claim: (1) pi_1(C^2 \ S_F) for the S4_deg3_deg4 support equals Z^2, same
  presentation shape as S3 (two commuting meridians, one per component),
  confirmed by two independent sirocco projections, closing the "S4 pi_1
  not computed" gap of bb3-r7-cex-search-finish. (2) A necessary meridian
  order filter (regular-abelian consequence of the required "fixed points
  plus m_i-cycles" cycle type of note 19 T1 / budget (B)) is applied to the
  S3/S4 mu<=8 transitive-rho count for three candidate m_i in {2,3,4}; it
  narrows but does NOT exclude either support at any mu<=8.
- Evidence status: EXACT-COMPUTATION-SCOPED (pi_1: sirocco group computation,
  two fibrations, exact match; order filter: GAP LowIndexSubgroupsFpGroup
  cross-checked against an independent number-theoretic HNF-lattice oracle,
  exact match after a bug-hunt, see s.2). NOT claimed-exclusion: the precise
  value of m_i for these supports (note 19 T1's r_x, eps_x data) was not
  located within budget, so the filter is reported parametrized by m_i, not
  applied at a verified single value.
- Base commit: 1e5f3526.
- Cell: R7 multi-active, attack 5 of FA/11 s.5, finishing the two open items
  of research/coord-20260922/bb3-r7-cex-search-finish/ (S4 pi_1; part of the
  note 19 T1 filter on S3's count).
- Mechanism: (1) same resultant-elimination + sirocco pattern as
  `pi1_S3.sage`, applied to S4's two parametrized components; the raw
  resultant of C2=(t^2,t^4-t^2) is a SQUARE (x^2-x-y)^2 (the t->x=t^2 fold
  doubles the resultant of an actual smooth conic y=x^2-x), so pi_1 was run
  both on the raw (doubled) union and on the reduced union, with identical
  result, confirming the doubling is a scheme artifact, not a support change.
  (2) rho: Z^2 -> S_mu transitive => regular (trivial point stabilizer,
  |G|=mu); a nontrivial regular-abelian element has cycle type = mu/ord(g)
  copies of one ord(g)-cycle, ZERO fixed points. Theorem L / note 19 T1
  requires a meridian's cycle type = r_x copies of an m_i-cycle plus eps_x
  fixed points; for a NONTRIVIAL meridian in a regular abelian rho this
  forces eps_x=0 and ord(rho(meridian)) = m_i exactly. This is computed for
  both meridians a,b (one per component, S3 and S4 share the identical
  presentation <a,b|[a,b]>) via GAP, cross-checked by an independent
  Hermite-normal-form lattice enumeration in plain Python (s.2).
- Depends on: bb3-r7-cex-search-finish (pi_1(S3)=Z^2, sigma(mu) transitive
  count, both unchanged, reused not re-derived); connector Theorem A
  (fixed-core, IPWS, unextended); the Theorem L cycle-type statement,
  research/coord-20260922/excess-cost/proof.md card line 4 (AUTHOR-PROOF,
  not independently reviewed here).
- Controls: punctured-plane C*xC pairs -- N/A (S3/S4 are not monomial;
  S1/S2 carry the trivial degenerate b=0 fibre, already excluded from this
  task by bb3). Danielewski A^2->Y_(l+1) -- N/A, different map type, not
  exercised. Fold cusp W=(z^3+wz,w) -- this IS the calibration the m_i
  filter is copied from (excess-cost card line 6: W realizes E=1, O(S)
  abelian Z, fixed-sheet meridians, transitive rho=S_3, and fails ONLY
  budget (B) via chi(CxC*)=0 -- group theory and cycle type alone cannot
  exclude it). Not re-run here; used only as the source of the cycle-type
  requirement's exact wording. Briancon (no mate) -- not tested. 3D control
  docs/control-normalization.md -- N/A, 2D computation. RK maps -- not
  tested.
- First gap: the actual numeric value(s) of m_i (and r_x, eps_x) for S3's
  and S4's two active components, as they would enter an actual Keller
  source realization, were not pinned down -- Theorem L's m_i is a LOCAL
  branch multiplicity at a marked point of the (hypothetical) source map's
  critical curve, and identifying that point/value for these two supports
  needs the connector's multi-active fixed-core construction (not read this
  run, time budget). The filter is therefore reported for three plausible
  small values (2, 3, 4) rather than applied definitively.

## 1. S4 pi_1 (part b of the task)

`pi1_S4.sage` / `pi1_S4b.sage`: C1=(t^3-t,t^2) resultant-eliminates to
`g1 = y^3-x^2-2y^2+y` (irreducible; singular at (0,1), a NODE: expanding
y=1+s gives s^2-x^2+s^3=0, leading form (s-x)(s+x)). C2=(t^2,t^4-t^2)
resultant-eliminates to `(x^2-x-y)^2` -- a doubled smooth conic (the
2-fold cover t->x=t^2 makes the resultant pick up multiplicity 2 on the
support y=x^2-x, which has no singular points). Ran `fundamental_group`
(puiseux=False, sirocco) on BOTH the raw doubled union and the reduced
union (g1 times the plain conic), two projections each (native x-fibration
and x<->y swap):

| run | ngens | nrels | relation | abelian_invariants |
|---|---|---|---|---|
| raw (doubled g2), x-fibration | 2 | 1 | `[a,b]` (Tietze (2,1,-2,-1)) | (0,0) |
| raw (doubled g2), y-fibration | 2 | 1 | same shape | (0,0) |
| reduced g2, x-fibration | 2 | 1 | same shape | (0,0) |
| reduced g2, y-fibration | 2 | 1 | same shape | (0,0) |

All four runs agree: **pi_1(C^2 \ S_F) = Z^2** for S4, identical
presentation shape to S3 (`bb3-r7-cex-search-finish/pi1_S3.sage`). The
doubling of g2 as a scheme does not change the pi_1 of the complement of
its SUPPORT, confirmed directly rather than assumed.

## 2. Meridian cycle-type / order filter on the mu<=8 rho count (part a)

`rho_order_filter.g` (GAP, method A) and `independent_check.py` (Python,
method B, pure number theory / linear algebra on sublattices of Z^2 via
column-Hermite-normal-form `H=span{(a,0),(b,d)}`, `ad=mu`, `0<=b<a`):
for every index-mu subgroup H<=Z^2 (mu=1..8), compute ord(a mod H) and
ord(b mod H), a,b the two meridian generators. Method B needed one bug
fix, caught by disagreeing with method A at mu=2 (method A said one
sublattice gives orders (2,2), an early draft of method B said (2,1)
twice, missing the "x+y even" sublattice -- traced to a row- vs
column-HNF convention error, fixed and reverified by hand for all 3
index-2 sublattices before trusting mu<=8). After the fix, methods A and B
agree EXACTLY at every mu<=8, cell for cell (both listed in the two
script outputs).

**Result, both S3 and S4 (identical Z^2 presentation, so identical
table):**

| candidate m_i | survivors / total, by mu (1..8) |
|---|---|
| 2 | 0/1, 1/3, 0/4, 1/7, 0/6, 0/12, 0/8, 0/15 |
| 3 | 0/1, 0/3, 2/4, 0/7, 0/6, 0/12, 0/8, 0/15 |
| 4 | 0/1, 0/3, 0/4, 2/7, 0/6, 0/12, 0/8, 0/15 |

For every candidate m_i tried, survivors exist at some mu<=8 (m_i=2 at
mu=2,4; m_i=3 at mu=3; m_i=4 at mu=4,8). The filter is a genuine,
independently-cross-checked NARROWING of the sigma(mu) transitive-abelian
count (down to at most 2 of the original count at any single mu), but for
none of the three tested m_i values does it reach ZERO across all mu<=8.
It does not, by itself, exclude S3 or S4 as Keller-realizable multi-active
supports at these small mu.

## 3. Applicability, status, checkpoint

Flag: **counterexample-candidate**-adjacent groundwork continues, same as
bb3-r7-cex-search-finish -- NOT counterexample-candidate (no actual Keller
map tested) and NOT claimed-exclusion (the filter, run at three plausible
m_i values, narrows but does not empty the survivor list at any mu<=8, and
the correct m_i was not independently confirmed). Verdict for the task's
checkpoint: **S3** -- pi_1=Z^2 (reused), order filter computed and
cross-checked, no exclusion at m_i in {2,3,4}. **S4** -- pi_1=Z^2 (new,
this run, two projections, both raw and reduced g2), same filter table by
symmetry of the presentation (no separate GAP run needed since the group
is identical to S3's). Stopping here per the task's checkpoint instruction;
not reached: pinning the correct m_i from the connector's fixed-core
construction; extending the filter past mu=8; a fresh review of this file.

## Files

`pi1_S4.sage`, `pi1_S4b.sage` (part 1, S4 pi_1, raw and reduced g2),
`rho_order_filter.g` (part 2, method A, GAP), `independent_check.py`
(part 2, method B, Python HNF lattice enumeration), all in this directory,
all run under `timeout 120` (longest single run: ~9s, sirocco x-fibration).
