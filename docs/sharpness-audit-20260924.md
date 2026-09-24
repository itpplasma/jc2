# JC2 unfinished-node sharpness audit

24 September 2026. Base: `3029406ae1bada5de9e5ae5e7e08d0d47141278b`.

This audit assigns the L0--L5 formulation sharpness from
`docs/agent/blocker-sharpness.md` to **every unfinished node in the canonical
proof graph**, including historical/imported lanes consolidated into
`docs/proof-graph.yaml`. Sharpness is a research-allocation annotation, not
proof status, difficulty, probability of success, or evidence promotion.

## Scope

Annotated statuses:

`OPEN`, `OPEN-SAME-MAP`, `OPEN-STRATEGIC`, `BLOCKED`, `AUTHOR-PROOF`, `AUTHOR-PROOF-CHAT-RECOVERY`, `AUTHOR-PROOF-CONDITIONAL`, `AUTHOR-PROOF-NONZERO`, `AUTHOR-PROOF-CLOSED-COMPATIBLE`, `AUTHOR-PROOF-CORRECTED`, `AUTHOR-PROOF-CONSUMING-LITERATURE`, `AUTHOR-PROOF-HOSTILE-RECHECKED`, `AUTHOR-PROOF-CONTROL`, `CONDITIONAL`, `CONDITIONAL-REVIEWED-CANDIDATE`, `EXTERNAL-EXACT-INDEPENDENTLY-AUDITED-CONDITIONAL`, `CONDITIONAL-LITERATURE-FRONTIER`, `REVIEWED-REPAIR-REQUIRED`, `REPAIR-REQUIRED-WITH-SCOPED-SUCCESSOR`, `SCOPE-REPAIR`, `FALLBACK`.

Nodes already terminal at their stated scope -- independently reviewed/proved,
quoted literature, exact computation/control/calibration, refuted/blocked
inferences, and closed nodes -- are deliberately left without a sharpness
field. Their mathematical scope remains whatever their status/review says.

Total graph nodes: **1322**. Unfinished annotated nodes:
**262**.

## Rubric

- **L0:** broad programme/strategy.
- **L1:** exact source sector/class but broad remaining task.
- **L2:** exact missing mechanism/map/adapter/producer.
- **L3:** explicit quantitative identity/bound/residual.
- **L4:** finite or highly rigid failure profile.
- **L5:** terminal lemma/consumer or equivalence wall.

The audit used the node statement/result/boundary/dependencies, imported
history recorded in the canonical graph, route-history semantics, and manual
overrides for terminal consumers/equivalence-wall nodes and ambiguous
historical bounded cells. It does not alter any status or dependency.

## Distribution

| Level | Count |
|---|---:|
| L0 | 2 |
| L1 | 32 |
| L2 | 28 |
| L3 | 160 |
| L4 | 29 |
| L5 | 11 |

## Current live-package overlay

The live PLAN packages are not themselves all represented by one OPEN graph
node, so retain this controller overlay alongside the node-level annotations:

| Live package | Current sharpness | Basis |
|---|---|---|
| Row-8c based frame | L4 | Seven-sheet `(3)(3)(1)` odd-exponent family is now excluded under the one-cusp source contract; remaining problem is source-derived connector admission across other degrees/types. |
| Row-8c third-component geometry | L4 | Actual split-cubic contact is reduced to `m=7` or `m=9`; the rigid `m=9` endpoint / source-to-`Γ3` divisor bridge remains. |
| G14 singleton admission | L2 | Degree/order/first-normal-jet data are exhausted; exact missing mechanism is a source-global marked critical-value relation. Equivalence wall is approaching. |
| UFC generic-projection sign | L3-L4 | Failure is confined to the Le--Weber joint dicritical profile, but restriction degrees/cross-branch compatibility remain globally unconstrained. |

## Every unfinished node by lane


### AUDIT

| Node | Status | Sharpness | Basis |
|---|---|---:|---|
| `AUDIT_20260920_FIRST_TRACE_BLIND_CONTROL` | AUTHOR-PROOF | L3 | explicit quantitative identity/bound/residual |
| `AUDIT_20260920_RH_WITH_AFFINE_RAMIFICATION` | AUTHOR-PROOF | L3 | explicit quantitative identity/bound/residual |
| `AUDIT_20260920_COUPLED_COEFFICIENT_TEST` | OPEN | L2 | manual full-graph/history audit override |
| `AUDIT_20260920_D0_FIELD_TOWER_CORRECTION` | AUTHOR-PROOF | L2 | manual full-graph/history audit override |
| `AUDIT_20260920_PRINCIPAL_PARTS_NOTATION` | AUTHOR-PROOF | L2 | exact missing map/adapter/mechanism |
| `AUDIT_20260920_TRACE_INTEGRALITY_NORMAL_C` | AUTHOR-PROOF | L2 | exact missing map/adapter/mechanism |
| `AUDIT_20260920_E_NONZERO_RESIDUE_PRODUCER` | OPEN | L1 | exact source sector/class but broad remaining task |
| `AUDIT_20260920_EULER_E1` | AUTHOR-PROOF | L1 | exact source sector/class but broad remaining task |
| `AUDIT_20260920_MONODROMY_UNCOVERED_SOURCE` | OPEN | L1 | exact source sector/class but broad remaining task |

### B0

| Node | Status | Sharpness | Basis |
|---|---|---:|---|
| `B0_20260920_CROSS_FACTOR_ADJUNCTION_SIGN` | OPEN | L3 | explicit quantitative identity/bound/residual |
| `B0_20260920_CUSP_AGGREGATE_DEFICIT` | OPEN | L3 | explicit quantitative identity/bound/residual |
| `B0_20260920_CUSP_FINITE_CONTACT_BUDGET` | SCOPE-REPAIR | L3 | explicit quantitative identity/bound/residual |
| `B0_20260920_PERIOD_MULTIPLACE_CLASSIFICATION` | OPEN | L3 | explicit quantitative identity/bound/residual |

### E

| Node | Status | Sharpness | Basis |
|---|---|---:|---|
| `E_20260920_SINGLE_MULTIPLIER_DEFECT_AUTHOR` | AUTHOR-PROOF | L3 | quantitative residual or named invariant |

### FINAL-ASSEMBLY

| Node | Status | Sharpness | Basis |
|---|---|---:|---|
| `FA_20260922_COVERAGE_REFRESH` | REVIEWED-REPAIR-REQUIRED | L1 | manual full-graph/history audit override |

### R27-A

| Node | Status | Sharpness | Basis |
|---|---|---:|---|
| `R27_Q3_SOURCE_TO_CHART_BRIDGE` | OPEN | L4 | finite/highly rigid explicit failure profile |
| `R24_NATIVE_DEGENERATE_CUSP_CONTROL` | AUTHOR-PROOF-CONTROL | L3 | explicit quantitative identity/bound/residual |
| `R27_NATIVE_LEAKAGE_CHAIN_CLOSURE` | OPEN | L3 | explicit quantitative identity/bound/residual |
| `R27_Q3_CENTERED_FIVE_ONE_EXCLUSION` | AUTHOR-PROOF | L3 | explicit quantitative identity/bound/residual |
| `R27_Q3_SMALLEST_POLAR_BUDGET` | CONDITIONAL | L3 | explicit quantitative identity/bound/residual |
| `R27_Q3_SUBMERSION_COUPLED` | OPEN | L3 | explicit quantitative identity/bound/residual |
| `R27_TRACE_RESIDUE_BRIDGE` | OPEN | L3 | explicit quantitative identity/bound/residual |
| `R29_Q3_FOUR_TWO_EXCLUSION` | OPEN | L3 | explicit quantitative identity/bound/residual |
| `R30_CONTACT_IDEAL_FINITE_DETERMINACY` | OPEN | L3 | explicit quantitative identity/bound/residual |
| `R30_HERMITE_ABSORPTION_GAP` | OPEN | L3 | explicit quantitative identity/bound/residual |
| `R30_Q3_ACTUAL_RECTANGLE_FIXED_CELL_CONSUMER` | CONDITIONAL | L3 | explicit quantitative identity/bound/residual |
| `R30_Q3_ALL_PARTITION_FIXED_CELL_SYNTHESIS` | CONDITIONAL | L3 | explicit quantitative identity/bound/residual |
| `R30_Q3_TWO_ONE_ONE_ONE_ONE_DELTA_FILTER` | CONDITIONAL | L3 | explicit quantitative identity/bound/residual |
| `R30_FIBER_LABELED_POLAR_DELTA_PROGRAMME` | OPEN | L2 | manual full-graph/history audit override |

### R27-B

| Node | Status | Sharpness | Basis |
|---|---|---:|---|
| `R30_A0_DILATION_TORSION_CANDIDATE` | CONDITIONAL-REVIEWED-CANDIDATE | L3 | quantitative residual or named invariant |
| `R30_POSITIVE_BRANCH_TRACE_KELLER_GAP` | OPEN | L3 | explicit quantitative identity/bound/residual |

### R27-D

| Node | Status | Sharpness | Basis |
|---|---|---:|---|
| `R26_F2_CONSTRUCTION_ORACLE` | OPEN | L3 | quantitative residual or named invariant |

### R27-E

| Node | Status | Sharpness | Basis |
|---|---|---:|---|
| `R27_AF_MINIMAL_MODEL` | OPEN | L2 | manual full-graph/history audit override |

### R27-G

| Node | Status | Sharpness | Basis |
|---|---|---:|---|
| `R30_Y2_RETAINED_MISSING_ENDPOINT_PREMISE` | CONDITIONAL-REVIEWED-CANDIDATE | L2 | exact missing map/adapter/mechanism |

### R30-C0

| Node | Status | Sharpness | Basis |
|---|---|---:|---|
| `R30_C0_HORIZONTAL_LOG_KERNEL_GENERATION` | SCOPE-REPAIR | L2 | exact missing map/adapter/mechanism |

### R30-E

| Node | Status | Sharpness | Basis |
|---|---|---:|---|
| `R30_E_TERMINAL_SOURCE_CHAIN` | OPEN | L5 | manual full-graph/history audit override |
| `R30_E_ALL_FINITE_VALUE_EXTENSION` | OPEN | L4 | finite/highly rigid explicit failure profile |
| `R30_E_GENERIC_KELLER_COMPATIBILITY` | OPEN | L1 | exact source sector/class but broad remaining task |

### RETAINED-POLE

| Node | Status | Sharpness | Basis |
|---|---|---:|---|
| `F_20260922_DANIELEWSKI_BRACKET_ONE_PRODUCER` | OPEN | L3 | explicit quantitative identity/bound/residual |

### UNBLOCK-GLOBAL

| Node | Status | Sharpness | Basis |
|---|---|---:|---|
| `C_20260922_ADJOINT_CONNECTION_FINITE_ORBIT_PRODUCER` | OPEN | L5 | manual full-graph/history audit override |
| `C_20260922_KALIMAN_GENUS_DROP_EXCLUSION` | OPEN | L5 | manual full-graph/history audit override |
| `C_20260922_PI1_COVERING_OBSTRUCTION` | OPEN | L2 | manual full-graph/history audit override |
| `C_20260922_DIRECTIONAL_SOURCE_PRODUCER` | OPEN | L1 | exact source sector/class but broad remaining task |
| `C_20260922_SAME_SOURCE_DICTIONARY` | OPEN | L1 | exact source sector/class but broad remaining task |

### UNBLOCK-ROUND

| Node | Status | Sharpness | Basis |
|---|---|---:|---|
| `UNBLOCK_20260920_PERIOD_OBSTRUCTION_XDY` | SCOPE-REPAIR | L3 | explicit quantitative identity/bound/residual |

### UNBLOCK-SOURCE

| Node | Status | Sharpness | Basis |
|---|---|---:|---|
| `C_20260923_ROW8C_D18_FIRST_CHART_CELL` | CONDITIONAL | L4 | manual full-graph/history audit override |
| `N_20260921_HC_UNCOUPLED_AFFINE_INTERSECTION_CONTROL` | REPAIR-REQUIRED-WITH-SCOPED-SUCCESSOR | L4 | finite/highly rigid explicit failure profile |
| `A_20260921_ONE_PRIME_CHART_EQUIVALENCE` | REVIEWED-REPAIR-REQUIRED | L3 | explicit quantitative identity/bound/residual |
| `A_20260921_R1_ORDER_THREE_CONTACT_CONTROL` | REVIEWED-REPAIR-REQUIRED | L3 | explicit quantitative identity/bound/residual |
| `A_20260921_SINGLE_MISSING_TRACE_REGULARITY` | OPEN | L3 | quantitative residual or named invariant |
| `A_20260922_W16_SOURCE_ADMISSION_AND_DEGREE_COVERAGE` | OPEN | L2 | exact missing map/adapter/mechanism |

### UNBLOCK-TOPO

| Node | Status | Sharpness | Basis |
|---|---|---:|---|
| `C_20260920_UNIVERSAL_SOURCE_LABELLED_INCOMPATIBILITY` | OPEN | L5 | manual full-graph/history audit override |
| `C_20260921_RETAINED_DECK_JOINT_BOUNDARY_EULER` | AUTHOR-PROOF | L4 | finite/highly rigid explicit failure profile |
| `C_20260920_FULL_VECTOR_BURAU_EULER_EXCLUSION` | AUTHOR-PROOF | L3 | explicit quantitative identity/bound/residual |
| `C_20260920_HERMITIAN_ORBIT_EULER_EXCLUSION` | AUTHOR-PROOF | L3 | explicit quantitative identity/bound/residual |
| `C_20260920_REDUCIBLE_REGULAR_PERFECT_EULER` | AUTHOR-PROOF | L3 | explicit quantitative identity/bound/residual |
| `C_20260920_REGULAR_PERFECT_SOURCE_EULER_EXCLUSION` | AUTHOR-PROOF | L3 | manual full-graph/history audit override |
| `C_20260921_BURAU_FINITE_IMAGE_CONSUMER` | AUTHOR-PROOF | L3 | manual full-graph/history audit override |
| `C_20260921_CYCLE_OVERLAP_CREDIT` | OPEN | L3 | quantitative residual or named invariant |
| `C_20260921_INTRINSIC_SEIFERT_EMBEDDING_OBSTRUCTION` | AUTHOR-PROOF | L3 | explicit quantitative identity/bound/residual |
| `C_20260921_MAXIMAL_CUSP_UNIVERSAL_SPACE` | REPAIR-REQUIRED-WITH-SCOPED-SUCCESSOR | L3 | explicit quantitative identity/bound/residual |
| `C_20260921_RECONSTRUCTED_SOURCE_TRICHOTOMY` | AUTHOR-PROOF | L3 | manual full-graph/history audit override |
| `C_20260921_REDUCIBLE_NONGRAPH_CONTACT_TREE_FRONTIER` | OPEN | L3 | quantitative residual or named invariant |
| `C_20260921_SEIFERT_BOUNDARY_PIECE_REPAIR` | AUTHOR-PROOF | L3 | explicit quantitative identity/bound/residual |
| `C_20260921_SIX_SHEET_MARKED_CONTINUATION` | OPEN | L3 | explicit quantitative identity/bound/residual |
| `C_20260921_SPECIAL_INFINITY_NONCYCLIC_COMPLEX_HUB` | OPEN | L3 | explicit quantitative identity/bound/residual |
| `C_20260921_SPECIAL_INFINITY_NONPRIMITIVE_FRONTIER` | OPEN | L3 | explicit quantitative identity/bound/residual |
| `C_20260921_T123_DECK_BOUNDARY_OBSTRUCTIONS` | AUTHOR-PROOF | L3 | explicit quantitative identity/bound/residual |
| `C_20260921_T123_GLUING_RESIDUAL` | OPEN | L3 | explicit quantitative identity/bound/residual |
| `UNBLOCK_20260920_FILLED_END_SPHERE_CONSUMER` | AUTHOR-PROOF-CONDITIONAL | L3 | quantitative residual or named invariant |
| `UNBLOCK_20260920_MONODROMY_TWO_COMPONENT_COMMON_SLOPE` | OPEN | L3 | quantitative residual or named invariant |
| `UNBLOCK_20260920_RETAINED_FILLED_BOUNDARY_SPHERE` | CONDITIONAL | L3 | quantitative residual or named invariant |
| `UNBLOCK_20260921_BRAID_COVERS_LIN_AND_B3_THEOREM` | AUTHOR-PROOF | L3 | explicit quantitative identity/bound/residual |
| `UNBLOCK_20260921_DUAL_OF_GRAPH_FAMILY_BRAID_GROUP` | AUTHOR-PROOF | L3 | quantitative residual or named invariant |
| `UNBLOCK_20260921_PERIPHERAL_SUBGROUP_IS_CENTRALIZER` | AUTHOR-PROOF | L3 | explicit quantitative identity/bound/residual |
| `UNBLOCK_20260921_T3_GENUS_CONDITION` | AUTHOR-PROOF-CORRECTED | L3 | explicit quantitative identity/bound/residual |
| `C_20260920_QUARTIC_PERIPHERAL_TRANSPORT` | OPEN | L2 | exact missing map/adapter/mechanism |
| `C_20260921_HIGHER_NONORDINARY_COMPONENT_FRONTIER` | OPEN | L2 | exact missing map/adapter/mechanism |
| `C_20260921_MARKED_OREVKOV_COMPLEX_CONTINUATION` | OPEN | L2 | exact missing map/adapter/mechanism |
| `UNBLOCK_20260920_MONODROMY_NECESSARY_CONDITIONS` | SCOPE-REPAIR | L2 | exact missing map/adapter/mechanism |
| `UNBLOCK_20260921_RAMANUJAM_EQUIVALENCE` | AUTHOR-PROOF | L2 | exact missing map/adapter/mechanism |
| `C_20260921_ACQUISITION_NO_STALLING_CONSUMER` | OPEN | L1 | exact source sector/class but broad remaining task |
| `C_20260921_R1_STRAIGHT_ARM_CHAMBER` | OPEN | L1 | exact source sector/class but broad remaining task |
| `C_20260921_UNIVERSAL_CUSP_MEMBER_GEOMETRY` | AUTHOR-PROOF | L1 | scoped obligation not yet reduced to one mechanism |
| `UNBLOCK_20260921_SLICE_GROUP_IS_BK` | AUTHOR-PROOF | L1 | exact source sector/class but broad remaining task |

### UNSPECIFIED

| Node | Status | Sharpness | Basis |
|---|---|---:|---|
| `DEGREE_ONE_FOUR_IDENTITIES` | CONDITIONAL-REVIEWED-CANDIDATE | L5 | manual full-graph/history audit override |
| `INVERSE_THEOREM` | OPEN | L5 | manual full-graph/history audit override |
| `LEGACY_H9_H10_TO_INVERSE` | CONDITIONAL | L5 | manual full-graph/history audit override |
| `ORIGINAL_DEGREE_ONE` | OPEN | L5 | manual full-graph/history audit override |
| `POISSON_COUNTEREXAMPLE` | OPEN | L5 | manual full-graph/history audit override |
| `R19_FIBRE_TORSION` | AUTHOR-PROOF | L5 | terminal lemma/consumer or explicit equivalence wall |
| `X2_SURFACE_DECODER` | CONDITIONAL-REVIEWED-CANDIDATE | L5 | manual full-graph/history audit override |
| `C_20260921_DISCONNECTED_TEMPLATE_SPLIT` | AUTHOR-PROOF | L4 | finite/highly rigid explicit failure profile |
| `C_20260921_R2_EXAMPLE_RIGIDITY_CONTROL` | AUTHOR-PROOF | L4 | finite/highly rigid explicit failure profile |
| `C_20260921_SPLIT_HANDLE_UNIFORM_C4_COCYCLE` | AUTHOR-PROOF | L4 | finite/highly rigid explicit failure profile |
| `R20_HGEN_GAP` | OPEN | L4 | finite/highly rigid explicit failure profile |
| `R23_PREPARAMETER_NONSPLITTING` | AUTHOR-PROOF | L4 | finite/highly rigid explicit failure profile |
| `R23_TARGET_ELIMINANT_POLYNOMIALITY` | CONDITIONAL-REVIEWED-CANDIDATE | L4 | finite/highly rigid explicit failure profile |
| `R25_E3_SECTOR_EXCLUSION` | AUTHOR-PROOF | L4 | finite/highly rigid explicit failure profile |
| `R25_EQUAL_T_OFFDIAGONAL_ARC` | AUTHOR-PROOF | L4 | finite/highly rigid explicit failure profile |
| `R25_SIX_SHEET_BUDGET_COLLAPSE` | AUTHOR-PROOF-CONDITIONAL | L4 | finite/highly rigid explicit failure profile |
| `R25_SIX_SHEET_CHAU_ONE_INFINITY_COLLAPSE` | AUTHOR-PROOF-CONDITIONAL | L4 | finite/highly rigid explicit failure profile |
| `R25_SIX_SHEET_INFINITY_CONNECTIVITY` | OPEN | L4 | finite/highly rigid explicit failure profile |
| `R25_SIX_SHEET_LINE_INFINITY_INERTIA` | OPEN | L4 | finite/highly rigid explicit failure profile |
| `R25_SIX_SHEET_UNIQUE_COMPANION` | AUTHOR-PROOF-CONDITIONAL | L4 | finite/highly rigid explicit failure profile |
| `R26_72108_EXTERNAL_EXCLUSION` | EXTERNAL-EXACT-INDEPENDENTLY-AUDITED-CONDITIONAL | L4 | manual full-graph/history audit override |
| `R26_F2_A1_ENDPOINT_MOD_R` | OPEN | L4 | manual full-graph/history audit override |
| `R26_F2_A1_Q13_CONTACT_POLE` | AUTHOR-PROOF | L4 | finite/highly rigid explicit failure profile |
| `R26_F2_A1_Q13_ZERO_Z_RESIDUAL` | OPEN | L4 | manual full-graph/history audit override |
| `R26_F2_DEGAPOS_Q15_POLE` | AUTHOR-PROOF | L4 | finite/highly rigid explicit failure profile |
| `R26_F2_DOUBLE_ROOT_ENDPOINT_DEFLATION` | AUTHOR-PROOF | L4 | manual full-graph/history audit override |
| `R26_F2_GLOBAL_Q16_LIFT` | AUTHOR-PROOF | L4 | finite/highly rigid explicit failure profile |
| `R26_F2_Q16_FULLU_DOUBLE_CUSP` | AUTHOR-PROOF | L4 | finite/highly rigid explicit failure profile |
| `R26_F2_S211_SIMPLE_ORBIT_RESONANCE_ELIMINATION` | OPEN | L4 | manual full-graph/history audit override |
| `R26_F2_U_SIMPLE_P10_PIVOT` | AUTHOR-PROOF | L4 | manual full-graph/history audit override |
| `R26_RS23_G42_PACKET` | FALLBACK | L4 | finite/highly rigid explicit failure profile |
| `ARBITRARY_DEGREE_LAST_ROW` | OPEN | L3 | explicit quantitative identity/bound/residual |
| `C_20260921_CHEBYSHEV_ENDPOINT_SUPPORT` | CONDITIONAL-REVIEWED-CANDIDATE | L3 | explicit quantitative identity/bound/residual |
| `C_20260921_CYCLIC_BRAID_GENERATING_CORES` | CONDITIONAL-REVIEWED-CANDIDATE | L3 | quantitative residual or named invariant |
| `C_20260921_FINITE_JET_UNIVERSAL_CYCLICITY` | AUTHOR-PROOF | L3 | explicit quantitative identity/bound/residual |
| `C_20260921_FIRST_E6_GENERATING_CORE_EULER` | CONDITIONAL-REVIEWED-CANDIDATE | L3 | explicit quantitative identity/bound/residual |
| `C_20260921_NONORDINARY_MUTUAL_EULER` | CONDITIONAL-REVIEWED-CANDIDATE | L3 | explicit quantitative identity/bound/residual |
| `C_20260921_RIGIDITY_WEIGHT_SCOPE` | REVIEWED-REPAIR-REQUIRED | L3 | explicit quantitative identity/bound/residual |
| `COMPLETE_TERMINAL_COMPILER` | OPEN | L3 | quantitative residual or named invariant |
| `P1_R15_PUNCTURE_IMAGE` | AUTHOR-PROOF | L3 | quantitative residual or named invariant |
| `POISSON_BRACKET_ONE` | OPEN | L3 | explicit quantitative identity/bound/residual |
| `R17_ASTRA_RATIONAL_MATE_CLASSIFICATION` | AUTHOR-PROOF | L3 | explicit quantitative identity/bound/residual |
| `R17_LAST_ROW_MC_FAMILY` | AUTHOR-PROOF | L3 | explicit quantitative identity/bound/residual |
| `R17_RESIDUE_METHOD_BOUNDARY` | OPEN | L3 | explicit quantitative identity/bound/residual |
| `R17_RNS_SLOPE_ONE_ENDPOINT` | AUTHOR-PROOF | L3 | explicit quantitative identity/bound/residual |
| `R18_CORNER_IDENTIFICATION` | AUTHOR-PROOF | L3 | explicit quantitative identity/bound/residual |
| `R18_LITERATURE_DEGREE_CONSTRAINTS` | AUTHOR-PROOF | L3 | explicit quantitative identity/bound/residual |
| `R19_APPROXIMATE_ROOT_FRAME` | AUTHOR-PROOF | L3 | explicit quantitative identity/bound/residual |
| `R19_CORNER_GCD_CONSTRAINT` | OPEN | L3 | explicit quantitative identity/bound/residual |
| `R19_EULER_ARITHMETIC` | AUTHOR-PROOF | L3 | explicit quantitative identity/bound/residual |
| `R19_FABER_CHANNEL_EQUIVALENCE` | AUTHOR-PROOF | L3 | explicit quantitative identity/bound/residual |
| `R19_FIBRE_AT_INFINITY` | OPEN | L3 | explicit quantitative identity/bound/residual |
| `R19_KALIMAN_DENOMINATOR_REMOVAL` | AUTHOR-PROOF | L3 | explicit quantitative identity/bound/residual |
| `R19_NONPROPER_PRIMARY` | OPEN | L3 | quantitative residual or named invariant |
| `R20_CANONICAL_DADIC_ALLRANK` | AUTHOR-PROOF | L3 | explicit quantitative identity/bound/residual |
| `R20_CARRY_SAFE_CHANNEL` | AUTHOR-PROOF | L3 | explicit quantitative identity/bound/residual |
| `R20_COMPOSITE_D_RNS_TARGET` | OPEN | L3 | explicit quantitative identity/bound/residual |
| `R20_COMPOSITE_FIBRE_LEMMA` | AUTHOR-PROOF | L3 | explicit quantitative identity/bound/residual |
| `R20_DICRITICAL_RAMIFIED` | AUTHOR-PROOF | L3 | explicit quantitative identity/bound/residual |
| `R20_FABER_SCALARITY` | AUTHOR-PROOF | L3 | explicit quantitative identity/bound/residual |
| `R20_RESIDUE_AB_RELATION` | AUTHOR-PROOF | L3 | explicit quantitative identity/bound/residual |
| `R21_FABER_SUBSUMES_CARRY` | AUTHOR-PROOF | L3 | explicit quantitative identity/bound/residual |
| `R23_FABER_HIGH_DEGREE_VANISHING_BAND` | AUTHOR-PROOF | L3 | explicit quantitative identity/bound/residual |
| `R23_LOW_ROWS_COMMON_ROOT_PREFIX` | AUTHOR-PROOF | L3 | explicit quantitative identity/bound/residual |
| `R23_SIMPLE_CLUSTER_P1_DIVISIBILITY` | AUTHOR-PROOF | L3 | explicit quantitative identity/bound/residual |
| `R23_TERMINAL_NEWTON_TRANSVERSE` | OPEN | L3 | explicit quantitative identity/bound/residual |
| `R23_TORIC_RESIDUE_CLUSTER_TRACE` | AUTHOR-PROOF | L3 | explicit quantitative identity/bound/residual |
| `R24_FIRST_LEAKAGE_DIVISIBILITY` | OPEN | L3 | explicit quantitative identity/bound/residual |
| `R24_IMMERSED_NODE_EXCLUSION` | OPEN | L3 | explicit quantitative identity/bound/residual |
| `R25_ENDPOINT_SCALAR_RESIDUE_SATURATION` | AUTHOR-PROOF | L3 | explicit quantitative identity/bound/residual |
| `R25_EXACT_K_IDENTIFICATION` | AUTHOR-PROOF | L3 | explicit quantitative identity/bound/residual |
| `R25_FORCE_SECOND_BRANCH_COMPONENT` | AUTHOR-PROOF-HOSTILE-RECHECKED | L3 | explicit quantitative identity/bound/residual |
| `R25_FULL_CONDUCTOR_FACTOR_TRANSPORT` | AUTHOR-PROOF | L3 | explicit quantitative identity/bound/residual |
| `R25_G36_DECORATED_SOURCE_PACKET` | OPEN | L3 | explicit quantitative identity/bound/residual |
| `R25_GENERIC_SOURCE_DEGREE_BUDGET` | AUTHOR-PROOF | L3 | explicit quantitative identity/bound/residual |
| `R25_GLOBAL_BRANCH_MONODROMY_CONSUMER` | SCOPE-REPAIR | L3 | quantitative residual or named invariant |
| `R25_IMPORTED_DEGREE_RESET_G36` | AUTHOR-PROOF | L3 | explicit quantitative identity/bound/residual |
| `R25_ISOLATED_NODE_HIGHER_INVARIANT` | OPEN | L3 | explicit quantitative identity/bound/residual |
| `R25_ISOLATED_NODE_NORMAL_CLOSURE_TRANSFER` | AUTHOR-PROOF | L3 | explicit quantitative identity/bound/residual |
| `R25_LOCAL_FINITE_FLAT_NODE_SATURATION` | AUTHOR-PROOF-CONTROL | L3 | explicit quantitative identity/bound/residual |
| `R25_MONODROMY_NONABELIAN_NECESSITY` | AUTHOR-PROOF | L3 | explicit quantitative identity/bound/residual |
| `R25_OTHER_COMPONENT_NORMAL_CLOSURE_TRANSITIVE` | AUTHOR-PROOF | L3 | explicit quantitative identity/bound/residual |
| `R25_SAME_MAP_INFINITY_BRAID_RELATION` | OPEN | L3 | quantitative residual or named invariant |
| `R25_SELECTED_COMPONENT_PULLBACK` | AUTHOR-PROOF | L3 | explicit quantitative identity/bound/residual |
| `R25_SIX_SHEET_CHAU_ONE_INFINITY_PERMUTATION_FILTER` | AUTHOR-PROOF-CONDITIONAL | L3 | explicit quantitative identity/bound/residual |
| `R25_SIX_SHEET_INTERSECTION_PARITY` | AUTHOR-PROOF-CONDITIONAL | L3 | explicit quantitative identity/bound/residual |
| `R25_SIX_SHEET_LOCAL_ARTIN_FILTER` | AUTHOR-PROOF-CONDITIONAL | L3 | explicit quantitative identity/bound/residual |
| `R25_SIX_SHEET_RS_RAW_GENERATOR_SCOPE` | SCOPE-REPAIR | L3 | explicit quantitative identity/bound/residual |
| `R25_SOURCE_INFINITY_DISCREPANCY` | AUTHOR-PROOF | L3 | explicit quantitative identity/bound/residual |
| `R25_TERMINAL_HPLUS_TRACE` | AUTHOR-PROOF | L3 | explicit quantitative identity/bound/residual |
| `R25_U4V5_FINITE_BUDGET` | AUTHOR-PROOF | L3 | explicit quantitative identity/bound/residual |
| `R25_U4V5_TOP_INFINITY_PASSPORTS` | AUTHOR-PROOF | L3 | explicit quantitative identity/bound/residual |
| `R25_WEIGHTED_COLLISION_COEFFICIENT` | AUTHOR-PROOF | L3 | explicit quantitative identity/bound/residual |
| `R26_COMMON_PREFIX_ENDPOINT_RESONANCE` | AUTHOR-PROOF | L3 | explicit quantitative identity/bound/residual |
| `R26_F2_A1_ENDPOINT_REDUCED_ROW` | OPEN | L3 | explicit quantitative identity/bound/residual |
| `R26_F2_A1_FULL_E_LIFT` | AUTHOR-PROOF | L3 | explicit quantitative identity/bound/residual |
| `R26_F2_A1_Q12_AFTER_Q13_LIFT` | AUTHOR-PROOF-CLOSED-COMPATIBLE | L3 | explicit quantitative identity/bound/residual |
| `R26_F2_A1_Q12_NORMAL_FORM` | AUTHOR-PROOF | L3 | explicit quantitative identity/bound/residual |
| `R26_F2_A1_Q13_NONCONTACT_CUSP` | AUTHOR-PROOF | L3 | explicit quantitative identity/bound/residual |
| `R26_F2_A1_Q13_NONCONTACT_P10_LIFT` | AUTHOR-PROOF | L3 | explicit quantitative identity/bound/residual |
| `R26_F2_A1_Q15_FIRST_RESIDUE` | AUTHOR-PROOF | L3 | explicit quantitative identity/bound/residual |
| `R26_F2_A1_Q15_HERMITE_COUPLING_REPAIR` | AUTHOR-PROOF | L3 | explicit quantitative identity/bound/residual |
| `R26_F2_A1_Q15_SECOND_HERMITE` | AUTHOR-PROOF | L3 | explicit quantitative identity/bound/residual |
| `R26_F2_A1_Q16_NATIVE_CLOSURE` | AUTHOR-PROOF | L3 | explicit quantitative identity/bound/residual |
| `R26_F2_CHAIN_DOUBLE_ROOT` | AUTHOR-PROOF-CONSUMING-LITERATURE | L3 | explicit quantitative identity/bound/residual |
| `R26_F2_CONTACT_DEFLATED_ENDPOINT` | OPEN | L3 | explicit quantitative identity/bound/residual |
| `R26_F2_DEFLATED_COMMON_POWER_JET` | AUTHOR-PROOF | L3 | explicit quantitative identity/bound/residual |
| `R26_F2_DEGAPOS_Q16_SURVIVORS` | AUTHOR-PROOF-CLOSED-COMPATIBLE | L3 | explicit quantitative identity/bound/residual |
| `R26_F2_DEPTH10_SHEAR_GAUGE` | AUTHOR-PROOF | L3 | explicit quantitative identity/bound/residual |
| `R26_F2_ENDPOINT_AFFINE_CONSTANT` | AUTHOR-PROOF | L3 | explicit quantitative identity/bound/residual |
| `R26_F2_ENDPOINT_GLOBAL_HERMITE_CONGRUENCE` | AUTHOR-PROOF | L3 | explicit quantitative identity/bound/residual |
| `R26_F2_ENDPOINT_NATIVE_DEGREE_CLOSURE` | AUTHOR-PROOF | L3 | explicit quantitative identity/bound/residual |
| `R26_F2_ENDPOINT_PASSPORT_POLE_MATCHING` | OPEN | L3 | explicit quantitative identity/bound/residual |
| `R26_F2_ENDPOINT_POLE_MATCHING` | AUTHOR-PROOF | L3 | explicit quantitative identity/bound/residual |
| `R26_F2_ENDPOINT_QJET_ELIMINATION` | AUTHOR-PROOF | L3 | explicit quantitative identity/bound/residual |
| `R26_F2_ENDPOINT_RATIO_IDENTITY` | AUTHOR-PROOF | L3 | explicit quantitative identity/bound/residual |
| `R26_F2_GLOBAL_DEPENDENT_NORMAL_FORM` | AUTHOR-PROOF | L3 | explicit quantitative identity/bound/residual |
| `R26_F2_Q16_SIMPLE_ROOT_CUBE` | AUTHOR-PROOF | L3 | explicit quantitative identity/bound/residual |
| `R26_F2_Q17_ARTIN_QUADRATIC` | AUTHOR-PROOF | L3 | explicit quantitative identity/bound/residual |
| `R26_F2_ROBUST_CUSP` | AUTHOR-PROOF | L3 | explicit quantitative identity/bound/residual |
| `R26_F2_ROBUST_REDUCTION` | AUTHOR-PROOF | L3 | explicit quantitative identity/bound/residual |
| `R26_F2_S211_CUBIC_SYMMETRY_CORE` | AUTHOR-PROOF | L3 | explicit quantitative identity/bound/residual |
| `R26_F2_S211_GLOBAL_REMAINDER` | OPEN | L3 | explicit quantitative identity/bound/residual |
| `R26_F2_S22_GLOBAL_REMAINDER` | OPEN | L3 | explicit quantitative identity/bound/residual |
| `R26_F2_SECOND_Q18_HERMITE` | AUTHOR-PROOF | L3 | explicit quantitative identity/bound/residual |
| `R26_F2_SIMPLE_ROOT_FILTRATION` | AUTHOR-PROOF | L3 | explicit quantitative identity/bound/residual |
| `R26_F2_TORIC_RECURRENCE_CROSSWALK` | AUTHOR-PROOF | L3 | explicit quantitative identity/bound/residual |
| `R26_F2_U_SIMPLE_Q16` | AUTHOR-PROOF | L3 | explicit quantitative identity/bound/residual |
| `R26_MAX125_F2_FRONTIER` | CONDITIONAL-LITERATURE-FRONTIER | L3 | explicit quantitative identity/bound/residual |
| `R26_RNS12_ENDPOINT_CROSSWALK` | AUTHOR-PROOF | L3 | explicit quantitative identity/bound/residual |
| `RNS_HAMILTONIAN_IMAGE_SIEVE` | CONDITIONAL-REVIEWED-CANDIDATE | L3 | explicit quantitative identity/bound/residual |
| `RNS_RECTANGULAR_RESIDUAL` | OPEN | L3 | explicit quantitative identity/bound/residual |
| `U1_CUBIC_NATIVE_FIBRE` | AUTHOR-PROOF | L3 | explicit quantitative identity/bound/residual |
| `U1_QUADRATIC_KELLER` | AUTHOR-PROOF | L3 | explicit quantitative identity/bound/residual |
| `U2_CUBIC_KELLER` | AUTHOR-PROOF | L3 | explicit quantitative identity/bound/residual |
| `U4_ALL_GENUS_ENDPOINT_CONTROL` | AUTHOR-PROOF | L3 | explicit quantitative identity/bound/residual |
| `U4_ARBITRARY_PLANE_TRANSFER` | OPEN | L3 | explicit quantitative identity/bound/residual |
| `U4_FIXED_WEIGHT_JD_CONSUMER` | CONDITIONAL | L3 | manual full-graph/history audit override |
| `U4_NEGATIVE_END_EXACTNESS` | AUTHOR-PROOF | L3 | explicit quantitative identity/bound/residual |
| `U4_POSITIVE_END_JD` | OPEN | L3 | manual full-graph/history audit override |
| `X1_POISSON_EXCLUSIONS` | AUTHOR-PROOF | L3 | quantitative residual or named invariant |
| `C_20260921_DECORATED_NODE_TRANSPORT` | AUTHOR-PROOF | L2 | exact missing map/adapter/mechanism |
| `C_20260921_HEAVY_R1_TUBE_FRAME_GENERATION` | OPEN | L2 | manual full-graph/history audit override |
| `LEAN_FULL_JC2` | BLOCKED | L2 | exact missing map/adapter/mechanism |
| `P1_CHAT_RECOVERY` | AUTHOR-PROOF-CHAT-RECOVERY | L2 | exact missing map/adapter/mechanism |
| `R20_KX_IRREDUCIBILITY_LEMMA` | AUTHOR-PROOF | L2 | manual full-graph/history audit override |
| `R25_COLLISION_CONDUCTOR_CONSUMER` | OPEN | L2 | exact missing map/adapter/mechanism |
| `R25_EXTRA_COMPONENT_NODE_MEETING` | OPEN-SAME-MAP | L2 | exact missing map/adapter/mechanism |
| `R25_GLOBAL_NODE_MEETING_OR_HIGHER_INVARIANT` | OPEN | L2 | exact missing map/adapter/mechanism |
| `R25_ISOLATED_NODE_UNIT_JET_SATURATION` | AUTHOR-PROOF-CONTROL | L2 | exact missing map/adapter/mechanism |
| `R25_QUADRATIC_CUBIC_NODAL_CONDUCTOR` | AUTHOR-PROOF | L2 | exact missing map/adapter/mechanism |
| `R25_SELECTED_COMPONENT_COMPLEMENT_GROUP` | AUTHOR-PROOF-HOSTILE-RECHECKED | L2 | exact missing map/adapter/mechanism |
| `R25_SIX_SHEET_KERNEL_S6` | AUTHOR-PROOF-CONDITIONAL | L2 | exact missing map/adapter/mechanism |
| `R26_F2_ENDPOINT_UNIFORMITY` | OPEN-STRATEGIC | L2 | manual full-graph/history audit override |
| `C_20260921_MARKED_RECOVERY_TREE_SUPPORT` | AUTHOR-PROOF | L1 | scoped obligation not yet reduced to one mechanism |
| `H10_ALL_STRATA` | OPEN | L1 | exact source sector/class but broad remaining task |
| `H9_FULL_SOURCE` | OPEN | L1 | exact source sector/class but broad remaining task |
| `P1_R14_RESTRICTED_CLASSES` | CONDITIONAL-REVIEWED-CANDIDATE | L1 | exact source sector/class but broad remaining task |
| `P2_R15_BOUNDARY` | AUTHOR-PROOF | L1 | exact source sector/class but broad remaining task |
| `R17_C0_AUDIT_CHECKPOINTS` | OPEN | L1 | exact source sector/class but broad remaining task |
| `R17_CONSTRUCTIVE_SEARCH` | AUTHOR-PROOF | L1 | exact source sector/class but broad remaining task |
| `R17_NATIVE_TO_ORIGINAL_SUPPORT_BRIDGE` | OPEN | L1 | exact source sector/class but broad remaining task |
| `R17_RNS_NATIVE_COEFFICIENT_ATTACK` | OPEN | L1 | manual full-graph/history audit override |
| `R17_RNS_SPARSE_COMPONENT_EXCLUSION` | AUTHOR-PROOF | L1 | exact source sector/class but broad remaining task |
| `R19_DEGREE_RATIO_OBSTRUCTION` | AUTHOR-PROOF | L1 | exact source sector/class but broad remaining task |
| `R20_LAMBDA_SCALAR_SEQUENCE` | OPEN | L1 | exact source sector/class but broad remaining task |
| `R23_GLOBAL_COMMON_ROOT_PREFIX` | OPEN | L1 | exact source sector/class but broad remaining task |
| `R23_TARGET_MONODROMY_POLYNOMIAL_EXCLUSION` | OPEN | L1 | exact source sector/class but broad remaining task |
| `R25_HPLUS_OFFDIAGONAL_CLASS` | AUTHOR-PROOF-NONZERO | L1 | exact source sector/class but broad remaining task |
| `R25_PAIR_ONLY_SOURCE_TREE_INSUFFICIENT` | AUTHOR-PROOF | L1 | exact source sector/class but broad remaining task |
| `R26_F2_ENDPOINT_ROOT_PASSPORTS` | AUTHOR-PROOF | L1 | exact source sector/class but broad remaining task |
| `R26_F2_Q15_DEGAPOS` | OPEN | L1 | scoped obligation not yet reduced to one mechanism |
| `R26_F2_Q16_DEGAPOS` | OPEN | L1 | scoped obligation not yet reduced to one mechanism |
| `R26_F2_S211_SYMMETRY_BREAKING_REMAINDER` | OPEN | L1 | exact source sector/class but broad remaining task |
| `U1_LND_PLINTH` | AUTHOR-PROOF | L1 | exact source sector/class but broad remaining task |
| `FRONTEND` | OPEN | L0 | manual full-graph/history audit override |
| `R16_C0_REFEREE_FRONTIER` | OPEN | L0 | manual full-graph/history audit override |

## Validation

- every node whose status is in the unfinished-status set has exactly one
  `sharpness: L0..L5` field;
- no terminal-at-scope node was annotated;
- node IDs, statuses, dependencies, proofs, reviews and mathematical content
  were not changed;
- the canonical graph remains the sole proof graph; this file is an audit view.
