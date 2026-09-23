# Dig crosswalk: existing tools per open cell, mechanism history, forgotten tools
23 Sep 2026, base `beb26c00` (FA/13 RED set), refreshed to `2a1f6807`. Built from the six miner reports here. V = source re-opened in this pass.
IPWS = INDEPENDENT-PASS-WITH-SCOPE, AP = AUTHOR-PROOF, ECS = EXACT-COMPUTATION-SCOPED. Evidence only; no status changes; JC2 OPEN.
`bb6-*` were committed in `17939892` (frontier-index one-liners) while this was written; "in flight" below means
the coordinator has not yet integrated them into graph or registry. **Miner correction:** three miners reported valuative-tree/log-discrepancy work as
"absent". It exists (section 2, M2). A new attack there must start from those results.

## 1. Open cells: what could bite (verified)
### Row 8c
(a) (N)/(1,9) j=2 shared-end leaf; smallest instance: two shared-end cubics.
- V `bb6-shared-end-cubic-pairs/proof.md` (AP; **Opus IPWS** in `review-opus/review.md`, in flight). For two (2,3) curves
  with a common end q, (B) of Thm SE holds for every pair, and (A) fails only on III*: equal kappa, y^2=x^3+p1x+q1 and
  (y-e0)^2=x^3+p2x+q2, contact>=6, L<=3. So no Keller map has ramified part C1 u C2 outside III*. III* contains the
  R7(ii) strata (V) and (L). **Next:** row-8c(a) smallest and R7(ii) (V)/(L) are one cell (section 4, #1).
- V `connector-20260923/multi-active-saturation/proof.md` (Luna PASS, C_20260923_SATURATED_MULTI_ACTIVE_WEIGHTED_CORE).
  For any active support, sum e_i + sum Delta_y = mu-1-u. Matched generating local groups force a common fixed sheet.
  **Next:** use it as a budget filter on rho searches.
- V `connector-20260923/local-cusp-ramification/` (AP, review required). A smooth germ with one ramification curve of
  index e, residue degree 1 and image branch (2,2s+1) has e=(s+1)l and local degree (2s+1)l. The (N)/(1,9) mu=27 data
  e1=3, e2=18 with a cusp needs mu>=31. **Next:** fresh review, then use it as a filter in the w11r2 redo at L<9.
- V `connector-20260923/multi-active-fixed-core/collapsed-active-fibre.md` (Luna PASS, C_20260923_COLLAPSED_ACTIVE_TARGET_FIBRE):
  no fibre of the full normalizer is a singleton. `collapse_filter.py` is an exact gcd prefilter for any census.
(b) AM-stuck, deg_u P>=3.
- IPWS C_20260923_QUADRATIC_SOURCE_COORDINATE_INVERSE (output degree 2). IPWS C_20260923_ROW8C_E1_POLE_DEGREE_TRANSFER plus the
  two-output extension (Luna): in the exact global bb2 chart, p_N<=47 (so p_N=38) and the box p_N<=180, q_N<=176 are excluded.
  IPWS C_20260923_ROW8C_CUBIC_DISCRIMINANT_CONTROL: P=f+u^3+u, Q=u refutes a general square-discriminant shortcut.
- V `bb6-r8c-cubic-fibre-qk/proof.md` Thm C3 (**Opus IPWS**, in flight). If P=Au^3+... and Q lie in C[f,u] with
  J_(f,u)(P,Q)=k in C*, then A=a^3 is constant and (P,Q) is an automorphism. This kills deg_u P=3 in the marked bb2
  chart at any p_N, which covers the region outside the box. The prime-u-degree Remark (s.5) is reading-level.
- V `autonomous-20260923/f-vfree-leading-power/proof.md` (Astra PASS plus a scope corrigendum). On S={x^2w=v(v-1)},
  {F,G}=1 forces the top coefficient f_M=c*h^(2^a), a=1+nu_2(M). This is the template for composite u-degree (d=4).
- Prior-art warning: `research/literature/03-prior-art-collisions.md` (Lang 1991 Thm 1.9(iv) is JC2-equivalent) and
  `docs/literature-statements.yaml:318` (gcd>=16). A general "u-degree d" classification is a partial-degree JC2
  statement, so check the literature before writing it.
- Chart universality: `connector-20260923/source-preserving-descent/02-active-core.md` (Luna IPWS) is the nearest
  reviewed actual-source consumer. Whether it yields the bb2 chart is **unverified**.
(c) Nodal o=3: the frontier-index lines (cusp transport excluded; nodal E3 action permitted; both Luna) are the full
  toolkit. Nothing new was found. (d) j>=3: `docs/unramified-boundary-refinement.md` Thm UR (AP): unramified components
  contribute exactly 1, so searches can stay on ramified components.

### R6
- (a') I>=2, smallest (4,6) e=4 c=2 mu=9. V `bb6-r6a-i2-46-instance/proof.md` (ECS; Opus IPWS): pi_1=Z on the
  special (4,6) two-cusp stratum off the zero set E of 13 polynomials. The mu=9 survivor is excluded there, and the
  calibration curve in E is decided. **Next:** review, and cover E. Also: `docs/zero-correction-cyclic-germs.md` (AP;
  ell=e*k forces a smooth cyclic germ) and `docs/simple-ramification-and-replicated-budget.md` Thm SR (AP).
- Cable ends gcd(m',j)>1 and depth>=2. V `connector-20260923/recursive-end-descent/` (AP, **no review**) gives the
  full gcd-chain descent and gamma=gcd(e,M+N-1-j_last). The ledger (~7334) records that recursive descent is a
  reduction only. The missing input is Hom's cable tau/epsilon (`docs/strategy-review-20260921-bp24.md` s.6 L2, never supplied).
- (b)(i) **CLOSED:** C_20260923_R6_SPECIAL_410_A17_E5_EXCLUSION and _A17_FULL_EXCLUSION (Luna IPWS) cover every index at the
  special j=3/a2=17 level. (ii) other special (4,10) levels, e>=6: V `connector-20260923/r6-46-uniform-cusp-ceiling` (Luna PASS): no birational
  (4,6) curve has a finite (2,N) branch with N>=11 odd. This is decisive at (4,6) only. Local-cusp e=(s+1)l allows
  (2,2e-1) at l=1, so it does **not** bite. Stein trace alone is refuted for B!=0 (ledger ~7330, model Y=A^2 u A^1).
  `workers-20260921/SI-bridge-B/02-result.md` (evidence): Lemma Lambda; either the lift is T^2xI or |B| divides e.
  (iii) generic (4,10) and (4,14): the Puiseux-order ceiling method has not been attempted there.
- (c) The class. V `bb6-r6c-4-14-bad-values/proof.md` (ECS, in flight): the 29 bad values form 7 Galois orbits
  (2,2,2,2,4,6,11). The 4 quadratic orbits give pi_1=Z; 21 values are over the compute cap. Its s.4 says orbit
  uniformity is "asserted, not proved", and it appeals to equisingular invariance, which Zariski pairs defeat. Repair: F6.
  Pipeline: `workers-20260921/SI-crossed-corridor` (sirocco, then GAP). Local PDFs never quote-checked: Orevkov-
  Zaidenberg 1996 (rigid cuspidal list), Flenner-Zaidenberg, Tono, Koras-Palka.

### R7
- (i) Shared ends: bb6 above settles (2,3)/(2,3) outside III*. Open: k>=3 (B_k), (2,3) vs (2,7), and other types.
- (ii) Equal kappa. V `bb6-r7-equal-kappa-strata/proof.md` (IPWS at quoted SP/SE-input level): Thm ST excludes 5 of 7 strata for all mu.
  Prop VL8 excludes (V) and (L) for mu<=8. Open: (V) and (L) at mu>=9, and both-noncoprime pairs.
- (iii) E=0 chains (3,9,3): Thm P covers e=1 only. Henon parity, mod-p slices and elimination all stalled. No new tool.
- (iv) mu=6 datum, r_0>=3: `workers-20260921/RED-mu6-profile/02-result.md` s.6 gives the exact surviving class
  (evidence). The Sol/Astra `mu6-*` chain has REPAIR verdicts and a different curve class (registry l.418, l.420).
- (v) Sole-active (H3). V `bb6-r7-sole-active-falsifier/proof.md` (ECS, no progress): abstract rho exist for mu<=8.
  Its FIRST GAP: the filter omitted budget (B) and the contact data. The unused filters are F1 to F3.

### R4 f=2 (e=3, f=2, smooth Y, mu>=11)
- C_20260923_INDEX_THREE_RESIDUE_COVER_BOUND (Luna IPWS) gives the threshold. `connector-20260923/torus-cusp-residue`
  LC-k, Thm G and Cor F4 (Luna IPWS) give f-passports. C_20260923_R4_F2_SMOOTH_CAP_PERIPHERAL_ADAPTER (Luna IPWS): the torus
  lattice <3m,-2ell-(2c-1)m> and fibre degree 6/gcd(3,2B+1). The covering/filling bridge is OPEN.
- V `bb6-r4-f2-smallest/proof.md` (OPEN checkpoint, in flight): at mu=11 the budget forces C reducible (8+2). So the
  cell moves to R7: separated ends go to SP (IPWS), shared ends to SE.

## 2. Creative mechanisms: prior repo work and no-gos (do not repeat)
cr1 (committed c886abb1, synthesis `research/coord-20260922/cr1-synthesis.md`, all AP, unreviewed) gave four proved no-gos and
one lead. **Admission rule:** name the input that sees the retained set R or the source X=A^2, and the line where the fold
W=(z^3+wz,w) and the C x C^* controls fail. The 3D control (`docs/control-normalization.md`) is necessary, not sufficient.
- **M1 Hodge/IH.** cr1 NO-GO: every MHS/IH invariant depends only on (S,rho). Before that:
  `autonomous-20260922/connection-kaliman-restart/compact-intermediate-extension` (Sonnet IPWS; N_+=IC_D(L_V), which reduces
  to T_c=I and nothing forces it); `research/hodge-boundary-extension-20260909.md` (AP, "no global invariant is forced");
  `E-GENERIC/compact-inertia-20260920/02-*` (Luna, generic-fibre scope). The E-SPECIAL and D0 lanes are RET or frozen.
- **M2 Valuative tree (the only live lead).** cr1-valuative-tree-jacobian: (V) a(D)=o_D a(D') is QC (Favre-Jonsson (5.2)),
  and node-wise (V) alone is a NO-GO (ledger). Lead (O): o_N=1 and a(N')=-15. If F_*v_N is the central (2,3)-node, then
  3|p_N, which fails at p_N=38 (synthesis follow-up 2). Earlier: `research/keller-iteration-discrepancy-20260909.md`
  (reviewed, escaping-orbit obstruction); UNBLOCK_20260920_AFFINE_BOUNDARY_DISCREPANCY_ROW (IPWS; log discrepancy >=3,
  "excludes no mu"); `coord-20260922/degree-realizability` (AP; thinness at infinity, no contradiction);
  `w4r1/w4r2` BMY local cost; `docs/plane-boundary-and-fibers.md` s.4-5; `CI-04b` log-adjunction; screen S9/S10.
- **M3 Connection/Fuchs.** cr1 NO-GO: pi_*O is the Deligne extension of (branch curve, rho), and Fuchs is (RH_w).
  Before that: `docs/keller-gauss-manin-poles.md` (AP, no monodromy exclusion); `autonomous-20260922/finite-connection-consumer-low`
  (AP); general-pq r10/r11/r12 frame and residue notes; `docs/coupled-shear-rank.md`. Zhang's char-p uniqueness fails in char 0.
- **M4 Point counts/char p.** cr1 NO-GO: the counts equal [H_c]=[Q_l(-2)[-4]] for every Q-homology plane. Before that:
  screen S6 (p-curvature vanishes automatically); `docs/obstructions.md` (char-p centre is a bridge only); R7 E=0 mod-p
  slices stalled; `a1-20260922/trace-power-control` (AP); ledger "counting alone" no-go. F6 below is a computational
  repair, not a mechanism.
- **M5 Symplectic/Stein.** cr1: the SH-of-cover channel is a NO-GO, and Prop D is OPEN with no task. The working channel is
  4D filling rigidity: R5(ii) was closed by Stein trace, MPV tau and the Ozsvath-Szabo L-space argument (Luna). No-gos:
  Stein trace alone for R6(b) B!=0 (ledger ~7330); the two-prime control "locates rather than defeats"; Donaldson retired.
  Unreviewed: `seifert-cap-amplification` Thm T and `SI-stein-trace`. Unused: Hom cable tau/epsilon, Borodzik-Livingston.

## Forgotten tools
Reviewed results that no current RED-cell packet applies (grep of FA/13, frontier-index and bb6):
- F1 `r30-general-polar-rules/frontier-monodromy-global-20260920/01-*` (Luna IPWS, R30_Y1_Y3_GALOIS_INTERMEDIATE_NILPOTENT_EXCLUSION).
  The normal closure of a point stabilizer is all of G; there is no Galois intermediate field; nilpotent monodromy
  forces mu=1. This is a free filter for every rho search (sole-active, III*, VL8 at mu>=9). No bb6 search uses it.
- F2 Same directory, `02-*` (Luna IPWS): inertia support against the global Euler budget. It is unused in current rho searches.
- F3 C_20260923_SATURATED_MULTI_ACTIVE_WEIGHTED_CORE, C_20260923_COLLAPSED_ACTIVE_TARGET_FIBRE and
  C_20260923_ONE_FIBRE_ACTIVE_CORE (all Luna). They give exactly the budget and collapse filters that the bb6
  sole-active falsifier says it omitted. Cheap unreviewed companions: `docs/uniform-small-support-monodromy.md`
  Thm HS (some meridian has 2<=#supp<=mu/2) and Cor AF (no Frobenius-type action for mu>2), both AP.
- F4 `r30-general-polar-rules/frontier-tr-keller-20260920/00-unit-coordinate-missing-prime.md` (Luna IPWS,
  R30_NATIVE_TR_KELLER_UNIT_COORDINATE_RESTRICTION): no missing prime has v(x)>=0>v(y) with both initial forms of
  P and Q surviving. It is unused in the row-8c (N)/(1,9) leading-form and bb2-chart work.
- F5 `autonomous-20260923/f-vfree-leading-power` (Astra PASS): the 2^a-power forcing. It is unused for AM-stuck composite u-degree.
- F6 A standard input, not a repo result: the profinite completion of pi_1(C^2 - C) is the etale pi_1. That is invariant
  under Aut(C), so it is constant on a Galois orbit. If the Keller consumer (Lemma LC, abelian/nilpotent monodromy
  exclusion) uses only finite quotients, one representative per orbit suffices. This repairs bb6-r6c s.4 soundly;
  equisingular invariance fails because of Zariski pairs. Check the consumer's exact use first.
- F7 The (4,6) cusp-ceiling Puiseux-order method (Luna PASS) has never been run at (4,10) or (4,14).

## 4. Six highest-value next tasks (ranked)
1. **III* at mu>=9: the equal-kappa (2,3)/(2,3) shared-end strata (V) and (L).** After the bb6 Opus IPWS, this is
   the single bottleneck of row-8c(a) smallest, R7(i) cubics and R7(ii). Extend VL8's rho search to mu=9..12 with
   filters F1+F2+F3 plus Lemma F. Then extract a stratum theorem, or a surviving rho as a counterexample seed. Claude; Astra Low review.
2. **R7(v) sole-active:** rerun the bb6 falsifier's surviving rho through F1-F3, HS and the actual contact budget. If
   all die, state the class theorem for those W. This is the cheapest decisive falsifier on audit hole H3.
3. **R6(c) orbits:** write F6 against Lemma LC's actual consumer. Then compute one representative per quartic,
   sextic and degree-11 orbit (split the projection or lower the precision), and cover E of bb6-r6a the same way.
4. **Row 8c(b) beyond the reviewed box, and chart universality:** run the cr1 valuative (O) follow-up. Decide whether
   Lemma P, the AM1 twig and the bb2 structure lemma force F_*v_N to the central (2,3)-node, which gives 3|p_N. Its
   hostile control is P0=u^2, Q0=u^3+lam f/u. In parallel, test F4 and source-preserving-descent as the chart and
   degree producer. For general u-degree, do the literature collision check (Lang, Heitmann, GGV) before generalizing C3 via F5.
5. **R6 cable ends and depth>=2:** fresh review of `connector-20260923/recursive-end-descent` (gamma formula,
   source_lift) as an adapter. Then supply Hom's cable tau/epsilon so the R5(ii) Stein/tau engine applies. Review
   `local-cusp-ramification` in the same batch.
6. **R6(b) (ii)/(iii) and (4,14):** Astra Low census of finite (2,N) branches on birational (4,10) curves, special and
   generic, using F7. Then abstract the IPWS actual-S3 instances (generic (4,6) e=5..9; a17 all indices) into one
   (2,2e-1) cable-end lemma (FA/13 attack 3).
Integration owed (coordinator): bb6 C3, shared-end-cubic and r6a Opus IPWS into graph/registry.
