# Independent review: M9 actual-prime admission

24 September 2026. **INDEPENDENT-PASS-WITH-SCOPE**, with the scope and wording
qualification below. Reviewed the frozen candidate at base
`1438fad0608a57f81dfb561c9d7a735971924fc7`.

## Freeze and inputs

Recomputed the manifest values. The candidate SHA-256 is
`055fda7045ceb8ecdc3d8f77074bb24c4924c6c2b6f4603c8374e8b979973e53`; the
candidate patch SHA-256 is
`596b213a6bb362a37d018ebfd6bfbbd580823ffea51d21c3baafa220ac98a22d`.
Both match `freeze.json`. Every listed input digest also matches, including
the archived source-interface file recovered at its pinned commit. The frozen
base commit resolves exactly. No candidate or dependency mismatch was found.

## Exact claim and first gap

The valid claim is an evidence-boundary statement: the reviewed current M9
source and curve controls do not establish that the two equation-level
 degree-three slots are distinct actual normalizer primes with the marked
incidences, and do not establish a source-valid `mu < 24` bound. This is not
an actual-source countermodel, a theorem that the admission implication is
false under all Keller-source hypotheses, or an M9 exclusion.

The first unsupported bridge is exactly

\[
\text{two degree-three curve slots}
\;\Longrightarrow\;
\text{two distinct actual }B\text{ primes carrying the marked incidences}.
\]

The frozen curve ledger assigns abstract rational maps and local divisor
profiles. Neither matching degree nor matching branch/root data identifies
their domains with normalizations of actual primes in the finite normalizer.
The actual-prime restriction identity has unknown `delta_B`, root fibers,
and terms from every retained-source, missing, and exceptional component.
Consequently it cannot be used to assert those incidences. Even if admission
were supplied, the reviewed conditional cost is `mu >= 24`; no cited input
provides the separate upper bound `mu < 24` needed for contradiction.

## Proof validity

The identities stated in the candidate are consistent with the frozen
source results and retain the material terms:

- For each actual `B` and root, restriction of the complete zero divisor gives
  `e_b m_i(alpha) = sum_D c_{i,D} I_b(C_B,D)`, with the sum over all
  components. Summing over the fibers of the actual finite map gives
  `delta_B d_i`; the full RH sum is `2 delta_B - 2`, including finite
  nonroot values and points over infinity. These are identities for actual
  `B`, not for abstract slots.
- The pointwise full-J formula retains the selected-branch polar order and
  the complete boundary/residual terms. At an actual simple-root incidence
  with `M_i`, the reviewed SNC argument has `rho=2`, `k=0`, `beta>=0`,
  `e=3-beta<=3`, while the complete contact has `e=3 I(C_B,M_i)+T`,
  `I=1`, `T>=0`; hence `e=3`, `beta=T=0`. This implication is correctly
  conditional on the incidence premise.
- The source-tree result excludes the two marked incidences on one `B`, but
  explicitly permits different `B`s. The conditional source-boundary adapter
  then gives `epsilon_B>=4` for each marked actual prime and, if two distinct
  degree-three slots are so realized, `mu=sum epsilon_B delta_B>=24`.
  It does not give an upper bound. No residue ramification index is confused
  with the generic normalizer index.

The candidate's `d_0=d_1=4`, multiplicities `(2,1,1)` and `(1,1,1,1)`,
disjointness of the root sets, and retention of all seven finite roots match
the frozen target frame. Its distinction between the known order-three
coefficients on `M_i` and the uncomputed complete pullback terms is correct.
I found no invalid divisor, RH, root-multiplicity, or dependency step in the
stated scoped conclusion.

One wording limit: “no-go” is sound only as “no-go for the current inference
from these frozen inputs” or “evidence-boundary no-go.” The packet does not
prove a formal non-implication from a model of all actual Keller-source
hypotheses, because no such source-compatible countermodel is constructed
and a future source theorem could force admission. The candidate states this
limit repeatedly; keep it attached wherever the result is summarized.

## Source applicability

The source claims are explicitly conditional on the reviewed row-8c carrier,
its actual finite normalizer, same-source completion, actual `M_0,M_1`, and
actual `Gamma_3`. The actual-prime RH/divisor identities apply to any actual
missing prime over `Gamma_3` under those hypotheses. The equation-level
split controls do not thereby become actual primes. The paired-incidence
graph obstruction applies only to one prime carrying both marks; the
cross-prime lower bound applies only if the two marked actual primes exist.
This transfer boundary is maintained in the candidate.

## Novelty and strategic value

The principal mathematical ingredients are already present in the paired
incidence no-go (`m9-source-incidence`) and the conditional cross-prime cost
adapter (`m9-split-primes-source-adapter`), as well as the reviewed complete
restriction/RH identity. This packet does not add a new source obstruction,
construct a countermodel, or advance the `mu<24` route. Its useful addition is
a compact, frozen synthesis that puts the exact slot-to-prime gap and the
separate upper-bound gap in one reviewable statement and explicitly keeps the
all-component accounting visible. That is useful for preventing an invalid
promotion of the curve control, but its strategic value is bookkeeping and
handoff clarity rather than a new theorem or queue-closing result.

**Disposition:** accept as an independent scoped audit of the evidence
boundary. Preserve `AUTHOR-PROOF` for the candidate itself unless the
controller elects to record this review status; this review does not promote
any graph node or settle actual M9 admission.
