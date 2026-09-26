# CAP_hM: the simultaneous marked-cap/source-boundary adapter holds for every number hM of missing primes

- CLAIM (CAP_hM): take the actual Keller source (R=C[P,Q] in S, A the integral closure, X -> Y open, pi finite) with C complete, irreducible and coprime (2<=r<s), Y smooth,
  and Y\X = M_1..M_hM (hM>=1) disjoint smooth A1 of residue degree one, with C/201-202 and C/126. Then one boundary-only SNC V has disjoint one-ended Mbar_j=P1, separated ends and S3 plumbing.
  Each corner is literal, k_j=e_j b_j+r+s-1, and one isotopy and one collar flow fix all corners. SP4' holds, and lambda_j=a_j m_j-h with a_j=(r+s-1)/e_j.
- STATUS: AUTHOR-PROOF (composition audit of reviewed arguments; fresh review required). At hM=2 every step is already in multi-prime proof.md s.1-2, reconstructed by the Luna review s.1-2.
  Danielewski hM=2,3 models and the per-corner algebra are EXACT-COMPUTATION-SCOPED (check_hm_models.py, two methods).
- BASE: 827092b8 (main, dirty tree; no tracked file edited). This worker writes only this directory.
- DEPENDS-ON: C_20260921_R1_CAP_CONTRACT_ADAPTER s.1-6 (IPWS), shown I-free by w7r2 (IPWS); C_20260921_MISSING_BRANCH_SEPARATION (C/126, IPWS, any number of primes);
  C_20260921_ACTUAL_KELLER_SOURCE_INTERFACE (C/201-202, IPWS); C_20260921_R1_SMOOTH_PRIME_CAP (03 Lemma A/B, IPWS at SP1-SP4); the source Euler identity (F), review-source-index-663c97d4 s.4.
- CONSUMER: C_20260921_R1_SMOOTH_TWO_PRIME_STEIN_TRACE_EXCLUSION (hypothesis = CAP_2): cell 2p is excluded once this composition is reviewed. For hM>=3 this is only the producer half of R3; the consumer is owned elsewhere.
- CONTROLS (fail line): Briancon and Henon fail at row 0 (no mate, no Y; Henon has hM=0). C*xC and RK have X != A2, so they fail at row 2 (C/126 needs the S3/QHS boundary) and row 4.
  C3 control: Y is a 3-fold, so the Hodge index in row 2 and the surface plumbing in row 4 fail. The affine two-prime control passes rows 1-4 and 7a, and fails row 5 through retained critical divisors, then row 8.
- FIRST GAP: no mathematical gap found. The remaining steps are bookkeeping and review. (i) A fresh review of table s.1, chiefly rows 1 and 3, which the multi-prime packet compresses to one sentence,
  and the hM>=3 extension. (ii) The coordinator must decide whether the two-prime node's phrase "marked-cap/source-boundary interfaces" means more than C/201-202, C/126 and multi-prime s.2.
- NON-CLAIMS: this does not derive "Y smooth", "M_j smooth", "hM primes" or "residue one" for any source (those belong to R4/R5/admission). It gives no hM>=3 consumer and no JC2 claim.

## 0. Answer to the reading question (why is 2p still COND?)

multi-prime-stein proof.md s.2 (lines 79-220) proves the simultaneous adapter at hM=2. It gives one completion V, two disjoint one-ended Mbar_i, the corners (2.2) with k_i=e_i b_i+r+s-1, one target isotopy and one collar flow Z_t vanishing on both corners,
and the common radii rho_i=(delta eps^-k_i)^(1/e_i) with slopes (2.4). The review (review-luna-multi-20260921/review.md s.1-2, lines 60-175) reconstructs both s.1 and s.2.
Its verdict (line 408-410) nevertheless says "conditional on the reviewed C/201--202, C/126, and marked-cap/source-boundary interfaces". The one-prime Stein node carries the same wording (proof-graph boundary). That is inherited boilerplate: it names the INPUTS reused at their reviewed scope.
The inputs are actual-source S3 (C/201-202), tree and one-attachment (C/126), and the Lemma A/B mechanism of 03. It does not name an unproved step. FA/06 line 121 ("No source-to-cap adapter for the simultaneous two-prime cap is recorded") overlooks s.2.
The real remaining scope question has two parts. (a) Were the compactification clauses (adapter s.1, s.3), stated in one sentence in multi-prime s.2, scoped to I=1? No: w7r2, reviewed IPWS, shows they are I-free. (b) Are they hM-free? The table below checks this.

## 1. Table: every step, where hM=1 enters, hM-prime replacement

A = review-cap-contract-second (adapter) section; 03 = 03-marked-collar-repair.md; RO = rank-one-normalizer proof.md s.1; MP = multi-prime proof.md.

| # | step | where hM=1 is used (line) | hM-prime replacement | status |
|---|---|---|---|---|
| 0 | hypotheses SP1-SP3 | "one reduced M=A1" (A lines 70-73, 03 lines 13-18) | assumed: M_1..M_hM disjoint smooth A1, each f_j=1 | hypothesis |
| 1 | A s.1: projective normalization T, resolve over L_inf only, pi_bar^-1(A2)=Y | none (uses Y smooth only) | verbatim | hM-free |
| 2a | A s.2: supp(pi_bar^*L_inf) connected (nef+big, Hodge index) | none | verbatim | hM-free |
| 2b | A s.2: "Mbar is a vertex outside the connected subtree ... one edge" | one vertex Mbar | C/126 lines 78-90 do this for EVERY missing M_j. E0=supp(A) u {Mbar_j}, since a component not over L_inf is the closure of a curve in Y\X | hM-free (C/126) |
| 2c | Mbar_i vs Mbar_j | not present | an edge Mbar_i-Mbar_j, or a common point after SNC, closes a cycle with the connected subtree (C/126 lines 100-105; MP lines 97-98) | new, proved |
| 2d | Mbar=P1, pole orders exactly r,s | residue one of the one M | per j: f_j=1 and M_j=A1 give M_j -> C^nu an isomorphism | hM-free |
| 3 | A s.3: embedded resolution centred on S0-Y separates retained ends | none | the finite union now includes all Mbar_j | hM-free |
| 4 | A s.4: plumbing boundary of B u Mbar is S3 | "B u Mbar" | S-X = B u (U_j Mbar_j) is the full boundary of X=A2, and common resolution with source P2 gives S3 (PLANE) | hM-free |
| 5 | A s.5: corner, omega=u^A w^(e-1)V | "E1 the unique component meeting Mbar", "only divisorial factor E1 and Mbar" | per j: other Mbar_i miss the corner (2c). div omega on Y = sum_j (e_j-1)M_j (Keller on X) | hM-free |
| 6 | k=eb+r+s-1 by adjunction | K.Mbar = (e-1)(-b)+A | Mbar_i.Mbar_j=0 gives A_j=e_j b_j-2 and k_j=e_j b_j+r+s-1; k_j+s-r>=0 per corner | hM-free (checked) |
| 7a | 03 Lemma A: target isotopy fixing Q, eta | none (target only) | ONE isotopy serves all corners. Each corner maps into the SAME labelled (u,eta) tube, because f_j=1 gives the same A0 after u_j -> zeta u_j (MP lines 105-108) | hM-free |
| 7b | 03 Lemma B: norms with h0=-2s log abs(u), q=0 on "the M corner" | one corner | the hM corners sit at distinct points of B (2c). Choose the norms on disjoint patches and V tangent to all marked ends; then Z_t=0 on every corner | hM-free |
| 7c | 03 (6): "The missing component of pi^-1(T_0)", degree e | one missing component | hM missing components plus d retained ones, mu=d+sum e_j. Take a common delta=c eps^N, N>max(k_j,0), and rho_j=(delta eps^-k_j)^(1/e_j) | replaced (MP (2.3)) |
| 7d | 03: Delta=Mbar minus infinity disk is a closed disk; "single solid cap" | one end of the one Mbar | each Mbar_j has one end (2b), so there are hM disjoint disks Delta_j and hM caps. N_B u (U N_Delta_j) is a regular neighbourhood of the full boundary | hM-free |
| 7e | 03 s.3 slope: lift of h closed, so e divides k; lambda=d0-b h0 | trivial fibre action | per j: e_j divides k_j, and a_j=(r+s-1)/e_j (e_j=1 allowed, a_j=r+s-1) | hM-free given row 8 |
| 8a | RO (1.1): "one e-cycle and d fixed sheets", J=e-1, c=1 | one prime | FAILS literally (c=hM, J=sum(e_j-1)). Only (F) mu-1=e+sum Delta_y is used, with e=sum e_j, and (F) is hM-free (source-index s.4: "Several missing primes add") | replaced |
| 8b | RO: "R=Fix(rho(sigma))" | e>=2 (gate, one prime) | FAILS if some e_j=1: that missing sheet is sigma-fixed. Use the literal retained set R_0 of the peripheral tube (MP s.1, Luna s.1 lines 82-98) | replaced |
| 8c | RO: z central, orbits of length o, o divides mu, d, n_y, Delta_y, and (F) gives o=1 | none | o divides mu and d, hence e; Delta_y=mu-b_y e-n_y is divisible by o; (F) gives o divides 1 | hM-free |

No row fails without a replacement. The two literal failures (8a, 8b) sit in the rank-one deck step. The reviewed two-prime s.1 already fixes both, and its argument never uses hM=2.
The e_j=1 case needs care. The missing sheet then lies in Fix(sigma) but not in R_0, and it still carries a cap (MP lines 76-77).

## 2. CAP_hM (as far as the table allows)

**Lemma CAP_hM.** Under the card hypotheses, with hM>=1 arbitrary, there is one smooth projective V -> P2_target with these properties. pi_bar^-1(A2)=Y. B=V-Y is SNC.
The Mbar_j=P1 are pairwise disjoint and each meets B once transversally, at a point E1^(j) that is distinct for each j. Retained ends are separated by boundary-only blowups. The boundary of N(B u U Mbar_j) is S3.
In each corner, Q=u_j^-s and P=u_j^-r(A0(u_j)+u_j^k_j w_j^e_j), with the SAME A0, k_j=e_j b_j+r+s-1 and k_j+s-r>=0. One target isotopy Phi_t and one source flow Z_t identify the level with the plumbing and fix every corner pointwise.
The missing solid tori |u_j|=eps, |w_j|<=rho_j, eta=u_j^k_j w_j^e_j lie over one target tube, and the hM normal disk bundles cap them. rho(h_t)=1, and lambda_j=a_j m_j-h with a_j=(r+s-1)/e_j in Z_{>0}.

*Proof.* Compose rows 1-8 in order. Every row uses the plane (X=A2) only through C/201-202 (S3, rational tree) and uses Keller only through div omega|_Y=sum(e_j-1)M_j and (F). QED at AUTHOR level.

Side facts (not load-bearing): O(Y)* is inside O(X)*=C*, so the sequence O(X)*/O(Y)*=0 -> Z^hM -> Pic Y -> Pic A2=0 gives Pic(Y)=Z^hM, free on the [M_j].
chi(Y)=1+hM and pi1(Y)=1. Pic enters no row. The w7r2 "Pic(Y)=Z" was used only in its non-load-bearing fibration part.

## 3. Controls and models (fail line = table row)

- Briancon: there is no Keller mate, so no Y exists. It fails at row 0. Henon: mu=1, C is empty and hM=0. It fails at row 0 (rows 5-8 are vacuous).
- Punctured plane C*xC (PP): X != A2, O(X)* != C*, and the boundary plumbing has H1=Z rather than S3. C/126's tree argument (row 2b) needs a QHS boundary, so PP fails at row 2b and row 4.
- C3 control (docs/control-normalization.md): Y is a 3-fold. The Hodge index connectedness (row 2a) and the surface plumbing (row 4) are statements about surfaces, so it fails at row 2a.
- RK factory (unconventional/ideas.md s.3): Omega != C2, so X != A2. It fails at row 2b (C/126 needs the S3 boundary) and row 4. The argument needs the full plane.
- Affine two-prime control (MP affine-control.md): Y={xz=y(y^2-1)}, with M_+ and M_- disjoint. It satisfies rows 1-4, 2c and 7a-7d, because those are pure geometry.
  It fails at row 5: Jac=(3/2)x(3x^2t^2-1) vanishes on the retained M_0 and on {3x^2t^2=1}. So div omega|_Y is not supported on U M_j, the corner exponents and k_j fail, and (F) fails (row 8), since G is not a covering off a complete nonproper curve.
- Danielewski models (check_hm_models.py): Y_n={xz=prod_{i=0}^{hM}(y-i)} with hM=2,3. Y is smooth, and j(a,t)=(a,at,t prod_{i>=1}(at-i)) is an open immersion onto Y minus hM disjoint lines.
  Checked by Groebner plus exact inverse, and independently by F_p counts: |Y|=p^2+hM p, the image has p^2 points and the missing lines have hM p, for p=5,7,11. PASS.
  These models satisfy the geometric rows 1-4 without any Keller structure, so those rows cannot carry an exclusion. The Keller content is rows 5, 6 and 8, which is exactly what the Stein consumer evaluates.
  Per-corner check: dP^dQ = +-s e u^(k-r-s-1) w^(e-1) for random coprime (r,s), e in {1,2,3,5} and b in [-3,4]. PASS.

## 4. Status and next step

At hM=2, CAP_2 = MP s.1-2 (reviewed) + A s.1, s.3 (reviewed, and I-free by w7r2) + C/126 (reviewed, any hM). Once a fresh reviewer confirms table rows 1, 3 and 7b, this makes cell 2p EXCLUDED under C_20260921_R1_SMOOTH_TWO_PRIME_STEIN_TRACE_EXCLUSION.
For hM>=3, CAP_hM supplies the producer half of R3. The Stein-trace consumer at hM>=3 (hM handles, the lattice and adjunction) is open and owned elsewhere.
Rerun: `timeout 120 python3 check_hm_models.py` (under 10 s).
