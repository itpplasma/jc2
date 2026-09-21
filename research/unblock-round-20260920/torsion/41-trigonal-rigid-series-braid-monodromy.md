# The rigid trigonal series by B_3 braid monodromy: exactly floor((s-1)/3) nodes, an Artin-type presentation with two odd-power relations, and the H_3 identification of the (3,5) cusp + A_4 group

Author: coordinator (Fable 5.1), 21 September 2026. Status: paper proofs (sections 2-3) using standard facts on braid monodromy of polynomial curves; section 4 is the structural consequence and the identification for `(3,5)`, whose transport data are those of Codex's C/203-206 intake. No new computation. Not Luna-reviewed. Consumer: PLAN item 1 (rigid trigonal families: the asymmetric cases such as `(3,8)` `A_2 + A_8` that C/214-233 do not cover), the source-Euler consumers, which need the local branch data and the node count.

## 1. The series

Type `(3, s)`, `gcd(3, s) = 1`, `p` with two simple critical points `c_1, c_2` (critical values `u_1 != u_2`), `q' = b p'` with `b` vanishing to orders `k_1 - 1 >= 0`, `k_2 - 1 >= 0` at `c_1, c_2` (so the curve has an `A_(2k_i)` point over `u_i`; `k_i = 1` is an ordinary cusp). Note 37 section 8 / note 38: the fixed-`p` stratum is maximally rigid iff

    k_1 + k_2 = s - 1 - floor((s-1)/3).                                       (1)

## 2. The node count from the exponent sum

**Proposition 1.** A member of the series (rigid or not) whose remaining affine singularities are ordinary nodes has exactly

    n = s - 1 - k_1 - k_2

nodes; in the rigid case (1), `n = floor((s-1)/3)`.

Proof. Project to `u`. The curve is monic of degree 3 in `v` with one place at infinity of type `(3, s)`, so the braid monodromy around a large circle in the `u`-plane is the `(3, s)` torus-knot braid `(sigma_1 sigma_2)^s in B_3`, of exponent sum `2s`. The singular fibres are: the fibre over `u_i`, containing the `A_(2k_i)` point, where two of the three sheets collide with local braid a conjugate of `sigma^(2k_i + 1)` (the `(2, 2k_i + 1)` branch) and the third sheet is elsewhere (generically); and one fibre per node, local braid a conjugate of `sigma^2`. The product of the local braids equals the braid at infinity, and the exponent sum is a homomorphism `B_3 -> Z`, so `(2k_1 + 1) + (2k_2 + 1) + 2n = 2s`. QED.

The same count with the delta budget: `delta_aff = (3-1)(s-1)/2 = s - 1 = k_1 + k_2 + n` (an `A_(2k)` point has `delta = k`), consistent.

Examples: `(3,5)`, `(k_1, k_2) = (1, 2)`: `n = 1`; `(3,7)`, `(2, 2)`: `n = 2`; `(3,8)`, `(1, 4)`: `n = 2`; `(3,10)`, `k_1 + k_2 = 6`: `n = 3`; `(3,11)`, `k_1 + k_2 = 7`: `n = 3`. So the rigid trigonal curves have very few nodes: at most a third of the degree, against `s - 3` nodes for the generic maximal-cusp curve and `s - 1` for the generic curve.

## 3. The presentation

**Proposition 2.** With meridian generators `x_1, x_2, x_3` of a generic fibre, the complement group of a member of the series is

    G = < x_1, x_2, x_3 | R(u_1), R(u_2), C_1, ..., C_n >,

where `R(u_i)` is the relation `x = beta_i(x)` for the local braid `beta_i = g_i sigma^(2k_i+1) g_i^(-1)` of the `A_(2k_i)` fibre, i.e. the `(2, 2k_i + 1)` torus-knot relation `(y z)^(k_i) y = z (y z)^(k_i)` between the two transported meridians `y = g_i(x_a)`, `z = g_i(x_b)` of the colliding sheets, and `C_j` is the commutation `[g_j(x_a), g_j(x_b)] = 1` of the two transported meridians colliding at the `j`-th node. In particular `G` is a quotient of the Artin group `A(2k_1 + 1, 2k_2 + 1)` of the Coxeter graph `a --(2k_1+1)-- b --(2k_2+1)-- c` (three generators, two odd-power relations) whenever the two `A`-points involve a common sheet `b` and distinct other sheets, by `n` further commutation relations.

Proof. Zariski-van Kampen with the vertical projection (monic in `v`, no vertical asymptotes): generators the fibre meridians, one relation set per singular fibre, `x = beta(x)` for the local braid `beta`; for a conjugate of `sigma^m` on two strands the relation set reduces to the single torus-knot relation on the two transported meridians (`m` odd) or the commutation of `(yz)^(m/2)` type (`m = 2`: `[y, z] = 1`). The three sheets over `u_1` are `{ colliding pair }` plus one, and likewise over `u_2`; the two colliding pairs share exactly one sheet or coincide; the shared-sheet case gives the chain graph. QED.

## 4. Consequences

1. **`(3,5)`, cusp + `A_4` + one node.** `k_1 = 1`, `k_2 = 2`, `n = 1`: `G` is a quotient of `A(3, 5) = < a, b, c | aba = bab, (bc)^2 b = c (bc)^2 >` by one commutation. With the actual transports of C/203-206 that commutation is `[a, c] = 1` between the two non-shared sheets, and `G = < a, b, c | aba = bab, bcbcb = cbcbc, ac = ca >`, the Artin group of type `H_3` (Coxeter diagram `3 - 5`, the icosahedral group), which is Codex's identification "rank-three Artin `H_3` presentation" and explains the finite quotients found in note 37 (`A_5`, `A_6`, `PSL(2,11)`: quotients of the Coxeter group `H_3 = A_5 x Z/2` and of the Artin group through its `SL_2`-type representations), the trivial Alexander polynomial, and the fingerprint `[1,1,1,1,3,5,1,1]`. Since Codex's source composition (C/220-223 for the balanced series, C/203-206 for this seed) kills this stratum, no further group theory is needed there.
2. **`(3,7)`, `A_4 + A_4`, two nodes:** quotient of `A(5, 5)` by two commutations (closed by C/214-223).
3. **`(3,8)`, `A_2 + A_8`, two nodes:** quotient of `A(3, 9)` by two commutations; the fingerprint equals `B_4 = A(3, 3)`'s, which would mean the two node commutations reduce the 9-relation to a 3-relation. This is the trigonal rigid case still outside C/214-233; the presentation above gives the C-lane the exact marked input (local branches `(2,3)` over `u_1`, `(2,9)` over `u_2`, two nodes, sheets shared as in section 3), and the Euler identity used for the seed (`1 = n_cusp + n_(A_4) - d`) should have the analogue `1 = n_(A_2) + n_(A_8) - d` with the same shared retained test, since the local structure over each `u_i` is again one unibranch point plus one transverse sheet.
4. **General `(3, s)`:** all rigid members are quotients of `A(2k_1 + 1, 2k_2 + 1)` by `floor((s-1)/3)` commutations of transported meridians. The transports are determined by the Hurwitz factorization `(sigma_1 sigma_2)^s = beta_1 beta_2 gamma_1 ... gamma_n` in `B_3`; for the real members with real ordered critical values and real nodes the factorization is the real-morsification normal form Codex's C/214-217 derive by the operator `D = (1/p') d/dt`, so the presentation is uniform across the series and the source composition can be stated once for all `(k_1, k_2)`.

## 5. What this replaces

No further enumeration or group fingerprinting is needed for the trigonal rigid series: Propositions 1-2 give the node count, the local branch types and the shape of the presentation for every `(k_1, k_2, s)`, the balanced and adjacent families are source-closed (C/214-233), and the remaining asymmetric members are handed over in the same marked form. The analogous statements for `r = 4` (four strands, `B_4` braid monodromy, at most `3` critical points) are the next paper item; the exponent-sum count reads `sum_i (a_i-type contributions) + 2n = 2s` with the local braids of the vertical branches.
