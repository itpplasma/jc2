# The E6-degenerate graph duals: the (4,5) seed is unique up to affine equivalence, its universal space has group B_5 by a Hopfian squeeze, and the higher-n family surjects onto B_n

Author: coordinator (Fable 5.1), 21 September 2026. Status: AUTHOR; imports C/100-101 (reviewed: the exported degree-five presentation is `B_5`), Lemma S (note 25), Lemma L (note 26), residual finiteness of braid groups (Krammer-Bigelow linearity), Hopf property of finitely generated residually finite groups. Exact computation `sage/e6_dual_56.sage` (`run_e6_dual_56.log`, `fp_e6_dual_56.log`). Not Luna-reviewed. Consumer: the E6 lane (Codex; "propagation beyond the seed"), note 29 section 5 (the one uncertified stratum).

## 1. The seed is one curve

The `(4,5)` E6 + cusp stratum is the graph-dual cell with `P''` having a double root: `(p, q) = (P', xi P' - P)`, `P` monic of degree 5, `P''(0) = P'''(0) = 0`, `P''(1) = 0`. Writing `P = xi^5 + c_4 xi^4 + c_3 xi^3 + c_2 xi^2 + c_1 xi + c_0`, `P'' = 20 xi^3 + 12 c_4 xi^2 + 6 c_3 xi + 2 c_2`, the conditions force `c_2 = c_3 = 0`, `c_4 = -5/3`, leaving only `(c_1, c_0)`, which is the `(u, v)`-translation plane of the member itself. So up to affine changes of `xi` and target translations there is exactly ONE `(4,5)` E6 + cusp graph dual,

    P = xi^5 - (5/3) xi^4,    p = P' = 5 xi^3 (xi - 4/3),    q = xi P' - P = 4 xi^5 - 5 xi^4 (the note 22 section 7 sample `p' = xi^2(xi-1)`, `q' = xi p'` is this curve after rescaling `xi` and a target shear),

with one `E_6`, one ordinary cusp and two nodes. This is why the joint certificate of note 29 section 5 reports `dim Lambda_p + dim Lambda_q = 1 + 2` and finds no general-position slice: the stratum has no moduli beyond the plane and scaling. Every "(4,5) E6 + cusp" statement is a statement about this one curve.

## 2. Universal space of the family and the Hopfian squeeze

Let `Lambda_n := { P in Poly_n : P''(0) = P'''(0) = 0 }` (one degenerate flex at `0`, other flexes free) and `U_n := Lambda_n minus Disc`, the universal space of the E6-degenerate graph duals of type `(n-1, n)`; the members are its `(c_1, c_0)`-slices. `Lambda_n` is a linear subspace of `Poly_n` containing the fibre direction `c_0`, so Lemma S applied to `Poly_n minus Disc` with the slice `U_n` gives `pi_1(U_n) ->> B_n`, and Lemma S applied to `U_n` gives, for every member `h`, `pi_1(A^2 minus h) ->> pi_1(U_n)`.

For `n = 5`: `Lambda_5 = { c_2 = c_3 = 0 }` has coordinates `(c_4, c_1, c_0)`; the members with `c_4 != 0` are all equivalent to the seed (scaling `xi`), and `c_4 = 0` gives `P = xi^5 + c_1 xi + c_0`, the `(4,5)` torus-knot curve. C/100-101 (reviewed) give `pi_1(seed complement) = B_5`. Hence `B_5 ->> pi_1(U_5) ->> B_5`. `B_5` is residually finite (linear) and finitely generated, hence Hopfian, so the composite surjection `B_5 -> B_5` is an isomorphism and both arrows are isomorphisms: `pi_1(U_5) = B_5`, and the slice inclusion of the seed induces an isomorphism onto `pi_1(U_5)`. (The torus-knot member's group `<a, b | a^4 = b^5>` surjects onto `B_5` through `U_5`, consistent with note 25 section 3 (i).)

## 3. Higher n: the family surjects onto B_n; sample (5,6)

For `n >= 6` the members of `U_n` are graph duals with one `E_6`, `n - 4` ordinary cusps and nodes (generic member), and `pi_1(member) ->> pi_1(U_n) ->> B_n`. The sample `P = xi^6 + xi^5 - 3 xi^4 + 2 xi + 1` (`P'' = 30 xi^2 (xi^2 + (2/3) xi - 6/5)`, affine Tjurina 15 = `E_6` (6) + two cusps (4) + five nodes (5)) has a certified nonabelian presentation with 5 generators and 9 relators after simplification (`G_e6_dual_56_full.g`); its low-index fingerprint against `B_6` (per index `[1, 1, 1, 1, 1, 3]` up to 6, `braid_fingerprint.log`) is in `fp_e6_dual_56.log` (appended in section 5 when the GAP run finishes).

If the fingerprint matches, the natural conjecture is `pi_1(U_n) = B_n` and equality for every member off `Sigma_(Lambda_n)` (Lemma L inside `U_n`: `Lambda_n` contains the `u`-direction `c_1`, its `u`-quotient is an affine space, coprimality of `(n-1, n)` excludes non-birational members). The Hopfian squeeze proves it for any `n` for which ONE member is shown to have group exactly `B_n`; the seed does this for `n = 5`. A degree-six exported presentation with a certified isomorphism to `B_6` (the C/100-101 method) would settle `n = 6` the same way, and then all off-`Sigma` members of type `(5,6)` with one `E_6`, two cusps and five nodes have group `B_6`.

## 4. What this gives the E6 lane

1. The `(4,5)` seed has no deformation inside its stratum: any "propagation" is to higher `n` (`U_n`) or to other degenerate flex patterns (`P''` with a triple root: `(t^4, t^5)`-type members, link-excluded; two double roots of `P''`, etc.), each a linear subspace of `Poly_n` with the same Lemma S/L structure.
2. For the source/Euler adapter the relevant group is `pi_1(U_n)`, a quotient of every member's group and a group surjecting onto `B_n`; for `n = 5` it is `B_5` exactly, so the C/97 consumer's group input is the universal one, not a sample-dependent one.
3. The complete list of nonabelian irreducible primitive candidates that the geometry lane has NOT excluded at author scope is now: the E6-degenerate graph duals `U_n` (and other graph-dual degenerations with `P''` non-squarefree), plus members on `Sigma` of the certified strata. Every ordinary member of every cusp cell that is not a graph dual, and every member with exactly one tacnode/triple point/`A_4`/`E_6` plus nodes in the certified types, is abelian.

## 5. Fingerprint

`fp_e6_dual_56.log`: conjugacy classes of subgroups of index `<= 6` per index `[1, 1, 1, 1, 1, 3]`, no epimorphisms onto `S_3, A_4, S_4, A_5, S_5`: identical to `B_6` (`braid_fingerprint.log`). So the `(5,6)` member with one `E_6`, two cusps and five nodes has the `B_6` fingerprint, as conjectured in section 3; a certified isomorphism with `B_6` would, by the Hopfian squeeze, give `pi_1(U_6) = B_6` and `B_6` for every off-`Sigma` member of that type.

## 6. Explicit epimorphism of the (5,6) group onto B_6

`sage/e6_56_rootmap_search.sage` (`e6_56_rootmap_search.log`): the Tietze-simplified presentation of `G = pi_1` of the `(5,6)` member (`sage/tz_e6_56.g`: generators `f1..f5`, nine relators) admits the assignment

    f1 -> a_12,  f2 -> a_13,  f3 -> a_14,  f4 -> a_45,  f5 -> a_46      (a_ij = positive half twist of strands i, j),

under which all nine relators are trivial in `B_6` (exact Garside normal forms; the first of several solutions with `f1 = sigma_1` fixed by conjugation symmetry). The five half twists form a spanning tree on the six strands (vertex 1 of degree 3, vertex 4 of degree 3), so they generate `B_6`: `phi : G ->> B_6` is an explicit epimorphism, the "literal root epimorphism" for this member. Injectivity, hence `G = B_6` and by the squeeze `pi_1(U_6) = B_6`, is equivalent to the tree presentation relations of `B_6` for this tree (Sergiescu: adjacent edges braid, disjoint edges commute, and one cyclic-star relation at each degree-3 vertex) holding in `G`; this is the degree-six analogue of the free-word derivation of C/100 and is left as the bounded next step (attempted below with GAP rewriting).

GAP attempts (`sage/sergiescu_check.g`, `sage/tz_consequence.g`): Knuth-Bendix `IsOne` did not terminate in 240 s, and Tietze elimination is inconclusive (it rewrites the relator set rather than removing the added tree relator), so the tree relations are neither verified nor refuted by these runs. The status of `G = B_6` for the `(5,6)` member is: explicit epimorphism onto `B_6`, `B_6` fingerprint to index 6, injectivity open; a free-word derivation of the twelve tree relators from the nine relators (C/100's method) is the certificate to produce.
