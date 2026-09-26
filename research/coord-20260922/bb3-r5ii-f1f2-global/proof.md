# R5(ii) hM=1 F1 checkpoint: the delta budget plus a lens-space branched-cover count excludes (1,6,5,1,3,5,7,15)

- CLAIM. (K) The F1 tuple (A,g,D,|x|,r,s,e,mu) = (1,6,5,1,3,5,7,15) has no actual Keller source. Global input: delta(C) = 4 for the coprime (3,5) curve, NODE_FREE, and Sigma. These force the branch beta of C at z* = pi(z_s) into {A2, A4, A6, E6}. Local input: the germ (Y,z_s) -> (C^2,z*) is a branched cover of S^3 along K_beta whose total space is the lens space L(6,.) and whose meridian has type (7,1^c) with c >= 1. No such cover exists. (Z) Lemma Z: if e is prime and c >= 1, the fibre class of a torus-knot branch acts trivially. (S) Lemma S: for a torus-knot branch T(p,q) the cover then needs cyc(X)+cyc(Y) = e+1, with at most one short cycle.
- STATUS. K is AUTHOR-PROOF. It uses one EXACT-COMPUTATION-SCOPED value, H_1 = Z_3 for the unique A2 candidate (d=9); three concordant paths give it, see s.4. Z and S are AUTHOR-PROOF. The full scan d <= 15 is EXACT-COMPUTATION-SCOPED on two independent paths. SUPERSEDED at cell level: origin/main ed46542e (C_20260923_R5_ONE_PRIME_SINGULAR_SOLID_TORUS_EXCLUSION, Luna IPWS) closes all of t<=1, including F1, F2 and the edge (1,13,6,2,3,5,15,30), by Stein adjunction and fillings of RP^3. K is therefore an independent-mechanism cross-check for one tuple. It closes no new cell. No review exists.
- BASE: 3a495f80 (clean). origin/main is at cfc6e091, and no input file used here changed. This directory is the only place written. branched_lens.g sha 4c813aee5ae95ed4, pathB_bridge.py 2d400fa9a3416aad, f1f2_list.py 4bc44f77aba01b3b, run_checkpoint.g 417069322eb5838f.
- CELL: FA/08 RED R5 (positive-loss singular Y), R5(ii) hM=1, t<=1, D>=2, family F1 (bb1 Theorem F). FA/10 s.5 attack 6, Claude's part.
- MECHANISM: per-point Sigma plus the delta budget at z*, then a transitive knot-group representation whose branched cover is L(g,.). Lemma Z (the centre dies) makes the cover Seifert over a branched cover of S^2(p,q). Riemann-Hurwitz and the rule of at most two exceptional fibres give the count.
- DEPENDS ON: bb1 Theorem F (tuple data) and Lemma P (beta singular, c_s>=1, and meridian type (e,1^c) with the cover branched only along K_beta), both AP. bb2 Lemma H (d_s <= m(e-1)), AP, used only as a cross-check. gluing-two-branch Sigma, AP. C_20260921_R1_NODE_FREE_EXCLUSION, IPWS. delta(C) = (r-1)(s-1)/2 for coprime type (r,s) (w4r1 l.68; w9r3 review l.25). Also w9r1/w9r2 COND cell inputs, the B2 chart 1/g(1,-e) and torus-knot Seifert structure (classical).
- CONTROL C*xC: Sigma reads sum Delta = d and there is no T(r,s) end, so there is no delta(C) formula. It fails at s.1 line 1.
- CONTROL Danielewski A^2->Y_(l+1) (review-luna): the normalizer has no singular point z_s and g=1, so the lens test is vacuous. It fails at s.2 line 1.
- CONTROL fold cusp W=(z^3+wz,w): g=1, e=2, beta=A2, d=3. It passes s.2-s.3: the count 2+1 = e+1 holds, and the GAP scan gives H_1 = 0, i.e. S^3 = L(1,.) (checkpoint.log, last line). It fails only through g >= 2.
- CONTROL Briancon: there is no mate and no Y, so it fails at setup. The 3D control (docs/control-normalization.md) has link S^5, with no knot group and no lens space; it fails at s.2 line 1. RK maps: the source is not A^2, so chi(source) = 1 fails in Sigma at s.1 line 2.
- FIRST GAP: none for K inside its inherited scope. Family level: F1 with e = g+1 prime and a torus-type beta reduces to Lemma S plus |H_1| of a two-fibre Seifert space. The closed-form H_1 is not derived. Composite e (for example the edge, e=15) needs Lemma Z for a semiregular centre of order 3 or 5. Both are moot for t<=1 after ed46542e.

## 1. Global step: the delta budget forces delta(beta) <= 3

C is the complete non-proper curve, irreducible, of coprime type (r,s) = (3,5), with normalization M = A^1 (f=1). So delta(C) = (r-1)(s-1)/2 = 4 (the genus of T(3,5), or the arithmetic genus of the closure in P(1,3,5)).
Sigma (gluing s.2, with a Keller source so chi(source)=1): sum_z Delta_z = d-1 = mu-e-1 = 7, where Delta_z = mu - n_z - b_z e >= 0.
- b_z >= 3 would give Delta_z <= 15-21 < 0, so b_z <= 2 everywhere.
- NODE_FREE supplies a point z_1 with b = 2, and delta_{z_1} >= 1.
beta is the branch of C at z* coming from (M,z_s). It is singular by Lemma P.
- If z* = z_1, then delta_{z*} >= delta(beta) + (beta.beta_2) >= delta(beta) + 2, so delta(beta) <= 2.
- Otherwise delta(beta) <= 4 - 1 = 3.
The unibranch germs with 1 <= delta <= 3 are A2 = (2,3), A4 = (2,5), A6 = (2,7) and E6 = (3,4). A germ with two Puiseux pairs has delta >= 8 (semigroup <4,6,13>). Also c_s >= 1, and d_s = e + c_s <= mu gives 8 <= d_s <= 15.

## 2. Local step: the lens-cover criterion

Lemma P step 1 (AP) gives the following. Near z_s the cover is branched only along K_beta. The germ (Y,z_s) is normal, so its link is connected. So pi restricted to the link is a connected d_s-fold branched cover N_rho -> S^3 along K_beta = T(p,q). It comes from a transitive rho: G = pi_1(S^3 \ K_beta) -> S_{d_s} with meridian of type (e,1^c), where e = 7 and c = c_s >= 1. N_rho is the link of 1/g(1,-e), the lens space L(6,.): pi_1 = Z_6.
Write G = <x,y | x^p = y^q>, with x and y the cores of the two Seifert solid tori, fibre class h = x^p = y^q central, and meridian mu. Set X = rho(x), Y = rho(y), and M = rho(mu).
**Lemma Z** (e prime, c >= 1 => rho(h) = 1).
- z = rho(h) commutes with the transitive image, so it is semiregular. Its orbits, of size l = ord z, form a block system.
- z preserves the unique M-orbit S of size e, so l | e, i.e. l in {1,e}.
- Suppose l = e. Then S is a single block, and every other block consists of M-fixed points. So M fixes every block, and so does every conjugate of M.
- Meridians normally generate G, so rho(G) fixes every block. Transitivity then leaves one block, d = e and c = 0, a contradiction. So z = 1.
**Lemma S.** Let rho(h) = 1.
- N_rho is Seifert fibred with fibre degree 1 over the base B, the d-fold branched cover of S^2 with local monodromies X, Y, M.
- An X-cycle of length l | p lifts the order-p core to a fibre of order p/l (w9r1 s.3), and likewise for Y.
- An M-cycle of length k lifts the torus of T(p,q) to a k-fold torus with lattice <mu^k, h>. The filling slope mu^k meets h k times, so the core is exceptional of order k. The e-cycle therefore gives an order-e fibre.
- Cyclic pi_1 surjects onto pi_1^orb(B). So B = S^2 with at most 2 cone points, and at most one short cycle exists among the cycles of X and Y.
- Riemann-Hurwitz: 2 = cyc(X) + cyc(Y) + cyc(M) - d, and cyc(M) = d-e+1. Hence **cyc(X) + cyc(Y) = e+1.**
Calibration: family E (g=6, beta=(2,11), d=12) has X = 2^6 and Y = 11+1, so 6+2 = 8 = e+1 with fibres of orders 7 and 11. The fold cusp has 2+1 = 3.

## 3. Case analysis at e=7 (count = 8; at most one short cycle; d in [8,15])

- A4 (2,5): 7d/10 = 8, or (d+1)/2 + d/5 = 8 (7d = 75), or d/2 + (d-1)/5 + 1 = 8 (7d = 72). No integer solution.
- A6 (2,7): 9d/14 = 8, or 9d = 105, or 9d = 100. No integer solution. Independently, Sigma forces d_s in {13,14} (s.1 leaves only z* and one node), while H gives d_s <= 12.
- E6 (3,4): Y-cycles have length 4, 2 or 1. 7d/12 = 8, or 7d = 88 (X fixed point), 87 (Y fixed point) or 90 (Y 2-cycle). No integer solution.
- A2 (2,3): the only solution is d = 9, with X = 2^4 1 and Y = 3^3. N_rho is Seifert over S^2 with fibres of orders 2 and 7, i.e. a lens space. Its H_1 is Z_3, not Z_6 (s.4: one conjugacy class, three paths).
So no germ exists over any admissible beta, and the tuple is excluded (K). QED, within the inherited scope.

## 4. Computation (EXACT-COMPUTATION-SCOPED; logs in this directory)

Path A, GAP (branched_lens.g, run_checkpoint.g, checkpoint.log, 48 s):
- LowIndexSubgroups of G/<<mu^e>>, filtered to meridian type (e,1^c) with c >= 1.
- H_1(N_rho) by Fox calculus on the permutation representation, plus lifted meridian-power 2-cells, coker minus Z^(d-1).
- Cross-checks: Reidemeister-Schreier AbelianInvariants on the same subgroups agree. Braid-closure and <m,y|(ym)^p=y^q> presentations of T(2,3) and T(3,4) agree on e = 2..5, d <= 8.
- Calibration: the family-E germs appear with H_1 = Z_g (g = 2, 3, 6), and the fold cusp gives H_1 = 0.
- Result at g=6, e=7: no rep with H_1 = Z_6.
  - T(2,3), d <= 15: d=8 gives Z_12 and d=9 gives Z_3.
  - T(2,5), d <= 15: d=8 gives Z_5+Z_20 and d=10 gives Z_4 (3 reps).
  - T(2,7), d <= 12.
  - T(3,4), d <= 15: 61 reps, none Z_6.
Path B, Python (pathB_bridge.py; pathB_T2{3,5,7}.log, pathB_calib.log):
- Brute force over all b of cycle type (7,1^(d-7)) against a fixed 7-cycle a in the 2-bridge presentation (ab)^k a = b(ab)^k.
- Own Fox matrix, and sympy invariant_factors for the SNF.
- Covers T(2,3), T(2,5) and T(2,7) for every d in [8,15]. The solution counts equal the GAP classes times |C(a)| = 7(d-7)!, and all H_1 values agree.
- Calibration: the family-E germs, g = 2, 3, 6.
Path B is independent of GAP, of the braid presentation and of Lemmas Z/S. The full-range scans agree with s.3, which is a proof, on every case.
E6 has only path A as a computation, but s.3 excludes it by hand. The (2,3), d=9 value Z_3 is confirmed by GAP-Fox, GAP-RS and Python-Fox.

## 5. F1/F2 tuple list for the edge work (f1f2_list.py, f1f2_tuples.tsv, f1f2_list.log)

- Two paths: the closed form of bb1 Theorem F, and raw constraints with no ansatz on e or |x|. Both give 3935 equal sets (3521 F1, 414 F2, 4 edge), reproducing bb1's count.
- Columns: deltaC, the Sigma total mu-e-1, the beta budget deltaC-1, the edge flag, and whether the realised family-E germ (delta = g-1) fits.
- 37 tuples lie outside the E-germ budget. Among them are the checkpoint, (1,5,4,1,3,4,6,12) and the edge (1,13,6,2,3,5,15,30).
- At the edge (g=13, e=15, deltaC = 4) the same four branches remain. The Lemma S count with target 16 has no integer solution for any of them (by hand, as in s.3). The rho(h) = 1 step is open there, since semiregular centres of order 3 or 5 are not excluded for composite e.
- Moot for t<=1 after ed46542e. It is kept as a regression oracle.

## 6. Novelty, non-claims, next step

Grep of docs/results-registry.md shows no delta-budget coupling at z* and no lens-space branched-cover count. bb2 excluded only quasi-homogeneous germs, and ed46542e uses Stein/adjunction.
Non-claims:
- No new cell is closed.
- Nothing about hM >= 2, t = 2 or row 8c.
- The general F1 statement is not proved.
Reuse: the s.1-s.3 test needs only a singular normalizer point of type 1/g(1,-e), a torus-type image branch, and a delta/Sigma budget. It could therefore test the R5(ii) hM >= 2 survivors, for example (0,5,4,4,9,7,2,4,5), once their per-point budgets are fixed. That is the suggested consumer.
