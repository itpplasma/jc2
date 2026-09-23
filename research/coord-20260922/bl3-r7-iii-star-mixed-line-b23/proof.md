# Mixed line b=-2/3 of nodal III*: pi_1 = Z x B_3 with a central nodal meridian, so Lemma N at the node excludes it

MECHANISM (one line): on b=-2/3, e0!=0 the ramified pair is (nodal C1) u (cuspidal C2) with a shared III* place of contact 6. There pi_1(C^2-C1uC2) = Z x B_3 and the C1 meridian generates the central Z. The two branch meridians of C1 at its self-node n1 are therefore equal, and N3's Lemma N ((*) at n1, from [TA]) forces rho(C1 meridian)=1. The cusp group B_3 of C2 does not matter, and neither does Thm L's deck/budget step.

| Card | |
|---|---|
| CLAIM | **Theorem M (mixed line).** Take C1: y^2=x(x+1)^2 and C2: (y-e0)^2=(x+2/3)^3, the bb6 nodal-III* normal form at al=1, b=-2/3, c1=0. Let E* = {0, +-i/(3 sqrt3), +-i sqrt6/9}, i.e. e0=0 or 27e0^2 in {-1,-2}. (a) For e0 not in E*, pi_1(C^2-C1uC2) = <m1> x <a,c | aca=cac> = Z x B_3, where m1 is a C1 meridian and a, c are C2 meridians. (b) For e0 not in E*, no Keller map C^2->C^2, of any degree mu>=2, any excess and any Y, has ramified part exactly C1uC2 or an affine image of it. |
| STATUS | (a) EXACT-COMPUTATION-SCOPED. The braid monodromy is sirocco-certified by Sage zariski_vankampen; one engine is used, with two projections and three sample points. The extension to a stratum uses the generic-pattern device, whose discriminants are exact. (b) AUTHOR-PROOF (unreviewed), given (a) and N3's Lemma N (IPWS). Not promoted here. |
| BASE | 6f745727 (HEAD 6f7457273d3d). No git writes. Only this directory was written. |
| CELL | FA/08 R7(i) shared ends, feeding row 8c (a); FA/17 s.3 R7(i) "b=-2/3 with e0!=0 (mixed nodal/cuspidal)"; FA/17 s.4 R7 item 21 ("no mechanism yet for the mixed line"); FA/17 s.5 attack 3. |
| DEPENDS-ON | [LN] Lemma N from bl2-r7-nodal-iii-star-deck-lemma (N3, fresh Opus IPWS), which rests on [TA] Theorem A (IPWS): (*) at a transverse self-node. [S6] rho factors through pi_1(C^2-W) (IPWS). Affine Zariski-van Kampen for curves with constant leading y-coefficient (classical). bb6 III* normal form (IPWS). The generic-pattern constancy device, as used in N3 s.3 and Lemma LC. NOT used: Thm L's R_T, Lemma D, the budget (B_W), F1-F3, HS/AF. No rho enumeration was done, so filters F1-F3 do not apply. |
| CONTROLS | (L), i.e. e0=0: this Sage pipeline gives profile [1,3,5,11,7,36,14], identical to Thm L's hand P_L (plcheck.log), so the pipeline is validated on this family by an independent engine. The C1 meridian is NOT central there (prof.log gives an S_4 witness at index 4). The mechanism fails at s.2 line "m1 central", and Thm L's R_T route is genuinely needed on (L). It does not reproduce Thm L, it complements it. C x C* source: Theorem A fails, so the proof fails at s.3 line "(*) at n1 [TA]" (Lemma N). Danielewski A^2->Y_(l+1): the target is not C^2, so there is no plane ZvK and the proof fails at s.2 "(a)". Fold cusp W=(z^3+wz,w): the map is not etale and W is irreducible without a self-node, so Lemma N has no input (s.3 hypothesis line). Briancon: no mate, no rho. 3D control (docs/control-normalization.md): the branch locus is a surface with no plane complement group, so the proof fails at s.2. RK maps: [TA] fails, so it fails at s.3 "(*) at n1". |
| FIRST GAP | The genuine points 27e0^2=-1 and 27e0^2=-2, each a pair of conjugate points. At 27e0^2=-1, C2 passes through n1, so n1 becomes a triple point. pi_1 there has profile [1,3,5,10,7,32,14], which is not Z x B_3, and m1 is NOT central (witness at index 4), so Lemma N's hypothesis fails. At 27e0^2=-2 the cusp of C2 lies on C1. The profile equals that of Z x B_3 up to index 7 and no witness was found, but centrality is unproved: the GAP Tietze attempt timed out. |
| NON-CLAIMS | Not JC2. Nothing is claimed at the two genuine point pairs, on the rest of Delta, for k>=3 components, or for other singular partners. The profiles are evidence, not isomorphisms. The Sage braid words are certified, but only one engine was used on e0!=0. |

## 1. Local picture at (b,e0)=(-2/3,1) (local.sage -> local.log, exact)
- C1: y^2=x(x+1)^2 is nodal. Its node is n1=(-1,0) and its vertical tangent is v1=(0,0).
- C2: (y-1)^2=(x+2/3)^3 is cuspidal. Its only singular point is the cusp (-2/3,1), where C2 has a vertical tangent.
- The normal form's generic v2 and n2 have merged into the cusp, since c1=1+3b/2=0.
- f1-f2 = 2e0 y - e0^2 + x/3 + 8/27 is linear, so the x^3 and x^2 terms cancel. Hence C1 n C2 consists of 3 affine points on this line, the roots of the cubic M(x) = Res_y, with lc -4e0^2. They are transverse and distinct from n1, v1 and the cusp, because disc_x of the bad polynomial is nonzero (below).
- Contact at infinity: both curves have a flex at [0:1:0] with tangent z=0, and the shared place has I_inf = 9-3 = 6. At e0=0 one mutual point escapes to infinity (lc M = -4e0^2) and I_inf = 7. This is stratum (L), where C2 = y^2=(x+2/3)^3 and C1 = D_(2/3) after x -> x-2/3.
- Bad x for the x-projection: {0, -1, -2/3} u roots(M), 6 simple points. disc_x of the squarefree bad polynomial = const * e0^2 (27e0^2-8)^4 (27e0^2+1)^6 (27e0^2+2)^7.
- Meaning of the exceptional set E_x:
  - 27e0^2=8: C2 passes through v1, transversally. This is a projection artefact.
  - 27e0^2=-1: C2 passes through n1.
  - 27e0^2=-2: the cusp lies on C1. This is also where Delta's factors b^3+2b^2+b-e0^2, b^3+2b^2+8e0^2 and the tangency factor meet the line.
  - The whole line lies in Delta through the factor (3b+2), because C2 changes type there.

## 2. Certified presentation (zvk.sage; logs zvk_e*_eps*.log; GAP prof.g -> prof.log)
Sage fundamental_group_arrangement([f1,f2], projective=False) with sirocco braid monodromy gives:
- (e0,eps)=(1,0), the x-projection: G = <x0,x1,x2 | [x1,x0], [x2,x0], x2x1x2=x1x2x1>, meridians {C1: x0, C2: x1,x2}.
- (1,3/7), coordinates X=x+(3/7)y, Y=y, a genuine linear change and not a y-shear: <x0,x1,x2 | [x0,x1^-1], [x2^-1,x1], x2x0x2=x0x2x0>, with C1: x1.
- (-5/2,0), (-5/2,2/9) and (1/3,0) give the same shape. In every case the C1 meridian commutes with both generators, and the other two satisfy the braid relation.
So G = Z x B_3 literally from the relators, with m1 central. The C1/C2 labels are forced independently: killing the C1 meridian must give pi_1(C^2 - cusp cubic) = B_3, and killing the C2 meridians must give pi_1(C^2 - nodal cubic) = Z.
GAP low-index profiles to index 7:
- Z x B_3: [1,3,5,9,7,28,14].
- e0=1 in both projections: [1,3,5,9,7,28,14].
- e0=0: [1,3,5,11,7,36,14], which equals Thm L's P_L profile.
Stratum extension (generic-pattern device):
- The curves are monic in y. On C \ E_x the bad set has constant pattern: the lc is nonzero, the squarefree discriminant is nonzero, and the multiplicities x^1 (x+1)^2 (3x+2)^3 M^2 are constant. So the complement family is locally trivial with C1 labelled globally.
- C \ E_x is connected. Hence (a) holds on C \ E_x from the sample e0=1.
- Sheared projection eps=3/7 (sheardisc.sage -> sheardisc_3d7.log): the factors of disc_x in e0 are listed there, with lc proportional to e0^3.
  - 27e0^2-8 divides none of them, so +-sqrt(8/27) lies in the connected sheared-generic region C \ E_{3/7}.
  - That region contains e0=1, where all factor values are nonzero and the sheared ZvK gives Z x B_3.
  - So (a) extends to 27e0^2=8. The remaining exceptional set is E*.

## 3. Proof of (b)
1. Suppose F is Keller with ramified part exactly W=C1uC2 and e0 not in E*. The point n1=(-1,0) is a transverse self-node of C1, and C2 does not pass through it (27e0^2 != -1). So n1 is a transverse self-node of W.
2. Let g0 and g1 be the branch meridians of C1 at n1, taken along one path. Both are meridians of the irreducible curve C1, so both are conjugate to m1. Since m1 is central by (a), g0 = g1 = m1.
3. Lemma N ((*) at n1, from [TA]) gives supp rho(g0) n supp rho(g1) = empty. So rho(m1) = 1, and C1 is unramified, which contradicts the hypothesis on the ramified part.
4. This holds at every mu, excess and Y. Affine images follow because the Keller property and pi_1 are affine invariants.
This is the same kill as registry l.187 (R/excess-one-mu8, a cusp u nodal cubic at DISTINCT kappa, Z x B_3 with a central nodal meridian). Here it is transported to the equal-kappa III* place (I_inf=6), where Oka-Sakamoto does not apply, and it is closed by Lemma N at every mu rather than by the mu=8 budget.

## 4. Where dimension two enters, and consumers
- Dimension two enters through [TA], which applies because the source is C^2. [TA] gives (*) at the self-node. Plane ZvK then gives the product structure.
- The 3D control has no plane complement group. C x C* and RK break [TA].
- The argument is not dimension-free: it needs a transverse self-node plus (*).
- Retires (after review): FA/17 s.4 item 21 "no mechanism for the mixed line b=-2/3", except for the 4 points in E* \ {0}. e0=0 is Thm L.
- Next steps:
  - (i) Prove or refute m1 central at 27e0^2=-2: Tietze by hand, or a second engine. The profile agrees with Z x B_3.
  - (ii) At 27e0^2=-1, n1 is an ordinary triple point. The [TA] orbit argument still puts at most one nontrivial branch meridian on each local orbit, but m1 is not central there, so the local pair must be read off the braid words (zvk_nf_D-3.log).
- Registry grep ("Z x B_3", "central meridian", "(CM)", "mixed"): l.144, l.151 and l.187 are analogues in other strata. There is no prior claim on the b=-2/3 III* line.
sha256 (12): local.sage c49ada917c2c, zvk.sage d91edf6a9db2, zvk_nf.sage 5a51dfb79f44, sheardisc.sage 706b791d327f, prof.g 87f41d4f4e9b, prof_nf.g 07035bd66593, tz6.g e077e68e0f05 (timed out, no log).
