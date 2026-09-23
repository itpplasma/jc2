# Review: E = 1 with a reducible W (w7r1-r7-e1-reducible-w)

| Card | |
|---|---|
| Verdict | **INDEPENDENT-PASS-WITH-SCOPE** for Theorem P, Lemma T, Corollary R and the checkpoint corollary, as implications from excess-one S1, S3 and (B) (S1, S3 are AP; my reconstruction below rests on excess-cost G3, L3, also AP). Theorem C: **PASS after a scope fix** (the rank formula omits the other Gamma_{j0} branches at p0). No bad bridge in the decisive chain. |
| Object | proof.md sha256 `bebdb4fe...`, check_P.g `fd2464c2...`, check_P.py `d5454476...`. Base HEAD b3b2289b. Proof and oracles are untracked. |
| Decisive new steps | P.3 (a single-cycle a and B centralizing A force A to be transitive) and T.3 (psi from pi_1(C^2 \ W_v) onto the flattened quotient Q). I reconstructed both. |
| Gap supplied | T.3 at p0 needs image(pi_1(B \ W_v) -> prod_C pi_1(B \ C)) to lie in lambda(G_{p0}). This holds because pi_1(dB \ W) -> pi_1(B \ W_v) is onto (Zariski-van Kampen in a polydisc adapted to W at p0; §2). The proof does not state it. |
| Imports | Oka-Sakamoto 1978 (QC; reducible pieces and inclusion-induced factors checked in w3r1 notes). Topological triviality of equisingular families, the same quoted input as Claim R. Claim R, k = 2 (IPWS). Orevkov 5.2 (QC). |
| Oracle (mine) | review-opus/oracle_P.py uses conjugation orbits under the generators and never enumerates G. For n <= 7, with a the canonical k-cycle and b in all of S_n: 0 violations in 10893 pairs. For n <= 6 it tests 1388 pairs with 15 control hits, the same as the author. Survivor: \|G\| = 720, not commuting. Log: oracle_P.log. |
| Oracle defects | check_P.g's survivor line tests IsAbelian(<A,B>), not [A,B] = 1. The conclusion is still true (A = B = S_6), and check_P.py and my oracle confirm it. |
| Controls | Fold cusp: W irreducible, so P is vacuous (and it fails C.2). C^3 control: the discriminant (C2) is irreducible (sympy, over Q(i, sqrt 3)), so W' is empty and P/T are vacuous. It does NOT fail "at T.3-T.4" as the card says (§4). C* x C, RK, Briancon, Henon: as the card says. |
| Scope correction | P.4 does not need the plane. The plane enters through S1/S3 (the single-cycle meridian a). P+T is dimension-free given that input (§4). |

## 1. Theorem P (reconstructed)
S1 (nu_i = 1): Z_i^nu = A^1 -> Gamma~_j = A^1 has local degree r_x = 1 everywhere. For d_x = m_i this is Orevkov 5.2; at x0 it is G3. A polynomial with no critical point is linear.
S3: a second Z_i over Gamma_{j0}, or an m_i = 1 one, has by S1 a point x over the beta place, where C_x = beta is singular (L3). If d_x = m_i, then C_x would be smooth (5.2; for m_i = 1, d_x = 1 makes pi a local isomorphism). So x costs >= 1 and E >= 2. Hence a = rho(gamma_{j0}) is an m-cycle (P.1).
P.2: C^2 is simply connected, so the meridians normally generate pi_1(C^2 \ W) and G = AB with A, B normal. The A-orbits form a block system, and B is transitive on it.
P.3: B centralizes a, so supp(a) is B-invariant. It lies in one A-orbit, and B moves A-orbits transitively, so there is exactly one A-orbit. Correct. (In general, #A-orbits <= #cycles of a.)
P.4: the centralizer of a transitive group is semiregular. b_1 != 1 because Gamma_1 is ramified. b_1 fixes a sheet because S_1 <= mu - 2 - m by (B1) and S1. (This also follows from any source point over a generic y in Gamma_1.) Valid.

## 2. Lemma T (reconstructed)
T.1: fix x over q. U_x \ pi^{-1}(C_x) -> B_q \ C_x is finite étale, hence a covering, so rho_x factors through pi_1(B_q \ C_x). This uses only that Z is one smooth branch at x and C_x = pi(Z ∩ U_x). At q != p0, C_x is smooth (setting S, via 5.2), so rho(G_q) lies in a product of cyclic groups. At p0 this gives lambda. Correct.
Points x with m_i = 1 over unramified branches have d_x = 1 (E = 1) and act trivially, so the restriction to W is harmless.
T.2: translation fixes L_inf pointwise, so the affine intersection number stays d0*d' and no crossing escapes. The difference map Gamma^reg x W'^reg -> C^2 is dominant (d0*d' >= 1 for every v). A generic regular value gives transverse points off both singular sets. The isotopy outside the Milnor balls is standard: a cut-off translation field, where the two curves are a positive distance apart outside the balls and diverge near infinity.
T.3: outer part = C^2 \ W (conic structure). For q != p0, H_1(B_q \ W_v) = Z^{#discs} ≅ G_q^ab, with meridians to meridians, compatible because [G_q,G_q] dies in Q.
At p0 the map B \ W_v -> prod_C (B \ C_v) is fine. For it to factor into Q one needs the image inside lambda(G_{p0}), which requires G_{p0} ->> pi_1(B \ W_v).
Proof of the ontoness: in a polydisc D1 x D2 adapted to W, with W ∩ (D1 x dD2) empty, the same holds for W_v when |v| is small. The fibre {t0} x D2 with t0 in dD1 lies in the boundary, and by Zariski-van Kampen (the section D1 x {pt of dD2}) its punctured pi_1 surjects. Supplied, not in the text.
psi is onto because K = pi_1(C^2 \ W) -> Q is onto. So the images of N_0^v and N'^v are the images of N_0 and N' in Q.
T.4: Oka-Sakamoto applies to d0*d' distinct points with reducible pieces and inclusion-induced factors, so the normal closures commute in pi_1(C^2 \ W_v). Pushing through rho o psi gives the claim. Valid.
Corollary R: the weighted top form is translation-invariant. The t^{rs} coefficient b1^r a0^s - a1^s b0^r != 0 (checked by hand), so the affine count stays rs. At the shared point at infinity, the three germs (the two closures and L_inf) keep their branch types and pairwise intersection numbers, so the family is equisingular and hence trivial (the quoted input). Claim R's hypotheses hold after a generic v. Valid in the stated scope.
Checkpoint: the only singular branch lies on Gamma_{j0}, so the cusp curve is Gamma_{j0} and the immersed Gamma_1 is in W'. Each polynomial curve has one point at infinity, so "different points" means disjoint closures there. Excluded, as claimed.

## 3. Theorem C (scope fix)
rank(rho(G_{p0})) = sum_x (d_x - 1) is correct: X is normal, so the orbits are the points over p0. But "= m + sum_j e_j(S_j - c_j)" drops the e'_{j0} other branches of Gamma_{j0} at p0. Each carries a point of Z_{i0} with d = m and adds m - 1; X1 does not exclude such branches when m <= mu/2. The correct (C.1) has (t_{j0} + e'_{j0})(m-1) on the left, and C.2 needs t_{j0} + e'_{j0} = 0. With that fix, C.2 holds: LHS - RHS <= -1 - sum c_j - sum f_j - f_u. No consumer in the checkpoint uses Theorem C.

## 4. Controls and the dimension test
P.1-P.4 plus T.1-T.4 form a dimension-free argument once a single-cycle meridian and a separated reducible W are given (Zariski-Lefschetz sections carry Oka-Sakamoto to C^n). So it cannot be the step that fails on the C^3 control.
It is consistent there because that control's branch divisor Delta = 4b^2 - 4cb^3 - 64a + 72abc - 108a^2c^2 is irreducible (sympy factor over Q, Q(i, sqrt 3); absolute irreducibility not proved). With W' empty, P is vacuous. For mu = 3, any meridian with a fixed sheet is a transposition, so a reducible separated W there would have been killed.
The genuine 2-dimensional inputs are S1/S3 (Z_i ≅ A^1, one-variable argument) and (B). The card's "plane enters only at P.4" and "C3 fails at T.3-T.4" should be corrected accordingly. Fold cusp: W irreducible. C* x C: S1 and (B) change (chi = 0). RK: no Theorem A/S input. Briancon/Henon: no rho. Every failure falls at a hypothesis, never inside the decisive P.3/T.3 logic.

## 5. Survivor datum (§4 of proof)
Permutation level only; not evidence. I verified the braid relation criterion 3 | 2h+1 by hand: with c = ab, (ab)^h a = (ba)^h b iff c^{2h+1} = 1. G = S_6, <<a>> = <<b>> = S_6, non-commuting. t_1 >= 3 is trivial by orbit counting (4 orbits need 3 transpositions).

## 6. Files
review-opus/oracle_P.py, oracle_P.log (reviewer code; 41 s for n <= 7). No git writes.
First open item for promotion: an independent review of excess-one S1/S3 and excess-cost G3/L3, which Theorem P consumes.
