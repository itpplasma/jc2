# Independent Luna proof audit: central-fibre transfer

VERDICT: FAIL WITH SCOPE

REVIEWED SCOPE:
The frozen comparison between the historical central-fibre gate, the conditional missing-prime cap formula, the distinct-image `m=7/9` split-chart carrier, and the retained `B_i` marks. This review audits scope and transfer, not an exclusion of any source class.

## Freeze verification

The base is `286aa91d74e69f8725c4f5f8ad7f40e85d690210`. The candidate result hash is `127b643548fcb2a8f035ceb2c53f6ced0d2e7146e5dc5ff063d3f8c5f3061f4c`; the reconstructed add-file patch hash is `828cb69d0631d3e1bd8bde830dd0d2ad4bde48133064f2fc1676f46786fd1fbc`. Both match `freeze.json`. All 17 pinned input blobs match their declared hashes, including the historical coverage refresh at `c63b7036a0d3ce3ff2b20e36649fd5b22a43c7d7`.

## First bad bridge

The candidate says the recorded budget has every term divisible by `o`, hence `o=1`, “in the irreducible/sole-active setting.” That is valid for the single-component irreducible budget, but it overstates the sole-active reducible case. The later caveats about a multi-active JSJ carrier do not repair this earlier claim: a sole-active representation can factor through the complement of its active component while inactive missing primes still contribute to the source Euler budget.

The sole-active packet named by the pinned coverage refresh, `research/coord-20260922/w9r2-r7-sole-active-stein-trace/proof.md` (blob SHA-256 `164c1a898584c9b3c1017a6b04f30fa6130ba7e05f9d528f4b396d8c12befe8b` at the assigned base), states the exact residual formula
`mu-1 = e + u_C + sum_y Delta_y`.
There the active-fibre image is central in the factored transitive image group, giving one global orbit length `o`; the divisibilities are `o | mu`, `o | e_j`, and `o | Delta_y`. The budget therefore gives only `o | 1+u_C`, not `o | 1`. That packet recovers `o=1` in the irreducible case `u_C=0` and proves it for sole-active subcases only under additional conditions (its Theorem O (a)–(d)). It explicitly leaves the general sole-active case open. Also, centrality in the factored image group does not imply that the full complement group of a reducible support has a central Seifert fibre.

FIRST BAD BRIDGE: Extending the irreducible divisibility `o | 1` to all sole-active reducible sources. The candidate’s later statement that row 8c is a necessary gate for sole-active R7 is sound; the broad derivation of that gate from the source budget is not.

## Valid conditional suffix

- **Irreducible global gate:** With one central fibre for the full monodromy action and the irreducible source budget, the common orbit length `o` divides every summand and hence `1`; so `o=1` at that scope.
- **Sole-active reducible scope:** Retain centrality/order `o` in the factored action and the consequence `o | 1+u_C`; infer `o=1` only in an explicitly proved Theorem O case. Sole-active status alone is not enough.
- **Conditional cap formula:** For an admitted actual missing prime with lattice `Lambda=<e_j m, ell+k_j m>` and section fibre `h=ell+beta_j m`, the order is `o_j=e_j/gcd(e_j,k_j-beta_j)`. In section `beta_j=0`, `o_j=1` iff `e_j | k_j`. This remains conditional on the smooth one-ended residue-one coprime cap adapter.
- **Split-chart substitution:** The reviewed common chart supplies actual missing primes `M_0,M_1` with pole orders `(r,s)=(2,3)` and index `e_j=3`. If the same-prime cap adapter applies, `k_j=3b_j+4`, so `gcd(3,k_j)=1` and `o_j=3`. The target contact `m=7` or `9` is not the cap exponent. This conditional arithmetic does not establish general row-8c admission or exclusion.
- **Retained marks:** In the m=9 residual, marked points over `Gamma_3` lie on retained `B_i` with generic points in `X`; pointwise residue-map index `e_{b_i}(q_{B_i})=3` differs from generic coefficient `epsilon_{B_i}=1`. The marked target points are distinct, but `B_0=B_1` is allowed. The missing-boundary tree proof does not transfer to these retained primes.

The candidate is right that no automatic transfer or source-coverage dichotomy follows. The frozen records do not prove that each remaining R6-depth or sole-active R7 source is discharged directly or enters the full `G_{7/9}` carrier; nor do they provide a complete exclusion of that carrier. The m=9 source-divisor bridge and m=7 residual remain open.

REPLACEMENT ARGUMENT:
Narrow the unconditional global `o=1` statement to the irreducible one-component budget. For a sole-active reducible support, use the exact `F_red` conclusion `o | 1+u_C` and require a separately established Theorem O condition before concluding `o=1`. This repairs the scope wording; it does not establish the broad sole-active claim.

CONDITIONAL SUFFIX THAT SURVIVES:
The irreducible central-fibre gate; the sole-active `o | 1+u_C` divisibility; the conditional cap formula and `o_j=3` split-chart calculation; the reviewed `m in {7,9}` contact restriction; and the retained-prime `B_i` distinction with `B_0=B_1` unresolved.

UNNECESSARY DEPENDENCIES:
The m=9 retained-prime RH material is needed only for the `B_i` distinction, not for the cap arithmetic. No downstream contact consumer is needed for the local incompatibility `o=1` versus `o_j=3` under the same-prime cap hypotheses.

NON-CLAIMS:
No arbitrary-source admission to the split chart; no full m=7/9 exclusion; no proof that every residual source satisfies the gate or enters this carrier; no source counterexample; no row-8c, R6, R7, or JC2 conclusion.

REOPENING CONDITION:
To claim `o=1` across sole-active reducible support, prove a missing Theorem O condition or another source-specific input that removes the `u_C` term. For a geometry transfer, prove for every residual source either a direct discharge or the full `G_{7/9}` hypotheses in one unchanged source and target frame, preserving complete active support, actual missing and retained prime identities, residue maps, and infinity terms; then provide a complete exclusion of that carrier. Alternatively, prove or bypass the historical gate at the exact R6-depth or sole-active R7 consumer scope.
