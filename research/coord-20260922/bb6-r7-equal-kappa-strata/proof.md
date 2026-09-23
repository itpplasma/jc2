# R7 equal kappa, (2,3) vs (2,3): product strata excluded for every mu; (V) and (L) excluded for mu <= 8

| Card | |
|---|---|
| Claim | Let C={y^2=x^3} and D=(t^2+a,t^3+bt^2+ct+d), (a,b,c,d) != 0. This normal form covers every equal-kappa (2,3) partner of the cuspidal C (bb5 s.1). (1) **Theorem ST.** Split C^4\0 into the seven strata S5n, S5c, S4n, S4c, S3n, (V), (L) of s.1. On the five strata other than (V) and (L), no Keller map has ramified part exactly C u D, for any degree mu and any position, including tangent mutual points, D through the cusp of C, and the node of D on C. (2) **Proposition VL8.** On (V) and (L), no Keller map of degree mu <= 8 has ramified part exactly C u D. Every transitive rho of degree <= 8 already fails Theorem A's disjoint-support rule (*) at a mutual node, or the budget (B). |
| Status | (1): AUTHOR-PROOF. It uses one exact literal product presentation per stratum, with a second projection for each (s.2), and the same owed QC as SP/SE: topological triviality of equisingular families of plane projective curves. (2): EXACT-COMPUTATION-SCOPED, mu <= 8, two generic projections (s.3). Nothing here is reviewed. |
| Base | beb26c00. No git writes. Only this directory was written. |
| Cell | FA/08 R7, the equal-kappa sector (FA/13 s.3 R7(ii)); FA/13 s.5 attack 4. |
| Mechanism | (1) Each stratum is an irreducible, Zariski-open subset of a linear space, with constant (C.D) contact at q=[0:1:0]. The good locus is connected and equisingular, so pi_1 is constant there, and it is a product. Positions off the good locus reach the good locus through SP step 3, and then Lemma G applies. (2) An exact ZvK run with local meridian pairs at every critical fibre, then GAP LowIndex up to index 8, then the Keller filters. |
| Depends on | Lemma G and Theorem SE step (i) (bb5-shared-end-product, AP, unreviewed). SP steps 1, 3 and (F)/(*) (bb4-cex-realize-survivors, IPWS). Theorem A (IPWS). Budget (B) (IPWS). S6: rho factors through pi_1(C^2 \ W). bb5 normal form s.1 (IPWS). QC: equisingular triviality (owed, the same input as SP/SE). |
| Control C*xC | Budget (B) shifts by chi(source)=0, and Theorem A fails. Both fail at the lines "(*) at every mutual node" and "(B)" of s.3. Theorem ST fails at Lemma G, which uses (*) from Theorem A. |
| Control Danielewski | The target is Y_(l+1), not A^2. There is no plane-curve complement, no ZvK and no stratum. The claims are vacuous at their hypothesis "ramified part C u D in A^2". |
| Control fold cusp W | W is irreducible. There is no D, no mutual point and no Lemma G. The hypothesis line fails. |
| Control Briancon | It has no mate and so no rho. The filter has no input. |
| Control 3D | The branch locus is a surface in C^3. There is no plane pi_1 stratum and no (B) of plane form. It fails at the s.2 line "the complement pi_1 is constant". |
| Control RK maps | The source is not A^2. Theorem A fails, so (*) fails at s.3 K1 and Lemma G fails at step 4. |
| Control parallel parabolas | Equal leading forms, and translation changes (C.D)_q. The reason Theorem ST uses **in-stratum** paths rather than translations is exactly that SE (A) fails at equal kappa. |
| First gap | (V) and (L) at mu >= 9. Which general property of pi_1(V) forces (*) to fail is not yet known (s.4). Also out of scope: a nodal C (both components nodal), and the mu=6 datum with r_0 >= 3 (task item 3, not attempted). |

## 1. Strata (strata.py, strata.log; exact sympy)
h(t)=F_C(D(t)) has coefficients, from t^5 down to t^0: 2b, b^2+2c-3a, 2bc+2d, c^2+2bd-3a^2, 2cd, d^2-a^3.
D is singular exactly at t=+-s with s^2=-c, because y(s)-y(-s)=2s(s^2+c). This is a node at (a-c, d-bc) if c != 0, and a cusp at t=0 if c=0.
The contact at q is (C.D)_q = 9 - deg h. Both closures are smooth flexes at q, tangent to L_inf with order 3. This gives the exact partition:
- S5n = {b!=0, c!=0}, S5c = {b!=0, c=0} (deg h 5);
- S4n = {b=0, 2c!=3a, c!=0}, S4c = {b=0, c=0, a!=0} (deg 4);
- S3n = {b=0, c=3a/2, a!=0, d!=0} (deg 3, nodal);
- (V) = {a=b=c=0, d!=0} (deg 3, cuspidal, D=C+(0,d));
- (L) = {b=d=0, c=3a/2, a!=0} (deg 2: the t^2 coefficient is -3a^2/4 != 0; D nodal, y^2=x^3-3a^2x/4-a^3/4).
The only point with b=0, c=3a/2, d=0, a=0 is 0, where D=C.
Each of the seven strata is a Zariski-open subset of a linear subspace, so it is irreducible.
(V) and (L) are single orbits of (x,y)->(l^2x,l^3y), which fixes C. Hence bb5's non-product result holds on the whole of (V) and the whole of (L), with no QC.
Good locus G_S of a product stratum S: S minus {disc_t h = 0} minus {(d-bc)^2=(a-c)^3} (the node of D lies on C).
On G_S the deg h mutual points are distinct transverse nodes at smooth points. Since squarefree h already excludes D through (0,0) and the cusp of D on C, this follows.
Every bb5 sample lies in its G_S: disc != 0, and the node is not on C (strata.log).
G_S is a nonempty Zariski-open subset of an irreducible S, hence connected.

## 2. Theorem ST (product strata)
Step 1 (constancy). Over G_S the projective curve Cbar u Dbar u L_inf has constant degree 7. Its singularities keep a fixed number and fixed topological types:
- the A_2 of C at 0;
- the A_1 or A_2 of D;
- deg h transverse nodes;
- the point q, where three smooth branches have pairwise contacts (3,3,9-deg h). For smooth branches these contacts fix the embedded topological type (Zariski).
Nothing else meets L_inf. By the owed QC, equisingular triviality over the connected set G_S, the complement pi_1 is constant along G_S, and meridians map to meridians.
Step 2 (the product at one point). One exact presentation per stratum (Sage ZvK, the bb5 files in projection c0) literally contains [g,h] for every C-generator g and every D-generator h.
This covers S5n (1,1,2,3); S5c (1,1,0,3), (1,2,0,3); S4c (1,0,0,2), (1,0,0,3); S4n (1,0,2,3), (0,0,1,1); and S3n (2,0,3,1), (1,0,3/2,1), (2,0,3,5), (-1,0,-3/2,2), (3,0,9/2,-1). The syntactic check is prodcheck.py -> prodcheck.log.
Here mC u mD is the whole generating set, so N_C = <mC> and N_D = <mD> commute.
Second projection (c1). The presentations are literal products in prodcheck.log for S5n, S5c and S4n. For S4c (1,0,0,2) and S3n (2,0,3,1) they are literal products after GAP Tietze simplification with tracked meridian words (simp.g -> simp.log).
The same test reports "not literal" on every (V) and (L) file, in agreement with bb5's non-product result.
Step 3 (every position). Let F be Keller with ramified part C u D at an arbitrary (a,b,c,d) in S. By S6, rho factors through pi_1(C^2 \ C u D).
Put Milnor balls B_p at the affine mutual points (tangencies, 0 in D, and the node or cusp of D on C are all allowed).
Take a short straight segment in the linear span of S that ends at a nearby point of G_S. S is open in its span and G_S is dense in S, so such a segment exists.
Along the segment:
- deg h is constant, so no mutual point escapes, and for a short segment all of them stay in the balls;
- the type at q is constant (Step 1 QC, as in SE step (i));
- the own singular point of D moves with a constant type, because c=0 or c!=0 holds on all of S;
- C is fixed.
So E = C^2 \ (C u D u balls) is isotopic to E_eps. SP step 3 transports rho to rho_eps on pi_1(C^2 \ C u D_eps), using only (F) at the mutual points. By Steps 1 and 2 that group has commuting N_C and N_D.
Lemma G (SE s.1, which is SP step 4) then gives a contradiction at an actual mutual point, which exists because deg h >= 3. QED.
Scope. This holds for every mu, every excess E and every position in S5n u S5c u S4n u S4c u S3n, with C the cuspidal cubic. It excludes these strata from R7 equal kappa at the stated dependence. Theorem ST turns bb5's "12 samples" into a stratum theorem.

## 3. Proposition VL8: (V) and (L) at mu <= 8 (localbm.sage, filter.g, run8.g -> run8.log)
Presentations. We run exact Sage braid monodromy in two generic projections. The first, c1, is (x,y)->(x+2y, y-3x) and the second, c2, is (x,y)->(x-5y, y+2x). We use V=(0,0,0,1) and L=(2,0,3,0), which represent the whole of each stratum (s.1).
Each run has 6 strands and 7 braids, and we keep the relators unsimplified.
Each braid beta is written exactly as w^-1 s0^e w (libbraiding conjugating_braid, with the equality checked). Its local meridians are then y_i = x_i * w (Sage right action).
Convention check (localbm.log): every one of the 28 local pairs has consistent curve labels. Cusps (e=3) and branch points (e=1) lie on one curve, and nodes are either mutual or the node of D.
The count also matches expectations: in V there are 2 cusps (one per curve) and 3 mutual nodes; in L there are 1 cusp on C, 1 node on D and 2 mutual nodes.
Every rho also satisfies each local relation (commuting for e=2, braid for e=3, equality for e=1). No "LOCAL RELATION FAILS" line appears.
Oracle cross-check. The number of transitive classes of degree <= 6 is 125 for V and 62 for L. These equal bb5's s.2 counts and its reviewer's independent y-projection counts.
Filters (all Keller inputs are reviewed):
- K0: rho(C-meridian) != 1 and rho(D-meridian) != 1. Both components are ramified.
- K1, which is SP (*) from Theorem A: at every mutual node, and at the node of D, the two local meridians have disjoint supports. Z_i is unibranch, so each point of X over the node lies over a single branch.
- K2: at a cusp, every local orbit is one point of a unibranch Z_i, so the nontrivial cycles of the meridian on that orbit have one length.
- K3, the budget (B): supp(a) + supp(b) + E <= sum m_i nu_i + E = mu - 1.
Result (run8.log, identical in c1 and c2):
| stratum | classes of degree 2..8 | after K0 | after K1 | after K2 | after K3 |
|---|---|---|---|---|---|
| (V) | 295 | 229 | **0** | 0 | 0 |
| (L) | 115 | 75 | 2 | 2 | **0** |
The two (L) classes that pass K1 have mu=6 and image of order 48, which is bb5's first noncommuting L-rep. They have a of type 2^2 1^2 or 4 1^2, and b of type 2 1^4.
So supp(a)+supp(b) = 6 > 5 = mu-1, and the budget alone kills them, before any excess is counted. K2 and T1 are never needed. Dropping (*) at the node of D and keeping it only at mutual nodes gives the same counts (filter_mutualonly.g, runLm.g -> runLm.log).
Conclusion: for mu <= 8 there is no Keller map with ramified part C u D in (V) or (L). This is an exact computation at two projections. It is not a proof for mu >= 9.

## 4. What is specific to dimension two; what (V) teaches
Theorem ST uses the plane-curve complement (ZvK and the equisingular QC) and Theorem A at mutual points (the source is C^2). The 3D control has no mutual points of two plane curves and no plane (B).
In (V) the group is not a product, yet no rho up to degree 8 satisfies (*) at the three mutual nodes. Every transitive action moves some sheet by both local meridians.
This suggests a structural Lemma-U-type statement for (V): if (*) holds at all three nodes, then rho(N_C) and rho(N_D) commute.
If that statement is true, Lemma G would close (V) at every mu. It is not proved here.
(L) is killed by the budget, not by (*). A general-mu argument for (L) therefore needs (B) together with the fibre count Lemma F. In the vertical projection this gives 2 rank(a) + 2 rank(b) >= mu-1 >= supp(a)+supp(b)+E. That inequality is not contradictory in general.

## 5. Retirements, non-claims, novelty, files
- Retired: "equal kappa at (2,3) vs (2,3) with a cuspidal C needs a new idea on the 5 product strata". They are closed by ST, modulo the QC already owed by SP and SE.
- Not claimed: (V) or (L) at mu >= 9; a nodal C; g >= 2 at equal kappa ((2,3) vs (4,6)); the mu=6 datum with r_0 >= 3 (for example a (3,4) curve with an A_2 cusp against a (2,s) curve). Task item 3 was not attempted.
- Registry grep ("equal kappa", "Lemma G", "w7r1"): the only hit is the attached-collapse corridor (l.374, a different mechanism). The stratum form and the (*)-filter census are new.
- Files: strata.py/.log; prodcheck.py/.log; simp.g/.log; localbm.sage (+ localbm.log, V_c1.g, V_c2.g, L_c1.g, L_c2.g); act_test.sage (action convention); filter.g, run5.g, run7.g, run8.g, runL.g, run8.log. Every run finished in under 15 s under timeout 120.
- sha256 (first 12 characters): localbm.sage 4ab1371a9bf3, filter.g dba99599fcfd, prodcheck.py 3648f31376fc, strata.py 2c3a735f6e73, V_c1.g 4171b85718e1, L_c1.g 3c1147d459cd.
