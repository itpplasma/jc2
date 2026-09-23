# Coverage refresh (23 September 2026): RED cells R1-R7 and G0 after rounds w7r1-w7r3

Base: `main@1a5f2e1b` (= origin/main at writing). Predecessor:
`06-coverage-refresh-20260922.md` section 9 (RED set R1-R7 + G0). Coverage
worker record; no graph status is changed here. Status key: IPWS =
INDEPENDENT-PASS-WITH-SCOPE, AP = AUTHOR-PROOF, COND = CONDITIONAL, ECS =
EXACT-COMPUTATION-SCOPED, QC = QUOTED-CHECKED. `R/` = `research/coord-20260922/`,
`P2` = `research/frontier-prompts-20260921/R1-TUBE/multi-prime-stein-e7d79aad-astra/`,
`S1` = `research/frontier-prompts-20260921/R1-TUBE/rank-zero-source-ee44446a-astra/`,
`RO` = `research/frontier-prompts-20260921/R1-TUBE/rank-one-normalizer-2d525063-astra/`.

Frozen inputs rechecked against the review digests: CAP_hM proof.md 7903847d,
T_hM proof.md cf172fab, `P2/proof.md` a17c1a14 (sha256 prefixes).

## 1. Leaves that moved (with citations)

| cell | before (FA/06) | now | evidence |
|---|---|---|---|
| G0 | AUTH | CLOSED [IPWS] | `R/g0-closure-review/review.md`, node `C_20260923_G0_COMPLETE_DIVISOR_A1_NORMALIZED`; common coprime type add-on `review-g0-astra-20260923/review.md` [IPWS, rests on QC `CHAU04-T1`]. Correction recorded there: Z_i has normalization A1 but need not be isomorphic to A1 (unibranch, possibly cuspidal). |
| R1 (1p, any I) | COND on H_cap(I>=2) | EXCLUDED at SP1-SP3 scope [IPWS] | `R/w7r2-r1-yside-fibration-cap/review-opus/review.md` (CAP and SP4' are I-free; "leaf I.MB2.cop.rigid.1p loses its only COND item"), consumer `C_20260921_R1_SMOOTH_ONE_PRIME_STEIN_TRACE_EXCLUSION` [IPWS]. Second producer: CAP_hM at hM=1. |
| R2 (2p) | COND on simultaneous cap | EXCLUDED at SP scope by composition [IPWS producer + IPWS consumer] | CAP_hM review (`.../review-opus/review.md`, NEXT line: the coordinator may read the two-prime "marked-cap/source-boundary interfaces" as discharged) + `C_20260921_R1_SMOOTH_TWO_PRIME_STEIN_TRACE_EXCLUSION`. Table 3.2. |
| R3 (hM>=3) | RED (no adapter, no consumer) | EXCLUDED at SP scope by composition [IPWS producer + IPWS consumer that is COND on exactly that producer] | CAP_hM [IPWS] + T_hM `R/w7r3-r3-multiprime-stein-trace/review-opus/review.md` [IPWS; "source exclusion stays CONDITIONAL on that interface"]. Table 3.3 finds every interface clause supplied. |
| R6(a) | RED | narrowed [IPWS] | `R/w7r3-r6a-cap-si-scope-audit/review-opus/review.md`: every contract clause consumed by the SI chain holds without SP2 (coprime), given SP1, SP3, C/201-202, C/126; Lemma A' proves the two-pair cable end when gcd(m',j)=1 (every prime m', including (4,6)). |
| R6 (4,6) level 1 | -- | evidence only [ECS, unreviewed] | `R/w7r2-r6-46-joint-family-codim/proof.md`: codim NB_2 = 4 >= 2 (Lemma L hypothesis); scripts left in `/tmp`, not in the repo. |
| R7 E=1 | RED | narrowed [IPWS] | `R/w7r1-r7-e1-reducible-w/review-opus/review.md`: Theorem P, Lemma T, Corollary R exclude E=1 unions W = Gamma_j0 u W' whose parts are separated at infinity (or one coprime type with distinct kappa); Theorem C passes after a scope fix. |
| R7 E=0 | RED | necessary condition [IPWS] | `R/w7r1-r7-e0-meridional-rank/review-opus/review.md`: Theorem 1' (rho factors through O(W); meridional rank >= mu-1); RED-mu6 needs mr(pi_1(C^2\C_1)) >= 5. NN criterion closes nothing. |
| R7 (6,9) member | RED | killed [ECS pi_1 = Z, unreviewed, + IPWS Theorem 1' abelian case] | `R/w7r2-r7-mu6-reflection-rectified/proof.md` (Lemma R is AP via AMS, QC at theorem level; no review file). |

Not moved (AP, no review on file), in `research/connector-20260923/`:
`y-normalizer-constraints/central_fibre_residue.md` (Theorem R: every missing
residue degree is one for complete irreducible coprime C, without smoothness
of Y or M_i) = proposed R4 closure; `many_prime_cap.md` and
`seifert-cap-amplification/` = all-hM alternatives overlapping CAP_hM/T_hM.
The w7r1 polycurve search did not reach checkpoint 2. The F-hedge lane
(`F_20260923_*`, IPWS) is a counterexample search, not a coverage cell.

## 2. Refreshed status of every former RED cell

* **G0.** CLOSED [IPWS]. Nothing remains for coverage. The coprime-type
  package stays on QC `CHAU04-T1`; `R19_NONPROPER_PRIMARY` is unchanged.
* **R1** (hM=1, Y smooth, M=A1, f=1, coprime, any I). EXCLUDED at SP1-SP3
  scope [IPWS]. Remaining obligation: coordinator graph record only. The
  former smallest instance ((4,s), s in {5,7}, I=2) is excluded whenever it
  satisfies SP1-SP3; otherwise it falls into R4/R5.
* **R2** (hM=2). EXCLUDED at SP scope by composition of two IPWS items
  (table 3.2). Remaining: coordinator record of the composition.
* **R3** (hM>=3). EXCLUDED at SP scope by composition (table 3.3). The
  consumer is IPWS for "interface => no source"; the interface is the
  reviewed CAP_hM. The two reviews were frozen separately at 827092b8 and
  neither saw the other; the clause match is done here, not by a fresh
  reviewer. Remaining: coordinator record (optionally a fresh composition
  check) and a QC receipt for the Seifert classification of S3 (T_hM
  review remark 1, inherited from P2).
* **R4** (some f_j >= 2). RED. Remaining: an admission theorem f_j=1.
  Candidate: Theorem R of `central_fibre_residue.md` [AP]. Required: fresh
  review of its unit-longitude coefficient and residue-cycle
  identification, without f=1 in the Euler step. Smallest undecided
  instance unchanged from FA/06: `I>=2`, some point with `b_y=2`,
  `I_out>=2`, and a prime of residue degree two.
* **R5** (Y singular, or some M_j not smooth). RED. No new producer. The
  G0 correction makes cuspidal M_j (normalization A1, unibranch singular
  point) an explicit sub-case. Remaining: a resolution/filling with
  canonical-class control that feeds an orbifold or rational-blowdown
  variant of the Stein trace. Smallest undecided instance unchanged: a
  cyclic quotient point of Y on M; first reviewed sector without derived
  smoothness is the `I=2` equality face (`mu=3e-1`, `d=2e-1`).
* **R6** (special infinity). RED, narrowed. (a) The contract clauses are IPWS
  without SP2. Still open: (a') producers of SP1 and SP3 at special infinity
  (w7r3-r6a first gap (ii): is `01-source-extension.md` s.2-3 coprime-free
  for the I=1 (4,6) class?), and cable ends with gcd(m',j)>1 (composite m',
  deeper iterated cables). (b) Unchanged: an original-source constraint that
  contradicts `n=e*S_edge/(B*S_edge-me)` in the all-X_j!=0 branch; the
  nine-sheet control agrees with CAP-SI, so (b) is still needed. (c) Unchanged.
  Smallest undecided instances: (a'),(b): the I=1 member class
  `(m'r,m's)=(4,6)`; (c): a rigid deepest `p=t^4+4t`-type member with two
  unibranch bad points. On the (4,6) level-1 stratum the Lemma-L codimension
  hypothesis holds [ECS, unreviewed]; its items (i) local triviality off
  Sigma and (ii) connected vertical divisors are unchecked.
* **R7** (intersecting nongraph unions). RED, narrowed. Remaining: based
  forest-aligned joint generation with the weighted budget, outside II.1,
  II.2.a, the closed subfamilies, and the E=1 unions separated at infinity.
  Smallest undecided (both in the mu=6 profile `((2,1),(1,1))`):
  - E=0: a joint-reflection C_1 = {g(x,y^2)=0} of degrees (2m,km), with m>=5
    and k>=3 odd. The first is (10,15) with 7 nodes. It needs U1
    (pi_1(C^2\C_1) abelian) or meridional rank <= 4. No m>=5 member has
    been built.
  - E=1: the shared-infinity datum mu=6, m=2, H=S_3, meridian types
    2 1^4 and 2 1^4.

## 3. Decisive matching check: does CAP_hM supply each consumer's interface?

CAP_hM = `R/w7r3-r2-r3-multiprime-cap-adapter/proof.md` s.1-2 [IPWS for
every hM>=1; review re-derives rows 1-8 hM-free, oracle 12/12 corners].
"Row n" = its table s.1. All three consumers take as hypotheses: C complete,
irreducible, coprime `2<=r<s`; Y smooth; M_j smooth; f_j=1. These are the
cell predicates and admission hypotheses, not interface clauses (see s.5).

### 3.1 One-prime consumer `C_20260921_R1_SMOOTH_ONE_PRIME_STEIN_TRACE_EXCLUSION` (S1 s.0)

| clause | supplied by | status |
|---|---|---|
| (H1) C complete irreducible, birational polynomial normalization, coprime, finite branches retained | cell predicate; completeness and A1 normalization by G0 | hypothesis / IPWS |
| (H2) Y smooth; Y\X one reduced M=A1; residue one | cell predicates | admission (R5, R4) |
| (H2) no isolated omissions; normal index e>=2 | automatic for affine open in normal Y (w7r2 review s.4); RO s.1 lines 60-63 (e=1 contradicts transitivity) | IPWS |
| C/201-202, C/126 | `C_20260921_ACTUAL_KELLER_SOURCE_INTERFACE`, `C_20260921_MISSING_BRANCH_SEPARATION` | IPWS |
| CAP: V, SNC B, Mbar meets B once, B u Mbar full boundary of X, separated retained ends | adapter s.1-4 (`C_20260921_R1_CAP_CONTRACT_ADAPTER`), I-free by w7r2 review s.2; CAP_hM rows 1-4 at hM=1 | IPWS |
| literal corner, k=eb+r+s-1 | adapter s.5-6, `03-marked-collar-repair.md` eq. (0); CAP_hM rows 5-6 | IPWS |
| marked disk cap (03 Lemma A/B: isotopy, collar flow fixing the corner) | `C_20260921_R1_SMOOTH_PRIME_CAP`; CAP_hM rows 7a-7d | IPWS |
| SP4' retained deck, rho(h_t)=1 | RO s.1 (I-free: w7r2 review s.3); CAP_hM row 8 | IPWS |
| (0.1) a=1, e=2AB-A-B-1, E_fill=-1/(AB), lambda=m_M-h | RO s.1, s.4, s.5 degree-free corollary (review followup, H3-free); slope form also CAP_hM row 7e | IPWS |
| B4 core, one 2-handle, framing, Stein Chern, trace inequality | S1 s.1-4 | IPWS (consumer) |

**First unsupplied clause: none.** Only the admission hypotheses remain.

### 3.2 Two-prime consumer `C_20260921_R1_SMOOTH_TWO_PRIME_STEIN_TRACE_EXCLUSION` (P2 s.0-6)

| clause | supplied by | status |
|---|---|---|
| hyp. 1-2 (C complete irreducible coprime; Y smooth; exactly two smooth residue-one primes) | cell partition hM=2 + predicates; G0 | admission (R5, R4) |
| C/201-202 (open immersion, full boundary); C/126 (disjoint, A1, one infinity attachment) | `C_20260921_ACTUAL_KELLER_SOURCE_INTERFACE`, `C_20260921_MISSING_BRANCH_SEPARATION` | IPWS |
| s.1 o=1 with retained R_0; d+2 tori | P2 s.1 (Luna review s.1); CAP_hM row 8 | IPWS |
| s.2 one V, pi_bar^-1(A2)=Y, B connected, Mbar_i one transverse attachment, disjoint, distinct attachment points | CAP_hM rows 1, 2a-2d, 3 | IPWS |
| (2.1) div omega = sum (e_i-1)M_i | CAP_hM row 5 | IPWS |
| (2.2) corners with the same A0, k_i=e_i b_i+r+s-1, k_i+s-r>=0 | CAP_hM rows 5-6 (reviewer re-derivation + oracle) | IPWS |
| one target isotopy and one collar flow Z_t fixing both corners; (2.3) common delta, radii, one target tube; N_B u N_Delta_1 u N_Delta_2 regular neighbourhood of E_full | CAP_hM rows 7a-7d | IPWS |
| (2.4) lambda_i=a_i m_i-h, a_i=(r+s-1)/e_i in Z>0 | CAP_hM row 7e + row 8 | IPWS |
| s.3 pair-level B4, two 2-handles, (3.3), Stein core; s.4-6 lattice, Chern, adjunction | P2 s.3-6 | IPWS (consumer) |
| boundary phrase "marked-cap/source-boundary interfaces" | the rows above; CAP_hM review NEXT line licenses this reading | IPWS |

**First unsupplied clause: none.** Only the admission hypotheses remain.

### 3.3 hM>=3 consumer T_hM (`R/w7r3-r3-multiprime-stein-trace/proof.md` s.0)

| clause | supplied by | status |
|---|---|---|
| C complete irreducible coprime; Y smooth; hM>=3 disjoint smooth residue-one M_j=A1 | cell partition + predicates (CAP_hM uses the same hypotheses) | admission (R5, R4) |
| C/201-202 + C/126 | as in 3.2 (C/126 argued for any number of primes) | IPWS |
| Step 0: o=1; d+hM tori; one torus per M_j of length e_j, kept when e_j=1 | P2 s.1, count-free (T_hM review s.1); CAP_hM row 8 (8a-8c replacements) | IPWS |
| one completion V; hM disjoint one-ended Mbar_j meeting B once | CAP_hM rows 1-3, 2b-2d | IPWS |
| one target isotopy and one source level flow fixing all hM corners | CAP_hM rows 7a-7b | IPWS |
| (H.1) lambda_j=a_j m_j-h, a_j=(r+s-1)/e_j in Z>0 | CAP_hM row 7e and Lemma CAP_hM (same objects and sign as P2 (2.4)) | IPWS |
| missing tori over one target tube; N_B u (U N_Delta_j) regular neighbourhood of E_full | CAP_hM rows 7c-7d | IPWS |
| pair-level B4 W_X=V-int N(E_full) with hM 2-handles along K_j | P2 s.3 (count-free: T_hM review, dependency line) applied to CAP_hM's (V, E_full), which is boundary-only and SNC (rows 3-4) | IPWS |
| (H.2) c_j=1-e_j | CAP_hM row 5 (div omega = sum (e_j-1)M_j); T_hM review s.1 | IPWS |
| Stein core W_Y, H2=Z^hM on the Sigma_j | P2 s.3, count-free (T_hM review s.3) | IPWS |
| Seifert fibrations of S3: base S2, <=2 exceptional fibres | standard; quoted without its own receipt (T_hM review remark 1; also in P2 (4.2)) | receipt missing |
| Forstneric 2003 App. Thm II | QC in P2 | QC |

**First unsupplied clause: none mathematical.** The first open item is
bookkeeping: a QC receipt for the Seifert classification of S3, which the
reviewed two-prime node already uses unrecorded.

**Verdict.** CAP_hM supplies exactly each consumer's interface at its own
count: hM=1 (rows 1-8, with RO s.4-5 for (0.1)), hM=2 (the P2 s.2 rows),
hM>=3 ((H.1), (H.2), pair-level B4, Stein core). No clause lies outside
CAP_hM, the count-free P2 sections, and C/201-202 + C/126. So the smooth
residue-one sector of I.MB2.cop.rigid is excluded for every hM>=1: IPWS at
hM=1, a composition of IPWS items at hM>=2 (coordinator record pending).

## 4. New exact RED set

* **R4** residue degree >=2 (every branch with a missing prime, including
  coprime irreducible). Consumer: the f_j=1 hypothesis of all three Stein
  consumers and of the SI chain (SP3). Candidate closure: Theorem R [AP],
  review needed.
* **R5** Y singular, or some M_j singular (cuspidal, with normalization A1).
  Consumer: an orbifold or rational-blowdown Stein trace. Smallest: a cyclic
  quotient point on M; the I=2 equality face.
* **R6** special infinity: (a') SP1/SP3 producers at special infinity, and
  cable ends with gcd(m',j)>1; (b) the B!=0 edge relation; (c) protected-rigid
  nonprimitive I>=2. Smallest: I=1 (4,6); a deepest `t^4+4t` member.
* **R7** intersecting nongraph unions outside the closed subfamilies and the
  E=1 unions separated at infinity. Smallest: the (10,15) joint-reflection
  C_1 (E=0), and the E=1 shared-infinity mu=6, H=S_3 datum.
* **Records and reviews (no new mathematics).**
  (i) Coordinator graph nodes for the 1p/2p/hM>=3 exclusions at SP scope
  (section 3), optionally with one fresh composition check.
  (ii) A QC receipt for the Seifert classification of S3.
  (iii) The review items of FA/06 section 9: `02` Theorems A/B if used;
  `cross_model_review:` of the final closure including
  `DEGREE_ONE_FOUR_IDENTITIES`; K1-K5.
  (iv) Commit the w7r2 (4,6) codim scripts (now in `/tmp`) if used.
Removed from RED: G0, R1, R2, R3.

## 5. Remaining admission hypotheses

On the coprime irreducible branch, exactly three admission hypotheses of
the Stein consumers remain: **Y smooth, every M_j smooth (= A1), every
residue degree f_j = 1**. Their complements are **R5** (Y, M_j smooth) and
**R4** (f_j=1). No reviewed theorem derives them beyond the I=1 source
extension; G0 gives only M_j^nu = A1. If Theorem R passes review, only R5
remains on this branch. At special infinity the same SP1/SP3 are R6(a').

## 6. Non-claims

This file changes no graph status and reviews nothing. The section 3 match
is a coverage reading of two separately frozen IPWS reviews. It is not a
fresh review of their composition. All connector packets of 23 September
stay AUTHOR. The "smallest undecided instances" are the smallest found in
the records, not certified minima. JC2 remains OPEN.
