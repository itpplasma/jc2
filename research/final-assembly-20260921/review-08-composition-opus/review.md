# Fresh review: FA/08 s.3 composition (CAP producers x Stein-trace consumers, hM=1, 2, >=3)

- (a) R1, hM=1: INDEPENDENT-PASS-WITH-SCOPE. (b) R2, hM=2: INDEPENDENT-PASS-WITH-SCOPE. (c) R3, hM>=3: INDEPENDENT-PASS-WITH-SCOPE.
- Scope for all three: an actual Keller pair X=A2 -> Y -> A2. C is complete and irreducible, with polynomial normalization of coprime degrees 2<=r<s (ordinary infinity). Y is smooth.
  Y\X = hM disjoint M_j ≅ A1, each of residue degree one (SP1-SP3). C/201-202 and C/126 are used at their IPWS scope. Any I, any rank at finite points, e_j=1 allowed for hM>=2.
- First bad bridge: none. Every consumer clause is supplied by a producer as its REVIEW scoped it (tables below). The conventions V, h, m_j, e_j, the sign of lambda_j and the one isotopy/flow agree verbatim.
- Seifert fact: QUOTED-CHECKED here. Geiges-Lange, Seifert fibrations of lens spaces, Abh. Math. Semin. Univ. Hambg. 88 (2018) 1-22, arXiv:1608.06844v2, p.5, Lemma 4.1 and Prop. 4.2 (S3 does not fibre over RP2). It is load-bearing in (a) (RO (4.2)), (b) (P2 (4.2)) and (c) (4.2').
- SP1-SP3: no hidden I=1 use. Coprime and f_j=1 are used only in their stated roles: one torus-knot end, one target tube with a common A0, and one torus per M_j.
- Controls: punctured-plane pairs, Danielewski A2 -> Y_(ell+1) and the C3 control each fail before any decisive step (s.5).
- Oracle: oracle.py. It checks the corner lattice (lambda=a m-h, 200 cases; the sign mutation fails 200/200), the corner volume order and the PP control. ALL PASS.
- Minor: the RO follow-up froze proof bytes b7d5afb8, but the repo holds 564f6d4b (the S1 review pin). C3 "fails at row 2a" is overstated. Neither blocks a verdict (s.6).
- Base e2358d0f (= origin/main). Frozen inputs: CAP_hM 7903847d, T_hM cf172fab, P2 a17c1a14, S1 703b9075, RO 564f6d4b (sha256 prefixes, rechecked). The verdicts do not cover R4-R7, special infinity, reducible C, or JC2, which stays OPEN.

## 1. Conventions reconstructed once (used by all three consumers)
Corner: B={u=0}, Mbar_j={w=0}, Q=u^-s, P=u^-r(A0(u)+u^k w^e). Keller gives div(dP^dQ)|_Y=sum(e_j-1)M_j. In u the volume order is k-r-s-1, and adjunction on Mbar_j (Mbar_j.Mbar_i=0, Mbar_j^2=-b_j) gives eb-2, so k=eb+r+s-1 (oracle part 2).
Target fibre on the tube at A_t=A0(0): u -> e^{-i th}u with eta fixed. So h_t=(-1,0) in (u, eta) coordinates, and its lift through (d0,h0) -> (1,k),(0,e) is h=(k/e)h0-d0. This lift is integral iff e|k, which o=1 supplies.
The finite frame w_f=u^b w gives the positive cap meridian lambda=d0-b h0=a m-h, with a=(r+s-1)/e and m=h0 the positive normal meridian of M_j.
This is literally RO (4.1)/03 s.3, P2 (2.2)-(2.4), CAP_hM rows 6/7e and T_hM (H.1). S1 (2.4) n=1-AB equals T_hM Q_ii=(1-Pi/a)/a at a=1.
V is in every case the normalization of P2_target in L, resolved over L_inf only and then resolved outside Y (CAP rows 1, 3 = adapter s.1, s.3 = P2 s.2 = S1 s.1). Different admissible V differ by boundary blowups, and the pair-level B4 lemma absorbs them.

## 2. (a) One prime: S1 (C_20260921_R1_SMOOTH_ONE_PRIME_STEIN_TRACE_EXCLUSION)
| S1 s.0 clause | producer, as its review scoped it | match |
|---|---|---|
| H1 C complete irreducible, coprime 2<=r<s, retained branches | cell predicate; G0 | admission |
| H2 Y smooth, one reduced M=A1, residue one, index e | SP1-SP3 | admission |
| no isolated omissions | complement of an affine open in normal Y is pure codim 1 (w7r2 review s.4) | yes |
| e>=2 | RO s.1: e=1 gives sigma=id, and the normal generation of pi1(A2-C) by a meridian contradicts transitivity (one prime only) | yes |
| 03 compactification and marked cap | adapter s.1-6 + 03 Lemma A/B, which the w7r2 Opus review shows are I-free (s.1-2); CAP_hM rows 1-7 at hM=1 as a second producer | yes |
| SP4 -> retained deck, rho(h_t)=1 | RO s.1 (follow-up PASS), I- and H3-free (w7r2 review s.3) | yes |
| (0.1) a=1, e=2AB-A-B-1, E_fill=-1/AB, lambda=m_M-h | RO s.4 and the s.5 degree-free corollary (H3-free, stated in RO lines 345-361) | yes |
Hidden I: RO removes {A,B}={2,3} (r,s)=(3,4), e=6 only through (3.1) d-1=I(e-1), which uses H3. S1 imports only the degree-free corollary, and S1 (4.2) 4g<=2 kills every coprime A,B>=2, including (2,3). So no I or H3 enters.
The w7r2 review s.4 already made this match. I reproduce it and find nothing further.

## 3. (b) Two primes: P2 (C_20260921_R1_SMOOTH_TWO_PRIME_STEIN_TRACE_EXCLUSION)
P2 s.2 PROVES its own two-corner adapter, and the Luna review reconstructs s.1-2. The Luna verdict is "conditional on the reviewed C/201-202, C/126, and marked-cap/source-boundary interfaces".
The only clauses P2 compresses to one sentence are pi_bar^-1(A2)=Y, B connected, one transverse attachment, and SNC separation of the retained ends. CAP_hM rows 1, 2a-2d, 3 supply them for hM=2. The CAP_hM review reconstructed these rows hM-free and is IPWS.
| P2 clause | supply | match |
|---|---|---|
| s.1 o=1 with R_0, d+2 tori (e_i=1 kept) | P2 s.1 (Luna s.1); CAP rows 8a-8c | yes |
| s.2 one V, B connected, disjoint one-ended Mbar_i, distinct attachment points | CAP rows 1, 2a-2d, 3; C/126 (any number of primes) | yes |
| (2.1)-(2.2) div omega, k_i=e_i b_i+r+s-1, k_i+s-r>=0, same A0 | CAP rows 5-6 (reviewer oracle 12/12); f_i=1 gives u_i -> zeta u_i with zeta^s=1 | yes |
| one isotopy Phi_t and one flow Z_t fixing BOTH corners; (2.3) common delta, rho_i | CAP rows 7a-7d. H0=H=-2s log abs(u_i) on disjoint patches, and the corners lie in the abs(Q)^2 cone since k_i+s-r>=0 | yes |
| (2.4) lambda_i=a_i m_i-h | s.1 above; CAP row 7e | yes |
Hence the "marked-cap/source-boundary interfaces" boundary is discharged. The CAP_hM review NEXT line licenses exactly this reading, and I confirm it clause by clause.

## 4. (c) hM>=3: T_hM
The T_hM review's IPWS covers the implication "interface => no source". Its interface is: one V; hM disjoint one-ended Mbar_j meeting B once; one target isotopy and one source flow fixing all hM corners; all tori over one target tube; (H.1); (H.2); pair-level B4 with E_full=B ∪ U Mbar_j.
| T_hM clause | supply | match |
|---|---|---|
| Step 0: o=1, d+hM tori, e_j=1 kept | P2 s.1 count-free (Euler identity + central fibre + R_0); CAP rows 8a-8c | yes |
| one V, disjoint one-ended Mbar_j, distinct points of B | CAP rows 1-3 (review s.1: SNC gives at most 2 components per point) | yes |
| one isotopy and one flow fixing ALL corners | CAP rows 7a-7b. Several patches on one E1 use disjoint coordinate patches (CAP review s.1, row 7) | yes |
| common tube, N_B ∪ U N_Delta_j regular nbhd of E_full | CAP rows 7c-7d (N>max_j(k_j,0)) | yes |
| (H.1) lambda_j=a_j m_j-h, a_j in Z>0 | s.1; CAP row 7e with e_j or k_j from row 8 | yes |
| (H.2) c_j=1-e_j | CAP row 5 + [M_i].Sigma_j=delta_ij from the core/cocore (P2 (3.3), count-free) | yes |
| pair-level B4 = V-int N(E_full) | P2 s.3 blowup comparison. It needs only V smooth projective with V-X=E_full SNC, which CAP rows 1-4 give | yes |
| Stein core W_Y, H2=Z^hM | P2 s.3 (f0+eps abs(i)^2), count-free | yes |
| Seifert S3: base S2, <=2 exceptional fibres | QC above. The base is S2 by construction (planar exterior base + disks), so only the "<=2" part is used | QC |
| Forstneric 2003 App. Thm II | QC in P2. S^2=2 already violates S^2<=-2 | QC |
The pattern completeness is mine. hM>=4 leaves >=2 regular caps (the annulus sphere has (S^2, c1)=(2,0)). hM=3 with two exceptional caps forces t=0 and L0=2ab+a+b, and then a|b-1, b|a-1 is impossible.
Also E_fill<0 for hM>=2, and |H1|=Pi abs(E_fill)=1 (order formula, reviewed in P2 (4.3)/RO (4.3)).

## 5. Controls (where each fails)
- Punctured-plane pairs u=z^m+w^2+w^3, v=w on C*xC (Jacobian m z^(m-1), oracle). C={u=v^2+v^3} is a coordinate curve of degrees (3,1), so H1 (2<=r) fails.
  Even without H1, the Euler step of P2 s.1 reads 0=0 (chi(X)=0, d=0), so o=1 is not forced. X is not A2, so C/201-202 (S3 tree), C/126 and the pair-level B4 also fail.
- Danielewski étale A2 -> Y_(ell+1) (Luna review: image Y minus a point, degree 2ell+1, target not A2). It fails at the first line: there is no finite pi to A2_target, no P2_target (CAP row 1), no (r,s) torus-knot exterior and no transfer (P2 s.1).
  CAP_hM's own Danielewski-type models {xz=prod(y-i)} pass the geometric rows 1-4 and 7 but carry no Keller data (rows 5, 8), so the exclusion rests on the Keller rows, as it must.
- C3 control (docs/control-normalization.md, a noninvertible Keller map with smooth normalization). It fails at P2 s.1/RO s.1 (no plane-curve torus-knot end with a central fibre), at (4.2') (the source end is S5, not a Seifert S3) and at the 4-dimensional trace/adjunction.
  Dimension-two property: the S3 Seifert end of a plane curve and 4-dimensional Stein-trace inequalities.

## 6. Non-blocking defects
1. RO provenance: the follow-up froze proof.md b7d5afb8 (20,483 B), which was never committed. The repo holds 564f6d4b (20,506 B, commit dc58ba61), and the S1 review pinned 564f6d4b.
   I read s.1, s.4, s.5 at 564f6d4b, and they contain the repaired text the follow-up quotes. The byte gap is unexplained. Record it when the node is written.
2. The CAP_hM and T_hM control lines claim that C3 fails at "row 2a (Hodge index)". Connectedness at infinity holds for affine varieties of every dimension >=2, so row 2a is not a dimension-two fail line. The real fail lines are those in s.5.
3. FA/08 table 3.3 "receipt missing": that receipt is now the QC above. The coordinator should record it on the P2 and T_hM nodes.
4. This review re-derives the composition. It does not re-review the internal proofs of RO, S1, P2, T_hM or CAP_hM beyond the steps quoted above.
Rerun: `timeout 120 python3 research/final-assembly-20260921/review-08-composition-opus/oracle.py` (a few seconds).
