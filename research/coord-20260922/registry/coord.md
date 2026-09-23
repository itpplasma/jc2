# Results registry shard: research/coord-20260922/

Mined 2026-09-23. One line per distinct result. Format:
`ID | claim (<=30 words, hypotheses) | objects | mechanism tags | status | path`
Status: IPWS=INDEPENDENT-PASS-WITH-SCOPE, AP=AUTHOR-PROOF, COND=CONDITIONAL,
ECS=EXACT-COMPUTATION-SCOPED, QC=QUOTED-CHECKED, REF=REFUTED, OPEN.

## a1-fixed-degree

coord:a1.R | Coupled recursion round oversized A1 root has NO all-order degree bound; retained-pole control solves it exactly, pole order 2 at disconnected fibre P=0, vacuous for actual Keller pairs | A1 root, recursion | budgetB other | AP, ECS(28/28+11/11 oracle) | research/coord-20260922/a1-fixed-degree/README.md
coord:a1.terminal | A1 single-output recursion parked as terminal formulation; not a route to JC2 | A1 | other | AP | research/coord-20260922/a1-fixed-degree/README.md
coord:a1.review | Fresh oracle reproduces T1 genus-0/invariance/alpha_p=2/5 claims independently | A1 | ECS | IPWS | research/coord-20260922/a1-fixed-degree/review-sonnet/review.md

## briancon-drop-site

coord:briancon.deg | Briancon control u (deg10, leading form x^6y^4) meets line at infinity in 2 fixed points (mult 4,6) for every fibre c; exact CAS on one fixed polynomial, NOT a JC2 exclusion | Briancon germ, control | other | ECS | research/coord-20260922/briancon-drop-site/README.md

## budget-refinement

coord:budget.refine | Refinement of identity (B): mu-1=sum m_i*nu_i+sum eps_p via degree nu_i of Z_i->normalization of its full image; eps_p>=0; RH gives sum(rho_p-1)=nu_i-1; gap: nu_i (deg on full image) generally != zeta_i (deg of u alone, used in (D)) | genus-drop-attack Thm A,B | budgetB other | AP (no review) | research/coord-20260922/budget-refinement/proof.md

## coordinate-squeeze

coord:squeeze.T | Theorem T: per-target-coordinate tightness identity sum rank(T_c-I)=2g_h+(n_h+s-1)-sum(kappa_c-1) (T3); invariant-cycle bound equiv to sum(kappa_c-1)<=n_h+s-1 (T4); direction-dependent terms cancel identically -> no line-pencil Euler/RH/invariant-cycle count can squeeze any target direction | any target Keller map, missing curves Z_i | budgetB C2-C4 other | AP, COND(CHAU07-LINECOMP QC) | research/coord-20260922/coordinate-squeeze/proof.md
coord:squeeze.rev | Independent review confirms Thm T/Lemma1/Cor N under same CHAU07-LINECOMP dependency, 2 exposition gaps noted, no verdict change | squeeze | other | IPWS | research/coord-20260922/coordinate-squeeze/review-sonnet/review.md

## degree-realizability

coord:degree.zhang | Refined Zhang-type bound mu<m+n on Keller degree from curvette-chart thinness at infinity (Thm1,2); does NOT contradict (star)/(RH-star): a data tuple satisfying all identities/inequalities exists (script part C) | Keller pair, valuation at infinity | pencil other | AP, ECS | research/coord-20260922/degree-realizability/proof.md
coord:degree.rev | Independent review reconstructs Lemma1/Thm1(i); Thm1(ii) depends on Theorem A of drop-sites-target (itself IPWS) | degree-realizability | other | IPWS | research/coord-20260922/degree-realizability/review-sonnet/review.md

## drop-sites-target

coord:drop.thm1 | Exact criterion: Euler jump at c = 2*sum delta(Chat_c,x) for x in Sigma_0 (singular/critical X-points, drop in every direction) or tangency of L_c with pi(Z_i) branch (m_i>=2) | missing curves Z_i, Kaliman fibres | drop-site tube T1T2T3 | AP, ECS(237 checks) | research/coord-20260922/drop-sites-target/proof.md
coord:drop.thm2-4 | Thm2 local drop/lambda formulas (AP,ECS 38 germs); Thm3 tangency sites forced generic direction (AP); Thm4 global identities (star)/(RH-star) (AP, given (B),(RH), ECS 6 controls) | missing curves | drop-site budgetB | AP | research/coord-20260922/drop-sites-target/proof.md
coord:drop.excl | Excluding tangency drop-sites is REFUTED as a route: they exist in every generic direction of every noninvertible Keller map, so exclusion is equivalent to JC2 itself, still OPEN | tangency sites | drop-site | REF(as-exclusion-target)/OPEN(JC2) | research/coord-20260922/drop-sites-target/proof.md
coord:drop.rev | Independent review: 237/237 checks pass, "excluding tangency = JC2" confirmed non-circular, no error found | drop-sites | drop-site | IPWS | research/coord-20260922/drop-sites-target/review-sonnet/review.md

## edge-scan-graph-duals

coord:edge.b4 | B_4 edge-cover 1-3 regression reproduced exactly (sum Delta=d, chi(X\Z)-1=0); no survivor | B_4 graph duals | B4 tube other | ECS | research/coord-20260922/edge-scan-graph-duals/proof.md
coord:edge.35 | (3,5) cusp+A_4+node extension: 13 transitive low-index(<=8) actions found but meridian-to-point labeling missing (3 generators globally conjugate, identical cycle type) -> Delta_z/chi(X\Z) not computable; blocked, not reached | (3,5) curve, A_4/node/cusp | NN B4 | OPEN (not reached) | research/coord-20260922/edge-scan-graph-duals/proof.md,README.md

## excess-cost

coord:excost.L | Theorem L: local dichotomy rho_x(G_p) abelian <=> d_x=m_i <=> C_x smooth; nonabelian cost d_x-m_i=m_i(r_x-1)+eps_x>=1, equality iff r_x=eps_x=1 (2-transitive of degree m_i+1) | missing curve germs, S_F branches | budgetB other | AP, ECS(12 germs+3 perm models) | research/coord-20260922/excess-cost/proof.md
coord:excost.global | G0-G4: E=0<=>all S_F branches smooth; block theorem (O(S_F) abelian => N_bad transitive); E=1 structure (m=2=>G=S_mu); graph-dual local group bounds | S_F, N_bad | budgetB other | AP | research/coord-20260922/excess-cost/proof.md
coord:excost.calib | Calibration: fold-cusp W=(z^3+wz,w) has E_loc=1, O(S)=Z abelian, transitive rho=S_3, fails ONLY budget (B) via chi(C x C^*)=0 -> no local/group-theory argument alone excludes E>=1; budget (B) or source extension needed | fold cusp W | budgetB other | ECS(calibration) | research/coord-20260922/excess-cost/proof.md
coord:excost.refuted | Task's "eps-currency" (nonabelian => sum(d_x-m_i r_x)>=1) is REFUTED: trefoil->A_4 on 6 pts has meridian 3^2 (r=2,eps=0); correct currency is d_x-m_i | trefoil->A_4 | other | REF | research/coord-20260922/excess-cost/proof.md

## excess-one

coord:exc1.S | Theorem S (E=1, no NN): nu_i=1 all i; phi_i immersion except at bad pt x0; k_{j0}=1; every non-branch component Gamma_j has self-crossing so M'_j<=mu/2 (AMS+CHAU07-LINECOMP, no Chau no-A^1 import needed); rho factors through pi_1(C^2\W) | E=1 missing curves | AMS CHAU07 pencil | AP | research/coord-20260922/excess-one/proof.md
coord:exc1.X1 | Theorem X1: E=1 impossible when W=Gamma_{j0} (unibranch) and m>mu/2; irreducible S_F with E=1 forces m=2, mu=4 | irreducible S_F, E=1 | budgetB Lin-Zaidenberg | AP | research/coord-20260922/excess-one/proof.md
coord:exc1.I | Claim I: with E=1, (star)/(RH-star)/Sigma/chi(F^-1 S_F) all reduce to (B)+RH of cover; no integer contradiction; exclusion needs complement-group input (Lin-Zaidenberg, Nori, T1-T3), not counting | E=1 | budgetB T1T2T3 | AP(negative) | research/coord-20260922/excess-one/proof.md
coord:exc1.search | Irreducible mu=4 E=1 candidates (36 generic (3,7), 32 generic (4,5), the (3,4) curve, the A_8-cusp (3,7) curve): NO admissible rho exists, every complement group is Z; no survivor, no counterexample | mu=4 curves (3,7)/(4,5)/(3,4)/A_8 | ECS other | ECS | research/coord-20260922/excess-one/proof.md

## excess-one-mu8

coord:exc1mu8.K | Theorem K: E=1,mu=8, cusp(2,3)+nodal(2,3)cubic sharing infinity place, pi_1=Z x B_3 (central meridian on nodal component): NO admissible rho exists for any position, generic or degenerate (Lemma D transfers via branch-flattened group); central meridian with fixed sheet in transitive group is impossible (Lemma C) | cusp+node (2,3) pair, mu=8 | ZvK Oka-Sakamoto other | AP, ECS(GAP low-index [1,3,5,9,7,28], search.py 30 homs 0 transitive) | research/coord-20260922/excess-one-mu8/proof.md

## f-mixed-search

coord:fmix.bounded | Bounded search: 72/72 candidate (A,B) submersion templates (2 families, bidegree<=x^3/w^3) for nonconstant-B REJECT via critical-ideal Groebner (GB=(1) test); cross-checked 2 cases independently (sympy); F=w positive control confirms method; NOT exhaustive, not a nonexistence proof | submersion search, S=z^2-1-4x^2w | other | ECS (bounded hedge, no claim of completeness) | research/coord-20260922/f-mixed-search/README.md

## genus-drop-attack

coord:gda.A | Theorem A: Z=X\C^2 is disjoint union of unibranch curves Z_i, each with A^1 normalization; X is a rational homology manifold, holds UNCONDITIONALLY for any open embedding C^2 in normal affine surface (strengthens C_20260921_MISSING_BRANCH_SEPARATION, removes its H_1(boundary)=0 hypothesis) | missing curves Z_i, X normalizer | tube other | AP | research/coord-20260922/genus-drop-attack/proof.md
coord:gda.B | Identity (B): mu-1=sum_i m_i+sum_{x in Z}(d_x-m_i); all terms nonneg so mu>=1+sum m_i | Z_i, ramification m_i | budgetB | AP | research/coord-20260922/genus-drop-attack/proof.md
coord:gda.C | Theorem C: degree of v on u^{-1}(c) is mu for every c (uniform at infinity), poles/orders independent of c | Kaliman fibres | pencil | COND(CHAU04-T1/CHAU07-LINECOMP QC) | research/coord-20260922/genus-drop-attack/proof.md
coord:gda.D | Theorem D: exact local genus-drop formula 2(g-g_c)=sum_p G_p, G_p=r_p-d_p+e_p(m_i-1)>=0; Corollary D3: "no genus drop at finite c" is EQUIVALENT to invertibility, so this direction is JC2 itself, not a reduction | missing points p | budgetB | AP, OPEN(assigned goal = JC2) | research/coord-20260922/genus-drop-attack/proof.md
coord:gda.E | Theorem E: no obstruction from local data alone — exact local data satisfying A-D can produce positive drop (calibration) | local data | ECS other | AP, ECS | research/coord-20260922/genus-drop-attack/proof.md
coord:gda.revAE | Independent reviews: main review (Thms B-E) IPWS, first gap (no global inequality) confirmed real; separate Theorem A review IPWS, strictly strengthens C_20260921_MISSING_BRANCH_SEPARATION, one fixable scope gap on irreducibility/density of C^2 in X | genus-drop-attack | tube | IPWS | research/coord-20260922/genus-drop-attack/review-sonnet/review.md, review-theoremA-sonnet/review.md

## genus-drop-controls

coord:gdc.table | Calibration table of 6 pencils: Broughton x+x^2y (no drop, infinity only); x^3y^2-2x^2y+2x (no drop); y^2-x^3 on y!=0 (drop 1->0 via FINITE cusp); y^2-x^3-x (drop 1->0 via FINITE node, no puncture/reducibility change); (8,12) control not a C^2 map; Pinchuk component skipped | calibration pencils | control other | ECS | research/coord-20260922/genus-drop-controls/README.md

## global-inequality

coord:gi.corner | Lemma 2.1-2.2: corner lemma (one point over (inf,inf), sections at infinity, boundary=bouquet of spheres); orthogonal splitting, H_2(X;Q) neg. definite, link at infinity a QHS | Kaliman-direction X | tube other | AP, COND(CHAU07-LINECOMP QC) | research/coord-20260922/global-inequality/proof.md
coord:gi.collapse | Theorem 3.1: EVERY Hurwitz/adjunction/Hodge/Euler/Noether relation in every linear direction collapses to local data or (B); Cor 3.2: at least 2 finite genus-drop fibres | Kaliman pair | budgetB pencil BMY | AP | research/coord-20260922/global-inequality/proof.md
coord:gi.slope | Prop 4.1 slope bound (S) COND on Xiao's slope inequality (not read); Prop 4.2 local monodromy excess bound (E) and monodromy form (B*) AP | excess E | budgetB other | AP/COND | research/coord-20260922/global-inequality/proof.md
coord:gi.priority | Priority note (QC by author from PDF): identity (B) IS Orevkov's Lemma 4.2 (1986); "mu>=1+sum m_i" is his Cor 4.3; Orevkov 1990 states his own local-infinity example "not extendible to a counterexample", immediate consequence of Lemma 4.2 | literature | Orevkov | QC | research/coord-20260922/global-inequality/proof.md
coord:gi.rev | Independent review confirms negative collapse claim (every relation local or reduces to (B)) | global-inequality | budgetB | IPWS | research/coord-20260922/global-inequality/review-sonnet/review.md

## gluing-two-branch

coord:g2b.sigma | Theorem Sigma: for irreducible S_F, sum_z Delta_z = d-1 (d=mu-M) over finite singular points, via Riemann-Hurwitz on Abar~->Gtilde; rewritten form of (B) | irreducible S_F | tube C2-C4 | AP | research/coord-20260922/gluing-two-branch/proof.md
coord:g2b.edge | EDGE: if M=mu/2 every multibranch point is a b=2 edge point, unibranch singular points carry total defect mu/2-1>=1; edge EXCLUDED when S_F has no cusp with nonabelian local monodromy | edge configuration M=mu/2 | EB other | AP | research/coord-20260922/gluing-two-branch/proof.md
coord:g2b.lm | LM: at an edge point the two local meridians have complementary supports | edge point | EB | AP | research/coord-20260922/gluing-two-branch/proof.md
coord:g2b.cusp | CUSP: Lin-Zaidenberg Thm A now QC (PDF p.1); edge exclusion for cusp case unconditional up to its own review | edge+cusp | Lin-Zaidenberg | AP+QC | research/coord-20260922/gluing-two-branch/proof.md
coord:g2b.b4 | (3,4) curve (node+2 cusps, pi_1=B_4): only edge actions index<=13 are covers 1-3 (mu=4,8,12), each has sum Delta=d (chi(X\Z)=0); no survivor | B_4 curve | B4 EB | ECS | research/coord-20260922/gluing-two-branch/proof.md

## iterates

coord:iter.dict | Iteration dictionary (I1)-(I4): missing data of F^n grow at most mu^n (or linearly for s_n); every degree-growth comparison reduces to known mu<=lambda; NO contradiction found | Keller iterates F^n | budgetB other | AP (given IPWS deps) | research/coord-20260922/iterates/proof.md
coord:iter.gap | First gap: needs a LOWER bound linear in mu^n on sum_k deg F^k(S_F) (or missing-place count n_n) to make (G1)_n tight | Keller iterates | budgetB | OPEN | research/coord-20260922/iterates/proof.md

## marked-torus-branch

coord:mtb.T1T2 | (T1) degree-m cover of S^3 branched along T(p,q) (p,q coprime prime powers) with meridian one m-cycle and H_1 gen by lifted knot has cyclic monodromy, gcd(m,pq)=1; (T2) zero excess impossible for positive-braid S_F with smooth/prime-power-torus finite singular branches, independent of Orevkov Lemma 5.2 | torus branch T(p,q) | zero-excess Orevkov budgetB | AP (external derivation, transcribed, not reviewed) | research/coord-20260922/marked-torus-branch/proof.md
coord:mtb.L5 | (L5) (3,5) curve mu=6 meridian 3 1^3 EXCLUDED | (3,5) curve | budgetB | AP | research/coord-20260922/marked-torus-branch/proof.md
coord:mtb.FC | (FC) control: fold-cusp germ has excess 1 and nonabelian S_3 local monodromy on a smooth germ; shows no local excess-cost bound above 1 exists, universal step must be GLOBAL obstruction | fold-cusp | budgetB | AP (control) | research/coord-20260922/marked-torus-branch/proof.md

## mu12-nodal-cubics

coord:mu12.dead | Last open (2,3) h=3 mu=12 union-Theorem-S survivor DIES at every position: every admissible rho has abelian image (nodal case, G=Z^3 or Z^3-generic) or central meridian (cusp variant G=Z^2 x B_3); no counterexample | 3 nodal (2,3) cubics, mu=12 | ZvK Oka-Sakamoto tube T1T2T3 | AP+ECS (GAP low-index [1,7,13,35,31], 2 independent projections+generic triple) | research/coord-20260922/mu12-nodal-cubics/proof.md

## no-slack-genus-drop

coord:nsgd.AB | Theorem A: compact H^1 local system Lbar has H^0=0, no nonzero sub-local-system with trivial local monodromy at every finite missing point (elementary, Deligne not needed); Theorem B: dim Lbar^{T_c}=2G_c+b_1(Gamma_c), G_c+b_1<=g, T_c=I iff G_c=g | Kaliman pair (u,v), compact fibres | genus-drop other | AP, ECS(control) | research/coord-20260922/no-slack-genus-drop/proof.md
coord:nsgd.equiv | N_+ finite over C[u] <=> T_c\|V=I all finite c <=> V=0 (Cor C,D), using only elementary direction, not Dimca-Saito; noninvertible Kaliman direction (g>=2) has sum(g-g_c)>=g so T_c\|V!=I at some genus-drop c: producer has NO SLACK, proving it IS the terminal contradiction | Kaliman positive orbit | genus-drop | AP | research/coord-20260922/no-slack-genus-drop/proof.md
coord:nsgd.rev | Independent review confirms Theorem A/B, Cor C/D, Section 5 control, on the actual carrier (reselected plane Kaliman pair, not abstract surrogate) | no-slack-genus-drop | genus-drop | IPWS | research/coord-20260922/no-slack-genus-drop/review-sonnet/review.md

## pi1-covering

coord:pi1c.thm0 | Theorem 0: quasi-homogeneous branch curves admit NO topological realization (failure object cannot exist), for ALL mu, using only quasi-homogeneity | conical/quasi-homog branch curves | conn Keller-Euler | AP, IPWS(review) | research/coord-20260922/pi1-covering/proof.md
coord:pi1c.thm3 | Theorem 3: mu=2 and mu=3 closed in normalizer language, COND on Lin-Zaidenberg (as quoted) or Chau 2003 Cor.3 | mu=2,3 | Lin-Zaidenberg | COND, IPWS(review) | research/coord-20260922/pi1-covering/proof.md
coord:pi1c.thm4 | Theorem 4: full end Sigma is a rational homology sphere, negative definite core; Cor 4.2 torus-knot ends (planar base, no framing hypothesis) | end at infinity Sigma | ZvK other | AP, IPWS(review) | research/coord-20260922/pi1-covering/proof.md
coord:pi1c.equiv | Covering formulation (transitive rho + Keller meridian types + simply connected filling, S^3 at infinity) is EQUIVALENT to JC2 itself (repo's existing terminal formulation, torsion note 11/19); T2 controls (C*xC) violate Theorem 2's conclusion exactly at chi(C^2)=1 line | pi_1 covering formulation | Keller-Euler | AP (equivalence, not reduction) | research/coord-20260922/pi1-covering/proof.md
coord:pi1c.rev | Independent review: checkpoint-0 ECS confirmed (extends cusp to mu<=11); Thm0/3/4/5 all IPWS-scope; Thm3's Abhyankar-Moh route has a real gap (use Chau/Lin-Zaidenberg instead) | pi1-covering | Keller-Euler | IPWS | research/coord-20260922/pi1-covering/review-opus/review.md

## pi1-lattice

coord:pi1lat.thm6 | Theorem 6 (configuration duality): x->((x.E_j),(x.D_i)) is iso H_2(X~_core)->Z^{#Exc+s}; Cor 6.1 H_1(Sigma) generated by lifted knots K_i; Cor 6.2 sum H_1(L_x) cyclic per Z_i; Cor 6.3 (s=1) exact lattice pairing formula mod 1 | X~_core, Sigma end | ZvK other | AP, IPWS(review) | research/coord-20260922/pi1-lattice/proof.md
coord:pi1lat.U | Lemma U: pairwise-commuting meridian normal closures + one transverse mutual node => one of two components is inactive; corollary COND on C/87 Sec 2 (not reviewed) | union components | union | AP, IPWS(review) | research/coord-20260922/pi1-lattice/proof.md
coord:pi1lat.survive | B_4, all 118 index<=13 covers + Burau-342 cover: 0 pass exact chi together with 6.1; 0 pass chi with node separation | B_4 covers | B4 ZvK | ECS | research/coord-20260922/pi1-lattice/proof.md
coord:pi1lat.rev | Review: Thm6+6.1,6.2 IPWS; Cor6.3/Thm7(s=1) IPWS w/ 2 misprints; Lemma U IPWS (corollary COND, unreviewed C/87); computation ECS confirmed (Burau-342 not rerun); Thm7's general-end orientation sentence unproved+FALSE for general ends but not load-bearing, should be deleted | pi1-lattice | ZvK | IPWS | research/coord-20260922/pi1-lattice/review-opus/review.md

## r1-edge-polynomial

coord:r1ep.census | Conductor identity sum 2delta_z=(p-1)(q-1) (2 derivations, AP); full singularity census for p=3 curves via sigma-polynomial dictionary; edge combinatorics: 3 classes for (3,4), 9 for (3,5) | (3,4)/(3,5) polynomial curves | EB other | AP+ECS | research/coord-20260922/r1-edge-polynomial/proof.md
coord:r1ep.34excl | (3,4) edge EXCLUDED for every polynomial curve, all mu<=12 (covers T123/09's mu in {4,6,12}) | (3,4) curves | EB budgetB | AP+ECS, COND(T123/09 mu list) | research/coord-20260922/r1-edge-polynomial/proof.md
coord:r1ep.35partial | (3,5): 4 of 9 edge classes excluded for all mu (pi_1=Z); L8,L9 excluded at mu=6,10; L4,L7 excluded at mu=6; ONE candidate remains: L5 (A4+A2+A1), mu=6, image A_6, meridian 3-cycle, needs local Sigma test | (3,5) curves, L5 candidate | EB budgetB | ECS (partial exclusion) | research/coord-20260922/r1-edge-polynomial/proof.md

## r1-r4-tube-chain-n3

coord:tube3.thmA | Theorem A (Gen_3): for C=(t^3-3t,q(t)) with ordinary-node-only multibranch points, type (k+,k-) in listed model set T (13 pairs), some tube-connector gives H_0=F_3=pi_1 generated; with C/284 Thm4.1 such C is NOT S_F of a Keller map (mu>1), any mu | degree-3 coord curves, cusp types A_2k | tube C2-C4 other | AP, ECS(exact Q census); reviewed IPWS-SCOPED | research/coord-20260922/r1-r4-tube-chain-n3/proof.md
coord:tube3.rev | Review: PASSES on Zariski-open stratum U_{s,tau} (all 13 types); FAILS AS STATED on full class when k+=0 or k-=0 (ordinary node can pass through smooth vertical tangency; explicit counterexample q=3t^4-17/3t^3+3t^2-t, type (1,0)); scoped theorem adds side condition q(1)!=q(-2), q(-1)!=q(2), holds automatically for k+,k->=1 | tube-chain-n3 | tube C2-C4 | IPWS-scope (scoped repair) | research/coord-20260922/r1-r4-tube-chain-n3/review-opus/review.md

## r1-r4-weighted-product

coord:rkp.claimR | Claim R (AP): for k=2, any coprime (r,s), (P_w) for (Gamma_1,Gamma_2) follows from ONE cone-pair model K_1 u K_2'; pi_1(C^2\union) = M/<<N_1,N_2>>, M=pi_1(cone pair) | (r,s) coprime pairs, k=2 unions | union tube other | AP, IPWS(review) | research/coord-20260922/r1-r4-weighted-product/proof.md
coord:rkp.claimM | Claim M (ECS): M(2,3)=T23xT23 exact, M(2,5)=T25xT25 exact; M(3,4) cross commutators exact but remaining relators fingerprint-only (not fully word-checked) | (2,3),(2,5),(3,4) cone pairs | ZvK other | ECS, IPWS(review, (2,3)/(2,5) only) | research/coord-20260922/r1-r4-weighted-product/proof.md
coord:rkp.cor | Corollary: (P_w) holds for k=2, (r,s)=(2,3) or (2,5), distinct kappa, transverse mutual points; (3,4) and general (r,s) COND on unproven M(r,s)=LxL | products | union | AP+ECS / COND | research/coord-20260922/r1-r4-weighted-product/proof.md
coord:rkp.oracle | 4 new unions with exact census+ZvK+GAP confirm product groups: A_4+nodal(2,5) twice T25xZ; A_4+A_4(2,5) T25xT25; B4+nodal(3,4) B_4xZ | new union curves | union ZvK | ECS | research/coord-20260922/r1-r4-weighted-product/proof.md

## r1-rk-controls-t123

coord:rkctrl.g1 | RK map G1 = ((4x^4+y^2)^2/(16x^4), xy/(4x^4+y^2)) on Omega=C^2\{x(y^2+4x^4)=0}: exact S_G, rho_G=D_4, X_G1 smooth, chi(X_G1)=1; Theorem A FAILS ((A2),(A3)); identity (B) FAILS (3!=6); T1,T2 fail for all 3 retained sets | RK factory control | RK budgetB tube | ECS+AP (calibration control, not JC2 result) | research/coord-20260922/r1-rk-controls-t123/proof.md
coord:rkctrl.lemR | Lemma R: T1 fails for every RK map at every R inside Omega | RK maps | RK | AP | research/coord-20260922/r1-rk-controls-t123/proof.md

## r2-brieskorn-screen

coord:brk.lemK | Lemma K*: at unibranch pt z, if (B)-excess < #{Z-points x over z with t_x=1}, some x has d_x=m: m-fold branched cover, transitive, meridian one m-cycle. TASK CORRECTION: cyclic only for m<=3; for m>=4 non-cyclic actions exist (e.g. A_2 m=4: S_4, H_1=Z/8). Correct requirement: BAD(m,f) must quantify over ALL actions | unibranch points, Z-covers | budgetB other | AP, ECS(66/66 H_1 table); reviewed IPWS-scope (wording fix) | research/coord-20260922/r2-brieskorn-screen/proof.md
coord:brk.forcing | Brieskorn forcing: if supp(a_j)>mu/2 then Gamma_j unibranch everywhere, by Lin-Zaidenberg = phi(y^r=x^s), identification (p,q)=(r,s) via pi_1 at infinity; extends Lemma C to ALL coprime (r,s) | Gamma_j components | Lin-Zaidenberg budgetB | AP, IPWS(review) | research/coord-20260922/r2-brieskorn-screen/proof.md
coord:brk.screen | Screen on split N=1 end constellations ((2,3)mu<=12h<=3, (3,4)mu<=10h<=3, (2,5)mu<=10h=2, (3,5)mu<=9h=2): 63 cycle-type data, 12 KILLED, 51 SURVIVE (review settles all 7 PASS? entries: still 12/51) | end constellations | budgetB other | ECS, IPWS(review, complete: 12 killed 51 survive) | research/coord-20260922/r2-brieskorn-screen/proof.md, review-opus/review.md

## r2-l5-edge-sigma

coord:l5sig.excl | L5 (t^3-3t,t^5-5/2t^4+5t^2-5t), A4+A2+A1, mu=6: UNIQUE edge-type rho found (image A_6); Sigma test: sum Delta_z=3 != d-1=2, FAILS Sigma by exactly one -> L5 mu=6 EXCLUDED (stronger per review: excludes EVERY degree-6 Keller datum with this S_F, not just edge-type) | L5 curve, mu=6 | EB budgetB ZvK | ECS, IPWS(review, stronger form) | research/coord-20260922/r2-l5-edge-sigma/proof.md, review-opus/review.md

## r2-r5-cone-pair-product

coord:conepp.thm1 | Theorem 1: M=pi_1(C^2\{cone pair}) = L x L for EVERY coprime (r,s), c in C\{0,1} (L=T(r,s) knot group), fill maps = projections | cone pairs, all coprime (r,s) | union ZvK other | AP, IPWS(review) | research/coord-20260922/r2-r5-cone-pair-product/proof.md
coord:conepp.thm2 | Theorem 2: k cones (generic stratum G_k, distinct kappa/positions, no triple points) give M_k=L^k; with Claim R (k=2) this gives (P_w) for every transverse distinct-kappa type-(r,s) pair | k-cone configurations | union | AP, IPWS(review, one quoted equisingular-triviality input) | research/coord-20260922/r2-r5-cone-pair-product/proof.md

## r2-r5-pencil-generation

coord:penc.lemP | Lemma P: for one-place irreducible f, G=pi_1(C^2\C) = (Pi x|_h0 <m>)/<<v_1..v_k>>, generated by m, tube-whiskered K_p, and sum(r_p-1) cycle loops; thimble count = sum(r_p-1) exactly = rank H_1(C); (Gen_P) <=> l_{p,j} in H_ub at rho level | one-place plane curves | tube other | AP(unconditional generation part), COND(Abhyankar-Moh+Ha-Le/Suzuki QUOTED-UNCHECKED for completeness/count) | research/coord-20260922/r2-r5-pencil-generation/proof.md
coord:penc.gen3fail | Stratum verdict: the Gen_3-failing curve q=3t^4-17/3t^3+3t^2-t (from tube-chain-n3 review counterexample) has G=Z, so it IS excluded via pi_1=Z; random (1,0)/(2,0) s=5 members also excluded; general s OPEN | tube-chain-n3 counterexample curve | tube ZvK | ECS | research/coord-20260922/r2-r5-pencil-generation/proof.md

## r2-r5-two-pair-immersed

coord:2pi.instance | One explicit certified-immersed two-Puiseux-pair polynomial curve ((M)-violating per r3-nn-scope) has pi_1 abelianization Z, no nonabelian transitive quotient of degree<=8; no E=0 counterexample survivor from this instance (scoped, not a full O(S)=Z proof) | 2-Puiseux-pair curve, E=0 | NN other | ECS (scoped: index<=8 scan only) | research/coord-20260922/r2-r5-two-pair-immersed/proof.md

## r2-union23-t1

coord:u23t1.generic | (i) (2,3) h=3 mu=12, generic all-nodal stratum W_0 (18 mutual+3 self nodes): pi_1=Z^3; no Keller rho on this stratum for ANY mu/meridians (fixed-sheet + abelian => trivial meridian contradiction) | 3 nodal (2,3) cubics | ZvK budgetB | ECS(4 groups cross-checked)+AP; IPWS(review) | research/coord-20260922/r2-union23-t1/proof.md
coord:u23t1.cusp | (ii) generic-cusp stratum W_c (Gamma_3 has A_2 cusp): pi_1=Z^2 x B_3, Gamma_1/Gamma_2 meridians CENTRAL; kill claimed via (E4) but review found (E4)'s first clause FAILED separately (unions/review-opus); reviewer REPAIR via rho factoring through pi_1(C^2\Gamma_3)=B_3, b_1 counting; repair is CONDITIONAL (reviewer-authored, needs fresh check) | (2,3) cusp union | ZvK budgetB | ECS+AP; CONDITIONAL(repair unreviewed) | research/coord-20260922/r2-union23-t1/proof.md, review-opus/review.md
coord:u23t1.gap | Nongeneric strata (mutual tangencies, triple points, mutual crossing through self-node, alone or with cusp) OPEN | (2,3) unions, degenerate strata | ZvK | OPEN | research/coord-20260922/r2-union23-t1/proof.md

## r3-nn-scope

coord:nnsc.n1 | (M) [NN Thm 5.2] holds automatically for every S_F component with a single Puiseux pair | single-Puiseux-pair components | NN | AP | research/coord-20260922/r3-nn-scope/proof.md
coord:nnsc.fail | (M) FAILS for a two-Puiseux-pair one-place curve with weights (2,3),(2,3): d_2=-1 < p1q2-1=5; NN Thm2's abelian conclusion NOT available for every polynomial S_F, only those satisfying (M) at every splice node; author's bridge to realizability was WRONG (NN allows the moduli space of realizing polynomial curves to be empty), reviewer supplies explicit repair curve x=t^6+2sqrt2 t^2, y=t^9+3sqrt2 t^5+3t (splice weights exactly (2,3),(2,3)) | 2-Puiseux-pair curve | NN Orevkov | ECS; IPWS(review, with repair) | research/coord-20260922/r3-nn-scope/proof.md, review-opus/review.md
coord:nnsc.posbraid | Positive-braid route also lost for this weight system (NN Prop 5.5 iff): d_n > p1q2..qn fails too, so Orevkov's unconditional route unavailable here either | 2-Puiseux-pair curve | Orevkov NN | IPWS(review) | research/coord-20260922/r3-nn-scope/review-opus/review.md

## r3-r6-retained-section-loops

coord:rsl.EN P | Lemma E (degrees): for retained component D of Sigma over irreducible Gamma, D~->A^1 etale degree e_D, chi(D~)=e_D-m_D<=1; summed = Theorem Sigma with no new global content. Lemma N: at ordinary node, escaping D-puncture has ramification=m_i of entering Z-curve. Proposition P: if C/284 sheet lies on D with e_D=1, D~=A^1 | source components over irreducible S_F | tube other | AP (unreviewed) | research/coord-20260922/r3-r6-retained-section-loops/proof.md
coord:rsl.decision | DECISION: (B)+RH+chi(A^2)=1 do NOT force e_D=1; a single retained component of degree d>=2 satisfies every identity, B_4 model cover has e_D=2. Task's proposed implication (both whiskers transport to same point crossing source node) is FALSE as stated | retained components | budgetB | AP (negative/exact arithmetic obstruction) | research/coord-20260922/r3-r6-retained-section-loops/proof.md

## r3-r6-union-reduction-k

coord:urk.Rk | Claim R_k (all k>=2): k polynomial curves of ONE coprime type (r,s), pairwise distinct kappa, all mutual points nodes (no triples): pi_1(C^2\union) = G_1 x..x G_k, meridians in own factor | k-curve same-type unions | union ZvK | AP, IPWS(review) | research/coord-20260922/r3-r6-union-reduction-k/proof.md
coord:urk.URT | URT: same holds for unions of several direction classes (single-type each); 1 direction class AP; >=2 classes CONDITIONAL on Oka-Sakamoto 1978 (QUOTED-UNCHECKED, review upgrades to QC but 2 points remain unchecked: reducible induction step, inclusion-induced iso for meridian factors) | multi-class unions | union Oka-Sakamoto | AP/COND, IPWS(review, 1-class only) | research/coord-20260922/r3-r6-union-reduction-k/proof.md
coord:urk.kcor | Keller corollary: for Keller S_F of same-type-union shape, exactly one component is ramified, rho factors through pi_1(C^2\Gamma_w); this is a REDUCTION not a kill, moves configs into "one ramified + unramified companions" sector, excludes nothing alone | Keller S_F unions | union budgetB | AP, IPWS(review) | research/coord-20260922/r3-r6-union-reduction-k/proof.md

## r3-rk-singular-control

coord:rksc.neg | Among 5 checkpointed RK words (G1-G5), NONE has a singular point on S_G; G4/G5 literally equal G1 precomposed with source automorphism (same S_G, same rho); nonabelian-local-monodromy RK control NOT YET BUILT | RK factory words | RK other | OPEN (negative search), ECS(5 computations cross-checked) | research/coord-20260922/r3-rk-singular-control/proof.md
coord:rksc.fact | Fact (reusable): precomposing an RK word with a polynomial source automorphism changes neither S_G nor rho; only inserting a genuine non-automorphism tau_k changes branch data | RK words | RK | AP | research/coord-20260922/r3-rk-singular-control/proof.md

## r3-tube-generation

coord:tg.lemKN | Lemma K (=excess-cost G2 repeated): rho(G)=K<rho m> given O(S) abelian. Lemma N: (Gen_P) holds iff H=<rho K_p, rho m> normal in rho(G). Lemma U: P can be enlarged to all unibranch points at rho level | tube-frame generation | tube other | AP | research/coord-20260922/r3-tube-generation/proof.md
coord:tg.thmS | Theorem S: every polynomial curve (t^n,q(t)) whose multibranch points are ordinary nodes is EXCLUDED at EVERY mu (totally ramified coordinate case) | (t^n,q(t)) curves, ordinary nodes | budgetB tube | AP, IPWS(review) | research/coord-20260922/r3-tube-generation/proof.md
coord:tg.b4l5 | B4 and L5 satisfy (Gen_P) in strongest form (tube-whiskered cusp local groups alone generate G, coset index 1): both EXCLUDED at EVERY mu (previously B4 only excluded on edge covers idx<=13, L5 only at mu=6) | B4, L5 curves | tube ZvK | ECS(exact coset index, numerical path-words); IPWS(review, "equivalent to generation" downgraded to one-directional; ECS label downgraded since words are numerical) | research/coord-20260922/r3-tube-generation/proof.md, review-opus/review.md

## r4-union-centrality-scan

coord:rucs.CM | (CM): on 5 tested mixed-weight-type/same-weight-distinct-kappa union configurations, every component with abelian own-complement-group has a CENTRAL meridian in the union's pi_1; no case reached the rho-search step, no positive-excess survivor found; scan does NOT cover reducible unions >2 components or non-transverse strata | mixed unions, 5 configs | union ZvK budgetB | ECS | research/coord-20260922/r4-union-centrality-scan/README.md

## literature-genus-drop, literature-polynomial-curves, literature-t3, orevkov-chau-calibration (literature audits)

coord:lit.genus0 | Kaliman 1993, Razar 1979 Thm3, Friedland: genus-0 and genus-1 generic-fibre exclusions confirmed QUOTED-CHECKED primary text; no new JC2 source found in Zotero (physics library, 0 relevant hits) | generic fibre genus | other | QC | research/coord-20260922/literature-genus-drop/audit.md
coord:lit.polycurves | Web-abstract-level survey (NOT primary-read): Koras-Palka Coolidge-Nagata (rational cuspidal = Cremona line), Flenner-Zaidenberg classification, Orevkov-Zaidenberg rigid curves, Tono bounds, Borodzik-Livingston, Artal Bartolo-Dimca (abelian-complement topology) — candidate literature for graph-dual/non-ordinary/reducible-union residuals, none verified past abstract | rational cuspidal curves, literature gap | other | bibliographic (abstract-only, not QC) | research/coord-20260922/literature-polynomial-curves/audit.md
coord:lit.t3 | Ramanujam 1971 Thm (contractible+simply-connected-at-infinity smooth surface = A^2) QUOTED-CHECKED, matches torsion note 11 exactly. Fujita 1982 file mislabeled (is actually Kaneko 1985); genuine Fujita not located this session (later found: Cor 2.5 p.513, QC, matches note 11). Mueller 1995: no PDF found, note 44 flagged unverified, later found MISMATCH (note 44's sporadic-group exception list is incomplete/imprecise) | T3 literature (Ramanujam/Fujita/Mueller/Razar) | other | QC(Ramanujam,Fujita,Razar)/MISMATCH(Mueller) | research/coord-20260922/literature-t3/audit.md, audit-2.md
coord:lit.lz | Lin-Zaidenberg 1983 Thm A (Soviet Math Dokl) QUOTED-CHECKED verbatim: irreducible simply-connected affine curve = x^k-y^l up to automorphism, coprime k,l, at most one singular point; matches Lemma CUSP exactly, no gap; CAVEAT: source is a Doklady ANNOUNCEMENT (proof only sketched) so CUSP stays CONDITIONAL-on-LZ, not promotable to unconditional from this source alone | Lin-Zaidenberg CUSP dependency | Lin-Zaidenberg | QC(statement)/COND(proof rigor) | research/coord-20260922/literature-t3/audit-2.md
coord:lit.orevkov86 | Orevkov "On three-sheeted polynomial mappings of C^2" (Izv. 1990, repo-labeled "1986"/jc86): Theorem 1.1 QUOTED-CHECKED primary text; file identity note: this IS the paper cited as "Orevkov 1986" (preprint-year filename), DISTINCT from orevkov-1990-example-ramanujam.pdf | Orevkov 3-sheeted mappings | Orevkov budgetB | QC | research/coord-20260922/orevkov-chau-calibration/audit.md

## w16-boundary-coupling

coord:w16.DTDW | Theorem DT (place dictionary, part b restates existing discrepancy identity F3): AUTHOR-PROOF, needs only P monic in y. Theorem DW (W16 chart to normalizer data): AUTHOR-PROOF given reviewed W16 admission/degree-coverage | W16 chart, S_F places | tube other | AP, IPWS(review) | research/coord-20260922/w16-boundary-coupling/dictionary.md
coord:w16.LOCMU | Corollary LOC, Theorem MU: AUTHOR-PROOF via source time-form theorem ST (external, reviewed); NOVELTY-UNRESOLVED (may be classical Newton-polygon work, no priority check done) | LOC/MU inequalities | other | AP, IPWS(review, novelty flagged unresolved) | research/coord-20260922/w16-boundary-coupling/dictionary.md
coord:w16.CAL | Proposition CAL: a coupled exclusion in one top-form shape, CONDITIONAL on Lin-Zaidenberg (not quote-checked at time of writing); gcd=4 shape, gcd>=16 already classical — CAL is a CALIBRATION, proves nothing new about JC2 | top-form coupling | Lin-Zaidenberg | COND (calibration only) | research/coord-20260922/w16-boundary-coupling/dictionary.md
coord:w16.result | JC2 OPEN: no forbidden combination for an infinite class not already excluded was found; the coupling excludes nothing beyond HEIT90's gcd>=16 except the LZ-conditional 7.4 class | W16 coupling result | other | OPEN, ECS(controls), IPWS(review) | research/coord-20260922/w16-boundary-coupling/dictionary.md, review-opus/review.md

## unions

coord:unions.thmE | Theorem E: every Keller rho on Seifert-end union S_F (h>=2 same-type components, distinct kappa) gives planar constellation on D=mu/N base sheets satisfying (E1) genus-0/(E2) coprime exceptional fibres/(E3) union ledger sum supp(a_j)<=D-1/(E4) a_j!=1; (E4) first clause "a_j!=1" FAILS per review (no proof given, repo allows opposite) | Seifert-end unions, h>=2 | union Keller-Euler | AP, CONDITIONAL(review: E1/E3/splitting pass, E2 cond. on Cor6.2, E4-clause1 fails but harmless) | research/coord-20260922/unions/proof.md
coord:unions.lem1 | Lemma 1 (ledger from (B)): sum m_i e_i <= mu-1, giving a common fixed sheet across component meridians (generalizes C/273 pigeonhole via (B)) | union components | budgetB | AP, IPWS(review, valid for every S_F not just unions) | research/coord-20260922/unions/proof.md
coord:unions.thmS | Theorem S: END-LEVEL SURVIVORS EXIST — explicit N=1 constellations for (3,4)h=2mu=10 and (2,3)h=3mu=12 pass ALL end tests (E1-E4, Thm4 QHS, Cor6.1, T3 base genus, (B) at infinity, F6); NO uniform exclusion of Seifert-end unions from end data alone; NOT counterexamples (no finite-distance realization) | (3,4)h=2mu=10, (2,3)h=3mu=12 end survivors | union budgetB | ECS(2 independent scripts), IPWS(review confirmed) | research/coord-20260922/unions/proof.md

## unions-realize

coord:ureal.thmK | Theorem K: NO Keller rho realizes the (3,4)h=2mu=10 end survivor at finite distance, for EVERY (3,4) union (any Gamma_1, position, distinct kappa): Gamma_2 forced to be E6 curve (node rule/Lemma C), (B) forces a 3-cycle orbit at E6 point, giving cyclic cover z^3=y^3-x^4 with H_1(L_x)=Z/4+Z/4 NONCYCLIC, contradicting Cor 6.2 | (3,4)h=2mu=10 survivor | budgetB other | AP (unreviewed) | research/coord-20260922/unions-realize/proof.md
coord:ureal.lemC | Lemma C: a unibranch-only (3,4) polynomial curve is exactly the E6 curve (a s^3+c, e s^4+...), no Lin-Zaidenberg needed | (3,4) unibranch curves | budgetB | AP | research/coord-20260922/unions-realize/proof.md
coord:ureal.mu12partial | (2,3)h=3mu=12 PARTIAL: zero-excess cusp on 6-cycle or 3-cycle component killed (local H_1 non-cyclic/D_4); remaining OPEN configuration (nodal 6-cycle+3-cycle+Gamma_3 nodal-or-cyclic-A_2-cusp) passes every local test, needs T1 on actual G (later resolved DEAD by coord:mu12.dead and coord:u23t1) | (2,3)h=3mu=12 union | budgetB other | AP (partial exclusion) | research/coord-20260922/unions-realize/proof.md

## zero-excess-orevkov

coord:zeo.thm1 | Theorem 1 (ZERO-EXCESS THEOREM): E=0 and O(S_F) abelian => CONTRADICTION (no Keller counterexample); via Lemma2 (E=0 => rho(G_p) abelian, using Orevkov 5.2) + Lemma3 (transitive abelian => all stabilizers coincide => rho trivial, contradicts transitivity) | E=0 configurations | budgetB Orevkov zero-excess | AP, IPWS(review) | research/coord-20260922/zero-excess-orevkov/proof.md
coord:zeo.thm2 | Theorem 2: M_j > mu/2 => E >= k_j (heavy component costs excess); step c_j>=1 CONDITIONAL on Chau no-A^1 import (not audited by reviewer) | heavy union components | budgetB Orevkov | AP, IPWS(review)/CONDITIONAL(c_j>=1 step) | research/coord-20260922/zero-excess-orevkov/proof.md
coord:zeo.apps | Applications: Theorem1 excludes (2,3)h=3mu=12 zero-excess case; Theorem1+2 excludes (3,4)h=2mu=10 case (Chau not needed here, uses Abhyankar-Moh-Suzuki since 3 does not divide 4; k_2=2 needs unions (E4) clause 2) | (2,3)h=3mu=12, (3,4)h=2mu=10 | budgetB zero-excess | AP, IPWS(review) | research/coord-20260922/zero-excess-orevkov/proof.md
coord:zeo.lem6 | Lemma 6: ramification knot of a cyclic branched germ is null-homologous, so a cyclic A_2 cusp FAILS Cor 6.2's marked-generator condition (redundant with Orevkov 5.2 per review) | cyclic A_2 cusp | budgetB | AP, IPWS(review, redundant) | research/coord-20260922/zero-excess-orevkov/proof.md
coord:zeo.gap | First gap: positive excess can carry nonabelian local monodromy; universal step must show such monodromy costs more excess than E=mu-1-sum m_i allows, or find another global obstruction | positive-excess case | budgetB | OPEN | research/coord-20260922/zero-excess-orevkov/proof.md

## w3r1-l1-cusp-node-profile-scan

coord:w3r1p.excl | P2=(t^3+at^2,t^4+bt^3) and P3=(t^4+at^3,t^5+bt^4), minimal open cusp+node profiles: BOTH have pi_1(C^2\Gamma)=Z; excluded by abelianness alone, no nonabelian-quotient stage reached | P2 (A_2 cusp+2 nodes), P3 (E6 cusp+3 nodes) | ZvK budgetB | ECS(2 seeds each, B4 pipeline control confirms nonabelian) | research/coord-20260922/w3r1-l1-cusp-node-profile-scan/README.md

## w3r1-l1-stable-letter-adapter

coord:w3r1sa.presn | (A) One-T(d,d+1)-cusp+N=d-nodes curve: pi_1(dW) boundary presentation matches C/same-tube presentation EXACTLY (framing m^(-2N) forced, stable letters = Lemma P cycle loops) | one-cusp profile, general d | tube other | AP | research/coord-20260922/w3r1-l1-stable-letter-adapter/proof.md
coord:w3r1sa.notforced | (B) Marked action NOT forced by retained data; (C) for d=2,3, EVERY admissible marked action FAILS PB (36 actions at d=2, 37896 at d=3): NO Keller map with this S_F, mu=d+2, rho(m) transposition, for d=2,3. General d OPEN | one-cusp profile d=2,3 | PB tube | ECS(exact rank, all actions), CONDITIONAL(on PB, author-level) | research/coord-20260922/w3r1-l1-stable-letter-adapter/proof.md

## w3r2-mixed-type-union-oracle

coord:w3r2mto.partial | Mixed-type unions (r,s)!=(r',s'), same infinity point, transverse nodes: 2 of 4 assigned pairs computed, BOTH give PRODUCT G_1 x G_2 ((1,2)u(2,3) and (1,3)u(2,3)); tacnode/parallel-parabola controls correctly flagged non-product; (1,2)u(2,5) and (2,3)u(3,4) NOT RUN | mixed-type unions | union ZvK | ECS (partial, not a theorem) | research/coord-20260922/w3r2-mixed-type-union-oracle/proof.md

## w3r2-pb-defect-formula

coord:w3r2pb.F | (F) Exact PB defect formula via Mayer-Vietoris/graph-of-covers: Delta_PB=(2.3); nodes cancel exactly | one-cusp profile boundary | PB other | AP, ECS(36/37896 histogram, 0 passes) | research/coord-20260922/w3r2-pb-defect-formula/proof.md
coord:w3r2pb.U | (U) For u>0: Theorem A+(4.2)+C126 leave EXACTLY ONE cusp class for all d: d=5,u=1 (5-cycle U, (2)(3) V) — every other u>0 case excluded at the cusp for every d | cusp classes u>0 | budgetB | AP, ECS(exact search d<=9) | research/coord-20260922/w3r2-pb-defect-formula/proof.md
coord:w3r2pb.D | (D) At d=5,u=1 (mu=7): Delta_PB=0, PB does NOT exclude this class (needs T1 or another test); at d=2,3 PB excludes (matches w3r1sa); d=4,u=0 sampled 27639 reps, 0 PB passes (not exhaustive) | d=5,u=1 survivor | PB budgetB | ECS (random sampling, not exhaustive) | research/coord-20260922/w3r2-pb-defect-formula/proof.md

## w3r2-t123-35-edge-curve

coord:w3r2t35.excl | All 13 transitive index<=8 actions of the (3,5) cusp+A4+node group fail: 9 have empty Fix(sigma) (vacuous), of remaining 4 none passes C3P+T1 jointly; NO survivor at this index bound. Scope caveat: fold-cusp positive control NOT run (filter unvalidated against over-strong-filter risk) | (3,5) cusp+A_4+node | NN B4 tube | ECS (single GAP run, not cross-checked) | research/coord-20260922/w3r2-t123-35-edge-curve/proof.md

## w3r3-pd-zvk-oracle

coord:w3r3zvk.confirm | pi_1(C^2\P_d)=Z for d=4,5 at all 4 tested ratios (P_d=(t^d(t+a),t^{d+1}(t+b)) generic); presentation literally collapses to 1 generator 0 relations at 3 of 4 | P_d cusp+nodes curves, d=4,5 | ZvK budgetB | ECS (positive controls GAP-certified nonabelian; coordinate-shift cross-check did NOT finish for 2 of 4 cases) | research/coord-20260922/w3r3-pd-zvk-oracle/proof.md

## w3r3-w3r3-cusp-pencil-profile-abelian

coord:w3r3cpa.thm | Theorem: one T(d,d+1) cusp + d ordinary nodes on (d+1,d+2) polynomial curve => pi_1(C^2\Gamma)=Z, ALL d (via route A, using Lemma S/L IPWS-scope + Hattori classical); TWO normal-form families identified: P_{a,b} and extra curve Q_d (correction to task's normal form) | (d+1,d+2) cusp+node curves, all d | budgetB ZvK | AP (route A, all d, unreviewed); route B AP+ECS partial (d=2..7 only, general d OPEN) | research/coord-20260922/w3r3-w3r3-cusp-pencil-profile-abelian/proof.md

## w4r1-bmy-target-slack-oracle

coord:w4r1bmy.progress | Target-side BMY slack oracle checkpoint: E-formula spot check and node/A_2 local-group calibration only ECS-confirmed; vol(T_a) via Zariski decomposition, s/A/B computation, conjecture scan all NOT DONE (OPEN); no survivor claim | target-side BMY quantities | BMY other | ECS(partial)/OPEN(main deliverable) | research/coord-20260922/w4r1-bmy-target-slack-oracle/proof.md

## w4r1-keller-orbifold-bmy

coord:w4r1kobmy.star | Orbifold BMY exact mixture identity (**): (mu-d)[T_1^2-3e(A^2\Gamma)] <= d*sL(a)+3sum(n_p-d)e_loc(p;a)+(1-a)^2 J, given source pair lc and T_a Q-effective; derived from Langer 2003 Thm 0.1 (QC abstract/intro only, full paper not read) | Keller source pair, BMY | BMY other | AP, ECS(bookkeeping check) | research/coord-20260922/w4r1-keller-orbifold-bmy/proof.md
coord:w4r1kobmy.wall | New lc wall: lc-with-coeff-1 on Zbar forces every Z_i SMOOTH; on fold-cusp control this forces a<=1/2 while T_a Q-effective needs a>=2/3, so BMY NEVER APPLIES to fold-cusp | fold-cusp control | BMY | AP | research/coord-20260922/w4r1-keller-orbifold-bmy/proof.md
coord:w4r1kobmy.gap | First gap: (**) not yet evaluated on B4, L5 or general one-component profile; sign of T_1^2-3e(A^2\Gamma) decides whether (**) can bound mu-d at all | B4, L5 | BMY | OPEN | research/coord-20260922/w4r1-keller-orbifold-bmy/proof.md

## w4r1-mixed-type-union-product

coord:w4r1mtup.thmG | Theorem G (graph peeling): for graph Gamma_1={y=q_1(x)} and any curve C with (G1) transverse smooth mutual points, (G2) closures avoid [1:0:0] at infinity: pi_1(C^2\Gamma_1 u C) = Z x pi_1(C^2\C), via Oka-Sakamoto (QC) | graph + any curve unions | Oka-Sakamoto union | AP (unreviewed) | research/coord-20260922/w4r1-mixed-type-union-product/proof.md
coord:w4r1mtup.corM | Cor M: for Gamma_1 type (1,n), Gamma_2 coprime type (r',s')!=(1,n), transverse nodes: G=G_1 x G_2; URT case (c) CLOSED whenever one type is (1,n) | mixed unions with a graph component | union Oka-Sakamoto | AP, ECS(6 oracle instances confirm) | research/coord-20260922/w4r1-mixed-type-union-product/proof.md
coord:w4r1mtup.gap | First gap: mixed pairs with r,r'>=2 (e.g. (2,3)u(3,4)): peeling route CANNOT reach them (proved in section 5: no automorphism achieves Oka-Sakamoto position, affine delta too large) | (2,3)u(3,4)-type mixed pairs, r,r'>=2 | union Oka-Sakamoto | AP(negative), OPEN | research/coord-20260922/w4r1-mixed-type-union-product/proof.md

## w4r2-bmy-interpolated-local-cost

coord:w4r2bmyi.refuted | Step 0 vacuity lemma REFUTED: fold-cusp germ has (C^2,Z+aSigma) lc for all a<=1/2 despite C_x an ordinary cusp; corrected form needs coefficient 1 ALSO on Sigma-germs (<=> C_x smooth) | fold-cusp germ, BMY vacuity | BMY other | AP (exact germ, 2 independent lc computations) | research/coord-20260922/w4r2-bmy-interpolated-local-cost/proof.md
coord:w4r2bmyi.interp | Interpolated inequality: chi(source) cancels IDENTICALLY (plane invisible to this bookkeeping); at cost-1 fold point, Lhat_x=(b-a)^2>=0 EXACTLY over the whole lc window: interpolation adds SLACK not a constraint at cost 1 | cost-1 fold point | BMY | AP, ECS(9+5 orbifold groups, sympy+GAP agree) | research/coord-20260922/w4r2-bmy-interpolated-local-cost/proof.md
coord:w4r2bmyi.gap | First gap: compute Lhat_x at a cost>=2 point (B_4/L5's (3,4) point needs unread real-coefficient local e_orb, Langer) | cost>=2 points | BMY | OPEN | research/coord-20260922/w4r2-bmy-interpolated-local-cost/proof.md

## w4r2-edge-multibranch-scan

coord:w4r2ems.neg | Conjecture Delta (non-node multibranch edge, tacnode/A_2k+1/D4): NO curve/action constructed or scanned this round; tacnode search over integer coeffs [-5,5] did not finish in 120s budget, no certified curve produced | multibranch conjecture Delta test | EB other | OPEN (checkpoint not reached) | research/coord-20260922/w4r2-edge-multibranch-scan/proof.md

## w4r2-gen-p-general-degree

coord:w4r2gpgd.lemS | Lemma S (star union) + converse S': H_0=F_n iff (m,b_1..b_{n-1}) basis of F_n. Lemma X (partner exhaustion): distinct critical values => tree connectors give disjoint exhausting partner sets, so H_0 surjects onto H_1(F_n) | general-degree Gen_n | tube other | AP (unreviewed) | research/coord-20260922/w4r2-gen-p-general-degree/proof.md
coord:w4r2gpgd.n4 | Degree 4: curves A (A2,A2,VT) and B (A2,A2,A2) have H_0=F_4 at two base points (numerical, NOT independent since same code); real criterion (R4) for n=4 NOT proved; DIRTY BASIS found (Lemma X alone too weak, need connector freedom) | n=4 curves A,B | tube ZvK | ECS (evidence-level, not independently cross-checked) | research/coord-20260922/w4r2-gen-p-general-degree/proof.md

## w4r3-gen-p-exact-oracle

coord:w4r3gpeo.infra | Independent oracle attempt using sage's sirocco-certified braid_monodromy (vs w4r2's numerical path tracking): infrastructure validated on B4 control (exact discriminant match, exact Tietze words), but base-point/path-ordering ambiguity blocks matching to w4r2's tree-connector arms; checkpoint items (a)/(b)/(c) NOT completed, all OPEN | Gen_P independent oracle, B4 control | tube ZvK | ECS (B4 discriminant/word match only), OPEN (main deliverable) | research/coord-20260922/w4r3-gen-p-exact-oracle/proof.md

## w4r3-gen-p-shelling

coord:w4r3gps.shell | Shelling Theorem (B): if ONE geometric basis's arm-transported vanishing disks form an embedded cactus (condition E), then BFS tube connectors shell for EVERY root/lasso power/e_w, giving H_0=F_n, G=<m,tube-whiskered K_w>, for ANY degree | Gen_P general degree | tube other | AP (unreviewed) | research/coord-20260922/w4r3-gen-p-shelling/proof.md
coord:w4r3gps.dirty | (C) w4r2's dirty class VIOLATES shelling (mixes two bases), confirmed by 2 independent exact methods; Gen_P for all degrees reduces to condition (E) or a weaker shellable basis, still OPEN | w4r2 dirty class | tube | ECS (2 methods) | research/coord-20260922/w4r3-gen-p-shelling/proof.md

## w4r3-nonnode-multibranch-scan

coord:w4r3nnms.excl | Two exact singularity-certified curves (tacnode/cusp-branch class) built; BOTH excluded by abelian-pi_1 prefilter before any GAP scan; no survivor; NOT a general exclusion theorem, only 2 individual curves killed; only cubic base p=t^3-3t tried, quartic base unexplored | tacnode/cusp-branch curves | budgetB NN | ECS (2 independent Sage paths per curve) | research/coord-20260922/w4r3-nonnode-multibranch-scan/proof.md

## w5r1-class2-nonabelian-rt1-scan

coord:w5r1c2.excl | One new deg-p=4/deg-q=5 A_3-tacnode quintic built and certified; pi_1=Z (abelian, 2 independent projections agree), excluded by same pi_1 prefilter as w4r3. THREE sampled curves total (2 cubic-base, 1 quartic-base) all give pi_1=Z: empirical pattern only, not a theorem; class may be pi_1-abelian at these degrees, or search not sampling breaking curves (4 of ~6 free params barely varied) | deg-4-base tacnode quintic | NN budgetB | ECS (2 independent methods) | research/coord-20260922/w5r1-class2-nonabelian-rt1-scan/proof.md

## w5r1-lit-libgober-twisted-divisibility

coord:w5r1lib.lit | Cogolludo-Florens 2007 (arXiv v2 math/0504356) Thm1.1/Cor1.2 QUOTED-CHECKED primary (twisted divisibility restriction, algebraic curves only, fails on topological/Vitushkin surfaces); Libgober 1982 Duke reached only via SECONDARY sources (QUOTED-CHECKED-SECONDARY, primary Duke paywalled); item(3) Neumann-style surjectivity NOT FOUND within budget (later located by w5r2-g-level-gen-p Lemma A) | covering-route literature (Libgober/Cogolludo-Florens) | other | QC/QUOTED-CHECKED-SECONDARY | research/coord-20260922/w5r1-lit-libgober-twisted-divisibility/proof.md
coord:w5r1lib.control | Fold-cusp W control: divisibility HOLDS for W too (general form needs no line genericity), so divisibility ALONE cannot exclude the fold-cusp control | fold-cusp | Lin-Zaidenberg other | AP (negative) | research/coord-20260922/w5r1-lit-libgober-twisted-divisibility/proof.md

## w5r1-rational-t1-theorem0-general

coord:w5r1rt1.step1 | (RT1) source-plane homology identity: b_1(U~)=c(D), b_2(U~)=h^1_c(D); group form h_1(G;V_0)=c(D)-c(S_F)+sum mult(V)h^1(G;V). Step (i) HOLDS (=F6, Zariski-Lefschetz; Stein-handle route does NOT give it) | source-plane homology, general Keller | Keller-Euler other | AP, ECS(control values W,PP) | research/coord-20260922/w5r1-rational-t1-theorem0-general/proof.md
coord:w5r1rt1.step2fail | Step (ii) of Theorem 0' FAILS as an implication (sign of the bound is wrong): (i) gives only an UPPER bound h^1(G;V)<=h^1(pi_1 N;V); balancing term kappa=dim ker(H_1(N~)->H_1(U~))>=s>=1 is generally nonzero (only 0 in the conical Theorem-0 case). Theorem 0' stays OPEN | source-plane homology bound | Keller-Euler | AP (negative, refutation of the implication) | research/coord-20260922/w5r1-rational-t1-theorem0-general/proof.md
coord:w5r1rt1.c3 | C3 control: the (RT1) analogue HOLDS in A^3 (H_1=Z^{c(D)} for any hypersurface, general duality); (RT1) is therefore NOT a dimension-two step — the plane enters only via (B)/Sigma | C3 control | C3P | AP (control, negative for dimension-specificity of RT1) | research/coord-20260922/w5r1-rational-t1-theorem0-general/proof.md

## w5r2-g-level-gen-p

coord:w5r2glgp.AB | (A) Far-out fibre F_n -> pi_1(dPol\K) -> G onto (identifies Neumann-type surjectivity, answering w5r1-lit gap item 3, QUOTED-UNCHECKED isotopy of round-sphere link). (B) Tube connectors = strand-lift connectors (Lemma B) | Gen_P at G-level | tube ZvK Keller-Euler | AP (unreviewed) | research/coord-20260922/w5r2-g-level-gen-p/proof.md
coord:w5r2glgp.R | (D) m central in tube image Gamma; node loop n_j = m'_j^{+-1}m^a; (R) w4r3's base-mixing obstruction is EXACTLY conjugation by non-central node terms m'_j; for immersed C, G-Gen <=> G=Z (no gain); with cusps, mixing whose lift avoids node preimages is free (real but limited gain). G-Gen itself remains OPEN, untested on a nonabelian curve | node-strand diagnosis | tube | AP (unreviewed), ECS(section 5 data) | research/coord-20260922/w5r2-g-level-gen-p/proof.md

## w5r2-multibranch-retained-count

coord:w5r2mrc.count | COUNT: at multibranch point x with b_x branches, n_x=b_x d-(b_x-1)mu-rho_x (rho_x>=0); if branch carrying the missing germ is smooth, rho_x=0 so n_x exact (all tacnodes, ordinary/tangential multiple points with smooth branches); reduces class (II) to class (I) | multibranch points, irreducible S_F | budgetB other | AP (self-contained re-derivation; NOT NEW — already C/288/C126/T123), ECS(A3 k<=6, D4 k<=5) | research/coord-20260922/w5r2-multibranch-retained-count/proof.md

## w5r2-smooth-branch-nonabelian-scan

coord:w5r2sbn.blocked | Attempted bidegree-(4,9) two-tacnode all-smooth-branch curve: parity ansatz forces tacnodes but ALSO forces an uncontrolled extra complex singular locus (deg-8 relation, 4 conjugate points) not classified in budget; curve NOT certified all-smooth-branch, NO pi_1 computed, no survivor, no exclusion | 2-tacnode smooth-branch curve attempt | ZvK other | OPEN (construction stage only) | research/coord-20260922/w5r2-smooth-branch-nonabelian-scan/proof.md

## w5r3-class1-nonabelian-local-screen

coord:w5r3c1nls.cert | 6-member sibling family of curve B (deg p=4,q=5, cusps at common critical points): all 6 certified mu=5,k=3 cusps,N=3 nodes,delta=6 (genus-0 match); the counterexample-side LC screen (pi_1, GAP low-index) is OPEN — sirocco did not return within 120s even for calibration member M0 | curve-B sibling family | ZvK budgetB | AP+ECS(certification only), OPEN(pi_1/LC screen) | research/coord-20260922/w5r3-class1-nonabelian-local-screen/proof.md

## w5r3-curve-b-tube-gen-p

coord:w5r3cbgp.partial | Curve B's two sirocco projections (x, x+2y shears) agree EXACTLY on transitive-hom counts to S_5 (144) and S_6 (840): evidence of internal consistency, but NOT the independent oracle4-strand-label presentation needed; U_rho/Gen_P question at rho-level for curve B NOT resolved, steps (2)-(3) not reached | curve B, Gen_P at rho-level | ZvK tube | ECS (partial evidence only) | research/coord-20260922/w5r3-curve-b-tube-gen-p/proof.md

## w5r3-node-term-rho-absorption

coord:w5r3ntra.model | Model N1 (mu=4,d=2,e=2,k=1 A_2 cusp,N=1 node): explicit permutation model satisfies EVERY local Keller count ((4.2),(B),chi(X)=1+s,node rules,H_1 compat) yet is transitive with rho(H_T) fixing a sheet: NA_rho does NOT follow from local data+(4.2)+(B) alone; missing input is the single Lemma-P thimble relation v (G=NG/<<v>> when N=1, CONDITIONAL on Lemma P's count, QUOTED-UNCHECKED Abhyankar-Moh/Ha-Le) | N=1 node-cusp neighbourhood model | tube budgetB | ECS(model), AP(Lemma1/reformulation), NA_rho itself OPEN | research/coord-20260922/w5r3-node-term-rho-absorption/proof.md

## w6r1-graph-dual-clean-star

coord:w6r1gdcs.S | Symmetric graph dual h_r (p=t^r-rt): every ray arm from x0 is a direct tube connector, transported cusp arcs form a star at carried puncture, disjoint-interior covering => tube-whiskered cusp groups generate F_r, CLEAN-CHAIN holds for h_r; with Theorem T and openness this extends to ALL of U_{r,r+1}: every generic graph dual of type (r,r+1) EXCLUDED at every mu | graph duals (r,r+1), symmetric member | tube other | CONDITIONAL on real-arm input RA's acnode clause (verified only r<=13, ECS-style not interval-certified); AP otherwise (unreviewed) | research/coord-20260922/w6r1-graph-dual-clean-star/proof.md

## w6r1-rigid-38-cusp-a8-genp

coord:w6r1r38.open | GC test on rigid (3,8) A_2+A_8+2-node curve: geometric branch/node locus established EXACT; group-theoretic computation (index [G:H]) did NOT complete, hit numerical obstruction before any A_8-loop relation produced; OPEN | rigid (3,8) A_2+A_8 curve | tube ZvK | OPEN (geometry only, EXACT) | research/coord-20260922/w6r1-rigid-38-cusp-a8-genp/proof.md

## w6r1-single-cusp-node-term

coord:w6r1scnt.lem1 | Lemma 1': for k=1 (one cusp), N>=1, any Keller rho: sum of delta_x over Z-points above the cusp is at most 1. Prop A: if cusp is 2-bridge (A_{q-1}=T(2,q)), exactly one Z-point above it, mu<=q+1, for A_2 mu=4 | one-cusp+N-nodes curves | budgetB other | AP | research/coord-20260922/w6r1-single-cusp-node-term/proof.md
coord:w6r1scnt.domrina | Cor A2: Domrina 2000 no-mu=4 theorem (QUOTED-CHECKED, p.1 only, proof not audited) applied to actual Keller pairs excludes one A_2 cusp + N nodes (any N) | A_2 cusp + N nodes | budgetB Domrina | AP+QC(import unaudited) | research/coord-20260922/w6r1-single-cusp-node-term/proof.md
coord:w6r1scnt.e6 | (b) Multiplicity-3+ cusps give NO bound: E6=T(3,4) (e=2) has admissible transitive NG-models for EVERY mu=4s+1 (checked s<=6); k=1 there is exactly an NA_rho(v) question, REFUTED as an NG-level statement for E6/E8, stays OPEN for actual G | E6/E8 cusps | budgetB other | ECS (GAP+own enumeration, 28/28 agree), REF(NG-level)/OPEN(actual G) | research/coord-20260922/w6r1-single-cusp-node-term/proof.md

## w3r1-l1-lit-oka-domrina / r3-r6-lit-domrina-oka (Oka-Sakamoto / Domrina literature)

coord:lit.oka | Oka-Sakamoto 1978 (JMSJ 30(4) 599-602) QUOTED-CHECKED full text: for plane curves C1,C2 meeting in exactly d1*d2 DISTINCT points, pi_1(C^2-C1uC2)=pi_1(C^2-C1) x pi_1(C^2-C2); URT for >=2 direction classes now UNCONDITIONAL not merely CONDITIONAL (C1,C2 need not be irreducible; iso is inclusion-induced) — SUPERSEDES earlier CONDITIONAL/QUOTED-UNCHECKED status used in r3-r6-union-reduction-k, w4r1-mixed-type-union-product | Oka-Sakamoto product theorem | Oka-Sakamoto union | QC | research/coord-20260922/w3r1-l1-lit-oka-domrina/notes.md
coord:lit.oka.bridgefail | Independent review FLAGS one bridge FAILS: "different asymptotic directions force d1*d2 DISTINCT affine points" is FALSE by Bezout (counts with multiplicity); counterexample y=0, y=x^k gives nonabelian tacnode group not a product. Corrected scope: needs #(G1∩G2)=deg1*deg2 counted WITHOUT multiplicity (all transverse at smooth points) | Oka-Sakamoto applicability | Oka-Sakamoto union | REF(loose bridge)/QC(corrected scope) | research/coord-20260922/r3-r6-lit-domrina-oka/review-opus/review.md
coord:lit.domrina | Domrina 2000 (Izv.Math 64:1, pp.1-33) Theorem QUOTED-CHECKED p.1: NO 4-sheeted polynomial self-map of C^2 has nonzero-constant Jacobian, UNCONDITIONAL (no irreducibility restriction stated); this ALREADY EXISTED in repo as AUDIT-DOM00-T1 (QC, docs/literature-statements.yaml) — the "novelty" claimed by this note's author is FALSE per review, only a missing docs/literature.md table row | mu=4 Keller maps | budgetB Domrina | QC (both notes); review found item-1-novelty claim FALSE (already known) | research/coord-20260922/w3r1-l1-lit-oka-domrina/notes.md, research/coord-20260922/r3-r6-lit-domrina-oka/notes.md, review-opus/review.md
coord:lit.domrina.applic | Domrina 2000 applicability to Keller pairs: PASS per review — needs only polynomial self-map with Jac=const!=0 and mu=4 sheets, no adapter needed; CLOSES excess-one's "irreducible E=1 forces m=2,mu=4" route (X1 corollary), though the 33-page proof itself was not audited | mu=4 Keller pairs, X1 corollary | budgetB Domrina | QC(theorem page)/unaudited(proof) | research/coord-20260922/r3-r6-lit-domrina-oka/review-opus/review.md

## Supersessions and stale statements seen

- genus-drop-attack Theorem A (this round) supersedes/strengthens C_20260921_MISSING_BRANCH_SEPARATION: removes its unverified H_1(boundary)=0 hypothesis, proves rationality unconditionally.
- w3r1-l1-lit-oka-domrina says Oka-Sakamoto is now UNCONDITIONAL; r3-r6-lit-domrina-oka's review found the applicability bridge FALSE (Bezout gives multiplicity not distinctness) and supplies the corrected scope — read the review before using Oka-Sakamoto, not the note alone.
- r3-r6-lit-domrina-oka's "Domrina Part II is a new find" claim is FALSE per its own review: already imported as AUDIT-DOM00-T1; only a docs/literature.md table row was missing.
- unions-realize's (2,3)h=3mu=12 "OPEN, needs T1" residual is CLOSED by coord:mu12.dead (mu12-nodal-cubics) and coord:u23t1 (r2-union23-t1): no survivor at any position.

## Named open gaps
- coord:budget.refine — nu_i (degree of Z_i onto normalization of its full image) generally != zeta_i (degree of u alone, used in identity (D)); refinement not yet connected to (D).
- coord:edge.35 — (3,5) group meridian-labeling ambiguity blocks Delta_z/chi(X\Z) computation; needs braid-monodromy source or direct ZvK run.
- coord:excost — first gap: global inequality using (B)+cost giving an E-dependent lower bound on singular-branch incidences; group theory alone only gives >=1 (sharp, by W calibration).
- coord:exc1 — first gap: E=1 with reducible W, or W=Gamma_{j0} with m<=mu/2; next test is rho search on nonabelian O^flat of a two-component W (cusp+nodal cubic sharing (2,3) point, mu=8) — addressed by coord:exc1mu8.K (dead).
- coord:exc1mu8 — first gap: E=1 classes whose pi_1(C^2\W) has no central component meridian (W=Gamma_{j0} with m<=mu/2, or reducible W with nonabelian/non-split complement).
- coord:gda.D — "no genus drop at finite c" is JC2 itself; no proper reduction found yet.
