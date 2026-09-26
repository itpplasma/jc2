# Cone pairs split: M(r,s) = L x L for every coprime (r,s), and M_k = L^k

| Card | |
|---|---|
| Claim | Thm 1: for coprime r,s >= 1 and c in C \ {0,1}, M = pi_1(C^2 \ {y^r = x^s} u {y^r = c(x-1)^s}) is L x L (L = T(r,s) knot group), and the two fill maps are the projections. Thm 2: k cones {y^r = c_j (x-p_j)^s} (distinct p_j, distinct c_j, generic stratum G_k: pairwise rs transverse points, no triple points) give M_k = L^k. With Claim R (IPWS for k = 2): (P_w) for every transverse distinct-kappa pair of type-(r,s) polynomial curves. |
| Status | Thm 1, Thm 2, Corollary: AUTHOR-PROOF (not reviewed). M(3,4), M(2,7) and the M(2,5) recheck: EXACT-COMPUTATION-SCOPED (new oracle check_mixed.py). |
| Base | d1be5758. No git writes. Only this directory was written. |
| Depends on | Zariski-van Kampen (ZvK) for curves monic in one variable; homotopy exact sequence of a fibration; the 5-term sequence of a central extension; Kuenneth; H_2(L) = 0. The constancy of pi_1 along an equisingular family (the same standard fact as Claim R Step 5, IPWS). Claim R: research/coord-20260922/r1-r4-weighted-product/ (IPWS for k = 2). |
| Controls | (i) same kappa c = 1: fails at Step 2 (the path to small c leaves C \ {0,1}; one of the s crossings of A, B goes to infinity). (ii) tangential mutual points: outside Claim R Step 1, and Step 3's Rouche count needs simple crossings. (iii) PP C* x C: Lemma C has no fixed sheet (section 8). (iv) C3: Steps 1 and 4 need a plane-curve complement fibred over a punctured line. Briancon, Henon, RK: (P_w) is true topology there; Briancon and RK fail at the Lemma C input ((B), L1), and for Henon S_F is empty. |
| First gap | An independent review of Steps 1-6. Downstream: note 16 needs (H*) beyond (P) (section 7), and Claim R needs its k >= 3 version to consume Thm 2. |

Literature: Oka-Sakamoto 1978 (UNREAD) is the classical precedent for transverse curves with generic infinity. The weighted cone case may be in the literature (not checked). The proof below is self-contained, and nothing from Oka-Sakamoto is used.

## 1. Cyclic model (Step 1)

Let K_1 = {y^r = x^s}, K_2' = {y^r = c(x-1)^s} and X = C^2 \ (K_1 u K_2'). Set p(x,y) = (x, Y = y^r). The curves become A = {Y = x^s}, B = {Y = c(x-1)^s} and the branch line D = {Y = 0}. Let U = C^2 \ (A u B u D). The equation Y(Y-x^s)(Y-c(x-1)^s) is monic in Y. By ZvK, the fibre group F<g,alpha,beta> of {x = x_0} \ (3 points) surjects onto pi_1(U).
- X \ {y=0} -> U is the connected Z/r cover given by phi: pi_1(U) -> Z/r, the linking number with D mod r. {y=0} n X = {(x,0): x != 0,1} is connected, and its meridian maps to (conjugates of) g^r. Hence M = H/<<g^r>>_H with H = ker phi. Also <<g^r>>_{pi_1 U} = <<g^r>>_H, since the conjugates by h g^i equal the conjugates by h. So **M = ker(Gbar -> Z/r), with Gbar := pi_1(U)/<<g^r>>.**
- A meridian of A (resp. B) in U has phi = 0 and lifts to a meridian of K_1 (resp. K_2') on every sheet.

## 2. Reduction to small |c| (Step 2)

For c in C \ {0,1}, consider the three sections 0, a = x^s and b = c(x-1)^s over C_x. The coincidence loci are x = 0 (D, A; order s), x = 1 (D, B; order s) and the s simple roots of x^s = c(x-1)^s. These roots are x = u/(u-1) with u^s = c, and they are distinct, != 0,1, and finite because the leading coefficient 1-c != 0. The family over C \ {0,1} is equisingular, monic, and has a constant number of critical values, so pi_1(U_c), its meridians and hence M_c are constant (standard, as in Claim R Step 5). **This is where c != 1 is used. At c = 1 the degree drops, one crossing (r mutual points upstairs) escapes to infinity, and the path to small |c| does not exist.** Fix |c| << 1 from now on.

## 3. Strip lemma (Step 3)

Let S = {|x| < delta} x C_Y with delta small, and let e = c(-1)^s, so |e| << delta^s. Deform B through B_t: Y = c(-1)^s[(1-t)(1-x)^s + t] for t in [0,1] (so B_0 = B and B_1 = {Y = e}). On the closed strip, for every t:
- A n B_t consists of s simple points of size ~|c|^(1/s) (Rouche; the derivative s x^(s-1) dominates c phi_t'), all interior;
- B_t n D is empty;
- on |x| = delta we have |A| = delta^s >> |B_t| ~ |c|, so nothing happens at the boundary.

So S n U is homeomorphic, preserving meridians, to S minus {Y=0, Y=e, Y=x^s}. That in turn has the same pi_1 as N := C^2 \ {Y=0, Y=e, Y=x^s}: by ZvK in x, all critical values lie in the disc and the presentations agree. The strip contains an x-fibre, so by ZvK **pi_1(N) = pi_1(S n U) ->> pi_1(U)**, sending meridians to meridians.

## 4. Key lemma: the model fibres over the Y-line (Step 4)

Project N to Y. Over C_Y \ {0,e} the fibre is C_x \ {x^s = Y}, which is s points moving without collision. So N is a locally trivial fibration over C \ {0,e} with fibre group F_s. Over |Y| < |K|^s, the constant section x = K is available with |K|^s > |e| + 1, and restricting to that disc is a homotopy equivalence. Let g and h be the lifts along x = K of loops around Y = 0 and Y = e. They are meridians of D and of B_1 = {Y=e}. The fibre generators a_1..a_s are meridians of A, since the line Y = const meets A transversally at x != 0. Then:

  pi_1(N) = F_s(a_1..a_s) x| F_2(g,h),   g acts by the rotation braid,   **h acts trivially**,

because near Y = e the s points x = Y^(1/s) are single-valued holomorphic, so the monodromy around e is isotopic to the identity rel K. **Consequently [h, w] = 1 for every w in F_s. F_s is normal, so also [g^m h g^-m, w] = 1 for every m in Z.**

## 5. Splitting and the central kernel (Steps 5-6)

Step 5. Map to Gbar. Let A_M := image of F_s and B_M := <g^m h g^-m : m in Z/r>. By Step 3, the images of a_i, g, h generate Gbar.
- A_M is normal in Gbar, as the image of a normal subgroup under a surjection.
- B_M is normalized by g (g^r = 1), by h, and by every a_i (they commute).
- Both lie in M (phi = 0), and M = <<a_i, h>>_Gbar is contained in A_M B_M, so **M = A_M B_M with [A_M, B_M] = 1.**
- A_M is generated by lifts of A-meridians and is normal, so A_M = <<K_1 meridians>>_M. Likewise B_M = <<K_2' meridians>>_M (the K_j are irreducible).
- Hence M/B_M = pi_1(C^2 \ K_1) = L and M/A_M = L, via the fill maps f_1 and f_2.

Step 6. Phi = (f_1, f_2): M -> L x L is onto, since Phi(A_M) = L x 1 and Phi(B_M) = 1 x L. Its kernel Z = A_M n B_M commutes with A_M and with B_M, so it is central. The 5-term sequence reads H_2(M) -> H_2(L x L) -> Z -> H_1(M) -> H_1(L x L) -> 0.
- H_1(M) = Z^2 (two components) maps onto H_1(L x L) = Z^2, so it is an isomorphism.
- H_2(L) = 0 (the complement is aspherical and H_2 = 0), so Kuenneth gives H_2(L x L) = H_1 (x) H_1 = Z.
- The torus T around one transverse point of K_1 n K_2' (which exists, since rs >= 1) bounds a solid torus in C^2 \ K_j after K_i is filled. So Phi(T) is the product of the two meridian circles, and its class is the generator m_1 (x) m_2. Hence H_2(M) -> H_2(L x L) is onto.
- Exactness then forces Z -> H_1(M) to be injective with zero image, so Z = 1. **M = L x L, with Phi = (f_1, f_2) the projections.** QED Thm 1.

Where dimension two enters: Y = y^r is a cyclic cover of a plane, ZvK surjectivity holds for a plane-curve complement, the model fibres over a punctured line with free fibre group, and H_2(L) = 0 because L is a knot group. None of these has an analogue for the C3 control (a threefold with a surface branch divisor).

## 6. Thm 2: k cones (second checkpoint, AUTHOR-PROOF)

Take K_j = {y^r = c_j(x-p_j)^s}, j = 1..k, with distinct p_j and distinct c_j != 0. Let G_k be the set of such parameters for which every pair meets in rs transverse points and no point lies on three cones. It is the complement of a proper algebraic subset, so it is connected, and M_k is constant on it (equisingular, as in Step 2).

Choose a point of G_k with |c_1| >> |c_l| for all l >= 2 and with distinct heights e_l = c_l(p_1-p_l)^s. In the strip about p_1, every A_l (l >= 2) is nearly horizontal at height e_l, and all crossings A_1 n A_l cluster at radius ~(|e_l|/|c_1|)^(1/s). The model is N = C^2 \ {Y=0, Y=(x-p_1)^s, Y=e_2, .., Y=e_k}. Over C \ {0, e_l}, each h_l acts trivially on F_s.

Steps 5 and 6 then give M_k = A^(1) B^(rest), with the two factors commuting and both normal:
- M_k/B^(rest) = L;
- M_k/A^(1) = M_(k-1) for K_2..K_k (in G_(k-1)), which is L^(k-1) by induction, via the fill maps;
- the kernel is central, and H_2(L^k) = the direct sum over i<j of Z e_i (x) e_j is hit by the node tori of K_i n K_j.

So M_k = L^k, and the product of the k fill maps is the isomorphism. Thm 2 is NOT yet consumed: Claim R is reviewed only for k = 2.

## 7. Consumers, and what note 16 still needs

(P_w). Claim R (IPWS, k = 2) says that G = pi_1(C^2 \ Gamma_1 u Gamma_2) = M/<<iota_1 N_1, iota_2 N_2>>, and that M = L x L passes to G = G_1 x G_2 with each meridian in its own factor (Step 5 of R). With Thm 1, this holds for **every coprime (r,s)** with distinct kappa and rs transverse mutual points, none of them at a self-singular point. Before, only (2,3) and (2,5) were exact.

Lemma C. Suppose a component Gamma_1 has abelian own group G_1 = Z. Then its meridian is central in G = G_1 x G_2. A central meridian with a fixed sheet is trivial in a transitive image. So **every component with abelian own group is unramified** under a transitive rho with fixed sheets. Lemma D carries this to degenerate positions within the same kappa data.

Where the plane enters: ONLY in the consumer. The fixed sheet comes from (B) and chi(A^2) = 1 (retained sheets). (P_w) itself is pure curve topology.

Note 16 needs one more hypothesis beyond (P), namely (H*): for every i, the peripheral subgroup Gamma_i (the image of the punctured tube over h_i) contains every factor G_j, j != i.
- Under (P), the G_j-meridians at the I_ij mutual points already lie in 1 x G_j.
- So (H*) holds if those meridians, transported inside the boundary of the tube of h_i, generate G_j.
- Step 4 shows that the B-meridian at a crossing equals h after transport along a FIBRE path, but that path leaves the tube of A. **(H*) is not proved here.**

Separately, note 16's Cor 2.2 also needs the descent of the Euler condition (its own stated gap).

## 8. Controls (the failing line of each)

- (i) Same kappa (c = 1; the note-15 (3,4) translates; parallel parabolas). Step 2 fails: x^s - (x-1)^s has degree s-1, one crossing (r mutual points) is at infinity, and C \ {0,1} does not contain the path to small c. Claim R Steps 1 and 3 also fail. Nothing is claimed.
- (ii) Tangential mutual point (tacnode contact). The union is not in Claim R's transverse translation family (Step 1). In Step 3, Rouche needs simple crossings. The local tacnode group <a,b | (ab)^2 = (ba)^2> has non-commuting meridians.
- (iii) PP pair u = z^m + w^2 + w^3, v = w on C* x C. (P_w) is not used. Lemma C fails at the fixed sheet, because the meridian is a full m-cycle (chi = 0, no retained sheet).
- (iv) C3 control. There is no plane-curve complement, so Steps 1, 3 and 4 (ZvK surjectivity and the fibration over a punctured line) have no analogue.
- Briancon (no mate) and the RK factory (no (B)). Thm 1 is true topology, and the failure is at the Lemma C input.
- Henon maps. These are automorphisms, S_F is empty, and the consumer is vacuous.

## 9. Computations (EXACT-COMPUTATION-SCOPED; run_all.sh, about 20 s, log computations.log)

Oracle check_mixed.py. This is new; it shares only the word parser idea with check_words.py.
- The two factor presentations are identified with <u,v | u^r = v^s> by an explicit Tietze. For (3,4), abca = bcab = cabc with u = abca and v = abc gives a = v^-1 u, b = u^-1 v^-1 u^2 and c = u^-2 v^3, and cabc = u becomes u^3 = v^4. For (2,s) with s = 2k+1, a = v^-k u and b = u^-1 v^(k+1).
- A word is trivial in L iff it is trivial in Z_r * Z_s = L/centre and has exponent sum 0 (the centre <u^r> has exponent sum rs != 0).
- Every relator is projected to each factor and checked there. The script also checks that all relators of L x L occur verbatim, up to rotation and inversion.
- So the group is exactly L_1 x L_2 by Tietze.

Results:
- M(3,4) (relators from ../r1-r4-weighted-product/gap_m34.log): all 18 relators, including **the 5 mixed long relators 14-18 (lengths 14, 24, 26, 38, 50), are trivial in T34 x T34**, and 13/13 relators of T34 x T34 are present. **M(3,4) = T34 x T34 exactly.**
- M(2,7) (new; the cone pair (t^2,t^7), (2t^2+1,t^7) with kappa ratio 2^-7; sirocco braid monodromy with 9 braids on 4 strands, then GAP simplification): 8 relators, the mixed ones 7 and 8 are trivial, and 6/6 are present. **M(2,7) = T27 x T27 exactly.** Low-index counts [1,3,4,7,6] equal those of the product, and all 20 transitive actions of degree <= 5 have commuting meridian images.
- M(2,5): recheck passes.
- Sanity checks: the standard relator is trivial, while [a,b] and a^r are not. Mutation controls (one exponent flipped in a mixed relator of m27 and of m34): the oracle answers False on both.

Scope: the presentations come from the ZvK pipeline (bm.sage and zvk.sage, unchanged copies). The oracle certifies the relator lists they produced, not the pipeline.

Files (sha256 prefix): check_mixed.py 82006f3b, curves.sage 12254b70 (cone pairs only), run_all.sh 552d7dfb, computations.log 5c4b93f6, gap_m27.log 8d37ac95. bm.sage, zvk.sage and check_P.g are copies from r1-r4-weighted-product. G_*.g, bm_*.sobj and mut_*.log are outputs.
