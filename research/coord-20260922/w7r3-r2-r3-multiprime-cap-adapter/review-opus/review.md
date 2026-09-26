# Fresh review: CAP_hM (simultaneous marked-cap adapter for hM missing primes)

- VERDICT: INDEPENDENT-PASS-WITH-SCOPE. The producer lemma CAP_hM holds for every hM>=1 under its stated card hypotheses. FIRST BAD BRIDGE: none.
- FROZEN INPUTS: base 827092b880452a8117444864cf4b86f4e44c39db. proof.md sha256 7903847d68615981ef644af30280b8113e536b706bde990708b2584a4d960707. check_hm_models.py sha256 0289823839f9ca17a4c8a2ecc4ae4f5dad31ecabf240c9b9d75afd7100c4099b.
- SCOPE: actual source with X=A2 open in Y. Y is smooth. Y\X consists of hM disjoint smooth A1s, each of residue degree one. C is complete, irreducible and coprime with 2<=r<s. The lemma is a producer only. Its consumer is the two-prime Stein node at hM=2; there is no consumer at hM>=3.
- DEPENDENCIES (all IPWS, all hM-free as I checked them): MP s.1-2 (Luna review), adapter s.1-3 (cap-contract-second), C/126 (01 s.1-3), C/201-202, and 03 Lemma A/B.
- ORACLE: review-opus/oracle_corner.py uses a different code path from the author's. It builds real projective corners (e in {1,2,3}, b in {-1,0,1,2}) and derives k with no adjunction input. PASS 12/12. It also checks Danielewski hM=4 over F_13. PASS.
- CHECKER DEFECT (non-fatal): the author's "adjunction" leg is tautological. It sets k=eb+r+s-1 and then tests k-r-s-1==eb-2. Only the Jacobian leg of that script is a real test.
- CONTROLS: Briancon and Henon fail at row 0. PP and RK fail at C/201-202 (no S3 or QHS boundary), so rows 2b and 4 are unavailable. C3 fails at rows 2a/4/6, which are statements about surfaces. The affine two-prime control fails at row 5 (div omega is not supported on the M_j).
- NON-CLAIMS: Y smooth, M_j smooth, residue one, hM>=3 consumer, JC2. None of these is derived here.
- NEXT: the coordinator may read the two-prime node's "marked-cap/source-boundary interfaces" boundary as discharged by MP s.2 + adapter s.1-3 + C/126 + C/201-202 + 03.
- REVIEWER: fresh Opus agent, not the author. I did not edit the author files.

## 1. Reconstruction (independent, row by row)

**Rows 1 and 2a (completion, connected infinity).** T is the normalization of P2 in L. Normalization commutes with restriction to A2, so T|A2=Y. Y is smooth, so every centre needed to resolve T lies over L_inf, and pi_bar^-1(A2)=Y holds literally.
B=pi_bar^-1(L_inf) is the support of a nef and big divisor, so B is connected by the Hodge index theorem. No prime count enters. Adapter s.1-2 already has this; I re-derived it.

**Rows 2b-2d (one-ended, disjoint Mbar_j).** E_full=V-X, and X=A2. So the plumbing boundary is S3, and E_full is a tree of P1s.
Each Mbar_j has positive intersection with pi_bar^*L_inf (projection formula). A vertex outside a connected subtree has one edge into it. Finite intersections Mbar_i∩Mbar_j are excluded by hypothesis and by C/126. C/126 is stated and argued for an arbitrary union M of primes.
In an SNC divisor at most two components pass through a point, so two closures cannot share a point of B. Residue degree one and M_j=A1 give M_j ≅ C^nu, so the pole orders at the end are exactly r and s.
**Row 3.** The embedded resolution has centres on V-Y only, and the finite union now includes all Mbar_j. **Row 4.** B ∪ U Mbar_j is the full boundary of the original A2, so the boundary is S3. All of rows 2b-4 hold for any hM.

**Rows 5-6 (corner and k).** I re-derived these without taking the packet's route.
- Near the corner, 1/Q is the pullback of a local equation of L_inf, and only E1 passes through the corner. So 1/Q = u^n·unit, and restricting to Mbar forces n=s. After taking an s-th root, Q=u^-s.
- P/Q is regular there, so P=u^-s v with v=u^(s-r)A0(u)+w h. Then dP^dQ = s u^(-2s-1) d_w(wh) du^dw.
- div(omega)|_Y = sum_j (e_j-1)M_j. This holds because omega is Keller-nowhere-zero on X, K_Y is a divisor on smooth Y, and the ramification is tame. At the corner the form is u^A w^(e-1)·unit, so wh = c u^(A+2s+1) w^e·unit. This gives P=u^-r(A0+u^k w^e) with k=A+r+s+1. No condition on v beyond regularity is needed.
- Adjunction on Mbar_j (Mbar_j^2=-b_j) gives A=e_j b_j-2. It uses that no other Mbar_i meets Mbar_j, which is row 2c. Hence k_j=e_j b_j+r+s-1, and regularity of v gives k_j+s-r>=0. Everything is per corner.
- The same A0 serves every corner: u_j restricted to Mbar_j equals zeta·tau, where tau is the end parameter of C, and u_j -> zeta^-1 u_j aligns the corners.
- Oracle check of k, which does not assume the adjunction step. Source (x,y) -> (x,y^e), followed by the target automorphism (q+p^3, p+(q+p^3)^2), so r=3 and s=6. The corner is taken on P2 and after n corner blowups (b=n-1). The lowest term of P·u'^r - A0(u') is always u^(eb+r+s-1) w^e/6. That is 12/12 cases, covering b=-1..2 and e=1..3, including e=1.

**Row 7 (one isotopy, one flow, radii).** The target isotopy A_t=(1-t)A0+tA0(0) lives on the one tube around the single end of C. Coprimality separates the s root disks, and every corner lands in that labelled tube because the A0 is the same.
H0=H=-2s log|u_j| is prescribed on hM disjoint patches. Several patches may lie on one component E1, but they use disjoint coordinate patches, so they do not conflict. Z_t=-qV0/d(H0+tq)(V0) then vanishes on every corner.
The common delta=c eps^N with N>max_j(k_j,0), together with rho_j=(delta eps^-k_j)^(1/e_j), is written for any finite family. The Mbar_j are one-ended P1s, so their parts outside N_B are disjoint closed disks, and N_B ∪ U N_Delta_j is a regular neighbourhood of E_full. None of this depends on hM. MP s.2 (Luna s.2) states the same thing for hM=2, in words that do not use hM=2.

**Row 8 (trivial fibre action and slope).** I checked the Euler identity 1 = mu chi(A2-C) + d chi(C-Sing C) + sum n_p for any hM, as follows.
- Over c in C_reg, the local group is Z, so each point y over c has a cyclic local cover of index e_y, and sum e_y = mu. Points of X have e_y=1. Each M_j contributes exactly one point, because M_j -> C^nu is an isomorphism, with index e_j.
- So X∩pi^-1(C_reg) -> C_reg is a d-sheeted covering with d=mu-sum e_j. Retained curves can meet M_j only over Sing C, which agrees with 01 s.3 (L).
- o divides mu, d and every n_p, so o=1. The lift of h is then closed, e_j divides k_j, and e_j divides r+s-1. This gives lambda_j = d0_j - b_j m_j = a_j m_j - h with a_j=(r+s-1)/e_j.
- The literal failures 8a and 8b of the one-prime RO text are real. MP s.1 replaced them with R_0, and that replacement does not use hM=2. I agree with the table.
Side facts: chi(Y)=1+hM, Pic Y=Z^hM (units of A2 are constant) and pi1(Y)=1. They are correct and not load-bearing. They match the F_p counts p^2+hM p, which I checked independently at hM=4 and p=13.

## 2. Applicability to an actual plane Keller pair

Carrier: Y is the actual integral closure, with X=C^2 ∪ Z in the frontier notation and Z=U M_j. G0 (IPWS) gives Z A1-normalized, and C/126 gives the one-ended, pairwise-disjoint structure.
The lemma does not produce smooth M_j, smooth Y, residue degree one, or a bound on hM. These remain hypotheses owned by R4/R5 and admission, and the author says so. No hypothesis is smuggled in.
The Keller input enters only at row 5 (div omega = sum(e_j-1)M_j) and row 8 (Euler identity, étale covering). Rows 1-4 and 7 are pure geometry, as the Danielewski and affine controls show.

## 3. Controls (where each one fails)

- Briancon: there is no mate, so no Y. It fails at row 0. Henon: mu=1, C is empty and hM=0, so every row is vacuous. It fails at row 0.
- C*xC (PP) and RK: X is not A2, so C/201-202 gives no S3 or QHS boundary, and the tree argument of C/126 (rows 2b and 4) fails.
- C3 control: Y is a 3-fold, and rows 2a, 4 and 6 (Hodge index, surface plumbing, adjunction on a curve) have no analogue.
  So the dimension-two input is the S3 tree boundary of A2 together with curve adjunction.
- Affine two-prime control: Y={xz=y(y^2-1)}. It passes rows 1-4 and 7 and fails row 5 on the retained critical divisors, so the lemma cannot exclude it.

## 4. Minor defects (none blocks the verdict)

1. The adjunction leg of check_hm_models.py is circular (see the card). My oracle supplies the missing real test.
2. Row 8c quotes the RO notation (Delta_y, "(F) gives o|1"). The clean hM-free statement is the MP s.1 Euler identity reconstructed above. It would be better to cite that.
3. The phrase "Danielewski" is loose: xz=prod(y-i) is a Danielewski-type surface of degree one. The model is correct as stated.

Rerun the oracle with `timeout 120 python3 review-opus/oracle_corner.py` (about 20 s, prints ALL PASS).
