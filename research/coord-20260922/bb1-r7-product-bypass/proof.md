# Steepest-slope splitting: mixed coprime types sharing the point at infinity are products

| Card | |
|---|---|
| Claim | **Theorem S.** D polynomial curve of coprime type (r',s'), 1<=r'<s' (closure meets L_inf only at [0:1:0]); C any reduced affine curve, no common component, with (C1) x\|C proper and (C2) \|y\| <= M(1+\|x\|)^sigma on C for some sigma < s'/r'; (N) every point of C n D is an ordinary node (smooth on both, transverse). Then pi_1(C^2 \ C u D) = pi_1(C^2 \ C) x pi_1(C^2 \ D), inclusion-induced, meridians in their own factors. **Cor S.** Two polynomial curves of distinct coprime types (r,s) != (r',s') in ONE direction class with nodal mutual points: G = G_1 x G_2 (distinct types have distinct slopes s/r != s'/r'). In particular (2,3) u (2,5) sharing infinity: G = G_1 x G_2. Keller: at most one of them is ramified (URT (K1)-(K3) verbatim). |
| Status | Theorem S, Cor S: AUTHOR-PROOF (not reviewed). One quoted input: topological triviality of equisingular families (the same input as Claim R, IPWS). Checkpoint instance (2,3)A_2-cusp u (2,5)A_4-cusp: EXACT-COMPUTATION-SCOPED, G = T(2,3) x T(2,5) verbatim, two projections. |
| Base | ecc349be. No git writes; only this directory written. |
| Cell | FA/08 R7 (intersecting nongraph unions); closes URT first gap "case (c): two types in one direction class" (r3-r6-union-reduction-k card) and the w4r1 residual "both r,r'>=2". |
| Mechanism | Vertical translation D+(0,v), \|v\| -> oo, stays in the equisingular stratum; at scale x~V^r', y~V^s' the slower curve C collapses into a thin tube around {y=0} while D crosses the tube in s' discs. Van Kampen over tube / outside: (G_C x F_s') *_(F_s' x Z) (Z x G_D) = G_C x G_D. No Oka-Sakamoto, no cone model for C. |
| Depends on | ZvK for curves proper over a coordinate (Zariski surjectivity, generic-fibre removal); equisingular triviality (quoted, as Claim R); Zariski: equisingularity of a reducible germ = branch types + pairwise intersection numbers (quoted, standard). Keller corollary: Lemma U (pi1-lattice appendix) + Theorem A (IPWS). Claim R_k only if a type class has several members. |
| Control: parallel parabolas | Fail at (C2)/Step 0 line (0.1): sigma = s'/r' = 2, h_v(t) = v-1 has degree 0 < s'n = 2, the count escapes to infinity. G = F_2. |
| Control: tacnode y=0 u y=x^2 | (C1),(C2) hold (sigma=0<2), (N) fails; Step 0 needs v=0 in U. Nonproduct, as it must be. |
| Control: triple point | (N) fails (the point is singular on C). G = Z x F_2. |
| Control: C* x C (z^2,w^2), RK | Topology holds (lines); Keller corollary fails at the Theorem A line of Lemma U (source not C^2). |
| Control: Danielewski A^2 -> Y_(l+1) | Target Y is not C^2: no plane-curve complement, no x/y projections; fails at Step 0. |
| Control: fold cusp W=(z^3+wz,w) | Branch curve irreducible (one (2,3) cusp): Theorem S vacuous; one ramified component is allowed, consistent. |
| Control: Briancon; 3D control | Briancon: no mate, no rho. C3 (control-normalization.md): no curve complement in C^2; fails at Step 2 (ZvK fibration). |
| First gap | Equal slope with equal kappa, and non-transverse mutual contacts (sec. 5): the translation leaves the equisingular stratum. Also: matching Cor S to the actual E=1 datum mu=6, H=S_3 (component types not checked here). |

## 0. Step 0: the translation family (where the slope inequality enters)

Let F_C in C[x,y] define C. By (C1) F_C is monic in y of degree n (up to a constant). Its roots y_j(x) satisfy \|y_j\| = O(\|x\|^sigma) by (C2), so the coefficient a_i(x) of y^(n-i) (elementary symmetric) has degree <= floor(sigma i). Put D_v = D + (0,v), D = (p(t),q(t)), deg p = r', deg q = s'. Then

(0.1)  h_v(t) := F_C(p(t), q(t)+v) = (q+v)^n + sum_i a_i(p)(q+v)^(n-i)

has degree exactly s'n in t, with leading coefficient lc(q)^n independent of v, since r' sigma i + s'(n-i) < s'n for i >= 1. So the affine intersection number C.D_v = s'n for every v: no mutual point escapes to infinity. Let U = {v : h_v has s'n simple roots, each giving a smooth point of C and of D_v, the points pairwise distinct}. Simple root + both smooth = transverse (the intersection multiplicity is ord_t F_C(gamma)). U is Zariski open and contains 0 by (N), so C \ U is finite and U is connected.

On U the configuration C u D_v u L_inf in P^2 is equisingular: self-singularities of C are fixed, those of D_v rigidly translated, s'n affine nodes, and at [0:1:0] the translation (x:y:z) -> (x:y+vz:z) fixes L_inf pointwise, so the branch types and the intersection numbers with L_inf are constant; the intersection numbers of D_v with each branch of C at [0:1:0] are fixed by the leading exponents (distinct slopes), and their sum deg C * s' - s'n is constant anyway. By the quoted triviality, pi_1(C^2 \ C u D_v) with its meridians is constant on U. So it suffices to treat \|v\| large.

## 1. Step 1: scale

Put v = V^s', x = V^r' xi, y = V^s' eta, t = V tau, p = a t^r' + ..., q = b t^s' + ....
- D_v: (xi, eta) = (a tau^r', 1 + b tau^s') + O(1/V), C^1 on compacta in tau. Limit K: a^s'(eta-1)^r' = b^r' xi^s'. It meets {eta=0} at tau^s' = -1/b: s' roots tau_k, and xi_k = a tau_k^r' are distinct (gcd(r',s')=1). There d xi/d tau != 0 != d eta/d tau, so K is smooth and transverse to eta=0. Choose Xi > max\|xi_k\|, rho small; for V large, D_v n (D_Xi x D_rho) is s' discs Delta_k, graphs xi = f_k(eta) near xi_k, each transverse to eta = const.
- C: over \|xi\| <= Xi, \|eta\| <= M' V^(r' sigma - s') =: delta -> 0. All critical values of x\|C lie at \|xi\| = O(V^-r'). Near xi_k, C is n disjoint holomorphic graphs eta = phi_j(xi) with \|phi_j\| < delta, hence (Cauchy) \|phi_j'\| = O(delta): C^1-small. Each graph meets Delta_k once, transversally: n s' points, all mutual points.
- All critical values of the x-projection for C u D_v lie in D_Xi; C u D_v is proper over x. So C^2 \ S deformation retracts onto X = (D_Xi x C) \ S (ZvK collar).

## 2. Step 2: van Kampen over tube and outside

X = P u Q with P = (D_Xi x D_rho) \ S, Q = (D_Xi x {\|eta\| >= rho}) \ D_v, P n Q = (D_Xi x S^1_rho) \ D_v ~ (D_Xi \ {xi_k}) x S^1 (graphs isotopic to vertical circles). pi_1(P n Q) = F_s'<gamma_k> x Z<c>, gamma_k = lassos in the horizontal disc eta = rho, c = the circle {xi_0} x S^1_rho, \|xi_0\| = Xi.

**P.** By the C^1-smallness in Step 1, an isotopy supported near the xi_k (moving Delta_k to {xi_k} x D_rho through graphs over eta, each meeting every phi_j-graph once) gives P ~ (D_Xi x C) \ (C u U_k {xi = xi_k}). ZvK in x (fibre C \ n points, section at eta = rho): the lasso around xi_k has trivial braid (C unbranched there), the fibres over the critical set of C give G_C's relations. Hence pi_1(P) = G_C x F_s', gamma_k -> F_s' generators, c -> omega_C in G_C (the loop around all n fibre points).

**Q.** Q ~ (D_Xi x C) \ (L0 u D_v), L0 = {eta = 0}, ~ C^2 \ (L0 u D_v) (proper over x, all critical values in D_Xi). Use the y-projection: D_v is proper over y (closure avoids [1:0:0]) and L0 is a regular fibre (s' transverse points). Removing a regular fibre adds a central Z (trivial local monodromy, section at large \|xi\|): pi_1(Q) = Z<mu0> x G_D, where G_D is the quotient of pi_1({eta=rho} \ D_v) = F_s'<gamma_k> (Zariski surjectivity; all s' punctures lie in D_Xi). c = mu0, since the section xi = xi_0 is homotopic to the section at infinity over \|eta\| <= rho. The gamma_k have L0-linking 0, so gamma_k -> (0, m_k) with <m_k> = G_D.

**Amalgam.** G = (G_C x F_s') *_(F_s' x Z) (Z x G_D) = <G_C, G_D | [G_C, m_k] = 1, [omega_C, G_D] = 1>. The m_k generate G_D, so [G_C, G_D] = 1 and G = G_C x G_D (the second relation is then redundant). Meridians of C lie in G_C, of D_v in G_D. **QED.**

Where the plane enters: Zariski surjectivity and the fibre-removal splitting are statements about plane-curve complements with a proper linear projection; (C2) is a growth condition in the second affine coordinate. The Keller exclusion enters only through Lemma U's last line (Theorem A: source C^2).

## 3. Corollaries

- **Cor S** (one direction class, distinct types): coprime s/r != s'/r'; order so s/r < s'/r'; a polynomial curve of type (r,s) in direction [0:1:0] satisfies (C1),(C2) with sigma = s/r. Theorem S gives G_1 x G_2. Checkpoint: (2,3) u (2,5), sigma = 3/2 < 5/2.
- **Cor S_k** (iterated peeling). Let S be a union of polynomial curves (coprime types, any direction classes) with (H2) of URT (ordinary nodes, no triple points), and distinct kappa inside each type group. In the steepest direction class pick the steepest type group D (a same-type, distinct-kappa family translated together; the proof is unchanged, since D_v is still proper over y with s' * #D transverse points on L0). Components in other classes have slope <= 1 < s'/r' and are proper over x; a vertical line in D's class is peeled first by generic-fibre removal (under (N) it is a regular fibre of x\|C). Induct: G = prod G_j after Claim R_k inside each group. This reproves URT for several classes without Oka-Sakamoto and removes case (c).
- **Keller (K3)**: every pair meets (N = max(sr', s'r) >= 1 inside a class, deg*deg across), at a transverse node; Lemma U gives rho nontrivial on at most one factor. One ramified component; Source-preserving descent / one-fibre transfer then apply to one active curve (their own hypotheses not re-checked here).

## 4. Exact oracle (checkpoint instance)

Files: curves.sage (new), bm.sage, zvk.sage, check3.g (copied unchanged from w3r3: 1bbb6985/afec8f91/b84db3f6), rels_dump.g (w4r1, d636d47b). Logs pipeline.log, gap.log. Every call under timeout 120 (max 3.6 s).
- m2325a: Gamma_1 = (t^2, t^3) (A_2 cusp, G_1 = T(2,3)), Gamma_2 = (t^2+1, t^5+t^2/3+2) (A_4 cusp, G_2 = T(2,5)), same direction [0:1:0]. Census (QQbar): intersection scheme length 10 = #points 10, 0 nontransverse (hence smooth on both).
- x-projection: 4 strands, 12 braids. GAP simplified G: 4 generators, relators exactly [f1,f3], [f1,f2], [f3,f4], [f4,f2], f3f2f3 = f2f3f2, f1f4f1f4f1 = f4f1f4f1f4, meridians f2,f3 (Gamma_1) and f1,f4 (Gamma_2). This is verbatim the presentation of T(2,3) x T(2,5) (Tietze-exact). Low-index 1..5 equal to the product; 0 noncommuting meridian pairs over 29 actions.
- Second projection x + y/7 (8 strands, 16 braids, independent braid data): the same 6 relators up to relabelling; low-index equal; 0/29.
- m2325b (Gamma_1 = (t^2+t/2, t^3-t) nodal, Gamma_2 = (t^2-2, t^5+t^2-1/2)): G = Z x T(2,5) verbatim.
- Earlier ECS data agree: (2,3) u (3,4) PRODUCT (w3r3), graph pairs (w3r2/w3r3/w4r1).
- Scope: certifies these instances; the second projection is the cross-check. No Burau/normal-form word oracle for T(2,5) was run.

## 5. Part (b): non-transverse contacts (not proved; first obstruction)

Theorem S needs (N) only in Step 0: v = 0 must lie in the equisingular stratum U. With a tangency or a mutual point at a singular point, generic v resolves it into nodes and changes the topology (tacnode control). A direct local check: the local group at a mutual point is a product only for a node in the tested cases (contact k: <a,b|(ab)^k=(ba)^k>, product iff k=1; a line through a cusp transverse to its tangent cone: F_2 x|_(sigma^3) Z, not a product). So (b) is not reached by this mechanism; Lemma U only needs ONE transverse node plus global commuting closures, which Theorem S does not supply when other contacts are non-nodal.

## 6. Novelty

Registry lines 142, 143, 249, 280, 356 record mixed-type r,r' >= 2 as OPEN (only ECS instances); w4r1 sec. 5 shows automorphism peeling cannot reach it. The tube/scale decomposition with generic-fibre removal in both projections is not in r1-r4, r2-r5, r3-r6, w3r*, w4r1. No literature priority asserted (w3r3 found no published statement).
