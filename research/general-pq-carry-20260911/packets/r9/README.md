# Round 9: adversarial recheck and standalone parallel prompts

Research snapshot: itpplasma/jc2 main 2eee20e8262c66033c8242ba76061f175d71436d, 15 September 2026. Delivery branch: worker/r9-adversarial-prompts-gpt-6-astra-pro-20260915. Every future worker must branch from freshly fetched main rather than assuming this snapshot is current.

This is a targeted adversarial recheck and proof-programme design, not independent certification of all merged notes. No H5, B16 or JC2 theorem is promoted. The strategies contain explicit unproved obligations; no claim of guaranteed success is made.

## Concrete H5 normalization correction

The exact reversed row is (1+x)^(v+D) B(x/(1+x)). At spectral deficit three the primary cubic contribution becomes

    r4 binom(varrho,3) (1+x)(A1 x+B1)^3

once the common x^(2E) is removed. It therefore contributes r4 binom(varrho,3) A1^3 to the recovered x^4 coefficient. The current corrected H5 Omega calculation omits this factor.

The full audit and exact checker, in research/general-pq-carry-20260911/, are:

    r9-h5-mobius-cubic-audit-gpt-6-astra-pro-20260915.md
    check_r9_h5_mobius_audit.py

The checker passed 35 exact tests locally. If the inherited finite-side and mode-exhaustiveness arguments hold, the repaired discrepancy would be -kappa/9. This may preserve the desired contradiction, but it does not certify those inherited arguments. The complete H5 proof needs re-audit.

## Other repairs to the strategy

1. The latest main triage records 152 unregistered notes, a lost Sol norm-support checker, a nonexistent half-band replacement reference, and nine PROVED-labelled nodes without recorded independent review.
2. Adjugate/norm identities do not establish mixed-fibre exclusion. The homogeneous ideal (x^2-y^2,x^3-y^3) excludes both nonzero axes but retains the diagonal. Higher coordinates must remain alive in the finite algebra.
3. An injective substitution need not preserve the selected leading term in a chosen filtration. H9 needs proved strictness or the exact marked jet image, not an assumed pullback inequality.
4. F^q is generally algebraic in the spectral parameter. A residue route needs the actual normalized root cover and all poles; ordinary trace can annihilate a nontrivial source character. Earlier nonlinear compatibility equations must also be retained.
5. The proposed actual B16 source slice is weaker than all-d CI or full residual rigidity. Its applicability needs independent verification, after which its two fixed invariant fibres deserve a direct lane.
6. Refuting an auxiliary conjecture ends that route, not the original mission. The replacement must prove the same downstream consequence. A relaxed local/ODE example is not a genuine plane Keller counterexample.

## Ten parallel lanes

01-foundations: faithful all-corner coverage, provenance and assembly.
02-h9-contact: positive-defect actual contacts and global marked pullback.
03-h9-boundaries: low slopes, nonpositive defect and nonprimitive covers.
04-h5-repair: full normalization repair and complete H5 A/B/C exclusion.
05-h10-universal: all-strata universal two-end source obstruction.
06-ci-residual: finite-free CI descent with weaker residual/source fallbacks.
07-b16-source: minimal actual-source B16 exclusion.
08-ggv-connection: complete mixed GGV equation and arbitrary pole mass.
09-alpha1: all-depth completion or fully proved atlas subsumption.
10-formal: faithful Lean infrastructure and final producer integration.

Lanes 1-9 work only on their own worker branches of itpplasma/jc2. Lane 10 works on its own branch of itpplasma/jc2-formal and reads the research repository. No main/max/other-worker writes.

## Files and reproduction

Each numbered *.strategy.txt has the exact repository, worker branch and full lane strategy. worker-contract.txt supplies the connector-only persistence and evidence rules. Run build_standalone.py locally to generate ten independently copy-pasteable Markdown files, all-prompts.md, and SHA256.json. EVERY generated prompt contains the full contract; no separate preamble needs to be pasted.

Each worker must remotely checkpoint every substantive result immediately. After each turn it chooses FOLLOW THROUGH, PIVOT TO A FALLBACK or INVENT A NEW PATH. Giving up is forbidden; fabrication and unsupported claims of terminal success are equally forbidden. Actual tool/context interruption requires a durable honest OPEN resume record, not a fictional asynchronous continuation.

Standard toolkit references only, not JC2 proofs: Stacks Project tags 0BD2 (norms), 07Z6 (Fitting ideals), 0120 (filtrations); John Tate, Residues of differentials on curves, Ann. Sci. ENS (1968), 1(1), 149-159, DOI 10.24033/asens.1162.
