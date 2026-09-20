# Paper proofs for the reducible sector: the k-component Euler bound and product actions

Author: coordinator (Fable 5.1), 21 September 2026. AUTHOR-PROOFS; not Luna-reviewed. Inputs: the reviewed identity (E1), the reviewed C3P theorem, note 15 (fingerprint B_4 x B_4 for two dual-of-graph (3,4) curves through O).

## 1. The k-component Euler bound

Let D = h_1 cup .. cup h_k be an admissible nonproper set whose components are dual-of-graph (3,4) curves through O (2 cusps and 1 node each), meeting each other affinely in I_(ij) ordinary nodes (I_(ij) = 16 - (intersection multiplicity at O)). Special points: the 2k cusps (1 branch), the k nodes (2 branches), the sum_(i<j) I_(ij) intersection nodes (2 branches). For component i, beta_i = 4 + sum_(j != i) I_(ij). With m_i = mu - d_i missing sheets over h_i and n_p >= 0, (E1) gives

    sum_i (mu - d_i)(beta_i - 1) = sum_p (mu - n_p) - (mu - 1) <= mu (3k + sum_(i<j) I_(ij)) - mu + 1.

For I_(ij) = I constant this is

    sum_i m_i <= [ mu (3k - 1 + k(k-1) I / 2) + 1 ] / (3 + (k-1) I).                       (EB_k)

For k = 1: mu <= 1 + 3d (note 09). For k = 2, I = 9 (the certified sample two_dual34 has 9 affine intersection points): d_1 + d_2 >= (10 mu - 1)/12, so the two retained fractions average at least 5/12. As k grows the right side of (EB_k) is asymptotically mu k / 2: on average each component must retain at least half of the sheets, more than the one third of the irreducible case. Equality in (E1) (test T2) additionally fixes sum_p n_p; the inequality is what a scan uses first.

## 2. Product actions

Hypothesis (P): G = pi_1(A^2 minus D) = G_1 x .. x G_k with the meridians of h_i in the factor G_i (fingerprint-exact for k = 2, note 15), and (H*): for every i the peripheral subgroup Gamma_i contains G_j for all j != i. (H*) holds when the meridians of h_j at the I_(ij) points of h_i cap h_j generate G_j; these are half-twists of B_4 along I_(ij) >= 9 arcs, and three suitably placed half-twists already generate B_4, so (H*) is expected and is checkable from the marked braid data of the union; it is not proved here.

Lemma 2.1. Under (P) and (H*), for a transitive action rho satisfying C2 and C3P, the retained set R_i is a union of orbits of G_(i^) := prod_(j != i) G_j, all these orbits have the same size b_(i^) (G_(i^) is normal in G, so its orbits are blocks), and d_i >= b_(i^), b_(i^) divides d_i. Moreover G_i acts transitively on the mu / b_(i^) orbits of G_(i^).

Proof. R_i is Gamma_i-invariant (C3P) and Gamma_i contains G_(i^); the orbits of a normal subgroup of a transitive group are blocks of equal size; R_i is nonempty (C2); transitivity of G = G_i x G_(i^) on Omega induces transitivity of G_i on Omega / G_(i^). QED.

Corollary 2.2 (k = 2, I = 9). Combining Lemma 2.1 with (EB_2): b_1 + b_2 <= d_2 + d_1 and d_1 + d_2 >= (10 mu - 1)/12 are compatible, but Lemma 2.1 also gives d_1 = e_1 b_2 with e_1 the number of G_2-orbits contained in R_1, and the meridian m_1 fixes every point of R_1, so m_1 acts trivially on e_1 of the mu / b_2 orbits of G_2 and G_1 permutes these orbits transitively; the induced action of G_1 = B_4 on Omega / G_2 is a transitive B_4-action of degree mu / b_2 in which the half-twist m_1 fixes at least e_1 >= 1 points and, if b_2 < mu, moves at least one. So every irreducible-sector obstruction (notes 08, 09: C/22 for the strand image, the Euler window, the finite-image results) applies to the induced action of each factor on the orbit space of the others. In particular if the irreducible B_4 programme proves that no transitive B_4-action of degree > 1 with a fixed half-twist point satisfies the source conditions inherited by the quotient, then under (P) and (H*) each G_(i^) must be transitive (b_(i^) = mu), i.e. R_i = Omega for all i, which contradicts the existence of a missing sheet over h_i. That is the reduction of the reducible sector to the irreducible one, conditional on (P), (H*) and on identifying which source conditions descend to the orbit space (C2 descends as stated; the Euler condition must be recomputed for the quotient action, which is the induced action on a smaller set and is not itself a Keller cover).

## 3. What is proved and what is not

Section 1 is unconditional given (E1). Lemma 2.1 is unconditional given (P) and (H*). Corollary 2.2's last step is a programme, not a theorem: the descent of the Euler condition to the orbit space is not established, and (P), (H*) are fingerprint-level.
