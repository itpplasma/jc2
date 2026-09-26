# R7 two-active-component counterexample search, finishing bb2 (parts a-c)

- Claim: (a) the degree-drop loci b=0 and g2=0 of the shear-coordinate search
  are now DECIDED as their own systems for all 4 bb2 supports; (b) the full
  cubic-shear group (b,g2,g3 all free, generic) is now DECIDED (excluded,
  no common fibre) for all 4 supports, closing bb2's open residual; (c) for
  the 2 supports (S3, S4) with no common totally ramified fibre anywhere
  tested, pi_1(C^2\S_F) is computed exactly for S3 by two independent
  sirocco projections and shown = Z^2; a GAP mu<=8 transitive-rho count is
  cross-checked against the divisor-sum formula sigma(mu) and matches
  exactly; every such rho is forced ABELIAN.
- Evidence status: EXACT-COMPUTATION-SCOPED throughout (parts a,b unit-ideal
  Groebner certificates over Q, method-B GF corroboration; part c sirocco
  group computation + GAP/formula cross-check). No AUTHOR-PROOF of any RED
  cell closure.
- Base commit: 3a495f80.
- Cell: R7 multi-active, attack 5 of FA/10 s.5 (Claude's counterexample
  side), finishing research/coord-20260922/bb2-r7-two-active-cex-search/.
- Mechanism: (a)/(b) same pure-power + Rabinowitsch-saturated elimination as
  bb2, applied to the literal boundary loci and the full 3-parameter group;
  (c) Zariski-van Kampen fundamental_group (puiseux=False, sirocco backend)
  on the resultant-eliminated union curve, two fibrations (x and y), plus a
  GAP LowIndexSubgroupsFpGroup count of index-mu subgroups of the resulting
  free-abelian presentation, checked against sigma(mu).
- Depends on: connector Theorem A (multi-active-fixed-core/proof.md s.0),
  unchanged, IPWS, not extended here (no actual-source link claimed).
- Controls: punctured-plane C*xC pairs -- S1/S2 (monomial pairs) DO carry a
  genuine common fibre at the b=0 boundary (see s.1), consistent with this
  control's known trivial solutions; S3/S4 do not, at any locus tested.
  Danielewski A^2->Y_(l+1) -- N/A (different map type). Fold cusp
  W=(z^3+wz,w) -- N/A (monomial-coordinate case, excluded by convention).
  Briancon (no mate) -- not tested. 3D control (Theorem C) -- N/A (2D
  computation). RK maps -- not tested.
- First gap: (c) only ran for S3, not S4 (time budget); the "Keller-type"
  meridian CYCLE-TYPE constraint of note 19 T1 / budget (B) was not applied
  to the raw rho count -- only the weaker necessary condition "image must be
  abelian" was checked, and even that against an unverified reading of
  budget (B)'s nonabelian-image requirement (docs/results-registry.md line
  179, fold-cusp control), not against the note 19 T1 text itself (not
  read this run).

## 1. Degree-drop loci b=0, g2=0 (part a)

`degdrop.py`, reusing `bb2-r7-two-active-cex-search/census3.py`'s
`pure_power_ideal`/`t0_expr` on the LITERAL reduced polynomials (parameter
absent, never substituted post hoc -- same soundness discipline as bb2 s.1).

- **b=0** (x=X, the coordinate change degenerates to the identity map):
  - S1_cusp_swap, S2_cusp_quartic: **COMMON FIBRE EXISTS** (a=0, t0=0 on
    both sides; X1=t^2 and X3=t^3-type members are individually critical at
    t=0 with the same value). This is the trivial "monomial control"
    solution flagged in bb2 s.3's S1 note -- genuine at the b=0 boundary,
    but the b=0 locus is the identity coordinate change (no shear applied
    at all), not a nontrivial member of the tested automorphism family.
  - S3_shift_cusps: **NO** common fibre (a1=0 != a2=-1/4), unit-ideal-free
    single numeric check.
  - S4_deg3_deg4: X1'=t^2-1 is never a pure square (eqs=[36]!=0): **NO**
    fibre possible at b=0 at all.
- **g2=0, b free (b!=0 saturated)**: all 4 supports give **UNIT IDEAL**
  (no solution) -- this locus was the OLD (retracted) census's affine-linear
  case, now redone with the corrected free-a bridge; confirms no genuine
  common fibre survives there for any of the 4 pairs.

## 2. Cubic shear, all 4 pairs (part b)

`cubicshear.py` calls bb2's `analyze_pair_saturated(..., use_g3=True)`
(Rabinowitsch-saturated away from both leading coefficients) for all 4
pairs, not just S1 as in bb2's spot check. Result: **UNIT IDEAL (no
solution) for all 4 pairs** (GB size 1 in each case, m1,m2 in {5,8}).

This resolves bb2's stated residual: the earlier "GB size 2, not unit"
verdict for S1 came from the UNSATURATED `analyze_pair` (which retains the
spurious lc=0 degree-drop components in the ideal); the saturated version
was simply never run for the cubic case in bb2. Method-B cross-check
(`gfcheck_cubic2.py`, hand-rolled GF(100003) modular polynomial arithmetic,
independent code path via gcd-multiplicity, no sympy/coefficient-ratio
elimination): 30000 random (b,g2,g3) triples per pair, **0 matched-fibre
hits** in all 4 cases, consistent with the unit-ideal verdicts.

**Combined verdict table** (b=0 / g2=0 / full cubic shear generic):

| support | b=0 | g2=0 (b!=0) | cubic shear (generic) |
|---|---|---|---|
| S1_cusp_swap    | FIBRE EXISTS (trivial/identity) | none | none |
| S2_cusp_quartic | FIBRE EXISTS (trivial/identity) | none | none |
| S3_shift_cusps  | none | none | none |
| S4_deg3_deg4    | none (never pure power) | none | none |

S3 and S4 have **no common totally ramified fibre at any locus tested**
(b=0, g2=0, or generic cubic shear); S1, S2 have one only at the degenerate
b=0 identity locus. bb2's open residual (cubic shear undecided) is now
closed for all 4 pairs.

## 3. pi_1 and mu<=8 rho search, S3 (part c)

`pi1_S3.sage`: implicit curves via resultant elimination (same pattern as
`bb1-cex-smallest-instances/r6a_46_sirocco.sage`): `g1 = y^2-x(x+1)^2`
(nodal cubic, node at x=-1), `g2 = -x^3+3xy+y^2+y`. `S_F = {g1 g2 = 0}`.
`fundamental_group(g1*g2, projective=False, puiseux=False)` (sirocco
backend) on **two independent projections** (native x-fibration, and the
x<->y-swapped curve as the y-fibration): both give a 2-generator group with
a single commutator relation `[a,b]=1` and `abelian_invariants = (0,0)`,
i.e. **pi_1(C^2\S_F) = Z^2**, confirmed by the two fibrations independently
(same presentation shape, same abelianization).

`rho_search2.g`: since pi_1 is abelian, any TRANSITIVE rho: pi_1 -> S_mu is
automatically regular (image order = mu), so transitive reps correspond
bijectively to index-mu subgroups of Z^2 (Cayley regular representation of
the quotient). GAP `LowIndexSubgroupsFpGroup` on `<a,b|[a,b]>` up to index 8
gives counts **[1,3,4,7,6,12,8,15]** for mu=1..8, matching the divisor-sum
formula **sigma(mu)** exactly (Method B, independent: elementary number
theory, not a group-theory computation) -- transitive rho's exist in
abundance for every mu<=8, but **every one of them is abelian**, so the two
meridian generators (one per irreducible component of S_F) always commute
under any such rho.

## 4. Applicability, status, and stop point

No actual-source (Keller map) link is claimed for S3/S4, as in bb2.
Flag: **not** counterexample-candidate (no Keller map tested against the
computed pi_1's actual constraints) and **not** claimed-exclusion (the
abelian-image observation is suggestive against a nonabelian budget-(B)
requirement, per docs/results-registry.md:179's fold-cusp control note, but
that requirement's precise statement -- note 19 T1 -- was not read this
run, so no formal exclusion is claimed). Reported as
**counterexample-candidate**-adjacent groundwork: parts (a),(b) are
complete, decisive, and cross-checked closures of bb2's stated residual;
part (c) reaches a genuine, cross-checked pi_1 computation and rho count
for S3 only, stopping before the cycle-type-constrained search the task
specifies.

Not reached: S4's pi_1 (same method should apply directly, not run, time
budget); the note 19 T1 / budget (B) precise cycle-type filter on the rho
count above; a fresh independent review of this file (author-only so far).

## Files

`degdrop.py` (part a), `cubicshear.py` + `gfcheck_cubic2.py` (part b,
methods A and B), `pi1_S3.sage` + `rho_search2.g` (part c, methods A and
B), all in this directory, all run under `timeout 120`.
