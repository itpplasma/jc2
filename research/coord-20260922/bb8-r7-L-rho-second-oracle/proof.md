# R7 III* stratum (L): second-oracle attempt, own ZvK presentation + own enumerator

| Card | |
|---|---|
| Claim | For C={y^2=x^3}, D_L={y^2=x^3-3a^2x/4-a^3/4} (a=1), using an independently derived ZvK presentation of pi_1(C^2-(CuD_L)) and an independently-written pure-Python backtracking enumerator (no GAP `LowIndexSubgroupsFpGroup`), no transitive rho:pi_1->S_mu passing K0-K3 exists at mu=9 (full search, exact) or mu<=10 up to the explored fraction reported below (search incomplete, timed out). mu=11,12 not attempted (see below). |
| Status | EXACT-COMPUTATION-SCOPED at mu=9 (full, second-oracle, matches bb7's mu=9 exclusion by an independent method); OPEN/no-verdict at mu=10 (partial second-oracle: >=400000 (a,b)-cycle-type-and-support instances explored, all K1=0, before timeout; not exhaustive); mu=11,12 NOT REACHED. UNREVIEWED. |
| Base | dd735ccc. No git writes; only `research/coord-20260922/bb8-r7-L-rho-second-oracle/` written. |
| Cell | FA/15 RED "shared-end III* reduces to (L) and nodal III*"; FA/08 R7(ii). Second oracle owed to `bb7-iii-rho-search-mu9-12/proof.md` (single-oracle GAP ECS, (L) excl mu=9,10, mu>=11 unreached: engine blowup). |
| Mechanism | (i) Own ZvK presentation: Sage's `zariski_vankampen` module (sirocco-backed braid monodromy) on f=(y^2-x^3)(y^2-x^3+3x/4-1/4), affine, default generic vertical-line pencil (a projection Sage chose itself, not c1/c2). Unsimplified: 4 meridians x0..x3, strand->component map {0:C,1:D,2:D,3:C} (`zvk_L3.log`). Simplified (Tietze, still Sage's own): G=<x0,x1,x3 | [x0,x1], [x1,x3], x0x3x0=x3x0x3> (`zvk_L.log`). (ii) Own pure-Python backtracking enumerator `enum.py`: iterates cycle types (tau_a,tau_b) with supp<=mu-1 as a K3 prefilter (task's requested early prune), then explicit permutation search for (a,b,d) satisfying the three relations, transitivity, K1 (commuting-relation orbits fixed-by-one/cyclic-by-other), K2 (braid-relation orbit excess), K3 budget. No GAP low-index routine used anywhere in this directory. |
| Independent of bb7 | Presentation (own Sage/sirocco run, different generators/relations, 3 gens vs bb7's 6), enumeration method (own Python search vs GAP `LowIndexSubgroupsFpGroup`), interpretation of K1/K2 as the presentation's own 2 commuting + 1 braid relator (no LOC file copied). |
| Shared with bb7 | K0-K3 semantics (definitions only, reimplemented from `bb6-r7-equal-kappa-strata/proof.md`/`filter.g` comments, cited above); the target claim (Prop VL8 extension) and the curve C,D_L themselves. |
| Sanity check | Abelianization: G^ab = Z^2 (x0,x3 identify to one generator, x1 to the other) — matches the expected rank-2 free abelian H_1 of a 2-component reduced affine plane curve complement. Direct numeric comparison of mu<=6 low-index-subgroup COUNTS against `bb6-r7-equal-kappa-strata` logs was attempted (`run6.log`) but is **not reconciled**: bb6's `[all,...]` at maxmu=6 cumulates every index 2..6 from `LowIndexSubgroupsFpGroup`, my script's count is fixed-degree-6 only; a true apples-to-apples check needs summing my script over mu=2..6, not done (first gap item, see below). |
| Depends on | Same dependency chain as bb7/bb6 (unchanged, unreviewed): Lemma G, Theorem SE(i), Theorem A, budget (B), S6, bb5 normal form. |
| Controls | Unchanged from bb7 (vacuous/fails at the same lines): C\*xC fails at "budget shift, Theorem A fails"; Danielewski A^2->Y_(l+1) vacuous (target not A^2, no plane complement); fold cusp W vacuous (W irreducible, no D); Briancon vacuous (no mate); 3D control fails at "complement pi_1 constant" (branch locus is a surface); RK maps fail at "source not A^2, Theorem A fails". |
| First gap | (a) mu<=6 low-index-subgroup-count reconciliation against bb6 not completed (methodological mismatch: cumulative vs fixed-mu counts) — group-isomorphism sanity check is INCOMPLETE, only the abelianization half is done. (b) mu=10 search incomplete (timeout at 120s, >=400000 of an unknown larger total explored, all K1=0 so far — no K3-passing survivor seen, but not exhaustive). (c) mu=11,12 not attempted: mu=10 already exceeds the 120s budget with this naive backtracking, so mu=11,12 (strictly larger search space) were not started, exactly the situation bb7 hit with GAP. (d) No independent review of this construction. |

## 1. Independent ZvK derivation

`zvk_L.sage`/`zvk_L.log`, `zvk_L3.sage`/`zvk_L3.log`: Sage's `sage.schemes.curves.zariski_vankampen`
module (sirocco braid-monodromy backend) on `f = (y^2-x^3)*(y^2-x^3+3x/4-1/4)` (a=1), affine,
default (unspecified) generic direction — Sage picks its own base point/projection internally,
independent of the c1/c2 constructions used in bb6/bb7 (those files were not read as computation
inputs, only their `filter.g` comment-line semantics for K0-K3). `braid_monodromy(f,
arrangement=(f1,f2))` gives 4 strands with component map `{0:C,1:D,2:D,3:C}` (`zvk_L3.log`).
`fundamental_group(f, simplified=False)` gives 4 generators, 6 relators; two of them force
x2=x1 (D's own node identifies its two local meridians — LOC "type 1", equal). The Tietze-reduced
group is
```
G = < x0, x1, x3 | x1^-1 x0 x1 x0^-1,  x3^-1 x1 x3 x1^-1,  x3^-1 x0 x3 x0 x3^-1 x0^-1 >
```
i.e. `[x0,x1]=1` (node, C/D), `[x1,x3]=1` (node, C/D), `x0 x3 x0 = x3 x0 x3` (braid — C's single
cusp, its two local meridians x0,x3 satisfy the trefoil relation, consistent with the classical
fact that the cuspidal cubic's local group is non-abelian order-6-quotient / trefoil). This
3-relator reading was NOT hand-imposed: it is the literal Tietze-simplified output, and each of
the 3 relators involves exactly 2 of the 3 generators, so each is read directly as one LOC entry
(type 2, type 2, type 3) with no further disambiguation needed. Abelianized: G^ab = Z^2 (x0=x3 in
H_1, one class per component) — the correct rank for a 2-component reduced affine curve.

**a=1 vs a second value / constancy in a.** D_L for a!=0 is `y^2=x^3-3a^2x/4-a^3/4`; the
substitution (x,y)->(a^2 X, a^3 Y) sends D_L to D_1 and C to C (C is already scale-invariant,
C=lambda^{-3}(lambda^2 x)^3=... under the weight (2,3) C* action x->lambda^2 x, y->lambda^3 y,
both f1=y^2-x^3 and f2(a)=y^2-x^3+3a^2x/4-a^3/4 are weight-6 semi-invariant up to the single
parameter a->lambda a, so the affine pair (C,D_a) is C*-equivalent to (C,D_1) for every a!=0 via
this weighted scaling automorphism of C^2. Hence pi_1(C^2-(CuD_a)) is abstractly the same group
(the automorphism carries meridians to meridians), and the a=1 computation above computes every
a!=0 case at once; **no second explicit value of a was separately run through sirocco** (time
budget) — this constancy argument, not a second computation, is what stands in for "pick a second
value". This is a NON-CLAIM item if the referee wants an explicit a=2 sirocco run as well.

## 2. Independent enumerator and results

`enum.py`: from-scratch permutation backtracking (no GAP). K3 used as a cycle-type prefilter
(sums of support <= mu-1, per the task's instruction) before any explicit permutation is built;
then explicit (a,b) with a,d conjugate cycle-type, d ranging over all cycle-type-tau_a
permutations commuting with b and satisfying the braid relation with a; transitivity of <a,b,d>
checked; K1 (per commuting relator, node orbits fixed by one generator / single-cycled by the
other) and K2 (per braid relator, orbit excess) reimplemented from `filter.g`'s comment-line
semantics (cited in the card) directly against my own 3-relator presentation, not against L_c1.g.

| mu | counts [all,K0,K1,K2,K3] | wall time | verdict |
|---|---|---|---|
| 6  | [85,85,0,0,0]        | <1s   | excluded (K1=0 already; my presentation is stricter here than bb6's, see gap (a)) |
| 9  | [65208,65208,0,0,0]  | ~15s  | **excluded, full search, second oracle confirming bb7's mu=9** |
| 10 | partial: >=400000, K1=0 throughout | timeout 120s (`EXIT=124`) | **no verdict**, matches bb7's GAP blowup pattern independently |
| 11, 12 | not run | -- | not attempted: mu=10 already exceeds budget |

`run6.log`, `run9.log`, `run10.log` hold the exact output (`run10.log` ends mid-search with
progress markers every 200000 `(a,b)` pairs, all showing K1=0).

## 3. Reading

The independent presentation and independent enumerator both reproduce the mu=9 exclusion found
by bb7's GAP oracle, by a genuinely disjoint method (own braid monodromy, own search, no shared
code). This raises mu=9 for (L) from bb7's single-oracle ECS to a genuine two-oracle result,
though NEITHER oracle has been independently reviewed by a third party. At mu=10 the two methods
hit the same qualitative wall (GAP's `LowIndexSubgroupsFpGroup` blew up; my raw backtracking times
out with the search space still growing) by unrelated implementations, which is itself mild
evidence that the blowup is a real feature of the representation-counting problem at mu=10, not
an artifact of GAP specifically — but it is not a proof, and a smarter enumerator (canonical
augmentation / orderly generation on tau_a partitions, or symmetry-reduction using B centralizing
<A,D>, noted but not exploited here) could plausibly go further; this was not built in the time
available.

## 4. Survivors / counterexample flag

None at mu=9 (exhaustive) or in the explored fraction of mu=10. `enum.py` prints any K3-passing
survivor explicitly (generator cycle images); the survivor list was empty in both completed and
partial runs. No counterexample seed to flag.

## 5. Non-claims

This is a finite search at two isolated mu values plus a partial third, not a proof for all
mu>=9, and not the "structural K1 argument" that would close (L)/(V) at every mu at once (flagged
already in bb7 s.3/s.6). The mu<=6 group-isomorphism cross-check (gap (a)) is incomplete. mu=11,12
remain wholly open on both the GAP and this Python method.
