# Mixed line b=-2/3, special points 27e0^2=-1 and -2: the extra local point makes the C1 meridian central under rho, and Lemma N kills C1

MECHANISM (one line): at each special point there is a new singular point of W where a C1 branch meets C2 (the ordinary triple point n1 at 27e0^2=-1, a D_5 point at 27e0^2=-2). Theorem A says each local orbit there is moved by at most one local branch, so under rho the C1 and C2 local meridians commute. The ZvK relations then make rho(m1) central in the image. So the two branch meridians of the C1 self-node n1 have equal images, and Lemma N forces rho(m1)=1.

| Card | |
|---|---|
| CLAIM | **Theorem M\* (special points).** Let C1: y^2=x(x+1)^2 and C2: (y-e0)^2=(x+2/3)^3 with 27e0^2 in {-1,-2}. No Keller map C^2->C^2 of any degree mu>=2, any excess and any Y has ramified part exactly C1uC2 (or an affine image of it). Uniform in mu; no budget and no rho enumeration. With Thm M (e0 not in E\*) and Thm L (e0=0), no point of the line b=-2/3 is left open. |
| STATUS | AUTHOR-PROOF (unreviewed), given the exact ZvK words of s.2. The words are EXACT-COMPUTATION-SCOPED: Sage 10.9 braid_monodromy (sirocco) over Q(sqrt D), in two projections (x, and X=x+(3/7)y). The convention identity is checked in convcheck_*.log. |
| BASE | Started at 6ec31595; HEAD at write time was 7343ea8f5b62. No git writes. Wrote only research/coord-20260922/bm1-r7-iii-star-e0-special-deck/ (the harness directory; the task text named bl4-..., which does not exist and was not written). |
| CELL | FA/08 R7(i) shared ends, nodal III*, feeding row 8c (a). FA/18 s.3 R7(i) "on b=-2/3 only 27e0^2=-1 ... and 27e0^2=-2"; FA/18 s.4 R7 item 22; FA/18 s.5 attack 5. |
| DEPENDS-ON | [TA] Theorem A (IPWS; genus-drop-attack s.2): the missing curves are disjoint and unibranch. [LN] Lemma N (N3, IPWS). [S6] rho factors through pi_1(C^2-W) (IPWS). Affine ZvK for curves monic in y (classical). NOT used: the budget (B_W), Lemma D, R_T, F1-F3, K-filters, or Thm M's central-meridian claim. |
| CONTROLS | Generic e0 (Thm M): the quotient Q of s.3 has the Z x B_3 profile [1,3,5,9,7,28,14], consistent with the generic group being a quotient of the special one. C*xC: [TA] fails, so the proof fails at s.1 line "z in Z: Z n U_z unibranch". Danielewski A^2->Y_(l+1): the target is not C^2, so there is no plane ZvK and the proof fails at s.2. Fold cusp W=(z^3+wz,w): not etale, so an X-point over the cusp is ramified; it fails at s.1 line "z in X: trivial orbit". Briancon: no mate, no rho. 3D control: the branch locus is a surface, there is no plane group and no curve statement [TA]; it fails at s.1. RK: [TA] fails (registry l.217); it fails at s.1. |
| FIRST GAP | A fresh independent review of the local words at the triple point, the node and the D_5 point (s.2), in particular that Sage's conjugate_positive_form conjugator gives a geometric local basis up to Hurwitz moves and a common conjugation (s.2 remark). The nodal Delta off b=-2/3 is untouched. |
| NON-CLAIMS | Not JC2. Nothing on Delta off b=-2/3, on k>=3 components, or on other singular partners. The census numbers are evidence only; the proof is s.3-s.4. |

## 1. Local lemma at a point of W ([TA] orbit form; Lemma N's proof with any number of branches)
Let F be Keller, Xbar the normalisation of the target in C(source), pi: Xbar->C^2 finite, Z = Xbar - C^2 (source), and W the image of Z (the non-proper set). Take w in W, a small ball B at w, and local branches W_1..W_k of W at w with local meridians g_j (common base path).
pi^{-1}(B) is a disjoint union of neighbourhoods U_z, one for each z over w, and U_z - pi^{-1}(W) -> B - W is a connected covering on the orbit O_z of the local group L = <g_j>.
- If z is in X = C^2, pi is etale at z, U_z = B, and O_z is one fixed point.
- If z is in Z, then Z n U_z is unibranch [TA], so its image is one irreducible germ, lying in one branch W_j (possibly an unramified missing curve). Off pi(Z n U_z), pi|U_z is finite and etale, so the covering extends over B - W_j. For i != j, the meridian g_i bounds a disc in B - W_j and acts trivially on O_z.

(OB) So on every L-orbit at most one local branch of C1uC2 acts nontrivially. The supports of meridians of different branches are disjoint, and their rho-images commute.
Two branches of the same component count as different. With two branches this is exactly (*) of Lemma N.

## 2. Exact braid monodromy and local words (bmloc.sage; logs bmloc_D*_c*.log, pres_D-3.log)
Representatives: e0 = sqrt(-3)/9 (27e0^2=-1) and e0 = sqrt(-6)/9 (27e0^2=-2). The affine map (x,y)->(x,-y) fixes C1 and sends C2(e0) to C2(-e0), so one sign per point suffices.
Base-fibre generators x0..x3 (Sage), with strand->curve [C2,C1,C1,C2]. Write a=x0, m=x1, b=x3.

**27e0^2=-1, x-projection.** There are four critical fibres. Each braid is gamma*alpha*gamma^-1 (conjugate_positive_form), and the local words are u_j = x_j * gamma^-1 (right Artin action, verified in convcheck_D-3_c0.log).
- Fibre 3, alpha=s1: vertical tangent v1 of C1, (x1,x2), so x1 = x2 = m.
- Fibre 2, alpha=s1^3: cusp of C2, pair (b, a^{m b}), relation braid(b, a^{mb}).
- Fibre 1, alpha=s1^2: transverse mutual node q, pair (a, n) conjugated by (m^2 b), n = m b m b^-1 m^-1. Relation [a, m b m b^-1 m^-1] = 1.
- Fibre 0, alpha=(s1 s2)^3 = Delta^2 on 3 strands: the ordinary triple point n1 (tangent slopes +-i and -1/(6e0)). Words (C1, C1, C2) = (m^b, m^{wb}, b^{wb}) with w = a m^2. Conjugated by b^-1 they are **g0 = m, g1 = m^w, h = b^w**, and the relations say g0 g1 h commutes with each of them.

Hand presentation P = <a,m,b | cusp, node, triple> (handpres.log): its profile [1,3,5,10,7,32,14] equals that of the Sage group (census counts 57 to index 6 in both projections) and bl3's zvk_nf_D-3 group. H1 = Z^2.
**Sheared projection X=x+(3/7)y** (bmloc_D-3_c3d7.log): 6 strands and six fibres (node, cusp, a C2 tangency, the triple point Delta^2 with curves (C1,C1,C2), and two C1 tangencies). This is a genuinely different braid monodromy. Its own local words are used in s.5.

**27e0^2=-2, x-projection** (bmloc_D-6_c0.log). Fibre 3 again gives x1 = x2 = m. Fibre 1 (s1^2, curves (C1,C1)) is the self-node n1, with pair (m^{mb}, m^{a m^2 b}); both are conjugates of m. Fibre 0 is the mutual node. Fibre 2 has alpha = s0 s1 s0 s0 s1 s1 s0 (exponent sum 7 = mu+mult-1 for D_5) with curves (C2,C1,C2): the cusp of C2 with C1 passing through it, transverse to the cusp tangent. Its words are **(u1,l,u3) = (b, m^b, a^{mb})**. The sheared projection gives the D_5 braid s3s2s3s2s2s3s2 with curves (C1,C2,C2) (bmloc_D-6_c3d7.log).

Remark (geometric basis). Any conjugator gamma with b = gamma alpha gamma^-1 differs from the geometric one by c with alpha = c alpha_geo c^-1. The canonical reduction curve (the round circle around the local strands) is conjugation invariant, so c maps the local disc to the local disc. So the u_j are a geometric local basis up to a common conjugation, and (OB) applies to them. The words of fibres 1 and 3 enter only as relations of G, which need no geometric reading.

## 3. Proof at 27e0^2=-1 (triple point)
Suppose F is Keller with ramified part exactly C1uC2, and let rho be its transitive monodromy [S6]. Write rho(x) as x.
1. By (OB) at n1, the triple (g0,g1,h) = (m, m^w, b^w) has pairwise disjoint supports, so its images commute pairwise. In particular [g1,h] = [m,b]^w maps to 1, so **rho([m,b]) = 1**.
2. The node relation [a, m b m b^-1 m^-1] = 1 holds in G. Under rho, b m b^-1 = m, so m b m b^-1 m^-1 = m, and **rho([a,m]) = 1**.
3. G is generated by a, m, b (the x_j, with x1 = x2). So rho(m) is central in rho(G), and rho(g1) = rho(w)^-1 rho(m) rho(w) = rho(m) = rho(g0).
4. (OB) gives supp rho(g0) n supp rho(g1) = empty (the two branches of C1 at n1). With rho(g0) = rho(g1), this forces rho(m) = 1. Every C1 meridian is conjugate to m, so C1 is unramified, a contradiction. QED for every mu.

Group form: in Q = G/<<[g1,h]>> the C1 meridian is central, and Q = <a,m,b | m central, aba=bab> has the Z x B_3 profile (handpres.log). Step 1 is the only point where Keller geometry enters beyond Lemma N. The cusp relation is not used.

## 4. Proof at 27e0^2=-2 (D_5 point: the cusp of C2 lies on C1)
1. By (OB) at the D_5 point, each local orbit is moved either by the C1 branch (l = m^b) or by the cusp branch (u1 = b, u3 = a^{mb}), never both. So rho(l) commutes with rho(u1) and rho(u3).
2. [m^b, b] = [m,b]^b, so rho([m,b]) = 1. Also [m^b, a^{mb}] = [m, a^m]^b, and [m, a^m] = [m,a]^m, so rho([m,a]) = 1.
3. So rho(m) is central in rho(G) = <rho a, rho m, rho b>. Both branch meridians of the C1 self-node n1 (fibre 1: m^{mb}, m^{a m^2 b}) map to rho(m).
4. Lemma N at n1 gives rho(m) = 1, so C1 is unramified, a contradiction. QED for every mu.

This also answers the question Thm M left open (item 22): whether m1 is central at 27e0^2=-2 is irrelevant. Centrality is only needed under rho, and there it is forced by (OB) at the D_5 point.

## 5. Independent oracles and the census (GAP 4, each under timeout 120)
- Convention: the identity x*b == ((x*gamma)*alpha)*gamma^-1 holds for all fibres and generators in both projections (convcheck_D-3_c0.log, convcheck_D-3_c3d7.log: True). So the local-model relations on the u_j have the same normal closure as the ZvK relations.
- Behavioural oracle for s.3 and s.4 in each projection, using that projection's own words (qcheck2.g -> qcheck2_N6.log). We impose the (OB) commutators at the special point and enumerate every transitive rho of the quotient. The count of rho with rho(n1 branch 0) != rho(n1 branch 1) is:
  - D=-3, x-projection: 0 to degree 6.
  - D=-3, sheared projection: 0 to degree 6.
  - D=-6, x-projection: 0 to degree 6.
  - D=-6, sheared projection: 0 to degree 5.
  The quotient profiles are [1,3,5,9,7,28(,14)], i.e. Z x B_3.
  qcheck_D-3_c0.log also gives 0 to degree 7 for each single commutator [g1,h] and [g0,h].
- Rho census at 27e0^2=-1 (census.g). The filters are: both components ramified; (OB) at the triple point; (*) at the node; and the budget prefilter mu-1 >= s1+s2, s1+|supp cusp group|, |supp node group|. Counts [all, both ramified, after (OB), after (*), after budget]:
  - x-projection, mu<=8: [110, 70, 0, 0, 0] (census_bm_D-3_c0_N8.log).
  - sheared projection, mu<=6: [57, 36, 0, 0, 0] (census_bm_D-3_c3d7_N6.log).
  mu=9 and the sheared mu=7,8 runs exceed 120 s and were not run. F1-F3 are not needed: nothing survives (OB). The earlier index-4 witness (m -> 3-cycle) fails (OB) at n1.
- Census at 27e0^2=-2, x-projection, mu<=6 (census6.g): [52 all, 31 both ramified, 0 after the D_5 (OB) filter, 0] (census_D-6_c0_N6.log).
- Negative control: dropping (OB) leaves 70 (resp. 31) both-ramified actions, among them the non-central index-4 witness. So (OB) is the active hypothesis, not the group alone.
- An attempt to show the triple-point local group is all of G (locgen.g) ran out of cosets (more than 4 096 000), so it probably has infinite index. It is not used.

## 6. Dimension two, retired shortcuts, consumers
- Where the plane enters: (OB) is [TA] (source C^2: missing curves disjoint and unibranch). Lemma N is [TA] at a self-node. The relations come from plane ZvK.
  - 3D control (docs/control-normalization.md): no plane curve complement and no unibranch-curve statement, so the step that fails is s.1.
  - C*xC and RK are etale with Keller-type data but violate [TA], so (OB) fails there.
  - The fold cusp is not etale, so the "z in X gives a fixed point" line fails.
- Relation to retired shortcuts (route-ledger l.7601-7612).
  - This is not the node-support-only commutation shortcut for (L), nor the group-only support inequality. Neither enters.
  - The decisive input is a Keller local fact, (OB) at a point where a C1 branch meets C2 (a triple or D_5 point). It is combined with specific ZvK relations (node q, tangent v1) and with Lemma N at n1.
  - The generic line has no such point. That is why Thm M needed the global centrality, and why (L) (e0=0) needs Thm L's R_T plus the budget.
  - Registry grep: "27e0" and "D_5" have no hits; "triple point" hits l.107 and l.124-131 (other strata: nodal coprime unions and fixed-p universal groups). So there is no prior claim on these two points. Registry l.409 is N3 (U5 u U7) and does not cover them.
- Consumers (after review): FA/18 s.3 R7(i) "on b=-2/3 only 27e0^2=-1 ... and -2" closes, so the whole mixed line b=-2/3 is closed (Thm L at e0=0, Thm M off E\*, M\* at E\* - {0}). FA/18 s.4 item 22's open centrality question at 27e0^2=-2 is bypassed. The attack 5 item "at 27e0^2=-1,-2" is done.
- Transfer (next checkpoint, not claimed): (OB) plus "rho(m1) central" is a cheap test at every genuine Delta component where a new singular point joins a C1 branch to C2. Two examples are "C2 through n1" (b^3+b^2+4e0^2=0, again a triple point at n1) and "C1 through n2". Run bmloc.sage and qcheck2.g at one point per component, with the sibling task's pi_1 on Delta. Mutual tangency gives a tacnode, whose (OB) is also available.

sha256 (12): bmloc.sage b94d5c32fd0f, convcheck.sage 2855dc3322ad, census.g 57f745dd22ae, census6.g 4429a42c013d, handpres.g 457cd7bf89b7, qcheck.g 3109156d9752, qcheck2.g d0bb60dcfd23, pres.g b3182de5ffa5.
