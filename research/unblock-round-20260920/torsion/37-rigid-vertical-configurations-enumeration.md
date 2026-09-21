# Enumerating rigid vertical configurations for small coprime types: the maximally rigid strata are torus knots, graph duals and their degenerations, and NEW nonabelian configurations (3,5) cusp + A_4 + node and (3,7) A_4 + A_4 + nodes

Author: coordinator (Fable 5.1), 21 September 2026. Status: exact computations (`sage/vertical_config_enumerator.sage`, logs `vertical_config_enumerator_r4s7.log`, `rigid_members_r4s7.log`; exported presentations `G_rigid_*_full.g`; GAP fingerprints `rigid_gap_pass.g`, `q_cuspA4.g`, `decide_37.g`; Alexander polynomials `alexander_rigid.sage`) on top of the author theorems of notes 34 and 36. Not Luna-reviewed. Consumer: PLAN item 1 (high-weight rigid nonordinary configurations): the first explicit list of nonabelian irreducible candidates outside the closed sectors, with marked presentations for the source-forcing consumers.

## 1. What is enumerated

"Vertical" configurations: all non-nodal singular points sit at critical points of `p` (ramification points of the `u`-projection). For coprime `(r, s)` with `r <= 4`, `s <= 7`: a partition `(mu_i)` of `r - 1` into critical multiplicities at rational points `c_i` (so `p' = prod (xi - c_i)^(mu_i)`), and at each critical point a number `K_i >= 0` of branch conditions: with branch parameter `t` (`p - p(c_i) = t^(mu_i + 1)`), the first `K_i` coefficients `b_j` of `q(xi(t))` with `j` not divisible by `mu_i + 1` vanish (`K = 1` at a simple critical point: cusp; `K = 2`: `A_4`; `K = 3`: `A_6`; at a double critical point `K = 2`: `E_6`, `K = 3`: the `(3,5)` branch, etc.). The `b_j` are computed exactly by series inversion and are linear in the Taylor coefficients of `q` at `c_i`. For each configuration the fixed-`p` stratum `L` (monic `q` of degree `s`), its direction space `L_0`, the exact criterion of note 34 (evaluation onto `C^3` on all root triples over some `u_0`) and rigidity (`dim L_0 = dim C[p]_(<= s-1)`, i.e. only shears) are computed; for rigid strata a member is built and its complement group certified (SIROCCO), with low-index fingerprints, small quotients and Alexander polynomials.

Horizontal singularities (nodes, tacnodes, triple points at fibre coincidences) are not part of this enumeration except as free nodes; they are the next enumeration (joint strata with fibre-pair parameters).

## 2. Result: every non-rigid vertical configuration in range has a certificate

**Corrected after C/193-194 (criterion = pair separation (P) and triple rank (T)).** With the corrected test (`vertical_config_enumerator_r4s7_v2.log`) the 55 rigid configurations are unchanged, but six non-rigid configurations lose their certificate at the sampled `u_0` values: `(4,5)` `K = (2,0,0)` (one `A_4` at one of three critical points, `dim L_0 = 3`), and `(4,7)` `K = (2,1,1), (3,0,0), (3,0,1), (3,1,0)` and `[3]; K = 4`. Their members' groups (`nocert_members_r4s7.log`): five of the six simplify to one generator, i.e. `Z` (`(4,5)` `A_4` at one of three critical points; `(4,7)` `(2,1,1), (3,0,0), (3,0,1), (3,1,0)`); the sixth, `(4,7)` with a `[3]`-branch of four conditions plus a node (Tjurina 15), has four generators and no subgroups of index `<= 6` beyond `Z`'s (Knuth-Bendix decision `kb_decide_4734.log`). So the statement "nonabelian only on rigid strata" holds for all configurations in range except these six, whose failure is a pair-separation failure (some pair of fibre roots is not separated by any configuration-preserving deformation), the mechanism C/193 identified. In the horizontal enumeration (`horizontal_config_enumerator_v2.log`) the configurations losing their certificate (`(4,5)` tacnode, `(4,7)` `A_5`, and two more) have members with group `Z` (one generator after simplification).

## 3. The rigid strata and their groups

| type | configuration (crit. mults; conditions) | member group | identification |
|---|---|---|---|
| (3,4) | [2]; K=2 (one `(3,4)` branch) | 39 classes idx<=6 | `T(3,4)` torus knot (link-excluded) |
| (3,4) | [1,1]; K=(1,1) two cusps | 23 | `B_4`, the graph dual (closed C/84-85) |
| (3,4) | [1,1]; K=(2,0) or (0,2): one `A_4` + node | 6 = Z | abelian (rigid but abelian, like the `D_5` of note 29) |
| (3,5) | [2]; K=3 (`(3,5)` branch) | 22 | `T(3,5)` (link-excluded) |
| (3,5) | [1,1]; K=(3,0)/(0,3): one `A_6` + node | Z | abelian |
| (3,5) | [1,1]; K=(1,2)/(2,1): **one cusp, one `A_4`, one node** | per index<=8 `[1,1,1,1,3,5,1,1]`; quotients `A_5` (2), `A_6` (1), `PSL(2,11)` (2); Alexander polynomial trivial | **NEW nonabelian**, not `B_4` (23), not a torus knot |
| (3,7) | [2]; K=4 (`(3,7)` branch) | `[1,1,1,1,1,1,51,127]`, Alexander `Phi` of `T(3,7)` | `T(3,7)` (link-excluded) |
| (3,7) | [1,1]; K=(2,2): **two `A_4` + nodes** | per index<=8 `[1,1,1,1,1,1,2,1]` | **NEW nonabelian** (two subgroups of index 7; `Z` has one) |
| (3,7) | [1,1]; K=(0,4), (1,3), (3,1): `A_8`; cusp+`A_6`; `A_6`+cusp | all-ones to index 8, trivial Alexander polynomial | undecided (`decide_37.g`: quotients onto `A_7`, `PSL(2,13)`, `PSL(3,3)`, `A_8` and index <= 10, running) |
| (4,5) | [3]; K=3 (`(4,5)` branch) | 57 | `T(4,5)` |
| (4,5) | [2,1]; K=(1,2), (2,1) and others | Z (1 generator after simplification) | abelian |
| (4,5) | [1,1,1]; K=(1,1,1) three cusps | (graph dual, `B_5`) | closed |
| (4,7) | [3]; K=5, [2,1] mixed, [1,1,1] mixed | mostly `Z`; several idx<=6 = 6 undecided | see `rigid_members_r4s7.log` (batch continuing) |

Rigidity is necessary, not sufficient, for nonabelian (note 34); the abelian rigid strata (`A_4` alone, `A_6` alone, `D_5`) show the necessary condition has slack.

## 4. The new nonabelian configurations

1. **`(3,5)`, one cusp, one `A_4`, one node.** `p = xi^3/3 - xi^2/2` (critical points `0, 1`), `q'` vanishes at both (so `q' = b p'` with `b` quadratic: the curve lies in the maximal-cusp cell of `(3,5)`), and the `A_4` condition at one critical point. It is a degenerate member (on `Sigma`) of `X^(3,2)`, whose universal group is `Z` (note 27): consistent with Lemma S (`G ->> Z`). The group `G` (`G_rigid_3_5_11_12_full.g`, three meridian generators, Tietze form in `rigid_gap_pass.g`) has abelianization `Z`, trivial Alexander polynomial (perfect commutator subgroup modulo the check), and finite quotients `A_5, A_6, PSL(2,11)` but not `S_3, S_4, S_5, PSL(2,7)`; it is not `B_4` and not a torus-knot group. Since the stratum is rigid, every `(3,5)` curve with this configuration is affinely equivalent to this one up to shears and the position of the two critical points (the critical positions are a modulus of `p`; the enumeration fixed `0, 1`, which is no loss for `r = 3`).
2. **`(3,7)`, two `A_4` points and nodes.** `p` as above with `A_4` at both critical points (`G_rigid_3_7_11_22_full.g`). Nonabelian by the index-7 count.

Neither is covered by the closed sectors (they are non-ordinary and not graph duals); both are coprime, primitive, one place at infinity, so they are admissible Chau types for an irreducible nonproper component, and they must be handed to the source-forcing consumers (generating-core / source-Euler, C/126 and successors) with these exact marked presentations. Their `q' = b p'` structure (both critical points are cusps or worse) means they are degenerate maximal-cusp members; the mechanism that makes them nonabelian is the `A_4` coalescence of a cusp with a node, i.e. a rigid heavy configuration in the sense of note 36 (`D = 5 > 2` and `D = 6 > 4`).

## 5. Next enumeration steps

Extend the vertical enumeration to `r = 5, 6` and `s <= 11` (running time is dominated by SIROCCO for the rigid members), add horizontal configurations (tacnode/triple at fibre pairs, with the pair as a parameter), and, for each new nonabelian rigid configuration, compute the peripheral data the C-lane consumers need. The finite list of rigid configurations per `(r, s)` is the object the frontier now asks for; in range it consists of torus knots, graph duals and their degenerations, and the two new configurations above (plus the undecided (3,7) cases).

## 6. Horizontal configurations (fibre coincidences): all abelian in range

`sage/horizontal_config_enumerator.sage` (`horizontal_config_enumerator.log`) treats tacnodes `A_3`, `A_5` (contact order 3), triple points and their mixes with cusps at rational critical points, for `(3,4), (3,5), (3,7), (4,5), (4,7)` with `p_3 = xi^3 - (11/3) xi^2 + (8/3) xi` (`p_3(0) = p_3(1)`, critical points `2`, `4/9`) and `p_4 = xi(xi-1)(xi+1)(xi-2)` (triple fibre `0, 1, -1`). Every configuration is EMPTY, passes the exact criterion (`Z`), or is rigid with an abelian member: `(3,4)` tacnode (Tjurina 4 = `A_3` + node, `Z`); `(3,5)` `A_5` + node (`Z`), tacnode + cusp (either cusp, `Z`); `(3,7)` `A_5` + cusp (`Z`), tacnode + two cusps (`Z`). No horizontal configuration in this range is nonabelian. Combined with section 3, the only nonabelian irreducible configurations found for `r <= 4`, `s <= 7` outside torus knots and graph-dual degenerations are the two vertical ones of section 4, both of the form "all critical points of `p` are singular points of the curve and one of them is an `A_4`".

## 7. Decisions by Knuth-Bendix

`kb_decide.g` (Tietze simplification, confluent rewriting system, all commutators): the `(3,7)` `A_8` + node group is ABELIAN (confluent system, commutator trivial, `kb_a8.log`), settling that undecided case as `Z`; the remaining undecided `(3,7)` and `(4,7)` cases are being decided the same way (`kb_decide_37.log`, `kb_decide_47.log`; the `(4,7)` `A_10`- and `A_8`-type members already simplify to one generator, `Z`).

## 8. The pattern behind the new nonabelian configurations, and the r = 3 series

Both new configurations lie in the maximal-cusp family `q' = b p'`, but the earlier claim that zeros of `b` determine the higher cusp type is false. At a simple critical point, an A4 condition requires `b'(c)=0`, not `b(c)=0`; higher conditions are the nondivisible local branch coefficients after removing powers of `p-p(c)`. For example `p=t^3/3-t^2/2`, `b=t`, `q=t^4/4-t^3/3` has a simple zero of `b` at zero but an A2 branch, not A4. C/204 independently verifies this correction and distinguishes it from the enumerator, which uses actual branch-series conditions. In the following dimension heuristic, `k_i` must mean additional independent branch-series conditions, not orders of zeros of `b`. If those conditions have the claimed independent rank, the direction space has dimension `s - 2 - k_1 - k_2` and the shear space `C[p]_(<= s-1)` has dimension `floor((s-1)/3) + 1`, giving the candidate rigidity equation

    k_1 + k_2 = s - 3 - floor((s-1)/3):   (3,5): 1 [cusp + A_4, nonabelian];  (3,7): 2 [A_4 + A_4 nonabelian; cusp + A_6 abelian by KB];
                                          (3,8): 3;  (3,10): 4;  (3,11): 5.

`vertical_config_enumerator_r3s11.log` lists the rigid `(3,8), (3,10), (3,11)` configurations in the sampled range (plus smooth-vertical-tangent and single-branch torus-knot cases), and `rigid_members_r3s11.log` computes their groups. These finite computations do not establish rank independence in every degree or a universal nonabelianity criterion. In particular, C/200 leaves note 36's all-member implication unresolved, so its proposed bound `D>s-r` is not an available universal necessary condition. Whether nonabelianity within this series follows a uniform rule remains open; the `(3,8)-(3,11)` calculations are evidence at their computed scope.

## 9. (3,8): cusp + A_8 + two nodes has the B_4 fingerprint

`rigid_members_r3s11.log`, `fp_38_b4.g` (`fp_38_b4.log`): the rigid `(3,8)` configuration with one cusp and one `A_8` (`K = (1,4)` or `(4,1)`, Tjurina 12 = 2 + 8 + 2 nodes) has subgroup classes per index `<= 7` equal to `[1, 1, 2, 5, 2, 12, 7]` and quotient counts `S_3:1, A_4:1, S_4:3, A_5:1, SL(2,3):2, S_5:0, PSL(2,7):1`, identical to `B_4` in every entry. So the maximal-cusp series produces, besides the new `(3,5)` and `(3,7)` groups, a `(3,8)` curve whose group is (by fingerprint) the braid group `B_4`, although it is not a graph dual and not a shear of one (degrees forbid it). The `A_4 + A_6` `(3,8)` members (`K = (2,3), (3,2)`) and the vertical-tangent + `A_10` members have no subgroups of index `<= 6` beyond `Z`'s; Knuth-Bendix decisions are running (`kb_decide_38.log`). The `(3,10)` and `(3,11)` members are being computed.

## 10. Status table of the rigid vertical enumeration (as of this commit)

| type | rigid configuration | group status |
|---|---|---|
| (3,4) | (3,4)-branch; two cusps; A_4 + node | T(3,4); B_4; Z |
| (3,5) | (3,5)-branch; A_6 + node; cusp + A_4 + node | T(3,5); Z; **nonabelian (new)** |
| (3,7) | (3,7)-branch; A_8 + node; cusp + A_6; A_4 + A_4 | T(3,7); Z (KB); Z (KB); **nonabelian (new)** |
| (3,8) | (3,8)-branch; vertical tangent + A_10; cusp + A_8; A_4 + A_6 | T(3,8); Z (KB, one of two orientations); **B_4 fingerprint**; undecided (index <= 6 only) |
| (3,10) | five maximal-cusp sub-strata (K = (1,5) ... (5,1)) | undecided at index <= 6 (index <= 8 running, `idx8_r3.log`) |
| (3,11) | four sub-strata (K = (2,5) ... (5,2)) | undecided at index <= 6 (index <= 8 running) |
| (4,5) | (4,5)-branch; three cusps; all other rigid ones | T(4,5); B_5; Z |
| (4,7) | 25 rigid configurations | 9 proved Z (one generator); 16 undecided at index <= 6, KB running (`kb_decide_47.log`) |

Proof status of the decisions: "Z (KB)" is a proof (confluent rewriting system, commutators trivial); "one generator" is a proof (Tietze); "nonabelian" is a proof when witnessed by a subgroup count exceeding `Z`'s or by nonabelian quotients; fingerprint identifications (`B_4`) are evidence only. Every rigid configuration in range now has an exported marked presentation `G_rigid_<r>_<s>_<mults>_<K>_full.g`.

## 11. Alexander polynomials decide three more (4,7) cases: nonabelian

`alexander_undecided.sage` (`alexander_undecided.log`, Fox calculus with all meridians mapped to `t`): among the 39 groups undecided by index `<= 6`, exactly four have a nontrivial Alexander polynomial: the `(4,7)`-branch torus knot (`[3]; K = 5`, a product of cyclotomic factors) and the three configurations `[1,1,1]` with `K = (0,2,3), (0,3,2), (0,3,3)`, i.e. one smooth critical point (vertical tangent), one `A_4` (or `A_6`) and one `A_6`, whose Alexander polynomial is `1 - t + t^2 - t^3 + t^4 - t^5 + t^6`, that of the `(2,7)` torus knot. A nontrivial Alexander polynomial means `G'/G'' != 0`, so these three groups are **nonabelian** (proof), giving three more new nonabelian rigid configurations, of a different kind from section 4: here not every critical point is singular (the `q' = b p'` structure fails at the smooth critical point), so this is not a maximal-cusp degeneration. Their fingerprints against `T(2,7)` and small quotients are in `fp_47_new.log`. All other undecided groups have trivial Alexander polynomial (units), consistent with `Z` but not a proof; the per-group Knuth-Bendix run (`kb_each.log`) continues.

## 12. Fingerprint of the (4,7) vertical-tangent + A_4 + A_6 group

`fp_47_new.log`: `rigid_4_7_111_023` has subgroup classes per index `<= 7` equal to `[1, 1, 1, 1, 1, 1, 34]`, quotients `D_14: 1`, `PSL(2,7): 3`, none onto `S_3, S_4, A_5, F_21`. The thirty-four index-7 subgroups (against one for `Z`, and against `T(2,7)`'s count) and the three `PSL(2,7)` quotients show a large group whose smallest nonabelian finite quotients live at index 7, consistent with the `A_6 = (2,7)`-branch being the source of the nonabelian part (the `D_14` quotient is the dihedral quotient of `T(2,7)`), while the `PSL(2,7)` quotients are new. Its exported presentation is `G_rigid_4_7_111_023_full.g`.

`fp_47_new.log` (complete): `rigid_4_7_111_023` and `rigid_4_7_111_033` both have per-index counts `[1, 1, 1, 1, 1, 1, 34]` and quotients `D_14: 1`, `PSL(2,7): 3`, none onto `S_3, S_4, A_5, F_21`; the `(2,7)` torus-knot group `T(2,7) = <a, b | a^2 = b^7>` has the same per-index counts `[1, 1, 1, 1, 1, 1, 34]`. Together with the Alexander polynomial `1 - t + ... + t^6` (section 11) this says: by every invariant computed, the complement group of these `(4,7)` curves is the group of the `(2,7)` torus knot, i.e. the local group of their `A_6` point (a `(2,7)` branch) survives as the whole group, and the other singular points (a vertical tangent, an `A_4` or `A_6`, and nodes) contribute no further relations. An abstract isomorphism with `T(2,7)` is not proved (fingerprints only); if it holds, the source consumers for torus-knot groups apply to this configuration although the curve is not quasi-homogeneous.
