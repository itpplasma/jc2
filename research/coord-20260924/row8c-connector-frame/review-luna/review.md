# Independent proof audit: row-8c connector frame boundary

Date: 2026-09-24.

## VERDICT: PASS

### REVIEWED SCOPE

The route-level consumer claim in the frozen result only: (a) a family of
selected based generic-fibre meridians that itself generates a transitive
action cannot meet the reviewed fixed-core affordability inequality; and
(b) if a nontransitive local subgroup is augmented by connector loops, the
fixed-core conclusion controls the local subgroup alone unless the added
loops' action on its common fixed set is separately accounted for. This does
not exclude the split carrier, row 8c, or JC2.

### Frozen-input verification

- Base commit: `67437d63ddfd2cb5b5b9182b9365fee6d95db0a8`.
- Observed current `HEAD`: `eda429d19935a4e1aae6192c3c98057ce0e1236f`.
- Candidate SHA-256: `f976de35b473b77d77813db63590fecd8747df9ac8a6006ab4bea9adc6d63a6a`.
- Patch SHA-256: `1333dfeb88b4ab3415357dc530f0416456e88c29c84184dcaeb89fa23249d1da`.
- Source-manifest SHA-256: `11a477d524bff66b4c7c39fb1b1728ed50e1a017c3f5ff62a86a78a541788ce5`.

All three candidate/patch/manifest hashes match `freeze.json`. Every frozen
uncommitted input in `source-manifest.json` matches its listed SHA-256. The
five tracked-context hashes match the named files read from the pinned base.
Their current worktree versions differ, so this review uses the exact pinned
base versions for that context; the relevant result, proof, review, and
adapter inputs are separately content-pinned. The G18 subset and full-fibre
results and their independent reviews match their frozen hashes. I did not
modify the candidate or authoritative files.

### FIRST BAD BRIDGE: none

### EVIDENCE

The fixed-core theorem says that for actual based local groups `K_y` and
source-point sets `A_y` transported by the same paths, if the local groups
generate transitively and

```text
sum_i (c_i-1) w_i <= sum_(y notin T0) Delta_y,
```

then the common pointwise fixed set has size at least `1+u`, contradicting
transitivity for `mu>1`. Its inputs include the same-normalizer identity
`sum_i w_i + Delta = mu-1-u`, nonnegative branch defects, and pointwise
fixing of each transported `A_y` by its matching `K_y`. The candidate uses
this as a reviewed conditional consumer, not as a new theorem.

For an arbitrary selected subset `S`, the transposition length
`ind(gamma)=mu-#cycles(gamma)` gives a transposition graph whose connected
components are exactly the `S`-orbits. Thus
`sum_S ind(rho(gamma)) >= mu-b(S)`. Since each selected meridian on `B_i`
has support `w_i` and `support=ind+kappa`,

```text
sum_i c_i w_i >= mu-b(S)+K_S.
```

Subtracting the full component sum, including terms with `c_i=0`, and using
the same-normalizer identity gives exactly

```text
sum_i (c_i-1)w_i >= u+Delta+K_S-(b(S)-1).
```

Combining this with affordability gives the necessary condition
`b(S)-1 >= u+K_S`. In particular, for `b(S)=1`, it fails: a transitive
family on `mu>1` cannot consist of one permutation, because each individual
support is at most `mu-1` by the identity and budget; hence a transitive
family has at least two nonidentity elements, and `K_S>=2`. The full-family
split-prime bounds are not incorrectly applied to arbitrary subsets. The
empty-family convention `b(S)=mu`, `K_S=0` also satisfies the displayed
identity and is explicitly excluded as a local-core generating family.

The path/loop distinction is correct. Choosing a connector path changes the
based representative of a local meridian by conjugation; it does not add
that connector as an independent generator. If the final selected local
groups (equivalently here, their based generic-fibre meridians) are
transitive, the subset cost proof applies regardless of those conjugations,
since support and cycle count are conjugacy-invariant and the graph argument
uses the final actual permutations. If instead `H=<H0,rho(c_j)>` adds loops,
the fixed-core theorem yields a set `A_*` fixed pointwise by `H0`, not by
`H`. If every added loop also fixes `A_*`, transitivity fails. If `H` is
transitive, each point of `A_*` must be moved by some added loop, giving
`sum_j |support(rho(c_j)) intersect A_*| >= |A_*| >= 1+u`. Also, joining
the `b` orbits of `H0` requires at least `b-1` transpositions across those
orbit blocks, so `sum_j ind(rho(c_j))>=b-1`. These are necessary costs, not
costs charged by (FC), and the candidate does not purport otherwise.

The factorwise correction test has the stated left-action convention:
`rho(a b^epsilon a^-1)` fixes `A` when `rho(b)` fixes
`rho(a)^-1(A)` pointwise. Normal generation, linking, or a connector path by
itself does not supply that certificate. The reviewed G18 full-fibre proof
retains vertical lassos in the full complement presentation and only
evaluates their images as trivial after applying the actual source action;
the candidate does not mistake this for a path-to-generator implication.

### Task-spec ambiguity

“Connector frame” can mean either paths used to choose based local groups or
loops adjoined to the generated subgroup. Those have different conclusions.
The packet explicitly separates the two, so the ambiguity does not create an
unsupported inference. It also distinguishes the mathematical consumer
limitation from the present absence of a source-marked connector certificate:
it asserts no actual-source countermodel or source exclusion.

### REPLACEMENT ARGUMENT: none

### CONDITIONAL SUFFIX THAT SURVIVES

The arbitrary-orbit inequality and the connector-loop necessary movement
bounds are valid as stated. They establish the precise limitation of the
reviewed fixed-core consumer while leaving open a nontransitive selected
family augmented by source-derived loops under a stronger consumer that
charges their action.

### UNNECESSARY DEPENDENCIES

The actual split adapter, nodal transport theorem, and abstract correction
controls are not needed for inequalities (1)--(3). They support only the
packet's summary of what the present carrier records and does not record.
No full-premise source countermodel or row-8c exclusion follows from them.

### NON-CLAIMS

No equality of transported clusters at distinct fibre punctures is assumed.
No arbitrary connector loop is shown to fix or move a specific cluster.
No source-compatible countermodel, row-8c closure, Q54 identification, or
JC2 conclusion is claimed.

### REOPENING CONDITION

Reopen the route when one actual source-marked connector system specifies
the local groups, matching transported sets, each connector's role as path
or added loop, its action/factorwise certificates on the relevant common
set, and the orbit-joining cost; alternatively provide a consumer that
charges the added-loop movement and proves the needed fixed-set conclusion.
