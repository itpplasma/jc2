# Independent review — R6 depth source-adapter audit

## Verdict

**PASS WITH SCOPE** for the source-admission audit and its stated separation from the depth consumer. The first unsupported source transfer is the attempted extension of the reviewed `I=1` producer to actual depth-`g>=2` sources outside its same-source hypotheses: notably `I>=2` (including special-infinity cases) and reducible complete support. The candidate does not make that transfer. The finite-normalizer projection does not repair it. Even when the `I=1` producer admits a source to SP1/SP3, the depth consumer remains open.

## Frozen provenance

- `result.md` SHA-256 matches `freeze.json`: `cf6e68652ae148e62b6b8fb239a673a4226269f2a1079da2b2bf535c5824ef56`.
- `candidate.patch` SHA-256 matches: `a766f93ee9ae60b8d3b50c24f9bbefa86a2c307a36909df963d13c6df91490bb`.
- All frozen input digests reproduce from their indicated source except for a narrow source-label mismatch on `docs/proof-graph.yaml`: the digest recorded in `freeze.json` (`549bc260...`) exactly matches `git show 6c4dfbdf:docs/proof-graph.yaml`, while `freeze.json` labels that input `worktree`. It does not match the stated base `1c36e604...`. The corrected freeze now pins the matching committed graph bytes directly. The repository was already at a later HEAD when reviewed; I did not alter shared state.

## Mathematical audit

1. The producer cited at the frozen archive proves its conclusion on one actual source with `mu>1`, complete reduced nonproper divisor irreducible, finite normalization `A1`, and intrinsic `I=1`. The independently reviewed composition extends that producer across infinity types, but explicitly leaves `I>=2` and reducible support uncovered. Its source-counting identities include `e=Σa_j f_j`, `c=Σf_j`, `J=e-c`, and `mu-1=e+I J-L`; the reviewed `I=2` ledger allows `c=2`, so the `I=1` squeeze cannot be transferred by merely changing the value of `I`. That control is not a realized global cover or Keller source and is properly used only to refute that numerical forcing step.
2. The depth proof assumes the literal SP1/SP3 marked-cap contract on the same carrier. Nothing in its conditional topology identifies end depth `g` with intrinsic excess `I`. Thus a source with `g>=2` can use the reviewed producer if it independently satisfies its full `I=1` bundle; the converse implication, and coverage of other `I` or support types, is absent.
3. The reviewed full-normalization projection gives a same-source map to `P1`, source-coordinate pole orders, and pure curve complement support. It does not establish smoothness of the normalizer, a unique omitted prime, `A1` geometry of that prime, or target residue/ramification data. The candidate correctly distinguishes source pole orders from target `f,e`; no SP1/SP3 transfer follows.
4. The two-output R4 ledger records two actual missing primes, with `(e,f)=(3,2)` and `(2,1)`. It is explicitly a different conditional carrier and supplies no R6 depth marking. It cannot be imported as an SP1/SP3 adapter for an R6 source. The end-only orbit control likewise has no actual-source realization and is used only to block an end-only residue-one inference.
5. The candidate identifies the independent consumer gap: the first unchecked recursive subtree inequality occurs at `g=2`, and the `B_g!=0` branch is unchecked. Consequently SP1/SP3 admission alone would not prove the R6-depth conclusion. Row8c's central-fibre gate is also correctly kept separate.

## Scope of pass

The audit supports exactly this conclusion: reviewed SP1/SP3 admission is available for an R6-depth source **if that same source** has the producer's complete irreducible `A1`-normalized `I=1` package; finite-normalizer projection alone does not supply SP1/SP3; uncovered `I>=2` or reducible cases remain open; and the all-depth consumer remains open after admission. No exclusion or graph/queue status change follows.
