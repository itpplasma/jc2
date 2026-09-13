# General p,q carry programme — reader map

Current scope: structural work on normalized approximate-root tail blocks,
Euclidean carry/remainder recursion, endpoint digit defects, and the primitive
2:3 spectral reduction. Original unrestricted JC2 remains open; all new general
statements are author proofs unless a separate review record says otherwise.

Read in this order:

1. `LITERATURE.md` — scoped primary/recent literature map and explicit boundary
   between classical approximate-root machinery and the present programme.
2. `PROVENANCE.md` — derivation lineage, commit-level provenance, novelty
   wording, computational-data boundary, copyright/source-use rule.
3. `proof.md`, `generating-function.md`, `differential-chain.md`, and
   `ladder-operator.md` — universal block compiler, generating function,
   differential chain, mixed ladder, and the boundary syzygy.
4. `quotient-hankel.md`, `order-lower-bound.md`, and
   `actual-first-orders.md` — Euclidean/Hankel recursion, safe Laurent-order
   theorem, and the preserved counterexample to the false leading-degree proxy.
5. `full-d-adic-block-calculus.md` and `canonical-d-adic-tail-normal-form.md` —
   finite p-1 digit state and the exact forced scalar row with later tails kept.
6. `two-ended-digit-defects.md` — proper-power endpoint compression and the
   current arbitrary-p,q producer target.
7. `primitive-zero-lambda-intermediate-band.md`,
   `primitive-zero-lambda-remainder-degree-collapse.md`, and
   `primitive-zero-lambda-resultant-square.md` — the primitive 2:3 lambda=0
   square core and all-degree first-band structure.
8. `primitive-zero-lambda-spectral-residue-obstruction.md` and
   `primitive-zero-lambda-linear-spectral-torsion.md` — Picard/Mumford rigidity
   and finite cyclic torsion classification.
9. `primitive-zero-lambda-beta5-r10-singular-normalization.md` — first singular
   normalization/Cantor compression.
10. `primitive-zero-lambda-low-r-cantor-cases.md` and
    `primitive-zero-lambda-beta5-s12-r5-e1-v2zero.md` — the cheapest live
    torsion cases; the e=1 branch now retains only `v1*v2!=0` and proceeds by
    weighted normalization `X=v2/v1^2`, `Y=u/v1^2`, `Z=v1^5`.
11. `search/` — finite-field conjecture-mining data; never a substitute for the
    characteristic-zero paper arguments.
12. `../next-69-remainder-20260911/` — retained p=6,q=9 diagnostic lane and
    source of permanent forced-scalar/retracted-degree controls; it is not the
    current first gap.
13. `primitive-zero-lambda-balanced-leading-saturation.md` — exact negative
    control showing that the nonresonant balanced leading system and one-end
    marked factor do not by themselves eliminate the bounded cube defect.
14. `primitive-zero-lambda-constant-tail-resonance.md` — universal strict
    normal-order bound for the exceptional constant tail and the beta7,s14
    constant-term repair.
15. `primitive-lambda-target-translation.md` — constant target translation
    removes the primitive `A^(1/2)` Magnus coefficient while retaining all
    later columns and transporting the four inverse identities.
16. `square-defects-are-euclidean-remainder.md` — REFUTED historical
    identification of naive 2:3 digit defects with the Euclidean square normal
    remainder; see the exact carry countercontrol below.
16a. `canonical-carry-square-defect-countercontrol.md` and
     `check_canonical_carry_square_defect_countercontrol.py` — exact family
     refuting the naive endpoint bridge and recording the carry repair.
16b. `first-order-balanced-deformation-cokernel.md` and
     `check_first_order_balanced_deformation_cokernel.py` — full first-order
     balanced square/bracket rows and the leading-pair cokernel criterion.
16c. `p6-carry-corrected-endpoint-image.md` and
     `check_p6_carry_corrected_endpoint_image.py` — exact square/cubic
     carry-corrected endpoint image for `p=6,q=9`.
17. `primitive-zero-lambda-beta5-low-balance-saturation.md` — forces all four
    low beta5 balances onto one exact saturated divisor locus.
18. `nonprimitive-positive-mode-normal-form.md` — records the proposed
    fractional-column normal form; its endpoint-support exclusion is currently
    suspended by `nonprimitive-positive-part-countercontrol.md`.
19. `higher-band-resultant-square-contact.md` — extends the square resultant to
    variable higher-band remainders and extracts the balanced contact identity.
20. `primitive-zero-lambda-beta5-a3-next-jet.md` — excludes the lowest
    saturated beta5 balance using the first square-equation jet.
21. `primitive-zero-lambda-beta5-a6-root-support.md` — confines the next
    balance to cubic cores supported on at most two roots.
22. `primitive-zero-lambda-beta5-a6-two-root-trichotomy.md` — classifies the
    remaining marked/depressed two-root multiplicities and root ratios.
23. `two-ended-normal-defect-support.md` — gives the finite Newton-support
    polytope for the independent t-polynomial normal defect.
24. `newton-valuation-endpoint-trichotomy.md` — transports the endpoint
    trichotomy to arbitrary strict proper-power Newton valuations, including
    infinity.
25. `nonprimitive-endpoint-mode-lattice.md`,
    `nonprimitive-single-lattice-reduction.md`, and
    `two-ended-nonprimitive-mode-intersection.md` — retain the exact
    arithmetic bookkeeping but do not currently establish a surviving-mode
    lattice or the `c_*=1` square-core reduction. See
    `nonprimitive-positive-part-countercontrol.md`.
25a. `cstar-kummer-endpoint-theorem.md` — repaired `c_*>1` endpoint consumer:
    full source/Kummer projections, zero-coefficient strata, exact stabilizer,
    and explicit normal plane descent; all complete-tail and projector
    hypotheses remain conditional.
26. `nonprimitive-endpoint-order-resonances.md` — conditional finite resonance
    lattice once the positive part is already in square-core form.
27. `odd-balance-sixth-power-defect.md` — branchwise parity at odd
    nonresonant balances, upgrading the bounded cube defect to a sixth-power
    defect supported on the first remainder polynomial.
28. `balanced-spectral-kummer-class.md` — the stronger componentwise square
    class `U^2=x^rho V` on the moving spectral curve, including all finite and
    infinity valuations and zero-resultant components.
29. `constant-tail-next-order-quantization.md` — the three-way arithmetic list
    for the first nonconstant remainder order after the exceptional scalar tail.
30. `constant-tail-absorption.md` — away from `3rho=5delta`, the exceptional
    scalar tail is absorbed into an ordinary balance or excluded at scalar
    order; beta5 `a=16` is consequently removed as an independent branch.
31. `balanced-leading-first-integral.md` — an exact separable first integral
    forcing the saturated leading family, with only the `rho=4delta/3` constant
    shift exception.
32. `scalar-equality-impossible.md` — the affine-integral/UFD contradiction at
    `3rho=5delta`, deleting the last scalar equality and all primitive delayed
    square-core branches.
33. `saturated-balance-ufd-parametrization.md` — complete coprime-factor
    parametrization of the forced saturation equations and the small-remainder
    specialization.
34. `balanced-twisted-cubic-cone.md` — the equivalent twisted-cubic cone and
    its normal-deformation interpretation for the higher-jet problem.
34a. `scalar-coincidence-sigma-divisibility.md` — at the scalar coincidence,
    the pre-scalar transport equation forces the first Sigma correction to be
    divisible by the primitive leading carrier, including zero-resultant
    factors; non-scalar resonances remain separate.
35. `balance-degree-quantization.md` and `primitive-balance-factor-degree-lattice.md`
    — finite degree and factor-type ladders for every primitive higher-band
    balance, including the beta5 and beta7,s15 collapses.
36. `primitive-zero-lambda-beta5-a6-first-jet-alignment.md` — corrected
    first-jet discriminator retaining the genuine triple-tie `y=1/2`
    cancellation alongside the strict `r1` alignments.
37. `primitive-zero-lambda-beta5-odd-balance-core.md` — combines the odd
    sixth-power defect with the beta5 UFD family: both odd balances reduce to
    squarefree quadratic `D` times a cubic sixth power, with the marked root
    carried by the cubic factor.
38. `primitive-zero-lambda-beta5-a6-closure.md` — combines the first-jet
    alternatives, including the restored triple tie, with the exact relative
    order-two square equation to close all three beta5 `a=6` configurations.
39. `primitive-zero-lambda-beta5-a9-root-support.md` — uses the first three
    square jets and first bracket to force `rad(U)|D`, reducing `a=9` to three
    oriented shared-root multiplicity types.
40. `primitive-zero-lambda-beta5-a12-jet-discriminator.md` — records the exact
    aligned strata, five strict arithmetic resonances and triple coefficient
    continuum, plus both a killed minimal cascade and an all-orders square lift
    with a nonzero bracket normal component.
41. `primitive-zero-lambda-beta5-a12-off-defect-closure.md` — uses the first two
    pre-scalar bracket rows and a Weierstrass square factorization to exclude
    every `T`-root off `D`, proving `rad(T)|D`; shared roots are handled by the
    next local congruence lemma.
42. `primitive-zero-lambda-beta5-a12-shared-root-closure.md` — uses a regular
    determinant congruence, square rows 1–4 and the first bracket row to exclude
    the four shared-root multiplicity types and close beta5 `a=12`.
43. `primitive-zero-lambda-beta5-a18-scalar-bezout.md` — integrates the narrow
    scalar row to its affine Bezout identity and gives a local countercontrol
    to premature defect divisibility.
44. `primitive-zero-lambda-beta5-a9-closure.md` — excludes multiplicity at
    least two at every shared `U,D` root and closes the complete `a=9` branch.
45. `primitive-zero-lambda-beta5-a15-scalar-jet.md` — integrates the simultaneous
    fifth scalar jet and isolates the fresh `h5 mod U` residue invisible to the
    remainder-bearing square row; leading two-ended support is exactly
    non-discriminating.
46. `primitive-zero-lambda-beta5-a15-full-closure.md` — combines the exact
    scalar-depth transport identity with the odd saturated core and forces
    `U^3 | D'U-2DU'`, an impossible degree condition; beta5 `a=15` is closed.
47. `universal-balance-scalar-convolution-integral.md` — proves that the scalar
    row at every balance is the derivative of one finite convolution, unifying
    scalar equality and the beta5 `a=15,18` affine identities.
48. `universal-scalar-defect-escape.md` — forces every defect of degree at
    least two to escape on both sides of the scalar convolution by finite depth;
    one-sided stability would imply degree loss.
49. `nonprimitive-beta5-e2-first-tail-coupling.md` — couples all three retained
    fractional columns to zero negative tail, with an exhaustive zero-stratum
    divisibility trichotomy; its second/third local jets sharpen the `a6`-first
    and `a10`-only strata, but delayed-row cancellation and global descent remain
    open.
50. `two-ended-support-total-criterion.md` — upgrades the coefficient support
    count to a single top-index degree-loss criterion, deleting every
    nonmonomial infinity branch whose zero-end normal defect is too deep.
51. `pre-scalar-tail-defect-countercontrol.md` — an exact p=2 model showing
    that zero pre-scalar rows plus a nonzero scalar carrier do not force digit
    composition; the source monomial and both endpoints are the missing inputs.
52. `cas/` — emits stratum-preserving finite local jet ideals with `uv`/SymPy
    and runs modular Gröbner reconnaissance in Singular; these are discovery
    discriminators and never mathematical certification by themselves.
53. `nonprimitive-first-retained-mode-valuation.md` — gives the exact local
    coefficient-field divisibility forced by the retained polynomial and the
    delayed hatted convolution, including the marked-descent saturation
    obstruction; zero/infinity jets still do not yield global power descent.
54. `arbitrary-pq-tail-digit-defect-countercontrol.md` — an infinite coprime
    `q=2p-1`, `beta=2` family with zero pre-scalar rows, nonzero scalar carrier,
    nonzero scalar bracket locally and a surviving digit defect; its required
    global `beta=2,alpha=1` source chart rejects the one-digit family by
    valuation, while arbitrary endpoint/source/descent coupling remains open.
55. `universal-balance-sigma-transport.md` — gives the exact fraction-field
    transport identity for `Sigma=N^2-HQ` and `Z=NQ-6HR` at every balance,
    including its first saturated factor correction and a conditional
    scalar-depth factor criterion; it is a bridge, not a closure or
    polynomial-descent theorem.
56. `pure-monomial-infinity-balance-countercontrol.md` — an infinite exact
    square-lift family satisfying the saturated zero endpoint, pure-monomial
    infinity degree pattern and degenerate Kummer relation, but rejected by
    its first intermediate bracket row; it isolates the remaining transport
    blocker.
57. `varying-approximate-root-digit-compensation.md` — an exact `p=3,q=5,
    beta=2` moving-`D` diagnostic with all normalized Magnus constants
    retained: the fixed-`D` digit Jacobian is full rank, yet mixed `D`/digit
    tangents preserve `R_1=R_2=0` and one changes the scalar carrier; complete
    polynomial-part transport gives an all-order formal bracket-one lift, so
    source-root/endpoints/original-plane descent remain the missing coupling.
58. `one-step-saturated-square-lift-bracket.md` — a uniform logarithmic
    obstruction for the coprime nonconstant `S=1` square-lift family: its
    first intermediate bracket row is nonzero for every `delta>0`, before
    scalar order, including the pure-monomial hostile family as a special
    case; the next item extends the same frozen-`H/R` argument to general
    `S`.
59. `one-step-saturated-square-lift-ufd-transport.md` — extends the preceding
    obstruction to arbitrary `S` in the saturated UFD form when the first
    remainder is a square at `rho=2m`: primewise sign analysis forces a
    proper-power or constant `G`, so the first intermediate row is always
    nonzero; extra `H`/`R` jets and other timings remain open.
60. `beta2-shifted-pre-scalar-countercontrol.md` — an exact beta-two,
    constant-digit `2:3` family with `R_1=...=R_(2d)=0` and a non-square
    constant shift; its first tail is at `3d`, so it has no forced scalar and
    remains a pre-scalar negative control only.
61. `beta2-weighted-endpoint-carrier-discriminator.md` — a fully weighted
    `p=3,q=5,beta=2` primitive cube-endpoint replay with arbitrary polynomial
    hatted jets; for one all-nonzero retained mode vector, the pre-scalar rows
    force the expected `x^8 w^-5` scalar slope to vanish. This is a finite
    mode-specific discriminator, not a universal endpoint theorem. Its
    companion `check_beta2_weighted_endpoint_carrier_certificate.py` verifies
    the finite implication with a branch-free power identity and an exact
    degree-seven Bezout certificate over `Q`, retaining zero strata.
62. `proper-power-square-syzygy-countercontrol.md` — an exact arbitrary-depth
    proper-power/zero-resultant square lift with a non-TE first correction;
    the square equation alone therefore does not align the first jet, while
    the exact intermediate bracket rejects this family before scalar order.
    Replay: `check_proper_power_square_syzygy_countercontrol.py`.
63. `source-character-finite-support-annihilator.md` — under the actual
    signed-strip hatted polynomiality, every normalized coefficient obeys a
    finite Euler annihilator retaining all allowed Laurent modes. It is a
    universal component discriminator, not a descent theorem. Replay:
    `check_source_character_finite_support_annihilator.py`.
64. `one-active-digit-producer-classification.md` — for one active monomial
    digit and one retained Magnus column, the forced carrier leaves only the
    `beta=2,q=2p-1` line, which the global source valuation excludes. Replay:
    `check_one_active_digit_producer.py`.
65. `higher-band-rees-descent-countercontrol.md` — an infinite higher-band
    leading family beyond `(72,108)` satisfying saturation, scalar balance,
    and marked multiplicity but failing the Rees/plane descent condition.
    Replay: `check_higher_band_rees_descent_countercontrol.py`.
66. `extra-h-jet-bracket-countercontrol.md` — an exact zero-resultant,
    nonsquare-remainder lift whose extra `H`-jet kills the first bracket row;
    the next defect-order row is nonzero. Replay:
    `check_extra_h_jet_bracket_countercontrol.py`.
67. `common-power-field-descent.md` — if the complete retained expression is
    rational in the original plane, a gcd-of-exponents argument descends a
    common power and reduces the nonprimitive stratum; a sixth-order pole
    survivor records why tail rationality is the missing hypothesis. Replay:
    `check_common_power_field_descent.py`.
68. `delayed-r-jet-bracket-countercontrol.md` — with fixed `H`, a variable
    nonsquare `R`-jet kills the first bracket row on a zero-resultant stratum;
    the second row is explicitly nonzero. Replay:
    `check_delayed_r_jet_bracket_countercontrol.py`.
69. `deep-common-factor-bracket-countercontrol.md` — an explicit common-factor
    lift kills bracket rows `x^0` through `x^9`; the order-ten constant part
    is `gamma/72` and cannot be changed by fresh polynomial order-ten jets.
    Replay: `check_deep_common_factor_bracket_countercontrol.py`.
70. `higher-band-factor-tail-countercontrol.md` — an infinite higher-band
    factor-lattice family with nonconstant `S` has vanishing leading scalar
    row but a nonzero first intermediate row and an exact Rees pole. Replay:
    `check_higher_band_factor_tail_countercontrol.py`.
71. `higher-band-source-rees-countercontrol.md` — a source-compatible family
    with successful marked Rees descent and pure-monomial opposite data still
    has a nonzero pre-scalar bracket row. Replay:
    `check_higher_band_source_rees_countercontrol.py`.
72. `multiple-digit-collision-countercontrol.md` — an exact `p=4,q=7,beta=2`
    state with three active digits and coincident raw blocks has
    `R1=R2=R3=0` and `R4=t`. Replay:
    `check_multiple_digit_collision_countercontrol.py`.
73. `p3-source-linear-digit-rank.md` — the full degree-one source-compatible
    p=3 digit family is eliminated by carried `R1,R2` coefficients, with the
    all-zero digit stratum retained. Replay:
    `check_p3_source_linear_digit_rank.py`.
74. `long-bracket-row-countercontrol.md` — a common-factor square lift with
    recursively chosen polynomial jets has all bracket rows through `x^60`
    zero. Replay: `check_long_bracket_row_countercontrol.py`.
75. `delayed-fresh-jet-rees-countercontrol.md` — an exact source-invariant
    square-lift family has successful marked Rees descent and vanishing of
    every bracket row, while a free delayed `c*x^3` fresh jet lies in an
    all-order Euler kernel. Replay:
    `check_delayed_fresh_jet_rees_countercontrol.py`.
76. `nonprimitive-first-retained-mode-valuation.md` §4.2 and
    `check_formal_magnus_chain_rule.py` — the complete formal positive Magnus
    sum has zero weighted bracket term-by-term; scalar production must enter
    through projection/carry or another sector.
77. `moving-kummer-nonsquare-countercontrol.md` and
    `check_moving_kummer_nonsquare_countercontrol.py` — spectral-field
    squareness can coexist with a squarefree ambient remainder, plane
    polynomiality and separate endpoint powers; the family is not Keller.

The live priorities and terminal dependencies are owned by `../../PLAN.md`.
There is no generic executable game layer; direct exact replay/checker scripts
remain attached to the individual research notes.

Novelty language is deliberately conservative. The permitted statement is:

> No exact match for the combined block-generating-function / differential /
> ladder / Euclidean-Hankel package was located in the scoped literature search
> performed on 11 September 2026.

Do not replace that with an unconditional historical novelty claim without a
full independent literature audit.
