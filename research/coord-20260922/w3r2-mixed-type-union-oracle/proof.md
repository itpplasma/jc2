# Mixed-type union residual (URT case (c)): oracle on 2 of 4 assigned pairs

| Card | |
|---|---|
| Claim | For Gamma_1 type (r,s), Gamma_2 type (r',s'), (r,s)!=(r',s'), same point at infinity, all mutual points ordinary transverse nodes, no triple points: is pi_1(C^2\Union) = G_1 x G_2 with meridians in their own factors? |
| Evidence status | EXACT-COMPUTATION-SCOPED for pairs (1,2)u(2,3) [4 pts] and (1,3)u(2,3) [6 pts]: PRODUCT, both seeds. (1,2)u(2,5) and (2,3)u(3,4) NOT RUN (time). |
| Base | 56129efc (no writes there). Only this directory written. |
| Depends on | r3-r6-union-reduction-k/proof.md (Claim R_k, k=2 case is the r=r' subcase); l1-lit-oka-domrina/notes.md item 1 (Oka-Sakamoto now UNCONDITIONAL, but its hypothesis needs the full affine Bezout d1 d2 distinct points -- here Gamma_1, Gamma_2 SHARE the point at infinity by hypothesis, so the affine count 4 or 6 is strictly less than d1 d2 = deg(f1) deg(f2); Oka-Sakamoto's hypothesis fails here, so this case is genuinely outside that theorem and needed its own oracle). |
| Controls | Tacnode y=0 u y=x^2: G simplified to 2 gens, 1 relator (f2 f1)^2 (f2^-1 f1^-1)^2, i.e. abab=baba -- the tacnode group, NOT a product (low-index counts differ, 25/45 transitive actions degree<=5 noncommute). PASS (nonabelian, as required). Same-kappa parallel parabolas y=x^2, y=x^2+1: 0 braid factors (curves never cross affinely), so G = F_2 free, nonabelian, NOT a product. PASS. Same-type product control ((2,3) cusp u nodal cubic): cited from r3-r6-union-reduction-k/proof.md (G = T23 x Z x T23 exactly, product relators verbatim) -- NOT re-run here (time budget); this is the r=r' boundary case of the present claim, already independently reviewed there. |
| First gap | Only 2 of the 4 requested pairs computed; (1,2)u(2,5) and (2,3)u(3,4) untested. No proof attempted (Thm-1-Step-1 gap from r3-r6 still applies: no known Z/r cover straightens a mixed cone pair), only the numerical oracle on 2 instances x 2 seeds. |
| Consumer/plane entry | If the pattern (PRODUCT for mixed types too) holds generally, it extends URT's residual (b)/(c) split: the Keller corollary (Lemma U + Theorem A) would then apply uniformly to ANY union of coprime-type components meeting only in transverse nodes, mixed or same type, closing case (c) of the first-gap list in r3-r6-union-reduction-k/proof.md sec.6. The Opus-review-flagged missing step would be: replace Thm 1 Step 1 (Z/r cover) with a direct cone-limit argument for two DIFFERENT weighted cones K, K' (r!=r'), i.e. redo r3-r6 Steps 1-4 without assuming a common r. |
| Positive-control misfire | None: tacnode and parallel-parabola controls both correctly flagged NON-product; no control failed. |
| Flag | progress (2 of 4 test pairs done, both product, but not a completed theorem: sample too small, no proof of the general mixed-type case, and 2 of 4 assigned pairs untested). |

## 1. Setup

Curves of type (r,s) are parametrized (p(t),q(t)) with deg p = r, deg q = s, gcd(r,s)=1, as in
r3-r6-union-reduction-k/curves.sage. `curves.sage` here builds mixed pairs with random small-rational
lower-order coefficients (leading coefficients fixed to 1, so kappa=1 for both -- genericity is carried by
the *relative* offset of the lower-order terms, not by kappa, since r!=r' anyway makes the direction-class
membership the only shared datum). Two independent seeds (1, 2) per pair, giving different random
coefficient tuples.

## 2. Census (both pairs, both seeds)

```
p12_23 (types (1,2),(2,3)): comp0 self-sing 0 pts, comp1 self-sing 1 pt (its own cusp, not on comp0).
  pair intersection: 4 distinct points, 0 nontransverse.  [predicted max(2*2,3*1)=4: matches]
p13_23 (types (1,3),(2,3)): comp0 self-sing 0 pts, comp1 self-sing 1 pt.
  pair intersection: 6 distinct points, 0 nontransverse.  [predicted max(3*2,3*1)=6: matches]
```
Both seeds give the same counts (transversality and count are generic, as expected).

## 3. ZvK oracle: PRODUCT in all 4 runs

For each of the 4 runs (2 pairs x 2 seeds), `bm.sage` (sirocco braid monodromy) + `zvk.sage` (own free-group
Tietze action, same code as r3-r6) + `check3.g` (GAP IsomorphismSimplifiedFpGroup + LowIndexSubgroupsFpGroup
+ transitive-action scan) gave, verbatim from the GAP logs (`gap_p12_23_s1.log`, `gap_p12_23_s2.log`,
`gap_p13_23_s1.log`, `gap_p13_23_s2.log`):

- H1(G) = [0,0], each factor group G_i simplifies to a free group with 0 relators on 1 generator (each
  single component here is a unibranch curve with one point at infinity, so pi_1 = Z, exactly as for the
  cuspidal (2,3) branch in r3-r6 -- the trefoil group only ever arises as a link-at-infinity group, not as
  a plane-curve-complement group here).
- G simplifies to 2 generators with exactly ONE relator, always the commutator f_i f_j f_i^-1 f_j^-1 (product
  relator, verbatim in all 4 runs, up to generator relabeling) -- i.e. **G = Z x Z**.
- Low-index subgroup counts (degree <=5) of G and of G_1 x G_2 agree exactly in all 4 runs.
- Of the 20 transitive actions of degree 2..5 (through the simplified 2-generator presentation), 0 have a
  noncommuting meridian pair, in all 4 runs.

So both tested mixed-type pairs are **PRODUCT**, cross-checked by an independent random seed each. No
mutation/positive-control misfire.

## 4. Not run (time)

(1,2)u(2,5) [predicted 5 mutual points, max(2*2,5*1)=5] and (2,3)u(3,4) [predicted 9, max(3*3,4*2)=9] were
not computed: this checkpoint stops after the first two pairs per the task's minimum bar, having spent the
remaining time on the two positive controls instead of a third/fourth pair, since a control misfire would
have invalidated pairs 1-2 as well. Recommended next step for whoever picks this up: run pairs 3-4 with the
same `curves.sage`/`bm.sage`/`zvk.sage`/`check3.g` pipeline (just add `'p12_25': [(1,2),(2,5)]` and
`'p23_34': [(2,3),(3,4)]` to `PAIRS`); if all 4 pairs are product, escalate to the general mixed-type proof
attempt named in the Consumer row above (redo r3-r6 Steps 1-4 for two distinct cones).

Files (this directory): curves.sage, bm.sage, zvk.sage, check3.g, burau_check.sage (last one unused --
no torus-knot factor appeared, so the Burau oracle was not needed); control_tac.sage, control_para.sage;
bm_*.sobj, G_*.g, gap_*.log are outputs.
