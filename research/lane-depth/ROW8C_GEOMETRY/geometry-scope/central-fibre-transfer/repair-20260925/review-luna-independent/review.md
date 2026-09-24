# Independent Luna proof audit: central-fibre scope repair

VERDICT: PASS

REVIEWED SCOPE:
The repaired central-fibre comparison, specifically (i) the distinction between the irreducible global budget and the pinned sole-active reducible budget, and (ii) the conditional use of the missing-prime cap calculation and the distinct-image split-chart data. This review does not audit the whole split-chart proof or establish a source-coverage theorem.

## Freeze and source verification

The candidate SHA-256 is `8ce7766e9514376c43bf156814326103f04b541971bb6e45c2c520e5fb7190ef`; the patch SHA-256 is `26e6b3ee49adbde12a325e178facd80652d424c80d674451bfc5c7d651a225d1`. Both match the task freeze. All five entries in the repair freeze match their declared content hashes. The historical crosswalk matches at archived ref `c63b7036a0d3ce3ff2b20e36649fd5b22a43c7d7`. The three entries labelled “workspace at frozen base commit” are not present in that commit, but their current workspace bytes match the pinned hashes; the repair freeze therefore content-pins those inputs, while the base commit alone does not reproduce them. The prior packet freeze in turn lists the split-chart and retained-prime evidence cited by the comparison.

## Audit

The repaired scope distinction is valid. In the irreducible one-component budget, the stated summands are divisible by the single orbit length `o` and sum to `1`, so `o=1` follows there.

For the *pinned* sole-active packet, the exact formula is

`mu - 1 = e + u_C + sum_y Delta_y`.

Using its stated divisibilities `o | mu`, `o | e_j` (hence `o | e`), and `o | Delta_y`, reduction modulo `o` gives `o | 1+u_C`. It does not give `o | 1` in general. The repair preserves this conclusion and lists Theorem O(a)–(d) as sufficient additional conditions for `o=1` under that packet’s hypotheses. It does not infer those conditions from sole-active status or assert that the active-piece fibre is central in the full complement group of reducible support.

The per-cap calculation is correctly kept conditional on admission of the *same actual missing prime* to the stated cap adapter. With `(r,s,e_j)=(2,3,3)`, the displayed formula gives `k_j=3b_j+4`, hence `gcd(3,k_j)=1` and `o_j=3`. This does not identify the target contact `m=7/9` with `k_j`, nor does it assert that the global centrality hypotheses hold for the multi-active carrier.

The packet also preserves the retained/missing distinction: the `B_i` marks are stated to be retained primes, while `M_i` are the actual missing primes to which the conditional cap calculation could apply. No source-coverage implication is claimed; the displayed coverage schema is explicitly a future obligation, and the text says it is unproved. Thus the repair does not smuggle source coverage or a relabelling of retained primes into the cap argument.

A wording limit: Theorem O(a)–(d) are sufficient gates established by the cited pinned packet, not a classification of every possible way to prove `o=1`. The disposition’s later qualification “or another source-specific input” correctly preserves this. Read “available only under Theorem O(a)–(d)” as describing the present cited proof route, not as a mathematical necessity; revising that phrase to “this packet establishes it under” would make the scope unambiguous. This does not create a load-bearing gap in the repaired claims.

FIRST BAD BRIDGE: none in the reviewed repaired scope. The broader extension of `o=1` to all sole-active reducible sources remains expressly unproved.

EVIDENCE:
The budget congruence above; the conditional same-prime arithmetic; and the explicit preservation of actual missing versus retained prime labels and of the unproved source-coverage obligation.

REPLACEMENT ARGUMENT: none required.

CONDITIONAL SUFFIX THAT SURVIVES:
The irreducible `o=1` gate; the pinned reducible conclusion `o | 1+u_C`, with `o=1` under any applicable Theorem O condition; and the conditional cap value `o_j=3` for either same marked missing prime if the cap adapter applies. The remaining comparison and source-coverage question stays open.

UNNECESSARY DEPENDENCIES:
The retained-prime residue-map discussion is unnecessary for the irreducible/reducible budget comparison and cap arithmetic; it is needed only to support the separate statement distinguishing the `B_i` marks from `M_i`.

NON-CLAIMS:
No general sole-active reducible `o=1` theorem; no automatic application of Theorem O beyond its pinned packet hypotheses; no admission of arbitrary actual primes to the cap chart; no identification of retained `B_i` with missing `M_i`; no source-coverage dichotomy, `m=7/9` exclusion, or row-8c/R6/R7/JC2 closure.

REOPENING CONDITION:
For a broader sole-active `o=1` statement, provide a source-specific proof of a Theorem O condition or another argument eliminating the `u_C` term, with the hypotheses checked for the source at issue. For transfer to the split-chart carrier, prove the stated source-level coverage implication in one unchanged source and target frame, preserving complete support and all actual prime markings.
