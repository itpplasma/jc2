# Independent strategist advice (Fable, 23 Sep 2026, base 520f5960)

Strategy, not evidence. Read: target, control-normalization, frontier-index, relation-r1-programme,
the corrected T123 graph, registry assessment, FA/06 section 9; grep only: results-registry, route-
ledger. Not read: the coordinator's strategy note. NEW = no repo hit under the grepped names; ALREADY
= found, path given. Nothing below is a result.

## 1. Is the covering route still the best bet?

Yes as the ledger, no as the coordinate system for the R1 producer.
- It is a complete reformulation (Riemann existence + Ramanujam, T/11, T/19), so it cannot be wrong,
  and every reviewed exclusion is an instance of it. Keep it as the ledger of record.
- Its only plane input is one integer, chi(A^2)=1, entering at C/284 (4.2). Every known limit of
  the R1 step (STRAIGHT-ARM refuted, (ALL) false, counting insufficient, group theory = JC2) is a
  consequence of feeding the bottleneck a single Euler number. A second, structural plane input is
  needed, and it lives on the other end of pi: Y -> A^2, the finite normalizer, not on S_F.
- The two ends are already in the repo under different names and have never been run on one
  instance: S_F side = covering lane (rho, T1-T3, Gen_P); Y side = A1 lane / W16 chart
  (research/route-A-20260922, FA/06 section 7 (E4) = Borisov-Gabber-Vasiu Thm 11.2: a source
  coordinate y with y|_M constant, x with pole order q along M, dx^dy = -q u^(n-q-1) du^dc, hence
  ramification e = n-q, W16-DEGREE-COVERAGE review line 116). 98-handover 7.4 already flagged
  "affine-surface classification of Y (Miyanishi-Sugie, Fujita): not consulted". It still is not.
- What the Y side adds that S_F cannot (NEW, structural lemma, 10 lines, needs Miyanishi-Sugie QC):
  Y smooth (cells R1, R2), X = A^2, Y\X = union of hM curves M_j = A^1. Then
  (a) kappa(Y) <= kappa(A^2) = -inf (open embedding), so Y is affine-ruled;
  (b) pi_1(Y) = 1 (quotient of pi_1(A^2)), so the base is A^1 and each degenerate fibre has
      coprime component multiplicities (pi_1 = Z/gcd for one degenerate fibre);
  (c) chi(Y) = 1 + hM, so sum over degenerate fibres of (#components - 1) = hM.
  For R1 (hM = 1): exactly one degenerate fibre, exactly two components, M is one of them (BGV)
  and the other is the reduced source line {y = const}. For R2: total excess two.
  This is not counting (it fixes the shape of Y) and not group theory. Controls: PP fails at
  (b)/(c) (pi_1(C*xC) = Z, chi = 0, its Y is A^2 with b_2 = 0); C3 fails at (a) (affine ruledness
  is a surface theorem); RK fails at Y\M != A^2; Vitushkin fails at "Y affine algebraic".
- Recommendation: keep the ledger; put the R1 attack on the "two fibrations on Y" picture: the
  A^1-fibration by the source coordinate (fibres = source lines, closed in Y, disjoint from M) and
  the own pencil f o pi of the defining polynomial of C (R/r2-r5-pencil-generation Lemma P, whose
  section N of the nearby fibre carries the node loops l_p). Both are algebraic and global; their
  interaction is the unused datum.

## 2. Hard nuts, mapped onto R1-R7

Graph duals (r,r+1), acnode clause r>=14, odd r>=9 stratum. MOOT for the target: registry line 29
places all-ordinary graph duals in the CLOSED cell C/84-85 (IPWS, every mu); w6r1 is DUPLICATE-OF.
If CLEAN-CHAIN is kept as a method: the acnode clause is real-algebraic (conjugate-tangency
bitangents of y = P_1(x) outside the strip); checkpoint = Sturm count on the bitangent resultant at
r = 14; no Keller content, no control needed. ALREADY partially: w6r1 section 3, ra_check.py r<=13.

R1 (rigid coprime irreducible, I>=2, one smooth residue-one prime; smallest: rigid (4,s), s in
{5,7}, two mult-2 branches, a node). Idea (NEW as a fusion, parts ALREADY): decide the smallest
instance with BOTH ends at once. Implication: for that curve, Lemma P gives G = (Pi x| <m>)/<<v_i>>
with #v_i = sum(r_p-1) Morse thimbles of the own pencil; the Y-side lemma of section 1 gives
the shape of Y (one degenerate fibre, two components, e = n-q). Gen_P at rho level for this curve
then is a finite question: rho(l_p) in rho(<m, K_q>) for every transitive rho: NG -> S_mu with
rho(v_i) = 1, mu bounded by MU (mu <= min deg). Checkpoint (30 min): realize one rigid (4,5)
member with two A_2 cusps and a node (T/29, T/37 templates; registry says "if realizable"), and
verify mu_off = sum(r_p-1) by Singular/sympy on f_x = f_y = 0 (as r2-r5 did for B4, VT). Control:
fold cusp W (one A_2, no node: H_ub = G, fails at (4.2)); PP (G = <m>, fails at (4.2)).
Consumer: C/284-285. If the thimble words are unreachable (w4r3 oracle stalled on base points),
fall back to the Y-side: list (q, n, e = n-q) admitted by the W16 bidegree exclusions for (4,s).

R2-R5. Same producer with more primes / residue degree / singular Y. The Y-side lemma gives R2
total fibre excess two. R4 (f_j>=2): M_j -> C_j nonbirational versus BGV's "y|_M constant";
checkpoint: write the degree identity for y|_M in the chart; if it forces f_j = 1, R4 is empty
(NEW, untested).

R6 (special infinity, (4,6) I=1). ALREADY: T/30 with its C/121 correction: the ordinary-member
transport (Lemma L) fails on fixed-p strata because the non-birational locus is a divisor there;
T/30 itself proposes "a joint family with codimension >= 2". Idea: build that joint family for the
a_5 = 0 stratum of type (4,6) (exponent 9/2, delta_inf = 4, T/30 section 3) and redo the
codimension count; then the certified universal group of the stratum (Lemma S certificates)
transports to every member. Checkpoint: the dimension count with the T/30 parametrization (sympy,
30 min). Control: PP has no such stratum (fails at the plane-curve family); C3 no curve.
Second idea (ALREADY named, never built): T3 graph-manifold form for m' > 1 (T/17 s.6); prefilter.
R7 (intersecting nongraph unions; smallest: mu = 6, C_1 of degrees (6,12) one node, C_2 (2,4) one
node, common Chau type (1,2), two transverse mutual points). NEW and cheap: every branch is smooth,
so E = 0 by G0 (R/excess-cost, AP), and every local group is Z^2, so O(S_F) = pi_1(A^2\S_F). Zero-
excess Theorem 1 (IPWS) then kills the instance iff pi_1(A^2 \ (C_1 u C_2)) is abelian. RED-mu6-
profile section 6 states no pi_1 computation was done. One sirocco run decides it. If nonabelian,
the survivor is "nodal union, nonprimitive infinity, nonabelian group", a sharper residual.
Control: PP fails Theorem 1 at (B) (chi = 0); 3D control has no Orevkov 5.2.

Class II (tacnode, triple point, node with a singular branch). All-smooth-branch class II on an
irreducible divisor is CLOSED (I.MB0, registry line 125). A node with a singular branch has I>=1;
E = 1 forces one singular branch with a 2-transitive local image of degree m+1 (G3) and, for
irreducible S_F, m = 2, mu = 4 (X1), dead by Domrina. So class II lives only at I>=2 and IS R1.
No separate idea; do not open a class II lane.

Mixed-type unions with non-transverse mutual points (II.2.b). Idea (NEW as a computation, G1 is
AP): at a mutual tacnode both branches are smooth, so O^flat (excess-cost G1) kills the local
commutators; test "O^flat(S_F) abelian" from a sirocco presentation plus those relations.

## 3. Did we miss something simple? (each tested against the four controls)

- Iteration F^n. ALREADY: R/iterates. Missing data of F^n are the exact dictionary (I1)-(I4); the
  comparison collapses to mu <= lambda; the C*xC map E = (z^2, w/(2z)) satisfies everything. Needs a
  lower bound on sum_k deg F^k(S_F), none available. Killed by the punctured-plane control.
- Isoperiodic translation surfaces (C_c, dv). ALREADY: R/unconventional item 6. dv is exact, all
  absolute periods vanish; the family is rho restricted to lines; PP drops genus in the same leaf.
- Lojasiewicz exponent at infinity (Chadzynski-Krasinski / Gwozdziewicz type). Not tried under this
  name (grep: only polar-invariant literature). It is a valuation/degree invariant of the branches
  at infinity, so any "L_inf(F) <= -c(mu, deg)" is a fixed-degree inequality of the lineage retired
  in R/a1-fixed-degree and R/degree-realizability; PP has the same branch data. Do not open.
- Abhyankar two-points-at-infinity (Abhyankar 1977, Heitmann, McKay-Wang 1991 in docs/literature.md).
  A closed CASE, not an obstruction: its residual content, ">= 3 points at infinity of the source
  pencil", reaches the covering side only through the link at infinity = Neumann-Norbury Thm 2
  (ALREADY, registry line 78). As a degree filter on R1 instances (shared leading form with >= 3
  distinct factors) it is a 30-minute check; a filter, not a producer.
- Suzuki / Ha-Le on the source pencil g = f o F: mu*sum(r_p-1) Morse points off X_0, atypical
  at infinity only at 0; the defect identity is exactly T2. ALREADY; killed by R/coordinate-squeeze.
- The one simple thing that is genuinely missing: the R7 smallest instance (section 2) reduces to
  one exact pi_1; and the Y-side fibre-count lemma (section 1) is a 10-line structural statement
  nobody has written down. Neither is a proof of JC2; both are decisive on their cell.

## 4. Top 3 tasks for the next round (self-contained)

T1 (sonnet, computation, R7). Files: W/RED-mu6-profile/02-result.md sections 6-7,
R/zero-excess-orevkov/proof.md Theorem 1 + review-opus/review.md, R/excess-cost G0,
R/r2-r5-pencil-generation/proof.md section 4 (sirocco recipe, two projections). Implication: the
mu = 6 residual union C_1 (6,12) u C_2 (2,4), type (1,2), transverse in two points, is excluded
iff pi_1(A^2 \ (C_1 u C_2)) is abelian (G0 + Theorem 1). Steps: realize the section-7 example
exactly, certify the singularities (one node each, two transverse mutual points), run Sage
fundamental_group in two projections, timeout 120 per call; if degree 16 times out, do C_1 alone
and report. Checkpoint: certified pair + abelianization. Control: the C*xC (z^2, w^2) union of
two lines is abelian and survives, failing at (B). Output: ECS verdict; if abelian, the
coordinator orders one fresh review of G0 (AP) and the cell closes at reviewed level.

T2 (opus, theorem, R1/R2 structure). Files: docs/control-normalization.md sections 3, 5-6;
FA/06 section 7 (E4) and lines 585-600; W16-SOURCE-ADMISSION/02-proof.md (14) and the
DEGREE-COVERAGE review line 116; 98-handover section 7.4; R/genus-drop-attack Theorem A (Z_i = A^1).
Implication: for Y smooth with hM missing primes, Y carries an A^1-fibration over A^1 with total
degenerate-fibre excess hM and coprime multiplicities per fibre; for hM = 1 the degenerate fibre is
M + reduced source line and e = n - q. Prove (a)-(c) of section 1 with Miyanishi-Sugie quoted at
theorem level (QC the statement: smooth affine surface, kappa = -inf, affine-ruled), and derive
the two-chart model of Y (source chart (u,v), M-chart (u,w), v = u^(e-1) w + gamma(u), gamma in
u^-1 C[u^-1]) for reduced M. Checkpoint (30 min): verify (a)-(c) fail on PP (b_2(Y) = 0, Y = A^2)
and are consistent with the mu = 3 calibration data in R/orevkov-chau-calibration. Controls: PP,
C3 (no surface theorem), RK (Y\M != A^2), Vitushkin (Y not algebraic). Consumer: the A1 lane
(bidegree exclusions now carry the fibre shape) and R4 (residue degree vs deg(y|_M)).

T3 (sonnet, computation, R6). Files: T/30 sections 2-3 and its C/121 correction paragraph,
C/121, C/145-146, T/sage/mprime_certificates.sage. Implication: on the special-infinity stratum
a_5 = 0 of type (4,6) (exponent 9/2), a JOINT family (not fixed-p) in which the non-birational
locus has codimension >= 2 in the u-quotient lets Lemma L transport the certified universal group
to every member; then the I = 1 class of R6(a)/(b) is abelian and excluded by the fixed-sheet
argument, or the stratum is shown to be where nonabelian members live. Checkpoint (30 min): the
codimension of NB_k inside the joint (a_5 = 0) parameter space, by the T/30 parametrization
(sympy dimension count, k = 2 and 3). Control: the fixed-p slice (T/30 says codimension 1 there;
the count must reproduce that failure). Consumer: C_20260922_SI_* chain.

Not proposed: pi_1 scans of curves in registry CLOSED cells; the acnode clause; a class II lane.
