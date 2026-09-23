# Fresh review (Opus): bm3-r6a-genuine-e-strata-pi1 (ids 7, 8 of bb8's E)

## Card
1. Verdict: INDEPENDENT-PASS-WITH-SCOPE, but only for the single c=1 orbit {(s,s^2,24s^3): s!=0}.
2. The claimed scope ("id7 excluded on s!=0 off c in {0,1/4,-2,2,4/3}") FAILS.
3. First bad bridge is s.2/s.3, "generic anchor c=1 avoids all exceptional values". (1,1,24) also
   lies on bb8 id3, and so does id8's anchor (1,1,0). The id7 curve there has an ordinary triple point.
4. At a generic id7 point (c=3) the curve has 2 cusps and 4 nodes, and ZvK gives pi_1=Z. id7 is only
   an x-projection coincidence (a node shares the fold x-value). The nonabelian group comes from id3.
5. The c=1 orbit's group is G=<a,b|aba=bab,a^3=b^3>. My own exhaustive S_n census (no GAP) finds
   exactly 1 index-9 class, normal with image order 9 (C9). Cumulative count 15, as GAP found.
6. Bridge: transitive degree-9 monodromy, then C9, then F1 gives N=1; or the meridian is a 9-cycle,
   contradicting 5 unramified retained sheets. Both routes are as in the bm2 c=8/81 review.
7. The true exceptional c-set of id7 in bb8's E contains 1 and 4 and irrational pairs (id4, id10,
   id11 quadratics), which the author's list omits.
8. id8: no verdict (as the author says). Reviewer finding: at generic c=3, pi_1 is nonabelian
   (4 gens, 6 rels, 9 index-4 classes). id8 is genuine, and c=1 is not its generic group.
9. Controls: the x^9 cover (no mate) escapes, as it must. The 3D control is untouched.
10. Evidence class: EXACT-COMPUTATION-SCOPED on the sirocco presentation (unreviewed engine, 3
   projections/orbit points agree). F1 is reviewed. bb8 is unreviewed; only 4 of its values are used.
Base: author cb36594a, reviewed at HEAD b852c277. Digests (sha256/16): proof.md 0434b87a1977eff4,
gap_id7_idx9.g 8b5ec8238e9b2e10, pi1_point.sage c644ca92c89ca862.

## R1. What holds (reconstructed independently)
- Orbit lemma: pp is weight 3 and qp weight 5 under (t,s,m,k) weights (1,1,2,3), so
  phi_l(s,m,k) carries C to (x,y)->(l^4x,l^6y)C. k7 and k8 are weight 3, so each fixed c with s!=0 is
  one C*-orbit and pi_1(A^2\C) is constant on it. This is valid, but only per orbit, i.e. per fixed c.
- Presentation: my own wrapper implicitizes by elimination ideals (not a t-resultant). F is
  squarefree and irreducible, with degrees (6,4). At the orbit point l=-1, (-1,1,-24), with the new
  projection X->X+(2/7)Y, it returns x2^3=x5^3 and x2x5x2=x5x2x5: the same group as the author's two
  runs. Index<=7 profile 1,1,1,2,1,3,1 (`log_id7_c1_lm1_shear.txt`).
- The author's relators reduce by cyclic conjugation to a^3=b^3 and aba=bab, i.e. B_3/<<a^3b^-3>>.
- Census oracle `census.c` (own C code): a runs over cycle-type representatives and b over all
  n! permutations. It keeps transitive solutions, canonicalizes by BFS relabeling and computes each
  image order by closure. Classes by index 1..9: 1,1,1,2,1,3,1,4,1, total 15, matching GAP li9=15. At
  index 9 there are 40320=8! transitive homs, so exactly 1 subgroup, normal, with image order 9.
  B_3 control (cube relation dropped): 1,2,4,7,9,17,24,34,52 cumulative, matching bl4 and GAP's 52
  (`log_census_id7.txt`, `log_census_B3.txt`). This replaces the author's randomized sampler.
- Every group of order 9 is abelian, and H_1=Z, so the image is C9. Every meridian is a 9-cycle,
  and F1 (Luna IPWS) or the retained-sheet count excludes this C as the survivor's nonproper curve.

## R2. First bad bridge: c=1 is not a generic id7 point
`strata_at_anchor.sage` evaluates all 13 bb8 polynomials. (1,1,24) is on id7 AND id3 (the degree-6
"node meets cusp x-value" polynomial), and (1,1,0) is on id8 AND id3. My direct double-point solve
from the parametrization (`geom.sage`, `log_geom.txt`) gives:
- id7, c=1: an ordinary triple point at (24,-72) with branches t=-2.408 and 0.204+-2.223i, plus a node
  at (-3,9). That node shares its x-value with the fold point (-3,-45).
- id7, c=3, (1,3,-36): four separate nodes, one at (-7,161) sharing x with the fold point (-7,111).
  There is no new singularity. The ZvK group is Z with 1 generator (`log_zvk_c3_offE.txt`), the same
  as off E at (1,1,25).
So id7 is a projection artefact, and the nonabelian group belongs to the id7∩id3 curve. `excset.sage`
restricts all 13 polynomials to (1,c,54-30c). Rational roots are 1/4, 4, 2, 1, -2, 0, 4/3, and id4,
id10 and id11 add quadratic c-factors. The author's claim to exclude everything off 5 values rests on
pi_1 being constant in c, which s.2 does not prove. The NON-CLAIMS concede that the list may be
incomplete.
Repair (not done here): generic id7 is plausibly closed by the off-E Z argument plus Lemma LC along
the c-family, but that needs its own packet. The special c in {1/4,2,4,-2,0,4/3} and the quadratic
roots stay OPEN, except c=1, which this packet closes.

## R3. Applicability and dependency closure
- Consumer: an actual plane Keller pair whose complete irreducible nonproper curve is the (4,6)
  survivor member C at a c=1 orbit point, with generic degree 9 (ledger e=4,c=2,J=2,L=0 from
  r6-i2-sp-producer-low, as used and reviewed in bm2). Over A^2\C the map is connected finite étale
  of degree 9, which gives a transitive action. This uses the Keller mate: without the Jacobian
  condition there are no unramified retained sheets and F1 does not apply.
- Reviewed inputs: F1 (Luna IPWS) and the bm2 bridge (Opus IPWS). Unreviewed: the sirocco engine
  (ECS, cross-checked over 3 projections and orbit points), bb8's table (only 4 of its values are
  used, and those were recomputed here), and the survivor ledger (used as stated, as in bm2).

## R4. Controls
- (x,y)->(x^9,y), C={x=0}: pi_1=Z has the C9 action and a genuine cover, but J vanishes on C and
  there are no retained sheets. The argument fails correctly.
- 3D control (docs/control-normalization.md): the decisive input is a plane-curve complement plus the
  plane ledger, so nothing transfers. C*xC, Danielewski, fold cusp, Briancon and RK do not have
  this target curve.

## R5. Non-claims
There is no claim for generic id7, the other special c, s=0, id8, or ids 2,3,4,9,10,11. The id8 c=3
group is a sample; its census is not attempted. bb8 remains unreviewed. Files: census.c,
census_ctl.c, zvk_rev.sage, geom.sage, strata_at_anchor.sage, excset.sage, log_*.txt.
