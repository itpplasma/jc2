# E = 1 with a reducible W: the single-cycle block lemma and translation flattening exclude every union whose parts are separated at infinity

Card (Claude Opus worker, FA/06 cell R7, E = 1 sub-cell; 23 September 2026):
- Claim: Theorem P (E = 1, W = Gamma_{j0} u W', W' != empty): if rho(N_0) and rho(N') commute, where N_0 and N' are the normal closures of the Gamma_{j0}-meridians and the W'-meridians, then no Keller map exists. Lemma T: under E = 1, if the closures of Gamma_{j0} and W' share no point of L_inf, then they commute (for any finite position: tangency, triple points, W' through p0). Corollary R: the same for Gamma_{j0}, Gamma_1 of one coprime type (r,s) with distinct kappa. Theorem C: the generation count of the task ((i)+(ii)) excludes E = 1 whenever rho(pi_1) = <rho(G_{p0}), one meridian per W'-component>.
- Checkpoint answer: W = Gamma_0 (an A_{2h} cusp, any h >= 1, plus any nodes) u Gamma_1 (an immersed nodal polynomial curve) is EXCLUDED for all h and mu when the points at infinity differ, or when both curves have one coprime type with distinct kappa. The first surviving datum lies in the shared-infinity class: mu = 6, m = 2, H = S_3 (h = 1 mod 3), meridian types 2 1^4 and 2 1^4, and local group at p0 = the T(2,2h+1) knot group. It needs at least 3 Gamma_1-conjugates.
- Status: Theorem P, Theorem C: AUTHOR-PROOF. Lemma T: AUTHOR-PROOF modulo Oka-Sakamoto 1978 (QUOTED-CHECKED, w3r1-l1-lit-oka-domrina) and the standard triviality of a small translation outside Milnor balls (the same input as excess-one-mu8 Lemma D). Corollary R: AP given Claim R (IPWS, k = 2). Group part: EXACT-COMPUTATION-SCOPED (check_P.g, GAP, 86 transitive groups of degree <= 8, 724 pairs, 0 violations; independent check_P.py, 1388 pairs in degree <= 6, 0 violations).
- Base: 520f5960 (HEAD b3b2289b differs only in registry files). No git writes.
- Depends on: excess-one S1, S3, S4 (AP), (B) (IPWS), excess-cost L1 (AP), zero-excess Lemma 2 argument (IPWS per coordinator), Oka-Sakamoto (QC), Claim R (IPWS).
- The plane enters only at P.4 (the fixed sheet of b, from (B): sum m_i = mu - 2 < mu) and through the plane-curve product theorems (T.4).
- Control, fold cusp W = (z^3+wz, w): W is irreducible, so P does not apply. In C, G_{p0} is transitive by itself because mu = m+1. It fails at the budget line C.2 (mu - 1 >= m + 1).
- Control, punctured-plane C* x C pairs: chi(source) = 0 shifts (B), so b may lack a fixed sheet. It fails at P.4. The GAP control finds 211 commuting pairs once the fixed point is dropped.
- Control, RK tau_2 o S o tau_2 (unconventional/ideas.md section 3): no Theorem A, so the S1/S3 single-cycle input fails at P.1.
- Control, C3 (docs/control-normalization.md): there is no plane-curve complement. It fails at T.3-T.4 (van Kampen over plane-curve balls, Oka-Sakamoto) and at P.4.
- Control, Briancon: there is no mate and so no rho; the statement is vacuous at P.0. Control, Henon: S_F is empty, so it is vacuous at P.0.
- Positive control, excess-one-mu8 (a (2,3) cusp u a nodal (2,3) cubic, shared place, distinct kappa): Corollary R kills it for every position, consistent with Theorem K there.
- First gap: two ramified polynomial curves sharing their point at infinity, with either equal kappa or different or non-coprime types in one direction class. These are the same open classes as R/r3-r6-union-reduction-k and R/w4r1 section 5. The minimal permutation datum is the mu = 6 one above.

## 0. Setting (excess-one S, E = 1)

Here x0 in Z_{i0} lies over the singular branch beta at p0 in Gamma_{j0}, with d_{x0} = m+1 and m >= 2. Also k_{j0} = 1 and nu_i = 1 (S1, S3). Every other branch of S_F is smooth, and d_x = m_i at every x != x0. W is the union of the ramified components, W' = W \ Gamma_{j0}, and G = rho(pi_1(C^2 \ W)) (S6) is transitive on mu sheets. Write a = rho(gamma_{j0}), and for a component Gamma_j of W' write b_j = rho(gamma_j), with support S_j, c_j nontrivial cycles and f_j missing primes with m_i = 1. Let f_u count the m_i = 1 primes over unramified components. Then (B) with E = 1 reads
    mu - 2 = m + sum_j (S_j + f_j) + f_u.                                    (B1)

## 1. Theorem P (single-cycle block lemma)

Theorem P. Under E = 1 with W' != empty, the groups A := rho(N_0) and B := rho(N') do not commute elementwise.
Proof. Suppose [A,B] = 1.
P.1 (a is one cycle). Over a generic point y of Gamma_{j0}, the only non-source point of X is the unique point of Z_{i0} (k_{j0} = 1, nu = 1), and its local degree is m. So a has cycle type m 1^{mu-m}: exactly one nontrivial cycle.
P.2. The meridians normally generate pi_1(C^2 \ W), so G = AB. A is normal in G, and G permutes the A-orbits transitively. Since A fixes each A-orbit, B already permutes the A-orbits transitively.
P.3 (A is transitive). Take b' in B and an A-orbit O. Then a b' = b' a, so a moves a point x of O iff it moves b'x in b'O. Since a != 1, a moves points of every A-orbit. But the one nontrivial cycle of a lies inside a single A-orbit (a is in A). So there is exactly one A-orbit, and A is transitive.
P.4 (plane line). The centralizer of a transitive group is semiregular, so every 1 != b in B is fixed-point-free. Take a ramified Gamma_1 in W' and b = b_1. Then b != 1, because some Z_i over Gamma_1 has m_i >= 2. But the missing sheets over a generic point of Gamma_1 number sum_{i over Gamma_1} m_i <= mu - 2 < mu by (B1), so b fixes a source sheet. Contradiction. QED.
Remark. This is the E = 1 twin of pi1-lattice Lemma U, which needs a transverse mutual node and Theorem A at it. P needs no mutual point at all, only the single cycle P.1, and so it survives tangential and higher contacts. Lemma C of excess-one-mu8 is the special case of a central b.

## 2. Lemma T (translation flattening)

Lemma T. Assume E = 1 and that the closures of Gamma_{j0} and W' in P^2 have no common point on L_inf. Then [rho(N_0), rho(N')] = 1.
T.1 (rho flattens). At q != p0, every x over q has d_x = m_i and a smooth C_x, so rho(G_q) is abelian (zero-excess Lemma 2 argument). At p0, rho_x factors through pi_1(B \ C_x) (L1) for each x, so rho|G_{p0} factors through lambda: G_{p0} -> prod_{branches C at p0} pi_1(B_{p0} \ C). Hence rho factors through
    Q := pi_1(C^2 \ W) / << [G_q, G_q] (q in Gamma_{j0} n W', q != p0), ker lambda >>.
T.2 (translate). Put W_v := Gamma_{j0} u (W' + v) for a small generic v. Translation fixes L_inf pointwise, so the closures stay disjoint at infinity, and Bezout gives affine intersection number d_0 d'. For generic v, the difference map Gamma_{j0}^reg x W'^reg -> C^2 is regular at every preimage of v (Sard), and v avoids the finitely many curves Sing - W', Gamma - Sing. So Gamma_{j0} n (W'+v) consists of d_0 d' distinct transverse points of smooth branches. Outside Milnor balls B_q around the points q of Gamma_{j0} n W' (p0 included when it is such a point), the family W_{tv}, t in [0,1], is isotopic. This is standard, the same input as excess-one-mu8 Lemma D and Claim R Step 5, since W' + tv never meets Gamma_{j0} near infinity. Self-singularities of Gamma_{j0} and of W' move rigidly.
T.3 (van Kampen). pi_1(C^2 \ W_v) is the amalgam of K := pi_1(C^2 \ (W u B_q's)) = pi_1(C^2 \ W) (conic structure) with the groups pi_1(B_q \ W_v) over pi_1(∂B_q \ W). Define psi into Q on K by the quotient map. For q != p0, send pi_1(B_q \ W_v) through H_1(B_q \ W_v) = Z^{#branches at q} = G_q^ab. The translated branches remain one disc per branch, and a translated node of W' remains two branches. For q = p0, map B \ W_v -> prod_C (B \ C_v) by inclusions, with C_v the (possibly translated) branch, isotopic rel boundary data to C. This matches lambda on ∂B. So psi is well defined and surjective, and it sends Gamma_{j0}-meridians to Gamma_{j0}-meridians and (W'+v)-meridians to W'-meridians.
T.4 (plane product). By Oka-Sakamoto (affine form with reducible curves allowed; the isomorphism is inclusion-induced and meridians of C_i go to factor i), pi_1(C^2 \ W_v) = pi_1(C^2 \ Gamma_{j0}) x pi_1(C^2 \ (W'+v)). So the two meridian normal closures commute, and applying rho o psi gives the claim. QED.
Corollary (checkpoint). E = 1 with a reducible W whose parts Gamma_{j0} and W' are separated at infinity is impossible. In particular, W = Gamma_0 (an A_{2h} cusp, any h >= 1, any extra nodes) u Gamma_1 (an immersed nodal polynomial curve) with different points at infinity is excluded, for every h and mu and every finite position (tangency with Gamma_0, triple points, Gamma_1 through p0 or through a node).
Corollary R (shared direction). Let Gamma_{j0} and Gamma_1 be polynomial curves of one coprime type (r,s) with kappa_0 != kappa_1, and W' = Gamma_1. Translation preserves (r,s) and kappa. The weighted top form of Gamma_1's equation, const*(b_1^r x^s - a_1^s y^r), evaluated on (a_0 t^r, b_0 t^s), has t^{rs}-coefficient proportional to b_1^r a_0^s - a_1^s b_0^r, which is nonzero. So the affine intersection count stays rs for every v, and no crossing escapes to infinity. After a generic translation, every mutual point is a transverse node off the self-singularities, so Claim R (IPWS, k = 2) gives the product. Then T.3 and P apply. The mu = 8 control is of this form.

## 3. Theorem C (the task's generation count)

Let rank(X) := mu - #orbits<X>, and for a permutation g let rank(g) = |supp g| - #cycles(g). Then rank<H, g_1..g_k> <= rank(H) + sum rank(g_i) (a spanning forest). Also rank(rho(G_{p0})) = sum_{x over p0}(d_x - 1) = m + sum_j e_j (S_j - c_j), where e_j is the number of branches of Gamma_j at p0 (each carries one point of every Z_i over Gamma_j, by nu = 1).
Theorem C. If G is generated by rho(G_{p0}), t_{j0} conjugates of a, and t_j conjugates of each b_j, then transitivity and (B1) force
    t_{j0}(m-1) + sum_j (t_j + e_j)(S_j - c_j) >= 1 + sum_j (S_j + f_j) + f_u.     (C.1)
C.2: if t_{j0} = 0 and t_j + e_j <= 1 for every j, then (C.1) fails, because the left side minus the right side is at most -1 - sum c_j < 0. Hence "O_{p0}(W) generated by G_{p0} and one meridian per component" is excluded. The plane enters through mu - 1 = m + 1 + ... ((B1)). In the fold cusp, mu - 1 = m and (C.1) holds with t = 0.
The count is weaker than P: the mu = 8 control needs t_1 >= 2 (2 + 2*3 >= 7) and passes (C.1), and P kills it.

## 4. The first surviving datum (shared infinity)

P is proved only when commutation holds. The live class is therefore the shared point at infinity without the Claim R hypotheses. By (B1), mu = m + S_1 + f + 2 >= 6. The minimal datum surviving (i) (B1), (ii) (C.1), (iii) Lemma 5 / S4 (2 S_1 <= mu) and non-commutation is:
  mu = 6, m = 2, H = S_3 on O_{x0} = {1,2,3} (a = (1,2), a' = (2,3); the T(2,2h+1) relation holds iff 3 | 2h+1, and h = 1, 4 are checked), gamma_1 of type 2 1^4 (m_1 = 2, k_1 = 1, f = 0), the node pair (4,5), (1,6) (disjoint and commuting), a third conjugate (3,4), and G = S_6 with <<a>>, <<b>> noncommuting. The local group at p0 is the T(2,2h+1) knot group, with Gamma_1 not through p0.
Checked by GAP (check_P.g) and independently in Python (check_P.py): G is transitive of order 720, [A,B] != 1, and none of the 15^2 choices of two transposition b-conjugates is transitive together with <a,a'> (so t_1 >= 3, as (C.1) predicts: 2 + t_1 >= 5).
This datum is permutation-level only. Its realization requires Gamma_0 (with a (2,3) or (2,9), ... cusp) and a nodal Gamma_1 sharing their point at infinity, with equal kappa or of a different type, and a flattened O_{p0}(W) that is not a product. No such curve pair was computed here.

## 5. Oracles

check_P.g (sha256 fd2464c2..., GAP, 1.3 s, log check_P.log). For all 86 transitive groups of degree 2-8, every class representative a with one nontrivial cycle and every b != 1: violations (commuting normal closures, transitive join, b with a fixed point) = 0 of 724 tested. Control: 211 hits once b is fixed-point-free. It then verifies the survivor datum.
check_P.py (sha256 d5454476..., pure Python, 103 s, log check_P_py.log) is independent code (its own closure and normal closure). For n <= 6, a = the canonical k-cycle and b ranges over all of S_n with <a,b> transitive: 0 violations in 1388 pairs, 15 fixed-point-free control hits. It repeats the survivor checks.
Scope: the oracles test only the group lemma P.2-P.4 and the survivor datum. Lemma T is a proof, not a computation.

## 6. Next step

Take a shared-infinity pair from the first gap, e.g. Gamma_0 = {y^2 = x^3} and a nodal Gamma_1 of type (2,5) or (3,4) in the same direction class. Compute O_{p0}(W) (ZvK, specialized coefficients, timeout 120) and test commutation of the meridian normal closures. Commutation gives a kill by P; failure gives a genuine T1-T3 candidate. Reviewer check: T.2 genericity/triviality and the p0-ball map in T.3.
