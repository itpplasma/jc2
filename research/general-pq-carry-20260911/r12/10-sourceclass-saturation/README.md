# R12-10: exact source-class saturation machinery and nonreduced controls

Branch: `worker/r12-10-sourceclass-saturation-20260916`.
Base main: `4e547206fa4cb54efb3dbe521851959da1bd8575`, repeatedly re-read unchanged, including after the new tests.

**Terminal status: universal H9/H10 source nonvanishing is NOT proved by this delivery.** The results below are AUTHOR PROOFS, with independent review and whole-repository promotion gates pending. The packet proves exact all-ring structural and certificate-consumer theorems, plus a complete strengthened calibration. It does not assert a universal producer of the required certificates.

## What was proved in writing

`001-split-source-and-exact-ideal-transport.md` proves the split exact source/defect row complex for every admissible contact coefficient algebra, including nonreduced algebras and the source resonance. The defect-to-source map has an explicit section `r -> B' integral(r)`. The nonlinear canonical source coordinates are triangularly split before original support marks are imposed. Most importantly, the complete direct row ideal equals the canonical pair-graph/source ideal as LITERAL IDEALS, and remains equal after adding every original source mark. This transports genuine kappa-saturation certificates without a radical, geometric-point or tangent-space argument.

`002-nilpotent-family-and-unit-descent-mark.md` completely determines the scalar-angular-defect source ideal of the existing (2,3) calibration. Allowing the later defect rows produces the exact zero-source curve

    d2=lambda, d4=-lambda^2/3, d6=lambda^3/27,
    d_j=0 for all other j.

The old fixed line still has ideal `(lambda^2)`; allowing d4 but not d6 gives a triple point. The full curve has zero source, while finite pair caps produce exactly `(lambda^e)` with `e=min(floor(N_F/2)+1,floor(N_G/2)+1)`. Thus nilpotent orders are not bounded by the rank-one ambient source quotient. A general strict angular-growth lemma gives a literal UNIT inverse-image coefficient. It excludes this entire scalar family, including all its nilpotent support truncations, when the explicit adapter condition `deg a(t)>R` holds. This is not an assertion about all actual contact data or faster angular growth.

`003-nilpotent-separator-saturation.md` proves an explicit universal algebraic consumer. For the complete incidence ideal `I=(H,T*u-b)`, suppose `lambda*b=c*kappa mod H`, with c a prescribed unit, and explicit witnesses `(lambda*T)_i^(e_i) in H` are supplied. Then

    kappa^e in I, e=1+sum_i(e_i-1).

The proof gives polynomial multipliers using a difference-of-powers identity. Nilpotent errors in a dual row are allowed; exact annihilation by a unit-valued dual row is unnecessarily strong on nonreduced bases. The note also gives the nonlinear source-remainder version and an explicitly contracting finite Koszul complex once the full unit certificate is supplied.

`004-fitting-certificate-without-minor-inversion.md` proves an aggregate alternative: if every r-minor d_i of T has a supplied power witness `d_i^(e_i) in H` and an explicit combination of augmented minors gives `c*kappa^q in H+I_r([T|b])`, then `kappa^(q*e) in I`. No individual generic or source minor is inverted. A symbolic example uses the two nonunit factors p and 1-p together and retains epsilon^2 rather than replacing it by epsilon.

## Exact map to H9/H10 and first remaining gap

For H9, the ideal-transport theorem applies at R10-01/004's proved finite stopping bound, with ALL canonical sources, pair tails, inverse-image equations and original marks retained. A uniform certificate in that ideal, plus the interface-compatible complete radial routing, would supply `H9_FULL_SOURCE`.

For H10, the nilpotent-separator or aggregate Fitting consumer must be instantiated on the COMPLETE raw marked U1 matrix and source, with all endpoints, source/moment equations and admissible-fibre marks. Producing its exact witness data on every admissible record would supply `H10_ALL_STRATA`.

**Missing:** a proof that those complete actual marked records always admit the displayed witness data, or another universal unit remainder. The split ambient source module does not supply this, and the scalar calibration cannot stand in for arbitrary defects. The unrestricted source coordinates actually have a zero-source locus, so source-only annihilator/Fitting arguments cannot by themselves discharge the global marked intersection.

`proof-graph.yaml` records these dependencies locally, with both terminal producers OPEN. The shared root PLAN, root proof graph, registration queue, main, max and sibling branches were not modified. No AUTHOR-PROOF result was promoted into a load-bearing accepted theorem.

## Executed verification

From the repository root:

```sh
python3 research/general-pq-carry-20260911/r12/10-sourceclass-saturation/check_sourceclass_saturation.py
python3 research/general-pq-carry-20260911/r12/10-sourceclass-saturation/check_fitting_certificate.py
```

Actual run: Python 3.13.5, SymPy 1.14.0.

    TOTAL 246 NEW PASS, 0 FAIL; 1.887 seconds
    TOTAL 22 ADDITIONAL PASS, 0 FAIL; 0.098 seconds

There are 268 executed assertions in these two checkers. All frozen predictions tested by them passed on the first full executions; no mathematical assertion was removed or weakened after a failure. The first tiny exploratory calculation checked the displayed rational family before the full suite; it is not counted again. The R10 packet's prior 539 assertions were READ as prior-run evidence and were NOT re-executed here.

Both checkers and their shared implementation were committed before their full executions. Their executed byte contents were verified against the remote Git blob identifiers. `execution-results.json` contains counts, scope and hashes. `execution-evidence.json.gz` contains BOTH full JSON assertion records and BOTH captured stdout transcripts; decode it with `gzip -dc`. Its checked Git blob is `352adc397fd7744d7551a60f53061e2b714b5144` and SHA256 is `2070b8484dce437fa350ad20b9b5f4b8d7733ccfb2131b1f42eacc3be6396884`.

The packet YAML was parsed locally, all internal dependency references were checked, and the graph was checked acyclic with the producer statuses still OPEN. This is NOT the whole-repository gate. `scripts/gate.py`, the project freeze/registration gate and Lean verification were NOT run. The mathematical results are not independently reviewed.

## Provenance and publication

The complete eleven-file R10 source-class directory was read at the base SHA, together with AGENTS.md, PLAN.md, docs/r11-integration-20260916.md and docs/proof-graph.yaml. Its tree is `86569d3ef120e384414387caa7211e8f18005ba0`. Standard Fitting/Koszul conventions were checked against the Stacks Project tags cited in the proof notes. Those references are not used to assume the missing JC2 implication.

Publication checkpoints before this final report:

- `693aa818df54f40f4a505f49e22486774510d423`: working packet and initial predictions.
- `8196558616649b904a897f8a500e2559820deb8d`: split source and exact ideal transport.
- `fa11a81b95530f01250a1d89bd75148a7f40bcc4`: exact nilpotent family and unit descent mark.
- `3a936244995d242b6be0540413b87ae42e664028`: nilpotent saturation theorem.
- `ded2f73f404eaa15936f18b38ef0df8094683bfe`: shared literal reconstruction implementation.
- `66f9cdb6ac361696badf42b687368a10555fe5f6`: first complete checker, before its execution.
- `842af8ad653f71340915b70a303f3a23227f8122`: aggregate Fitting theorem and added predictions.
- `40abf43b0c02a0b5267f42497cbd216ef36b2d65`: additional checker, before its execution.

All repository operations used the GitHub connector. Local Python was used only for exact algebra, evidence packaging and validation; no shell GitHub networking or force update was used.
