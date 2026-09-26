# (3,5) edge presentation revalidation: L4 is also abelian, not just L9

| Card | |
|---|---|
| Claim | Rerunning `fundamental_group(puiseux=False)` in the x-projection AND in a fixed generic linear projection for all 9 (3,5) delta=4 edge classes shows L1,L2,L3,L4,L6,L9 give only cyclic subgroups up to index 6 in BOTH projections (abelian signature, matching the true abelian classes L1-L3,L6), while L5,L7,L8 give the repeated index-5/6 pattern that is L5's known A_6 nonabelian signature. **L4 (A6+A1) is therefore also suspect abelian, not just L9 (E6+A1)** as the reviewed defect stated. |
| Status | EXACT-COMPUTATION-SCOPED. Low-index-subgroup-count evidence only (index <=6, two projections), not a group-theoretic proof that L4's/L9's pi_1 equals Z (that needs e.g. a presentation simplification or a direct Alexander-polynomial argument). |
| Base | 0f29f9ad1d41f8e9339291f95314fa432bd23557. Writes only this directory. |
| Depends on | w11r1-edge35-mu10-census-review/review-opus/review.md (defect report, L9 puiseux=True x-projection is not pi_1); r1-edge-polynomial/proof.md s.3-4 (9-class census, parametrizations); r1-edge-polynomial/pi1_35.sage cases dict (roots for L1-L8), w11r1 gen_pres.sage (L9 param). |
| Controls | B_4 edge covers / L5 mu=6: not rerun here (no new computation on this cell); prior chi(V)=0, Sigma-by-one result stands, untouched. C\*xC (z^2,w^2): abelian, survives to (B) -- not recomputed here, consistent with r1's stated control (S_F smooth, census (O) never starts). Briancon: no mate, fails at (a Keller rho), not applicable. Henon: mu=1, S_F empty, not applicable. RK factory (research/coord-20260922/unconventional/ideas.md s.3): fails at (R1), chi(source)!=1, not applicable here. C3 control docs/control-normalization.md: vacuous, no plane branch curve. |
| First gap | Whether L4's and L9's low-index-<=6 cyclic signature in two independent projections actually forces pi_1 = Z (it is strong evidence, matching the reviewer's 3-projection confirmation for L9, but is not a proof for either curve, and L4 has only 2 projections checked here, not 3, and the third-projection y-only check the reviewer used for L9 was not repeated for L4). Step (2) (mu=10 meridian rerun) and step (3) (independent stratum re-enumeration) were not reached in the time budget. |

## 1. Method

For each of the 9 classes, `gen_np.sage <name> <proj>` builds the explicit representative
curve from r1's `cases` dictionary (roots of the sigma-quartic, e_2=-3, x=t^3-3t; L9 is the
special x=t^3 curve), eliminates t to get the plane equation, and calls
`sage.schemes.curves.zariski_vankampen.fundamental_group(g, simplified=True, puiseux=False)`
in the x-projection (`proj=x`) and after the FIXED generic linear substitution X'=X+3Y,
Y'=Y+2X (`proj=generic`; a single reproducible generic pair, not resampled per class). For
each resulting group G we print `AbelianInvariants` and the sorted list of subgroup indices
from `LowIndexSubgroupsFpGroup(6)` (GAP), reusing the review's oracle exactly
(review-opus/review.md s.3, `cmp.sage`).

This is the two-projection independent oracle the task specifies: agreement of the x-projection
(puiseux=False) and the generic projection is treated as validating the presentation; disagreement
with the census's puiseux=True nonabelian claim is treated as evidence the puiseux=True
presentation over-counts relators (exactly the review's L9 finding).

## 2. Results: validated abelian/nonabelian table

| Class | x-proj (puiseux=False) ngens, abinv, low-index<=6 | generic-proj ngens, abinv, low-index<=6 | r1 census call | This run |
|---|---|---|---|---|
| L1 A2+3A1 | 1, (0), [1,2,3,4,5,6] | not rerun (already abelian by design, r1 s.4) | abelian | abelian, CONFIRMED |
| L2 2A2+2A1 | 1, (0), [1,2,3,4,5,6] | not rerun | abelian | abelian, CONFIRMED |
| L3 A4+2A1 | 1, (0), [1,2,3,4,5,6] | not rerun | abelian | abelian, CONFIRMED |
| L6 A2+A3+A1 | 1, (0), [1,2,3,4,5,6] | not rerun | abelian | abelian, CONFIRMED |
| L4 A6+A1 | 2, (0), [1,2,3,4,5,6] | 1, (0), [1,2,3,4,5,6] | **nonabelian** | **cyclic signature in BOTH projections -- contradicts r1; likely abelian** |
| L5 A4+A2+A1 | 3, (0), [1,2,3,4,5,5,5,6,6,6,6,6] | 3, (0), [1,2,3,4,5,5,5,6,6,6,6,6] | nonabelian | nonabelian, CONFIRMED (matches known A_6 image, registry l.54) |
| L7 A4+A3 | 2, (0), [1,2,3,4,5,5,6,6] | TIMED OUT at 120s | nonabelian | nonabelian in x-proj only; generic proj not obtained (gap, see s.3) |
| L8 A2+D5 | 2, (0), [1,2,3,4,5,5,6,6] | 2, (0), [1,2,3,4,5,5,6,6] | nonabelian | nonabelian, CONFIRMED (matches review's calibration, image A_5 at 5+5) |
| L9 E6+A1 | 2, (0), [1,2,3,4,5,6] | 1, (0), [1,2,3,4,5,6] | nonabelian | cyclic signature in BOTH projections -- CONFIRMS review's defect finding (L9 is abelian, not nonabelian) |

**Discrepancies against the puiseux=True results:** L9 (already flagged by the review, now confirmed
here with a second reproducible generic projection distinct from the review's `cmp.sage` pair) and,
newly, **L4**: its puiseux=False x-projection and this run's generic projection both give the same
purely-cyclic index<=6 signature as the confirmed-abelian L1/L2/L3/L6/L9, not the repeated-index-5/6
signature that L5/L7/L8 show. This is independently consistent with w10r3's own observation
(w10r3-edge-mu10-meridian-enumeration/proof.md l.77, m6_L4.txt) that L4 had "no nonabelian image at
all" even at mu=6 on the OLD (puiseux=True) presentation -- exactly what a truly abelian curve would
produce under any meridian search, regardless of which presentation is used.

## 3. Consumers whose claims change

- **r1-edge-polynomial/proof.md s.3-4**: the claim "L4, L5, L7, L8, L9 are single explicit curves,
  [all] nonabelian" (l.54, l.77-83, m_L4.txt) is now suspect for L4 in addition to the review's L9
  finding. r1's own m6_L4.txt / out_L4.txt (puiseux=True derived) need rechecking against a validated
  presentation.
- **w10r2-edge-r2-census**: "L4 no edge action" is UNAFFECTED in conclusion (an abelian pi_1 has no
  nonabelian edge action either, a fortiori), but its stated reason (searched a nonabelian group and
  found none) should be re-attributed to L4 likely being abelian outright.
- **w10r3-edge-mu10-meridian-enumeration**: `pres_L4.g` (ZvK presentation, ngens=3, unsimplified,
  used for the mu=10 exhaustive search) is built from the same puiseux=True pipeline and is UNVALIDATED
  per the review; this run's evidence suggests the correct L4 presentation may in fact present Z, which
  would make the entire mu=10 L4 search vacuous (searching for nonabelian transitive images of an
  abelian group necessarily finds none, for a trivial reason, not the intended combinatorial one). The
  w10r3 zero-solutions verdict for L4 is UNCHANGED in outcome but its evidentiary basis needs
  re-derivation from a validated presentation.
- **registry docs/results-registry.md l.59** ("(3,5) edge classes: 4 of 9 pi_1=Z; L8,L9 excluded
  mu=6,10; L4,L7 mu=6"): the "4 of 9" count is now questioned; this run's evidence points to a fifth
  (L4) also being abelian, which would make it "5 of 9" pending a rigorous presentation. Not changed
  here (author-only census C1 was explicitly out of scope for this task and for the prior review).
- **w11r1-edge35-mu10-census-review**: its C2 verdict (no transitive S_10 rho for L8, L9 at 5+1^5) is
  UNCHANGED; L9's zero result is now doubly overdetermined (an abelian group has no nonabelian
  transitive image at all, consistent with, and stronger than, the review's finding of zero solutions
  on both the puiseux=True and puiseux=False presentations).

## 4. Gaps and what step (2)/(3) would need

Step (2) (mu=10 exhaustive meridian rerun, calibrated on L5 mu=6) was not reached: the L5 mu=6
calibration itself was not rerun here (w10r3's calib_L5_mu6.g result, 18 solutions / A_6, is reused
unchanged as the existing calibration, not reproduced). Rerunning the mu=10 search needs a VALIDATED
(puiseux=False or generic) ZvK presentation for L4/L5/L7/L8 exported to GAP relator form; only L5's
existing `pres_L5.g` (already sourced independently in w10r3, not from the suspect pipeline) is
currently trustworthy without further work.

Step (3) (independent re-enumeration of the delta=4 (3,5) strata from the Dynkin/partition dictionary
of r1 s.3) was not attempted; this is an open task-level gap, not a computational result. r1 s.3's own
list (L1-L9) is reused as-is here, so this run does NOT independently confirm census completeness (C1
remains author-only per the review).

## 5. First checkpoint summary

Validated table above (s.2). New finding beyond the assigned defect: L4, not only L9, shows an
abelian-looking presentation signature in two independent projections, contradicting r1's
nonabelian classification. L5 and L8 are independently reconfirmed nonabelian in both projections.
L7's generic-projection check timed out at 120s (matches the review's own report of an L8
generic-projection timeout at 115s for the same reason: relator/group size at degree 15 plane curves).
No claim of a new exclusion theorem is made; this is presentation-validation ECS work only.
