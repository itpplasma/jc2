# Complement groups beyond the nodal case: cusps, two components, m' = 2 (certified computation, bounded cover tests)

Author: coordinator (Fable 5.1), 20 September 2026, night. Status: EXACT-COMPUTATION (certified braid monodromy, Sage 10 + SIROCCO 2.1.1; group analysis in GAP 4.16 with explicit bounds) for the listed inputs; the bounded cover tests are finite checks; nothing here is a universal theorem and nothing is Luna-reviewed. Consumer: the reviewed Nori exclusion `C_20260920_NORI_COPRIME_NODAL_EXCLUSION` (which this note calibrates beyond its hypotheses) and the abelian-complement theorem `UNBLOCK_20260920_ABELIAN_COMPLEMENT_AUTOMORPHISM` (which turns every abelian row below into an excluded nonproper set).

## 1. Question

Note 04 and the reviewed Nori application settle the irreducible, m' = 1, coprime-degree, ordinary-nodal nonproper sets: the complement group is Z, so no Keller counterexample has such a nonproper set. The remaining admissible geometries are (a) non-nodal affine singularities, (b) several components, (c) non-primitive infinity data m' > 1. This note computes certified complement groups in each of the three directions, locates the first curves with nonabelian complement, and runs the bounded cover tests (C1)-(C4) of `../98-handover.md` section 4 on them.

## 2. The Nori threshold, rederived

For an irreducible curve of Chau type (r, s), gcd(r, s) = 1, 1 < r < s, the strict transform after resolving only the point at infinity has self-intersection rs (the branch at O is (eta^(s-r), eta^s), and the multiplicities of its embedded resolution have square sum (s-r)s). Resolving an affine singular point p of the strict transform to normal crossings costs sum of squares of the centre multiplicities, while removing p from the node count costs 2 delta_p = sum m_i(m_i - 1); the net cost is E_p = sum m_i. With delta_aff = (r-1)(s-1)/2 fixed by genus zero, Nori's inequality C~^2 > 2 #nodes(C~) reads

    r + s - 1 > sum over non-nodal affine p of E_p,

and an ordinary cusp has E_p = 2 + 1 + 1 = 4. This agrees with the finite-cost extension in `research/frontier-global-20260920/C/02-luna-review-nori-nodal-exclusion.md`. The inequality is sufficient for an abelian affine complement; the table shows it is far from necessary.

## 3. Inputs and checks

Curves are built as xi -> (p(xi), q(xi)) with prescribed ordinary cusps: p' and q' share c simple roots at chosen integers, the cofactors have random integer coefficients in [-3, 3] (`cusp_curve.sage`, seeded). Checks before any group computation: the implicit equation F = Res_xi(u - p, v - q) has degree s and is squarefree (birational, one place at infinity), and the affine singular scheme of F has length delta_aff + c. Under the stated hypotheses (birational one-place parametrization, genus 0, the inequality tau_p >= delta_p with equality exactly for nodes, tau = 2 for an ordinary cusp) this length forces the affine singularities to be exactly delta_aff - c nodes and c ordinary cusps; samples violating the length test are discarded and reported as degenerate. The group is `Curve(F).fundamental_group()` (certified braid monodromy of the projection to the u-axis, degree r, Zariski-van Kampen); the unsimplified presentation on the r meridians of a generic fibre is exported to `G_<name>_full.g`.

Decisions on the group are bounded and recorded per curve (`group_analysis.g`, `decide.g`, `cyclic_test.g`): abelian invariants; the number of conjugacy classes of subgroups of index at most 5 (and 8), which equals the bound for Z and exceeds it for any nonabelian group with abelianization Z; epimorphisms onto small nonabelian groups (an epimorphism proves nonabelian); a bounded coset enumeration of the meridian subgroup (index one would prove G = Z). "Z" in the table means the certified simplified presentation is one generator with no relation. "nonabelian" means an explicit nonabelian finite quotient or an excess subgroup class was found. "undecided" means neither within the bounds.

## 4. Results

Irreducible, m' = 1, c ordinary cusps, remaining affine singularities nodes. Threshold column: Nori's sufficient condition 4c < r + s - 1.

| type (r,s) | c | seeds | Nori applies | complement group | (C1)-(C4) candidates to mu <= 7 / survivors |
|---|---|---|---|---|---|
| (3,4) | 1 | cusp34a | yes | Z | 0 / 0 |
| (3,4) | 2 | cusp34b, k34c2s1..3 | no (8 >= 6) | nonabelian, all four with the same fingerprint | 9 / 0 |
| (3,5) | 1 | cusp35c, k35c1s1 | yes | Z | 0 / 0 |
| (3,5) | 2 | cusp35b, k35c2s1..3 | no (8 >= 7) | Z | 0 / 0 |
| (3,7) | 2 | k37c2s1..2 | yes | Z | 0 / 0 |
| (3,8) | 2 | k38c2s1 | yes | Z | 0 / 0 |
| (4,5) | 1 | k45c1s1 | yes | Z | 0 / 0 |
| (4,5) | 2 | k45c2s1 | no (8 >= 8) | Z | 0 / 0 |
| (4,5) | 3 | k45c3s1..3 | no (12 >= 8) | nonabelian (6 subgroup classes of index <= 5; Z has 5) | 1 / 0 (s1); see section 5 for s2, s3 |
| (4,7) | 2 | k47c2s1 | yes | Z | 0 / 0 |
| (4,7) | 3 | k47c3s1..2 | no (12 >= 10) | Z | 0 / 0 |
| (5,6) | 3 | k56c3s1 | no (12 >= 10) | Z | 0 / 0 |
| (5,6) | 4 | k56c4s1..2 | no (16 >= 10) | s2 nonabelian (8 subgroup classes of index <= 6, an S6 quotient); s1 undecided (index <= 5 as for Z; S6 search unfinished) | pending (mumax 7 unfinished) |
| (5,7) | 3 | k57c3s1 | no (12 >= 11) | Z | 0 / 0 |
| (5,7) | 4 | k57c4s1..2 | no (16 >= 11) | Z | 0 / 0 |
| (5,8) | 4 | k58c4s1 | no (16 >= 12) | Z | 0 / 0 |
| (6,7) | 5 | k67c5s1 | no (20 >= 12) | undecided (index <= 5 as for Z; S7 search unfinished) | pending |

Nonprimitive infinity, m' = 2: three curves of type 2 (2,3), i.e. degrees (4,6), affine singular length 6 (mp2_a, mp2_b, mp2_c, `one_F.sage`): complement group Z in all three; no cover candidates.

Two components: three pairs of nodal cubics of type (2,3) through the common point O (two_a, two_b, two_c; affine singular lengths 8, 6, 8): complement group Z^2 (two generators, one commutator relation) in all three; no cover candidates. Nori's inequality does not hold for these pairs (each component has self-intersection 6 after resolving O against 2 (1 + 4) or 2 (1 + 6) nodes), so the abelian outcome is beyond the reviewed Nori scope.

Fingerprint of the (3,4), c = 2 group (identical for cusp34b and the three seeds): abelianization Z; 30 conjugacy classes of subgroups of index at most 7 (Z has 7), 11 of index at most 5; epimorphism classes onto S3: 1, A4: 1, S4: 3, A5: 1, SL(2,3): 2, D10: 0. The (3,4), c = 2 curves are the rational quartics with two cusps and one node whose fourth singular feature is a hyperflex tangent to the line at infinity; this is the smallest irreducible m' = 1 geometry with nonabelian affine complement after the cuspidal cubic (2,3), c = 1 (Chau 1999 excludes that one directly, as it is homeomorphic to C).

## 5. The nonabelian curves and the bounded cover tests

Fingerprints. (4,5), c = 3 (three cusps, three nodes; k45c3s1): abelianization Z, 10 subgroup classes of index at most 8 (Z has 8), an epimorphism onto S5; nonabelian. The (3,4), c = 2 group has 47 classes of index at most 8 and epimorphisms onto PSL(2,7), PSL(2,8) (two classes) and PSL(2,11). The (5,6), c = 4 and (6,7), c = 5 curves (k56c4s1, k56c4s2, k67c5s1) have Tietze-reduced presentations on 5 and 6 generators consisting of braid relations along a path, commutators, and one long relator; the bounded coset enumeration of the meridian subgroup (2 000 000 cosets) is undecided for them and for the two known nonabelian groups, as expected for an infinite-index subgroup; the incremental low-index count (`li6.g`) and the symmetric-group quotient search (`quick_quot.g`) decided k56c4s2 (8 classes of index at most 6 against 6 for Z, one epimorphism onto S6: nonabelian) while k56c4s1 and k67c5s1 remained undecided when this note was committed; their jobs run under timeouts and their logs (`li6_`, `quot_`, `smallq_`, `decide_`, `test2_`) are the record.

Cover tests (`test_c1_c4_v2.g`, mumax = 7). For each conjugacy class of subgroups H of index mu <= 7 (transitive monodromy rho, (C1)), keep those where the meridian m = G.1 has a fixed point (necessary for (C2)) and a cycle of length at least 2 (a ramified missing sheet, forced by the generation bound). Crude (C3): H^ab torsion-free with 1 <= b_1(H) <= #Fix(rho(m)). (C4): the normal closure in H of the lifts t m t^(-1) at the fixed points must be all of H; tested by abelianization of the quotient and, if that vanishes, a bounded coset enumeration (200 000 cosets).

    (3,4) c=2 (cusp34b, k34c2s1, k34c2s2, k34c2s3): 9 candidates each; one passes crude (C3) (mu = 4, cycle type (1,1,2), b_1 = 2 = #Fix) and fails (C4) with a nonabelian-free but nontrivial abelianization of H/N; the other eight fail (C3) (b_1 > #Fix or torsion Z/2, Z/4). Survivors: 0.
    (4,5) c=3 (k45c3s1, s2, s3): 1 candidate each (mu = 5, cycle type (1,1,1,2), b_1 = 2, torsion-free), fails (C4). Survivors: 0.
    every Z row and the Z^2 rows: 0 candidates (a transitive abelian action is regular, so no meridian has a fixed point), consistent with the abelian-complement theorem.

The earlier version `test_c1_c4.g` contained an unbounded word-problem check (`IsOne(Comm(...))`) that never terminates for a nonabelian G; it is superseded by `test_c1_c4_v2.g`. The same unbounded `IsAbelian` call in `one_curve.sage` is why the cusp34b run of that script hangs; `one_F.sage` and `cusp_curve.sage` export the presentation and leave every group decision to bounded GAP jobs.

## 6. What this says and does not say

1. Abelian complement is much more common than Nori's inequality predicts. Eleven of the fourteen irreducible (r,s,c) cells outside the Nori range still have complement Z, as do all m' = 2 samples and all two-component samples. A theorem covering these needs a different mechanism than the self-intersection count; the natural candidate is the explicit braid monodromy: for a curve with one place at infinity the product of the local braids is the torus braid (sigma_1 ... sigma_(r-1))^s, and the abelian outcome is a statement about which factorizations of that braid into r - 1 half twists, delta - c full twists and c cusp braids (sigma^3) collapse the Zariski-van Kampen presentation to Z. This is a finite combinatorial problem per (r, s, c), Hurwitz-equivalence of factorizations, and is the place where a uniform proof for the "beyond Nori" abelian cells should come from.
2. The first irreducible m' = 1 geometries with nonabelian complement found are (r, r+1) with r - 1 cusps: (2,3) c = 1 (cuspidal cubic; Chau 1999), (3,4) c = 2, (4,5) c = 3; the (5,6) c = 4 member is nonabelian in one of two samples, the other sample and (6,7) c = 5 are pending. In these curves O is a smooth point of the closure with L_infinity a hyperflex tangent of order r + 1. A Keller counterexample's nonproper set must be a nonabelian-complement curve, so this family, its m' > 1 versions and reducible unions containing such components are now the concrete targets; the sampled (r, s) cells with s >= r + 2 gave only Z, which is a pattern, not a theorem.
3. For the nonabelian curves found, no transitive monodromy of degree at most 7 satisfies the necessary conditions (C1)-(C4); the failure is always at (C3) or (C4), never at the crude fixed-point filter alone. This extends the mu <= 4 exclusions of Orevkov and Domrina to mu <= 7 for these explicit nonproper sets only; it is a finite computation, and a survivor at larger mu is not excluded by it.
4. Nothing here covers non-polynomial-curve components (none exist by Jelonek), curves with worse singularities than ordinary cusps (tacnodes, ramphoid cusps, higher multiplicity), m' >= 3, three or more components, or reducible unions with cuspidal components. Random integer coefficients sample the generic stratum of each cell; special strata (collinear cusps, coincident tangent data) are not sampled.

## 7. Reproduce

    cd research/unblock-round-20260920/torsion/sage
    sage cusp_curve.sage k34c2s1 3 4 2 1          # a (3,4) curve with two cusps, seed 1; writes G_k34c2s1_full.g, curve_k34c2s1.txt
    gap -q -b -c 'name := "k34c2s1_full";' group_analysis.g      # analysis_k34c2s1_full.log
    gap -q -b -c 'name := "k34c2s1_full";' decide.g              # decide_k34c2s1_full.log
    gap -q -b -c 'name := "k34c2s1_full"; mumax := 7;' test_c1_c4_v2.g   # about 20 s
    sage one_F.sage NAME "F(u,v)"                                # any explicit affine curve (used for mp2_*, two_*)
    sage impl.sage "p(xi)" "q(xi)"                               # implicit equation of a parametrized curve

Logs kept: `run_<name>.log` (curve, checks, certified group), `analysis_<name>_full.log`, `decide_<name>_full.log`, `cyclic_<name>_full.log`, `test2_<name>.log`. The batch of 28 seeded cells ran in parallel (one process per curve, 3-4 s per certified group at load 20 on 32 cores); two samples (k34c1s1, k45c2s2) failed the length test and were discarded.
