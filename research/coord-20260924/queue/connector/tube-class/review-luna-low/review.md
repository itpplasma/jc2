# Independent Luna Low audit: G18 component-tube class gap

**VERDICT: PASS WITH SCOPE.** The frozen packet supports the stated missing-data/no-go claim. It does not prove an actual tube inequality or exclude ROW8C.

## Reviewed scope

Audited whether the current G18 data select an intended relative component-tube class in the complete complement, whether the source-certified producer path is correctly reconstructed, and whether its endpoint/one-sheet data determine that class. Also checked the stated all-label lift and support/index-cost obligations. No authority state, commit, or promotion is part of this review.

## Freeze and evidence

- Candidate result SHA-256 matches `83ed0cd312053bf7058969eb31b1af69a64496035ddbd2b320fd2a5ad78a2c14`; candidate patch matches `4fc3b81cb7467f3a5494b4aece88f5dd50a53ec9144ae7393849231a4f4d0b8c`.
- The pinned base commit `8c323cc2c1ef730da32a274d1510796bc0b1d03d` exists. The shared checkout is now at `6cdccdc2611b20551593bf18bbd636d129f2737c`.
- All research-source inputs listed in `freeze.json` match their hashes, including the G18 full-fibre result, marked-braid audit, source-certified producer and its review, projection-lasso result, and fixed-core result/review.
- **Freeze discrepancy:** `PLAN.md` and `docs/proof-graph.yaml` do not match the hashes recorded in the packet. These are contextual authority snapshots; the frozen candidate and relevant mathematical source files match. I do not rely on the changed snapshots to establish the claim.

## Evidence

1. **Producer path and convention.** With the packet's left-to-right concatenation, `tau_prod = gamma^(-e) alpha` starts at `b` and ends at the same `q` as `alpha`. Since `e` is the actual cycle length of the selected label `s`, the initial loop lifts from `b_s` back to `b_s`; the remaining lift therefore ends at the same marked `q_s` as the lift of `alpha`. In this convention,
   `alpha (tau_prod)^(-1) = alpha alpha^(-1) gamma^e = gamma^e`.
   This is a valid source-certified path and matching lift for the chosen `s`, under the producer's reviewed hypotheses.

2. **Nontriviality in the full complement.** The reduced equation of the component met by the local meridian defines a map from the full complement `U` to `C*`; the positive based meridian has winding one. Conjugation does not change winding, so `gamma^e` has winding `e>0` and is nontrivial in `pi_1(U,b)`. This verifies nontriviality without filling any other component or discarding vertical lasso generators.

3. **G18 does not select the intended tube.** The frozen G18 interface defines `alpha`, `m`, and `gamma`, and states the connector conjugation identity conditionally for a separately supplied component-tube path. It does not give that path's relative class, a selected `sigma`, its source lift, or a full marked `P`-braid/van Kampen trace. The producer review explicitly limits its conclusion to its constructed path and does not identify it with that independent tube.

4. **Class comparison is algebraically correct.** For any same-endpoint path `tau_tube`, `sigma = tau_tube (tau_prod)^(-1)` is a based loop and uniquely gives `tau_tube = sigma tau_prod`. Inverting in the stated convention yields
   `c_tube = alpha (tau_tube)^(-1) = gamma^e sigma^(-1)`.
   Thus the intended and produced classes agree exactly when `sigma=1` in the full complement. No frozen source determines this loop. The path `alpha = gamma^e tau_prod` has the same endpoint and the same lift from `s`, but its correction is trivial; the winding calculation distinguishes it from the producer correction. This is a path ambiguity control only, not a claim that either path is an actual geometric tube.

5. **Lift and cost scope.** The producer establishes matching only for its selected `s`. For a general label `a`, lifting `gamma^(-e) alpha` first applies `rho(gamma)^(-e)` and then follows `alpha`; the cycle length of `s` gives no pointwise identity or matching on all of `A_*`. If added corrections are to join the `H0`-orbits, their supports must collectively cover `A_*`, hence their total support intersection is at least `|A_*| >= 1+u`; orbit joining also requires total index at least `b(H0)-1`. A connector family fixing all of `A_*` cannot restore transitivity. The producer's `gamma^e` fixes `s`, so as a sole added connector it misses `s` from the support cover. These are necessary consumer costs, not costs proved for a proposed actual tube.

## First bad bridge

None within the stated missing-data claim. The first unavailable application bridge is identification of the independently intended tube's relative class (and relevant source lift/full marked trace) with `tau_prod`; the packet correctly leaves it unresolved.

## Conditional suffix that survives

The algebraic parameterization by `sigma`, the endpoint/one-sheet ambiguity example, the nontriviality of the producer correction, and the all-label and consumer-cost obligations survive as stated. A future specified tube can be compared by computing its `sigma` in the same complete-complement frame and then auditing its lift and marked trace.

## Non-claims

No actual Keller map or geometric tube is exhibited. No inequality between an actual tube and the producer path is established; no source countermodel, orbit join, row-8c exclusion, Q54 identification, seven-sheet census change, or JC2 conclusion follows.

## Reopening condition

Supply one actual tube to the fixed endpoint, or an isotopy relative to endpoints, with its relative class in the retained complete complement. For geometric reconstruction, retain the full marked-divisor `P`-braid/van Kampen trace, including active and inactive punctures, vertical lassos, distinguished arcs, prime-cycle clusters, and the lift on every label required by the consumer. Then compute `sigma`, check every transported meridian factor on the inverse-transported labels, and charge support and index against the stated costs.
