# Fresh review (Opus): bb3 R5(ii) L5/L7/L8 edge-rho rerun at mu=10 on the bb2 x-presentations

| Card | |
|---|---|
| Verdict | INDEPENDENT-PASS-WITH-SCOPE (EXACT-COMPUTATION-SCOPED). |
| Claim reviewed | For the 3-generator presentations pres_L{5,7,8}_x.g, no transitive rho: pi_1 -> S_10 sends every generator to cycle type 5+1^5. |
| Base / frozen inputs | HEAD 3a495f80 (author base the same). sha256 prefixes: proof.md d1af24df5cd9, search_generic.g bcfc69ab6b04, search.py e0798709e4b5, run_search.py da2a24670436, pres_L5_x bf40ad7f96b0, pres_L7_x 15c0ffcea55c, pres_L8_x e2d835bc6da4, reps_L4_g2 74776bede14d. The pres files and reps are byte-identical to bb2 review-opus and w10r3. search.py is byte-identical to w11r1. |
| Oracle | review-opus/oracle.py uses numpy batch permutations. Relators are parsed from the .g TEXT by regex, with no GAP and no ExtRep. There is no orbit reduction: g2 and g3 each run over the full 6048-element class, pruned by the 2-generator relators. Logs: calib.log. |
| Result | Transitive solutions: 0 for L5, L7 and L8. Raw (intransitive) solutions with g1 fixed: 31/1/31. These fall into 3/1/3 Centralizer(g1)-orbits, which matches GAP's 3/1/3 raw solutions over the 66 orbit representatives exactly. |
| Positive control | Same oracle, same new presentations, mu=6 (type 3+1^3). L5 gives 18 transitive solutions (one centralizer orbit, order 18) with image order 360 (A_6). This matches registry l.54, which was derived from the old, independently computed pres_L5.g. L7 and L8 give 0. |
| Scope | Only these three presentations, meridian type 5+1^5, degree 10. Inherited: w10r1 meridian type (AP), AD1, C1 census completeness and pi_1 constancy on strata (author-only). Presentation correctness is inherited from bb2 bm.py plus low-index agreement with Sage. |
| Corrections | (a) The provenance is wrong. pres_L*_x.g is output of the bb2 reviewer's bm.py (numpy braid monodromy; the headers show `np.int64` braids). It is not Sage `fundamental_group(puiseux=False)`. (b) The raw solutions are intransitive, not "imprimitive". (c) "Revalidates the FULL L1-L9 census" holds only modulo C1 completeness (author-only). |
| Novelty | L5 is already excluded at every mu>1 by C/205-206 (IPWS, registry l.53). This rerun is a consistency reconfirmation for L5. L7 is the substantive new item. For L8, w11r1 used Sage with simplified=False and the Puiseux default, so L8 is now also covered on the bb2 presentation. |
| First gap | The (3,5) mu=10 tuple is closed only modulo C1 completeness. That tuple is a calibration cell, so the RED edge (1,13,6,2,3,5,15,30) and F1/F2 are untouched. |

## 1. Reconstruction of the decisive step
Take an actual edge pair in this cell. F restricted over C^2 - S_F is a connected unramified degree-10 cover,
so its monodromy rho: pi_1(C^2 - S_F) -> S_10 is transitive (the mate is used here). S_F = L_i is a rational,
hence irreducible, plane curve. X(t) is a polynomial, so the curve is monic in y and has no vertical asymptote.
The Zariski-van Kampen theorem then presents pi_1 of the affine plane complement (the plane is used here).
Its generators are meridians in a generic vertical fibre, and they are all conjugate. So every rho(g_i) lies
in the single class that w10r1 fixes, 5+1^5 (6048 elements; both oracles reproduce this count).
Global conjugation fixes rho(g1). The author's reduction of g2 to Centralizer(g1)-orbit representatives, with g3
over the full class, is complete: z in C(g1) = <g1> x S_5 fixes g1 and preserves the class and every relator.
My oracle does not use this reduction, so it checks completeness without depending on it.
Word-order convention: if the words were read in reverse, the reversed presentation would define G^op, which is
isomorphic to G via x -> x^-1. That map preserves 5-cycles and transitivity, so the verdict cannot depend on the
convention. I still used GAP's convention (i^(pq) = (i^p)^q).

## 2. Independent computation (different code path)
- Parsing: regex over `G:=F/[...]`, with an assertion that no unparsed characters remain. This parse is
  independent of the author's two paths (GAP RelatorsOfFpGroup, and the ExtRep dump copied into
  run_search.py). I also checked that run_search.py's lists equal extrep_out.log token for token (True x3).
- Search: the class is built from 5-subsets x cyclic orders. Relators with support {g1,g2} filter g2 over the full
  class, and relators with support {g1,g3} filter g3. Every relator is then checked on all surviving pairs.
  For L7, relators 1 and 2 have support {g2,g3}, so g2 is unfiltered (6048) and is checked against the 81 g3
  survivors.
- mu=10: L5 raw 31, transitive 0. L7 raw 1 (g2=g3=g1), transitive 0. L8 raw 31, transitive 0. Each run < 7 s.
- Cross-presentation consistency: the w10r3 review oracle, on the OLD puiseux=True pres_L5.g and pres_L7.g,
  found 31 and 1 intransitive raw solutions. The new presentations give the same raw counts. This is extra
  evidence that the old and new groups agree on this invariant. It is not a proof that they are isomorphic.
- The author's GAP output (out_L5.g) lists image orders 60, 5 and 60, all intransitive (a 5-cycle pair moving
  6 points gives A_5 on 6 points, plus 4 fixed points). This is consistent with my 3 orbits.

## 3. Controls
- 3D control (docs/control-normalization.md): there is no plane branch curve and no ZvK presentation, so the
  argument fails at its first line (pi_1 of a plane-curve complement).
- Briancon (no mate): there is no transitive cover, so the transitivity input is absent. Vacuous.
- C*xC: S_F is smooth with no multibranch point, so the census object never arises. Danielewski: the target is
  not A^2.
- A control that reached the claim would need an L5/L7/L8 curve carrying an edge rho at mu=10. None exists, and
  the positive control at mu=6 shows that the oracle does find genuine rho when they exist.

## 4. Assessment
The decisive computation is correct and reproduced on a third code path. The completeness reduction is valid.
The presentations match the bb2-reviewed files exactly. The (3,5) mu=10 tuple loses its "until L5, L7 rerun"
qualifier on the RED list (FA/10 s.3), but stays conditional on C1 completeness, stratum constancy and w10r1.
No change to the TRUE RESIDUAL follows: mu=10 is not the RED mu=30 edge tuple.
Files: review-opus/oracle.py, review-opus/calib.py, review-opus/calib.log.
