# Independent audit: source-boundary rational ramification budget

24 September 2026. **VERDICT: PASS WITH SCOPE**
(`INDEPENDENT-PASS-WITH-SCOPE`).

## Freeze and reviewed scope

Candidate: `../result.md`, SHA-256
`114d91760fa98b0dd04fc3da5788311eb78e9fa1e3bd976ef56986918e08b702`.
The working checkout is at frozen base `89ff1de7aa86db6d54fa4953728f41499f7f41cd`;
the assigned base is `1bf19dc05989d338dc28c557f72a7259b8966e86`. I verified the
candidate digest and all 12 pinned input digests against their specified
snapshot commits. One freeze path is mistyped: it gives
`research/frontier-global-20260920/C/201-actual-keller-source.md`; the actual
file is `201-actual-keller-source-interface.md` at the same snapshot commit,
and its digest matches the frozen value exactly. The other 11 paths and
hashes match as written. The candidate itself is unmodified by this review.

Reviewed: rationality of every actual finite-normalizer prime `B` over
`Gamma_3`; extension and degree of `q_B`; the complete local restriction /
intersection identity; the partial Riemann--Hurwitz inequality; and the
target-curve control's failure to meet the full-source hypotheses.

## Dependency audit

1. **Actual completion and rational boundary.** The source-interface input
   constructs a smooth projective completion by resolving the projective map
   with point blowups supported on the original source line at infinity,
   retaining the full reduced total transform. The strict transform of the
   line and every exceptional curve are rational. Extra SNC blowups remain
   outside `X`, so every component of the complete boundary is rational.
   This is a completion of the actual source, not an abstract boundary model.

2. **Actual normalizer primes.** The reviewed interface supplies the open
   immersion `X -> Y` into the finite normalizer and identifies `Y` with the
   restriction of the Stein middle surface over the target affine plane. The
   proper birational map from the completion is an isomorphism on `X`.
   Therefore a prime `B` in `Y\X` has a strict transform in the full source
   boundary. Proper birational maps to a normal surface are isomorphisms at
   generic codimension-one points, so this strict transform maps birationally
   to `B`. Since the boundary component is smooth rational, `B` has
   normalization `P^1`. The argument applies to each actual `B` dominating
   `Gamma_3`; it does not assume the primes are mutually disjoint.

3. **Map of normalizations.** Restricting the finite map `pi` to `B` gives a
   finite dominant map onto `Gamma_3`; normalization gives a finite map
   `q_B`. The reviewed pencil result supplies
   `Gamma_3` normalization `A^1` and nonconstancy of `H|Gamma_3`. Since
   `phi_1=phi_0+kappa`, `kappa != 0`, both `phi_i` are nonconstant of equal
   positive degree and their zero sets are disjoint. The finite map between
   affine normalizations extends to the smooth projective completions. Its
   degree stays `delta_B` under completion, giving
   `bar q_B:P^1 -> P^1`.

4. **Complete local intersection sum.** At `b` over finite `alpha`, the
   commuting normalization maps give
   `ord_b((g_i o pi)|Btilde) = e_b(bar q_B) ord_alpha(phi_i)`.
   This order is positive exactly when `alpha` is a root. Locally on the
   smooth completion, the pullback of `g_i` has an effective zero divisor.
   Because `g_i` is not identically zero on `Gamma_3`, `C_B` is not a
   component of that divisor. Restricting its full resolved Cartier divisor
   to `C_B` gives coefficient
   `sum_{D containing b} m_{i,D} I_b(C_B,D)`: all strict transforms,
   source and missing components, exceptional components, and their full
   multiplicities are included. This equals the order above. Resolving
   singularities locally does not change the order on the normalization of
   `B`; `C_B` is the smooth strict transform in the SNC boundary.

5. **Riemann--Hurwitz.** For a degree-`delta_B` map `P^1 -> P^1`,
   `sum_b(e_b-1)=2 delta_B-2`. Restricting this nonnegative sum to the
   fibers over any finite set `A` of distinct roots yields (1), using the
   local identity to replace `e_b` by `S/m_i(alpha)`. Fibers over distinct
   roots are disjoint; roots of `phi_0` and `phi_1` cannot coincide because
   their difference is nonzero constant. No points over infinity are counted
   on the left, so the result is correctly only an inequality.

6. **Curve-only control.** For
   `q(u)=a+(b-a)u^3/(u^3+1)`, the degree is three. The only ramification
   points are `u=0` over `a` and `u=infinity` over `b`, both index three;
   the three poles `u^3=-1` are unramified. Thus this realizes two selected
   tripled terms within the curve RH budget, with other distinct roots
   unramified. It supplies no finite surface normalizer, actual source,
   full Jacobian, or Keller pair, so it does not challenge the actual-source
   implication.

## Verdict and limits

**FIRST BAD BRIDGE:** None in the stated identities or scoped control.
Every load-bearing implication has the needed hypotheses in the frozen
inputs. The assertion is a local accounting constraint for each actual
normalizer prime, not a determination of the summands.

**REPLACEMENT ARGUMENT:** None needed.

**CONDITIONAL SUFFIX THAT SURVIVES:** For every actual `B` dominating
`Gamma_3`, its normalization is rational, `q_B` extends with degree
`delta_B`, and the complete local terms equal the corresponding ramification
indices after division by the root multiplicity. Any selected finite-root
sum is bounded by `2 delta_B-2`. The named order-three source-prime
coefficients yield the stated conditional contribution when such a prime
meets this `B` over a simple root.

**UNNECESSARY DEPENDENCIES:** The source-interface result is needed only for
the actual completion, normalizer identification, and rationality of `B`;
the other source-order results are needed only for the final conditional
order-three observation. The RH identity and target-curve control are
elementary once the rational map `q_B` is established.

**NON-CLAIMS:** No value of `delta_B`, full ramification profile, incidence
of `M_0,M_1` with any `B`, or complete local term table is established. The
curve control is not a full-premise countermodel. No `m=9` exclusion, source
realization, or JC2 conclusion follows.

**REOPENING CONDITION:** Re-audit if the source completion, finite-normalizer
identification, completeness of the resolved zero divisor, or rationality of
`Gamma_3` changes; a stronger endpoint needs actual incidence and
ramification data for all roots and all boundary primes.

## Compact provenance

Historical source input read with
`python3 scripts/proof_context.py --read ... --ref c63b7036a0d3ce3ff2b20e36649fd5b22a43c7d7`.
The source-interface proof and its scoped independent review support the
completion assertions. The frozen row-8c multichart result/review,
third-component geometry result/review, pencil result/review, source-divisor
result/review, and correspondence audit/review were hash-checked as pinned
in `freeze.json`. The first input pathname typo is corrected above by the
actual historical filename; its frozen digest is unchanged.
