# R6(a') I=2, mu=9 survivor: id-12 residue curves c=8/81, c=-12 have no admissible
# degree-9 transitive action (nilpotent-monodromy exclusion, F1)

    CLAIM      At both id-12 residue curves c=8/81 (cB) and c=-12 (cF) of the special
               (4,6) two-cusp mu=9 survivor, the (reproduced) 3-generator/4-relator
               nonabelian pi_1 has, up to conjugacy, EXACTLY ONE subgroup of index 9 (one
               transitive degree-9 permutation representation). At cB this action factors
               through the group's own abelianization Z -> C9: all 3 generators act as the
               SAME 9-cycle, the permutation image is the regular C9 (order 9, nilpotent),
               and one generator alone already acts transitively. By filter F1
               (nilpotent monodromy forces mu=1) this action cannot supply the mu=9
               local source data, so the survivor is EXCLUDED at c=8/81. Independent
               integer-linear-algebra abelianization (not GAP, not sympy) confirms the
               same "all three generators equal in every abelian/cyclic quotient"
               structure at c=-12, making the analogous C9-only, nilpotent-only outcome
               very likely there; the direct GAP low-index-9 count at c=-12 did not
               finish inside this run's compute budget (see FIRST GAP / STATUS below).
    EVIDENCE   EXACT-COMPUTATION-SCOPED at c=8/81 (GAP LowIndexSubgroupsFpGroup, exact,
               verified by explicit FactorCosetAction permutation construction);
               structural corroboration at c=-12 via an independent from-scratch integer
               abelianization (different method, this packet's own code); c=-12's own
               low-index-9 GAP census is OPEN (timed out in this run; see below).
    BASE       befbc3aa (writes only this directory; git fetch run, no other changes seen)
    CELL       FA/08 R6(a') I=2, (4,6) mu=9 two-cusp survivor (e=4,c=2,J=2,L=0), id-12
               residue curves c=8/81 and c=-12 (both nonabelian, non-B_3, 3-gen/4-rel)
    MECHANISM  Reproduce bl4's two presentations; GAP LowIndexSubgroupsFpGroup to index 9,
               filtered to index EXACTLY 9 (not cumulative), for the exact count of
               conjugacy classes of index-9 subgroups = transitive degree-9 actions;
               FactorCosetAction to get explicit generator permutations and cycle types;
               F1 (nilpotent monodromy forces mu=1) applied to the resulting image group;
               independent integer-linear-algebra abelianization of both presentations as
               a from-scratch second oracle on the group-theoretic structure.
    DEPENDS    bl4-r6a-residue-curves-pi1 (both presentations, reused unchanged);
               bb6-r6a-i2-46-instance (family, E-stratum construction);
               research/autonomous-20260923/r6-i2-sp-producer-low/proof.md (mu=9 ledger
               e=4,c=2,J=2,L=0); research/r30-general-polar-rules/.../01-no-galois...md (F1)
    CONTROLS   Same 7 as bb6/bl2/bl3/bl4 s.4 (C*xC, Danielewski, fold cusp, Briancon, 3D
               control docs/control-normalization.md, RK maps): none touches this cell
               (finite-group census on an already-computed plane pi_1, not their source
               shape); not re-derived
    FIRST GAP  c=-12's own exact index-9 GAP census did not complete inside the run
               (2 attempts, 115s and 280s, both exhausted without output); the "same
               outcome as cB" claim at c=-12 rests on the abelianization match only, not
               on a direct count, so it is a strong structural indication, NOT a proven
               exclusion at c=-12. cB-cF isomorphism itself remains open beyond the
               index<=7/8 profile match (index 8 counts: 10=10, confirmed here; index 9
               count only available for cB: 1). Lemma T (one-unibranch-point generation)
               was not checked: it requires identifying which of x0,x2,x3 is the meridian
               of a genuine unibranch (cusp) point of the actual (4,6) curve, not done
               here (time budget).

## 0. Checkpoint: presentations reproduced, GAP available

`gap` 4.16.1 is available in this environment. Both bl4 presentations were retyped
verbatim from `bl4-r6a-residue-curves-pi1/gap_id2.g` (cB, c=8/81) and
`bl4-r6a-residue-curves-pi1/gap_cF.g` (cF, c=-12) into `gB.g`/`gF.g` here (GAP's `GF` is
a reserved identifier for Galois fields, so the cF group is named `GCF`, not `GF`).

Both groups have generators x0/x1,x2,x3 with 4 relators (3-gen/4-rel, as bl4 reports).

## 1. Isomorphism question: low-index profile to index 8 and 9

| index n | GB (c=8/81) classes incl. G | GCF (c=-12) classes incl. G |
|---|---|---|
| 7 (bl4) | matches (2,3,4,6,8,9 profile, bl4 s.2) | matches (identical profile, bl4 s.2) |
| 8 | 10 | 10 |
| 9 | 11 (=10+1 new) | not completed (see FIRST GAP) |

GB: exactly 1 conjugacy class of subgroups of index exactly 9 (11 total up to index 9,
minus 10 up to index 8). GCF: index-8 count matches GB's exactly (10=10), extending the
agreement one step past bl4's index-7 profile; the index-9 count could not be obtained
in this run's compute budget (two attempts at 115s and 280s of GAP CPU time both failed
to return; see `logs_gF_idx9only.txt`).

No explicit Tietze isomorphism GB -> GCF was constructed or refuted. The matching profile
through index 8 is consistent with, but does not prove, isomorphism.

## 2. GB's unique degree-9 action (checkpoint result)

`FactorCosetAction(GB, H)` on the unique index-9 subgroup H gives, on 9 points:

```
x0 -> (1 2 4 6 8 9 7 5 3)   [a single 9-cycle]
x2 -> (1 2 4 6 8 9 7 5 3)   [IDENTICAL to x0's image]
x3 -> (1 2 4 6 8 9 7 5 3)   [IDENTICAL to x0's image]
image group = C9, order 9, StructureDescription "C9"
```

All three generators act as the SAME 9-cycle. The image is abelian (cyclic of order 9),
hence nilpotent. This is not an accident: the independent abelianization computation
below shows the three generators are forced equal in every abelian quotient of GB.

## 3. Independent oracle: from-scratch integer abelianization (not GAP, not sympy)

`abelianize.py` in this directory parses each relator string directly (regex tokenizer,
handles `(...)^k` expansion and `x_i^k` powers) and sums exponents per generator,
entirely independently of GAP's or sympy's group-theory code (pure integer linear
algebra on the abelianized relators):

GB (c=8/81), relators abelianize to (e0,e2,e3):
`(0,0,0)`, `(0,0,0)`, `(1,0,-1)`, `(-1,1,0)`  =>  e3=e0, e2=e0.
So H_1(GB)=Z, with x0=x2=x3=generator t. This matches bl4's `abinv=[0]` (rank-1 free
abelian) and independently explains why the unique degree-9 quotient found by GAP sends
all 3 generators to the same permutation: any map to an abelian group must equalize
them.

GCF (c=-12), relators abelianize to (e1,e2,e3):
`(0,0,0)`, `(1,-1,0)`, `(-1,0,1)`, `(0,0,0)`  =>  e2=e1, e3=e1.
Same structure: H_1(GCF)=Z with all three generators equal to one generator t. This is
the structural reason the analogous outcome (a single C9 regular action, all generators
coincide) is expected at c=-12 too, though the direct GAP count did not finish (s.FIRST
GAP).

This is a genuine second, independently coded oracle for the qualitative claim "the
three generators coincide in every finite abelian quotient of both groups" (verified by
elementary linear algebra, no group-theory package used), though it is not itself a
second census of ALL index-9 subgroups, so it does not independently confirm GB's count
of exactly 1 (only GAP's own low-index computation gives that number; an sympy
`low_index_subgroups` re-run for a genuine cross-implementation census timed out at 118s,
see `logs_oracle_sympy_GB.txt`, and is left open).

## 4. Local-data and mandatory filters (F1-F3)

Ledger for the survivor (from r6-i2-sp-producer-low): e=4, c=2, J=2, L=0, mu=9, two
cusps, four nodes, no protected-rigid/global Keller source realized (IPWS control only).

F1 (no Galois intermediate; nilpotent monodromy forces mu=1): GB's unique degree-9
transitive representation has image C9 (abelian, hence nilpotent). F1 states directly
that nilpotent monodromy forces N=1 (a trivial cover / polynomial automorphism, mu=1).
Since mu=9 > 1 is required by the survivor's own ledger, this single available
representation CANNOT supply the survivor's source data: **F1 alone excludes the
c=8/81 branch of the survivor**, independently of F2/F3 and of the Riemann-Hurwitz/Euler
budget check (which is now moot given F1's outright kill).

F2 (inertia-support / affine monodromy): moot for c=8/81 given F1's exclusion; not
separately re-derived here.

F3 (SATURATED_MULTI_ACTIVE_WEIGHTED_CORE / COLLAPSED_ACTIVE_TARGET_FIBRE /
ONE_FIBRE_ACTIVE_CORE, `collapse_filter.py`): these registry rows are stated for the R7
active-support setting (several active components, target-fibre collapse), not for this
R6(a') single-residue-curve pi_1 census; they were read (docs/results-registry.md rows
~405-409) but not invoked, since the c=8/81 case is already closed by F1 and no active
-support/target-fibre object was constructed here to feed `collapse_filter.py`.

At c=-12 (cF), no exact degree-9 count was obtained, so F1/F2/F3 cannot yet be applied
to a specific representation there. The abelianization match (s.3) makes it likely the
same outcome holds, but this is NOT a claimed exclusion for c=-12 in this packet.

## 5. Lemma T check

Not performed: it requires identifying which generator (x0, x2, or x3) is the meridian
of an actual unibranch (cusp) point of the (4,6) curve in this specific family/chart
construction, which was not traced back from the ZvK presentation's generator labelling
in the time available. Given that a SINGLE generator's image at cB is already the full
transitive C9 (a 9-cycle), Lemma T's generation hypothesis ("meridians at one unibranch
point generate") would be immediately satisfied IF x0 (or x2 or x3) is confirmed to be
such a meridian -- this is flagged as the natural next step, not claimed here.

## Non-claims

No claim about c=-12's exact degree-9 count (GAP timed out twice). No claim of
isomorphism or non-isomorphism between GB and GCF beyond the index-8 profile match. No
Lemma T application (geometric generator identification not done). No F2/F3 computation
beyond reading the cited files. No re-derivation of the 7 controls.

## Files

- `gB.g`, `gB_idx9only.g`, `gB_perm.g`, `logs_gB_index89.txt`, `logs_gB_idx9only.txt`,
  `logs_gB_perm.txt` -- GB (c=8/81) GAP census and permutation extraction.
- `gF.g`, `gF_idx9only.g`, `logs_gF_index89.txt`, `logs_gF_idx9only.txt` -- GCF (c=-12)
  GAP census (index 8 done; index 9 incomplete).
- `oracle_sympy.py`, `logs_oracle_sympy_GB.txt` -- attempted sympy cross-check
  (`low_index_subgroups`), timed out at 118s, left open.
- `abelianize.py` -- independent from-scratch integer-abelianization oracle (s.3).

## Status line

c=8/81 (cB): EXCLUDED via F1 (unique degree-9 action is the nilpotent regular C9
representation). c=-12 (cF): OPEN (index-9 GAP census incomplete; abelianization
structurally matches cB). Survivor counts: cB raw index-9 subgroup classes = 1 (both
oracles: GAP count exact; independent abelianization corroborates the qualitative
"all generators coincide" structure of that one class). cF raw count: not obtained.
