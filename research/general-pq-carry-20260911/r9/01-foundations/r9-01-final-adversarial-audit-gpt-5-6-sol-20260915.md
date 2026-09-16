# R9/01 final adversarial audit

Status: FINAL WORKER AUDIT / AUTHOR ASSEMBLY RESULT. No shared status is promoted by this file. H9 and H10 remain OPEN.

Frozen main SHA and merge base: `2eee20e8262c66033c8242ba76061f175d71436d`.
Worker branch: `worker/r9-01-foundations-20260915`.

## 1. Repository/evidence contract audit

- The branch was created exactly from frozen main `2eee20e8262c66033c8242ba76061f175d71436d`; the requested branch name was free.
- Main was re-read after the mathematical work and was still at the same SHA. No write was made to `main`, `max` or another worker branch.
- All GitHub reads, branch operations and writes used the GitHub connector.
- The initial checkpoint commit `1622521c0b3cb4bd616f0048c31c3b1671e1d2f3` preceded the mandatory preamble read and therefore used an honest nonstandard trailer. Commit `6d9908d3caa0bfa47eded8ae1b15ba643cb60389` records that procedural defect. History was not rewritten. Every subsequent worker commit uses exactly

  `Claude-Session: https://claude.ai/code/session_01VfzLkUZF391YGr3T9pj2VD`.

- The substitution checker was committed before execution at `f624505aee4802768dce32b038b7abd526b17cfa`, with predictions P1--P6 frozen in its source. Its result was recorded only afterward.
- Before this final record the branch compared `ahead 10, behind 0` against the frozen main, with only files under `research/general-pq-carry-20260911/r9/01-foundations/` changed.

## 2. Required source audit completed

The run read the frozen-main versions of:

- `AGENTS.md`, `PLAN.md`, `docs/target.md`, `docs/proof-graph.yaml`, `docs/registration-queue-20260915.md`;
- `packets/preamble.md`;
- `docs/jc2-assembly.md`, `docs/jc2-universal-bridge.md`, `docs/proof.md`;
- the complete R8 R2 assembly family: common-power, eigenform, starting-corner, arithmetic-contract, ramified-obstruction, small-ramified-endpoints, endpoint-ten-thirds and small-corner-theorem;
- `r8-assembly-uniform-coverage-20260916.md`;
- the H9 and H10 packet statements;
- the H6, U1 and R7 translated-bridge independent reviews;
- the full literature/provenance audits and the independent inversion-suffix review;
- the R9 H5 adversarial Mobius/cubic audit on `worker/r9-adversarial-prompts-gpt-6-astra-pro-20260915`;
- current R9 worker-branch state sufficiently to avoid overlap: R9-02 and R9-03 contain only their initial H9 packets at the time of the final check; R9-05 only its H10 working packet; R9-08 is pursuing a distinct GGV global connection/divisor route; R9-04 is the distinct H5 repair lane.

The direct arXiv re-fetch of GGV v3 attempted in this run failed with HTTP 503. Therefore no fresh primary-source verification is claimed. The load-bearing GGV imports are admitted only through the existing H6 independent review, which records its direct source-excerpt/TeX audit and exact applicability.

## 3. Adversarial mathematical gates

### Gate A — exact target quantifiers

PASS. The terminal theorem is the unrestricted plane Keller problem over `C`, with no bound on B, degrees, corner, root multiplicity or coprime ratio. The output is all four polynomial identities of `docs/target.md`, separately.

### Gate B — minimality notion

PASS. B is the well-ordered minimum of `gcd(deg P,deg Q)` among counterexamples. No degree-sum minimizer is selected or substituted. The H6 review confirms this is the hypothesis consumed by GGV Proposition 4.7.

### Gate C — preparation and same witness

PASS. The prepared standard pair is obtained by tracked invertible operations. Polynomial automorphy/nonautomorphy transports both ways via `F'=T o F o U` and inverse `G=U o G' o T`. The actual Newton corner is frozen only after preparation.

### Gate D — starting corner / top vertex distinction

PASS. `A0=T` is never used. The known off-top control remains admissible. The assembly requires one actual starting corner of the prepared pair, not equality with its rectangle top vertex.

### Gate E — common-power proof

PASS after one recorded repair. The first draft said only that the starting weight was positive. The hostile read-back caught that this did not state the exact leading-bracket inequality. Commit `4f248af00f4742fcffeb7a094d6383a0acd4adf8` repairs the proof:

`W=rho*r0-h*s0 >= rho`, hence `(m+n)W-(rho-h)>0`;

therefore the positive-weight leading bracket `J(A,B)` vanishes. Euler then makes `B^m/A^n` a weight-zero rational function in `x`, hence a scalar; UFD valuations and coprimality give `A=a_m R^m`, `B=a_n R^n`. Repeated roots and coefficient-zero strata are not removed.

### Gate F — eigenform and deeper successor claims

PASS by elimination from the dependency chain, not by promotion. The full R8 R2 family was read. Those notes are AUTHOR PROOF pending review and give substantial self-contained replacements, but the universal H9/H10 assembly does not consume their eigenform numerics, ramified small-corner exclusions or deeper successor chains. Their own boundary confirms GGV 4.7/5.21 remains a front-end input. The only successor fact consumed here is the reviewed strict upper successor of the prepared pair, used to force the translated pure highest-y row.

### Gate G — exact H6 source atlas

PASS at independently reviewed scope. The exponent map

`(i,j) -> (i,(rho-1)i-hj)`

is injective with the exact congruence/rectangle inverse, and the raw Jacobian multiplier is

`-h*w^(rho-h-2)`.

No deck-invariance surrogate is substituted for source polynomiality.

### Gate H — translated same-pair endpoint

PASS at independently reviewed R7 scope. The fixed source substitution

`P_r(1+u*t^rho,t^(-h))`

uses the same global prepared pair. The strict successor forces the constant nonzero polar coefficient; the triangular binomial inverse reconstructs every source coefficient and prescribed zero. The Jacobian multiplier is

`-h*t^(rho-h-1)`.

The K1/K2 controls invalidate the old original-chart endpoint prescription but do not invalidate this translated endpoint.

### Gate I — complete U1 normal form

PASS at independently reviewed sections 2,3,5. Every lower fractional mode, kernel constant, rank/zero stratum and the full residual/moment window is retained. A finite prefix, generic-rank system or H5/d4 dictionary is not substituted.

### Gate J — exact H9 statement

PASS as a frozen OPEN hypothesis, not as a proved theorem. The R9 statement matches `docs/jc2-assembly.md`: every point of every complete translated marked `U_tr(c;m,n)` satisfies the universal adapted-collapse alternative, with complete-pair transformations preserving endpoint and inverse-source marks. Reviewed source-face/contact consequences and F-only detecting tests are explicitly insufficient.

### Gate K — exact H10 statement

PASS as a frozen OPEN hypothesis, not as a proved theorem. Under H9, no complete marked residual system with `kappa!=0` exists, uniformly over all corners and coprime `(m,n)`, retaining all middle rows, both endpoint reconstructions and whole-G membership. No fixed H5/B16 exclusion is substituted.

### Gate L — composition

PASS as AUTHOR PROOF. Starting from a hypothetical counterexample, the chain

`B-minimal prepared witness -> actual starting corner -> exact H6 atlas -> translated R7 endpoint -> complete U1 system -> H9 -> H10`

keeps the same prepared pair and yields a contradiction. Thus H9+H10 imply there are no polynomial Keller nonautomorphisms.

### Gate M — all four inverse identities

PASS. For an arbitrary Keller pair, absence of counterexamples makes its pullback

`Phi:C[r,s] -> C[x,y]`, `r |-> P`, `s |-> Q`

a polynomial-ring isomorphism. With `Psi=Phi^(-1)`, `g1=Psi(x)`, `g2=Psi(y)`, the two compositions give separately

`g1(P,Q)=x`, `g2(P,Q)=y`, `P(g1,g2)=r`, `Q(g1,g2)=s`.

The independently reviewed `docs/proof.md` Theorem 2 gives a redundant suffix check once `mu=1` is derived from automorphy. `mu=1` is not a third research premise.

### Gate N — finite checker evidence

PASS at its stated finite scope. The preregistered exact checker passed all 420 checks in approximately 0.055 s, covering h=1,2,3 source-exponent fixtures including negative Laurent rows, both Jacobian multipliers, binomial matrix inverses through degree 9, full coefficient recovery including inserted zero strata, strict-successor top-row purity and both affine inverse compositions. No universal theorem is inferred from those finite tests.

### Gate O — latest triage hazards

PASS by nondependence. The assembly does not use the lost Sol norm-support checker, the nonexistent half-band replacement note, any of the nine unreviewed PROVED-labelled nodes, or the H5 Mobius/Omega formulas challenged by the R9 adversarial audit.

## 4. Minimal research frontier after the audit

At this scoped assembly level there are exactly two unresolved mathematical arrows:

1. **H9:** universal same-pair adapted collapse on every complete translated marked atlas point;
2. **H10:** universal emptiness of the complete marked residual system under H9 for `kappa!=0`.

Everything before H9 is either elementary/proved in R9/01 or consumed at an independently reviewed/QUOTED-CHECKED scope. Everything after H10 is elementary ring-theoretic inversion with a separately reviewed suffix available.

This statement does **not** say H9 or H10 are close, does not convert scoped H9/H10 subresults into their universal versions, and does not claim JC2 itself has been proved.

## 5. Delivered files

The lane now contains:

- initial OPEN working packet and provenance correction;
- front-end B-minimal/common-power author proof, including the repaired face-weight argument;
- exact same-pair H6/R7/U1 coverage lemma;
- preregistered exact substitution checker and post-run result record;
- two-open-arrow JC2 assembly with all four identities;
- minimal dependency ledger;
- controller-facing proposed registration/review protocol;
- this final adversarial audit.

No shared dashboard, gate or existing main proof was edited.

## Mission verdict

**SUCCESS at the assigned foundations/coverage/assembly scope.** The requested deliverable is an audited theorem that the exact universal H9 and H10 conclusions imply the original JC2 target, while exposing every other required foundation and preserving the same marked pair. That conditional theorem has been supplied. It is not a claim that H9, H10 or JC2 are solved.

## PERSISTENCE DECISION

**FOLLOW THROUGH to independent review/integration.** Reason: no hidden third research hypothesis survived the final hostile audit; the only remaining mathematical research inputs are intentionally H9 and H10, which belong to the parallel lanes. The next executable action for this result is an independent referee using `r9-01-proposed-registration-and-review-gpt-5-6-sol-20260915.md`; this worker must not self-promote it.
