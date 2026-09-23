# Review: Theorem S beyond (N), Prop L, Theorem T* (bb2-r7-theoremS-nontransverse)

| Card | |
|---|---|
| Verdict | **INDEPENDENT-PASS-WITH-SCOPE** for Theorem T* (C) and the sector exclusion (D). (A) confirmed (ECS; classical, already the bb1 tacnode control). (B) Prop L valid as a sufficient condition; LP failure at the tacnode and the i=2 point confirmed. No bad bridge. |
| Scope | T* is an implication from the E=1 structure that Theorem P consumes: S1/S3 and (B1) (AP), T.1 (IPWS w7r1), Theorem S (IPWS bb1), one quoted input (equisingular families are topologically trivial). All hypotheses must hold in ONE coordinate system after one automorphism phi. |
| Frozen input | proof.md sha256 4adfd011..., germ_bm.py 7c0f8813..., local_groups.g c3ec11a0..., seifert_check.g 29661cb6... Author base dceb9de8; HEAD df78da30 changes no dependency file (bb1, w7r1, w8r3 dirs identical). |
| Decisive step | T*.2 + T*.4: a generic 2D translation D+w keeps the affine count s'n (w1 does not raise deg a_i(p+w1)), so it stays equisingular at [0:1:0] and yields (N); Theorem S then replaces Oka-Sakamoto in T.4. Reconstructed. |
| Actual-source gap | (D) narrows R7(iv) and does not close it. Open: equal leading slope, a steeper component of non-coprime type in every coordinate system, and the promotion of S1/S3 (AP). Nothing proves an actual E=1 pair lies in the excluded sector. |
| Oracle (mine) | oracle_translate.py (sympy, exact): (0.1) under 2D w for a tangency and for D through C's cusp, deg 10 and lc 1 for all w, squarefree for random w; the equal-slope control drops to deg 4 with lc -3*w1. own_bm.py + own_zvk.g: tilted projection, own tracker and ZvK, both action orders. |
| Controls | Equal slope: fails at (0.1) (checked). Tacnode: topological nonproduct, invisible to rho after flattening (T.1). 3D: W' empty. C*xC: P.4 via chi. Danielewski: no plane. All failures sit at hypotheses. |
| Flag | progress |

## 1. Reconstruction of T* (C)
T*.0. A target automorphism phi transports F, S_F, W, E, S1/S3, (B1) and rho. T* uses no data at infinity beyond its own hypotheses, so this step holds.
T*.1 is Lemma T.1 verbatim. At q != p0 every x has d_x = m_i and a smooth C_x, so rho(G_q) is abelian for any contact order. At p0, rho factors through lambda (one branch C_x per x). This is local and needs no hypothesis on how branches meet. **Holds.**
T*.2. F_C = y^n + sum a_i(x) y^(n-i) with deg a_i <= floor(sigma i). In h_w = F_C(p+w1, q+w2), the terms with i >= 1 have t-degree <= r' sigma i + s'(n-i) < s'n. So deg h_w = s'n and lc = lc(q)^n for all w. Coprime (r',s') makes t -> D(t) birational, so these roots count C.D_w. Bezout then fixes the total s'(deg C - n) at [0:1:0]. Each i([0:1:0]; D_w, C_j) is upper semicontinuous and their sum is constant, so each is constant. The branch types are fixed: C does not move, and D_w-bar is a projective image of D-bar with L_inf fixed pointwise. Zariski's criterion gives an equisingular germ. Genericity: h_w is never identically 0, so Phi(c,d) = c-d has finite fibres and is dominant. Sard, plus avoiding the curves Sing(C)-D and C-Sing(D), gives s'n distinct transverse points at smooth points of both curves (Sing(D) contains D's nodes, so no two roots share an image). Roots of h_{tw} stay near the roots of h_0, i.e. inside the Milnor balls. The triviality outside the balls is the quoted input, used exactly as in Theorem S Step 0 and w7r1 T.2. **Holds** modulo that quoted input, which both earlier reviews already accepted.
T*.3 is Lemma T.3 with the w7r1 reviewer's polydisc surjectivity at p0. H_1(B_q \ W_w) = Z^{#components of W_w n B_q} by Alexander duality. A translated branch is still one disc, for any contact order. If D = Gamma_j0, the move is a global translation of Gamma_j0 u (W'-w), which is a homeomorphism that carries meridians to meridians. **Holds.**
T*.4. C u D_w meets every hypothesis of Theorem S (IPWS scope: same coordinates, D one polynomial curve of coprime type with 1 <= r' < s', C reduced and monic, sigma < s'/r', (N)). The product is inclusion-induced with meridians in their own factors, so N_0^w and N'^w commute. psi is onto and sends meridians to meridians, so psi(N_0^w) and psi(N'^w) are the images of N_0 and N' in Q. Hence [rho(N_0), rho(N')] = 1, and Theorem P applies. **Holds.**
Dimension test: P+T is dimension-free given S1/S3 (w7r1 review sec. 4). The genuine plane inputs are S1/S3, (B), and the plane-curve product theorem. The 3D control has an irreducible discriminant, so W' is empty and T* is vacuous. No inconsistency.

## 2. (D): applicability to the mu=6 datum
G0 (IPWS) makes Gamma_0 and Gamma_1 A1-normalized polynomial curves. (B1) 4 = 2+2 leaves W' = Gamma_1, a single curve. A polynomial curve with deg p = a >= 1 has Res_t(p-x, q-y) monic in y (up to a constant) with growth |x|^(b/a). So (C1) and (C2) hold for the flatter curve with sigma = b0/a0 whatever its type. This checks the author's line.
Scope fix: "the steeper component has coprime type in some coordinates" must mean in the SAME system where the slopes are compared. If a nonlinear phi is needed, recompute both slopes after phi. If phi separates the points at infinity, Lemma T applies instead. The w8r3 pair (2,3) vs (2,5) lies in the sector, and its computed Z x B_3 agrees.
Residual: equal slope ((2,3) vs (4,6), or equal kappa) and a steeper component of non-coprime type ((4,6), (4,10)). Step 1 of Theorem S needs distinct xi_k, so the list of open cases is correct.

## 3. (A), (B) and computations
(A): <a,b|(ab)^2=(ba)^2> has epimorphisms onto D8 (a -> s, b -> sr) with noncommuting images. This is classical and repeats the bb1 control, so there is no new mathematics. It is correctly scoped as a refutation of a purely topological extension.
Prop L: G_0 = pi_1(Out) (conic structure) and G_w = pi_1(Out) *_Lambda M. The LP composite forces Lambda -> M to be injective, and the polydisc ZvK makes it onto. Valid, but empty beyond nodes in every tested case.
Oracle: the tilted projection u = x + (0.37+0.11i) y differs from both author routes. It finds disc orders 4+1 (tacnode, mu+m-1 = 4) and 7+1 (i=2 germ, mu = 5, m = 3). Both action orders give H1 = Z^2 and low-index counts to index 6 of [1,3,6,16,20,71]. The tacnode group has 3 D8 epimorphisms (Z^2 has 0). The i=2 germ has 2 epimorphisms onto S3xC2, against [1,3,5,9,7,28] for T(2,3)xZ. This matches the author's counts.
Remark (new, harmless): the i=2 local group is ISOMORPHIC to the tacnode group. The Tietze substitution c = ab, d = a turns (ab)^2 = (ba)^2 into [c^2,d] = 1. Both exteriors are Seifert fibred over an annulus with one cone point of order 2. So LP fails at the two points for the same reason. The GAP counts, which agree to index 6, are consistent with this.
Defects: local_groups.log opens with a stray GAP syntax echo ("g[i]^-1); od; od;"); the results that follow are unaffected. The Epstein remark is quoted, unchecked and unused, as stated.

## 4. Files
review-opus/oracle_translate.py (.log), own_bm.py (.log), own_words.g, own_zvk.g (.log); every run < 10 s under timeout 120. No git writes.
First item for promotion: an independent review of excess-one S1/S3 (AP), which Theorem P and T* consume.
