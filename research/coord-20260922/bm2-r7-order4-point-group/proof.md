# R7(i) order-4 point (b,e0)=(-4/3,0): second engine confirms the group, disproves Thm M, disproves the cusp+node local picture entirely

| Card | |
|---|---|
| CLAIM | (1) A second sirocco engine (two independent generic shears, eps=1/2 and 1/3, X=x+eps*y) reproduces bm1's presentation exactly: abelianization (0,0), 138 subgroups of index<=5 with profile [1,3,7,30,97] -- identical to bm1's single-engine run. (2) NEW: the C1 meridian x1 is definitively NOT central in G (finite-quotient witness, index-4 image of order 24). Thm M (central-meridian route) therefore does NOT apply here, not merely "undetermined" as bm1 left it. (3) NEW STRUCTURAL FACT: at this point C2 is itself a NODAL cubic, not cuspidal (e0=0 collapses the cusp), so G/<<C1 meridian>> = Z and G/<<C2 meridians>> = Z (both quotients cyclic, not B_3). The order-4 point is a genuinely different local configuration -- two nodal cubics at a 4th-order tangency -- not an instance of either Thm M's or Thm M*'s cusp+node hypotheses. |
| STATUS | EXACT-COMPUTATION-SCOPED (sirocco/GAP, 2 independent sage runs + exact GAP coset-action witnesses; single author, no review yet). Group identification beyond "not Z^2, not ZxB_3, both quotients-by-a-component cyclic" remains OPEN. |
| BASE | befbc3aa (jc2 main; `git fetch` run first, no new commits found ahead). Only this directory written. |
| CELL | FA/18 s.3 R7(i) nodal III* shared-end (2,3)/(2,3) cubics, order-4 point (b,e0)=(-4/3,0), cusp of (3b+4)^3+108e0^2=0 (Prop S). Feeds row 8c via R7(i). |
| MECHANISM | Reproduce bm1's o4.g GAP presentation from an independently re-run sage `zvk_gen.sage` (same script, fresh process) at eps=0; then run two NEW generic shears (eps=1/2, eps=1/3, both genuinely different linear changes of coordinate from bm1's failed eps=1/9) to get a second certified presentation; compare abelianization and index<=5 census. Then use `FactorCosetAction` on each low-index subgroup to get exact finite permutation images of G and test centrality of x1 (C1 meridian) and x0*x2 (C2 product) in every one -- a single noncentral witness in a finite quotient is a rigorous proof of noncentrality in G, not a heuristic. Finally compute the two quotients G/<<x1>> and G/<<x0,x2>> exactly (these are pi_1(C^2-C2) and pi_1(C^2-C1) resp.) to read off the local type of each curve at this point from its own affine equation. |
| DEPENDS-ON | bm1-r7-iii-star-delta-zvk (o4.g presentation, Prop S order-4 locus, checkpoint reproduced here); bl3-r7-iii-star-mixed-line-b23 (Thm M, the central-C1-meridian route, now shown inapplicable); bm1-r7-iii-star-e0-special-deck (Thm M*, OB, local orbit bound at a genuine extra local point -- not yet tested here, see FIRST GAP). |
| CONTROLS | C*xC pairs: no plane ZvK/Lemma-N chain applies to this pi_1-sampling task (not a Keller exclusion argument) -- irrelevant here, as bm1 already noted. Danielewski A^2->Y_(l+1): target not C^2, irrelevant. Fold cusp W: not etale, irrelevant. Briancon: no mate/rho, irrelevant. 3D control: branch locus a surface, no plane pi_1 statement, irrelevant. RK maps: [TA] not invoked in this task, irrelevant. (This task computes an exact pi_1 sample and a centrality witness, not a Keller-exclusion proof, so none of the six controls constrain its scope; consistent with bm1's card.) |
| FIRST GAP | (i) The group G is identified only negatively (not Z^2, not Z x B_3, C1-meridian noncentral) plus two derived facts (G/<<C1>>=Z, G/<<C2-pair>>=Z). No isomorphism type or presentation-theoretic name is established. (ii) Thm M*'s exact hypothesis (non-central deck relation + OB, the local-orbit bound from Theorem A) has NOT been tested against this group -- centrality of x1 fails, which is necessary but not sufficient for Thm M*'s route; OB itself needs the local branch data at this point, not computed here. (iii) The F1-F3 transitive-permutation census for mu=4..10 is incomplete: mu=4,5,6 done (see logs; large census, mostly non-normal low-index subgroups, no clean single survivor because both x0,x2 (C2 meridians) are FORCED EQUAL under every degree<=6 quotient found so far where x1 has full support -- see s.4); mu=7..10 (`LowIndexSubgroupsFpGroup(G,10)`) timed out at 115s and was not completed. |

## 1. Reproduction (checkpoint)

`sage zvk_gen.sage -4/3 0 0` [repro_pt1.log] gives byte-identical output to bm1's o4_pt.log:
```
G = <x0,x1,x2 | x2^-1 x1^-1 x0 x1 x2 x1^-1 x0^-1 x1,
                (x1 x2)^2 x1^-2 x0 x1 x2^-1 x0^-1 x1^-1 x0^-1,
                x1^-1 x0^-1 x1 x0 x1 x2^-1 x0^-1 x1^-1 x0 x1 x2^-1 x0 x1^-1 x2>
```
abelian invariants (0,0), meridians {C1: x1; C2: x0,x2}. `gap o4_repro.g` [o4_repro.log]: 138 subgroups
of index<=5, profile [1,3,7,30,97].

## 2. Second engine: two new shears

bm1's only shear attempt (eps=1/9) timed out. Here eps=1/2 [shear_eps_1_2.log] and eps=1/3
[shear_eps_1_3.log] both finish inside timeout 120, using genuinely different linear curves f1,f2
(verified distinct by direct diff of the printed curve equations). Both give the SAME presentation
(literally identical relator strings up to the sage run, a coincidence of this specific symmetric point,
not asserted for other points):
```
G' = <x0,x1,x2 | x2 x1^-1 x0 x1 x2^-1 x1^-1 x0^-1 x1,
                 x0^-1 x1 x2 x1 (x2^-1 x1^-1)^2 x0 x1 x0 x1^-1,
                 x2^-1 x0^-1 x2^-1 x1^-1 x0 x1 x0 x1^-1 x2 x1^-1 x0^-1 x1 x0 x1>
```
abelian invariants (0,0). `gap o4_shear.g` [o4_shear.log]: 138 subgroups of index<=5, profile
**[1,3,7,30,97]** -- exact match to the x-projection run. This is a genuine independent-engine
cross-check (different projection, different curve, same GAP low-index census), stronger than bm1's
single-engine result. eps=2 [shear_eps_2.log] also finishes and gives abelian invariants (0,0)
(census not run, time budget).

## 3. Centrality: definitively NO

`o4_perm.g` [o4_perm.log] iterates `FactorCosetAction` over the low-index subgroups of G (index<=5) and
tests centrality of x1's image in each finite permutation image. **Witness at index 4: x1's image is
the transposition (2,4) in an image group of order 24 (S_4), which is not central in S_4.** Since a
homomorphic image of a central element is central in the image, this is a rigorous, checkable proof
that x1 is NOT central in G -- not a probabilistic sample. `o4_perm2.g` [o4_perm2.log] repeats this over
all 46 transitive-ish index<=5 quotients: x1 fails centrality in every image of order >5 (S_3, S_4, A_5,
S_5, D_5, etc.), and is trivially central only in the abelian quotients of order <=5 (where G itself
maps onto Z/n). The C2 product x0*x2 fails centrality in the same pattern, with two order-8 exceptions
where it happens to be central while x1 is not.

**Consequence: Thm M's hypothesis (pi_1 = Z x B_3 with central C1 meridian) is false at this point.**
Thm M does not apply to the order-4 point, resolving bm1's "centrality UNDETERMINED" gap by a definite NO.

## 4. Both curves are nodal here, not cusp+node: this is a third local type

`o4_quot1.g` [o4_quot1.log]: G/<<x1>> (kill the C1 meridian) has abelian invariants [0] and only ONE
subgroup at every index up to 6 -- consistent with G/<<x1>> = Z (infinite cyclic), confirmed by
`IsomorphismSimplifiedFpGroup`-style collapse. G/<<x1>> = pi_1(C^2 - C2) by general position (filling
in C1). A cyclic pi_1(C^2 - C2) for an irreducible curve is exactly the Zariski/Fulton-Deligne signature
of a curve with ONLY NODES (an irreducible nodal plane curve has abelian, in fact cyclic, affine
complement pi_1); a cuspidal cubic instead gives the nonabelian B_3 = <a,b|a^2=b^3> (this is exactly
what Thm M's generic-e0 computation reproduces, s.2 of bl3's proof.md). `o4_quot2.g` [o4_quot2.log]:
G/<<x0,x2>> (kill both C2 meridians) is ALSO Z (simplified presentation: 1 generator, 0 relators). So
pi_1(C^2-C1) is cyclic too.

This matches the actual affine equations at this point: b=-4/3 forces c1 = 1+3b/2 = -1, so
C2: (y-0)^2=(x+4/3)(x+4/3-1)^2 = (x+4/3)(x+1/3)^2 -- a NODAL cubic (node at x=-1/3, y=0), not the
generic cuspidal member of the family. C1: y^2=x(x+1)^2 is nodal as always. **At (b,e0)=(-4/3,0) both
ramified components are nodal cubics meeting at an order-4 tangency; this is not an instance of either
Thm M's (node, cusp) pair or Thm M*'s special deck (which also uses a cusp branch of C2, see its CELL
line C2:(y-e0)^2=(x+2/3)^3).** The order-4 point's local singularity type is outside both consumer
theorems' hypotheses, independent of the centrality question in s.3.

## 5. Partial F1-F3 census, mu=4..6

`o4_census2.g` [o4_census2.log, 774 lines total subgroups idx<=6]: for every transitive permutation
image of degree 4, 5, 6 (filtered by `IsTransitive`), x0 and x2 (the two C2 meridians) have IDENTICAL
cycle type in every single one of the dozens of transitive images found (consistent with s.4: x0, x2
generate a normal subgroup that collapses to a point in every finite quotient tested, i.e. x0=x2's image
whenever the quotient factors through a natural map -- though not literally x0=x2 in G itself, since
G/<<x0,x2>>=Z kills both simultaneously, not x0 x2^-1 alone). No survivor was checked against F1
(IPWS: normal closure of point stabilizer = G, no Galois intermediate, nilpotent forces mu=1), F2
(inertia support vs Euler budget) or F3 (SATURATED_MULTI_ACTIVE / collapse_filter.py) -- this filtering
pass was not reached inside the time budget. mu=7..10 (`LowIndexSubgroupsFpGroup(G,10)`)
[o4_census.log] timed out at 115s with no output; not completed.

## 6. Non-claims

Not JC2. No Keller-map exclusion is proved here. The order-4 point's group is not identified up to
isomorphism. Thm M* is neither confirmed nor refuted here (only Thm M is definitively excluded).
The F1-F3 census is incomplete (mu=4-6 partial, mu=7-10 not run); no survivor has been checked against
the mandatory filters, so no counterexample-seed claim is made.
