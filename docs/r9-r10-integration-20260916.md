# R9/R10 controller integration — 16 September 2026

This file records the controller ingest performed after the R9/R10 parallel proof rounds. It is an evidence ledger, not a theorem promotion record.

## Ingest policy

All worker branches were merged by ordinary GitHub merge commits into `main`, preserving worker history. Shared dashboards/proof files were not taken from workers; they are reconciled only by the controller commit that adds this ledger and the new compact `PLAN.md` / `docs/proof-graph.yaml`.

**Important:** physical presence on `main` is not acceptance. Worker note headers retain their evidence class. No post-ingest execution of `python3 scripts/gate.py` or `--freeze` was performed in this controller pass, so no new result is promoted to `PROVED HERE` solely by this integration.

## Ingested R9 heads

- R9-01 foundations: `830acd5d6a643af72791607da3884be7700d0ece`
- R9-02 H9 contact: `7caeb57621c8b91ca1f218715f7434164f774ce9`
- R9-03 H9 boundaries: `a9400014f73d18326f96d9732910dd9bc56013e8`
- R9-04 H5 repair: `294318ab894f89f1288271b914db17f9442a6add`
- R9-05 universal H10: `189826fa435e7256af6b784ff1f96c90374197cd`
- R9-06 CI/residual: `63516462f3d2f4709fe7df5d39f492ab6faf90ab`
- R9-07 B16 source: `5244ddcb9c0a52162e24a7101feace2d8a17930b`
- R9-08 GGV connection: `f4c74f2829918484717ff5bdbb27153115fcdfab`
- R9-09 alpha1: `dc3c83c3c1823355f1e402cddd37398b6f43bdd5`
- R9 adversarial H5 audit / prompt packet: `c7b945fd03bfddca73d98d484e7b1e23756f3fe2`

## Ingested R10 heads

- R10-01 H9 global defect: `e3f063aa5e2bd2e1d4ccdb23528afaa80bef0543`
- R10-02 H9 marked image: `90a330ae1df7568696313121569086cc2184eb14`
- R10-03 radial H9 repair: `2cc0e5a0c9a15337505cf1fc390b3c65cc76212e`
- R10-04 universal H10 Rees: `2b71f3d8cb766a1bf130001fae8080a5fd8d4002`
- R10-05 global source class: `8bc1e5d294c2a5d99c8fbdee27087d495df1e282`
- R10-06 B16 m0=0 Pell/Stieltjes: `bebadc34868393c542cc01a63c429c36b0780a5a`
- R10-07 H9 full-source incidence: `996d2f389c5402b68abb9303585a8d0e78be48e0`
- R10-08 independent review of radial H9 repair: `52e9ea9875c6a9648180d2c5403f646516bbd07c`
- R10-09 universal H10 adjoint: `2ed32e2803ff509817a9f8f65576061c9e96583d`
- R10-10 B16 m0!=0: `fef8e195f845b7fab368bc5a96ff6c6e1c582c25`
- R10-11 integral marked-source complex: `832c69c44016b8dd9f7c87c61f93cd26e6827d24`

## Controller classification

### Finished / reviewed candidate

**Radial H9 boundary routing:** R10-03 repairs the genuine angular/radial interface flaw in R9-03. R10-08 independently re-proves/reviews the repaired theorem and reports PASS at the supplied H6-input scope, with a separate checker reporting 24,402 exact assertions and zero failure. Scope: all previously unentered H9 boundary sectors are routed by exact radial polynomial-center transitions to the positive-contact interface, with strict `EW` decrease. It does **not** exclude positive contacts. Promotion/freeze is still a controller gate task.

### Finished scoped constructions / negative controls

- R9-01: audited two-open-arrow assembly, conditional on universal H9/H10.
- R9 adversarial + R9-04: H5 Möbius/row normalization repair; terminal H5 A/B closure still open.
- R9-02: exact descended positive-contact non-Keller control showing contact/support/defect data alone are insufficient.
- R10-02: exact projected-image zero-stratum counterexample; incidence must precede elimination.
- R9-06: noncircular norm/adjugate finite-free descent machine, conditional on actual mixed section exclusions.
- R10-04: complete raw H10 coefficient module and simultaneous filtrations.
- R10-09: complementary H10 adjoint/dual constructions.
- R10-05: marked primitive quotient and selector pole-budget theorem; ordinary cohomology route refuted as too coarse.
- R10-11: finite additive `C[P]` universal-obstruction shortcut refuted; three-layer integral/nonlinear replacement framework.
- R9-09: bounded residual-prefix strategy for all-depth alpha1 refuted.

### Still mathematically OPEN

1. **Universal H9 positive-contact exclusion:** full constant-Jacobian/source-incidence incompatibility after the radial boundary theorem.
2. **Universal H10:** all-strata nonmembership of the actual source vector in the complete U1 marked residual image under H9.
3. **B16 actual fixed-source emptiness:** both `m0=0` and `m0!=0` sectors remain open after strong structural reductions.
4. **H5 A/B terminal repair:** row normalization fixed, full globally linked source-mode exclusion not yet re-established.
5. **Global smash theorem:** no universal marked source class/nonlinear incidence theorem yet.

## Current shortest route

    reviewed front end / H6 / translated U1
      + radial H9 boundary routing
      + positive-contact full-source exclusion
      + universal H10 source nonmembership
      -> no polynomial Keller nonautomorphism
      -> all four inverse identities.

This route is the paper architecture that `jc2-formal` must mirror exactly. Open paper arrows must remain explicit formal hypotheses until proved, reviewed, frozen and formalized.
