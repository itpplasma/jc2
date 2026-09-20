# T3 as a planar dessin: the combinatorial form of the end condition, and what it does and does not force

Author: coordinator (Fable 5.1), 21 September 2026. AUTHOR derivation; not Luna-reviewed. Consumer: note 17, Astra's finite-image programme, PLAN lane C.

## 1. Reformulation

Let h be an irreducible m' = 1 nonproper set of type (r, s), K = T(r, s) its link at infinity, pi = < x, y | x^r = y^s > the knot group, h_K = x^r the fibre, mu_K = y^-1 x the meridian in the discriminant-slice normalization (note 17 section 1; for other (r, s) the meridian is the corresponding word). A transitive rho of degree mu with N = order of rho(h_K) induces a transitive action of pi / < h_K > = Z/r * Z/s on the D = mu/N base sheets. Define the bipartite map (dessin) M(rho): black vertices the < xbar >-orbits, white vertices the < ybar^-1 >-orbits, edges the base sheets, faces the cycles of sigmabar = ybar^-1 xbar (faces of a dessin for the pair (xbar, ybar^-1) are the cycles of the inverse product, conjugate to sigmabar). Euler's formula for the map, V - E + F = 2 - 2g, is exactly note 17's genus formula n_r + n_s - D + tbar = 2 - 2g. Hence:

Theorem 1.1. T3 (with one-place missing components) holds only if M(rho) is planar, every black vertex has degree r except at most two (an exceptional fibre each), every white vertex degree s except at most two, every face has degree 2 (a fixed sheet of sigmabar: a digon, i.e. a pair of parallel edges) or degree 2 rs c for some c >= 1 (a missing cycle of length rs c), except at most two faces, with at most two exceptions in all and, if two, coprime orders.

## 2. Counting consequences

With D edges, D/r + D/s vertices (up to the exceptions) and F = 2 + D(1 - 1/r - 1/s) faces, the face-degree sum 2D = 2 fbar + sum over long faces (>= 2rs each) gives

    fbar >= D (rs - r - s - 1)/(rs - 1) - 2rs/(rs - 1),

for (3,4): fbar >= 4D/11 - 24/11. So more than a third of the base sheets are digon faces (fixed by sigmabar) and every other face is very long. This is the precise content of "T3 forces many fixed sheets".

## 3. What is not forced

Planar bipartite maps with vertex degrees (r, s), a fraction 4/11 of digon faces and long faces otherwise exist combinatorially (a digon is a pair of parallel edges between a black and a white vertex; a trivalent black vertex can carry up to three digons, so the corner count permits fbar up to D). So T3 alone does not exclude mu > 1 at the level of Z/r * Z/s-actions; the further constraints are (i) the action must factor through pi_1(A^2 minus h) (for the dual-of-graph curve, through B_k / < Delta^2 >, a proper quotient of Z/r * Z/s), (ii) the retained sheets in Omega (not only base sheets) must satisfy T2, and (iii) T1. Both T2 and T3 push toward many fixed sheets; T1 has only been observed with few (Burau). The universal theorem is therefore "T1 together with the fixed-sheet abundance forced by T2 or T3 is impossible", and note 17's cycle-length condition (all missing cycles of length a multiple of rs) is the sharpest input from T3 to that statement: a half-twist whose permutation has a third fixed points and otherwise only cycles of length >= rs (with two exceptions) must not generate, with its conjugates inside the stabilizer, the whole stabilizer.

## 4. Evidence

`t3_lowindex_10.log`: none of the 28 covers of B_4 to index 10 with a fixed sheet is S^3-compatible; the run to index 13 is `t3_lowindex_13.log`. The two Burau covers of degree 342 fail by genus 8, by 17 exceptional missing fillings, and by a missing component with 16 places at infinity.

## 5. A consequence for the pure braid group (input for the stabilizer analysis)

Under T3 every cycle of rho(sigma) of length > 1 has length a multiple of rs on the base sheets, hence at least rs on Omega, with at most two exceptions. So the pure braid A_12 = sigma^2 and all its conjugates act with only fixed points and cycles of length at least rs/2 (6 for the quartic), again with at most two exceptions; in particular no conjugate of A_12 has a 2-, 3-, 4- or 5-cycle. Since the conjugates of A_12 generate P_k and P_k acts transitively (C/22), this is a strong constraint on the stabilizer H cap P_k that the finite-image analysis (C/54) can use: the image of every pure generator in the finite quotient has cycle type (1^d, >= rs/2, ...).

## 6. Exact form of T3 and first general-k data

Once every missing component has one place at infinity (forced by note 17, Theorem 6.1), Z_can is M~ with all boundary tori filled, so pi_1(Z_can) = H' / << lifted meridians at retained tori, lifted longitudes lambda_K^c at missing tori >>, where H' is the pullback of H to the knot group < x, y | x^(k-1) = y^k >, mu_K = y^-1 x, lambda_K = x^(k-1) mu_K^(-(k-1)k). Z_can = S^3 iff this quotient is trivial (Perelman), decidable by coset enumeration (`t3_pi1.g`, `t3_pi1_lowindex.g`). The Seifert necessary conditions of note 17 (`t3_general.g`, log `t3_general.log`) are passed by 13 of the 147 covers of B_3 to index 14, by 1 of 3 covers of B_5 to index 10 (mu = 10, exceptional orders 2 and 5) and by none of B_4 to index 10 and B_6 to index 9; so, as section 3 predicted, the necessary conditions alone are not universal, and the exact test decides the survivors.

## 7. Exact T3 results (`t3_pi1_lowindex.log`, `t3_pi1.log`)

Z_can = S^3 holds exactly for all 13 Seifert-compatible covers of B_3 to index 14 (consistent: for the cuspidal cubic T3 can hold while T1 always fails, note 08), for none of B_5 to index 10 (the mu = 10 candidate has H_1(Z_can) = Z/3), and for exactly one cover of B_4 to index 13, of degree 12. That cover fails T2 (the only B_4 cover to index 13 with chi(X_H) = 1 has degree 3, note 09 section 5) and T1 (all 118 fail C4). The standard degree-4 cover has H_1(Z_can) = Z/3; the degree-342 Burau cover has b_1(Z_can) = 16. Conclusion for B_4 to index 13: T1, T2, T3 are jointly unsatisfiable, and each single test has survivors, so the universal theorem must genuinely combine them; T2 (the Euler equality) is the test with the fewest survivors (one), T3 the next (one), T1 the weakest at small index (none pass, but the Burau covers pass at large index).

## 8. CORRECTION (see note 17 section 9)

Sections 2 and 5 (the bound fbar >= 4D/11 and the "cycles a multiple of rs" statement) and the exact-test results of sections 6-7 rest on the 0-framing lift for the missing fillings, which the audit C/58 shows to be unjustified; they are withdrawn. Section 1 stands in the weakened form: planarity of the dessin with digon faces at the fixed sheets and no constraint on the other face degrees; the resulting count is tbar >= D(1 - 1/r - 1/s) + 2 - (short-orbit corrections), i.e. the meridian has many short cycles on the base sheets, not necessarily fixed points.
