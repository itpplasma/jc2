# Independent review: R4 v-profile Hurwitz certificates

**Verdict: SCOPED PASS.** The exact finite construction and its 28-partition certificate check out. The result proves that none of the five permitted v-fibre profiles, even after specifying any compatible pole partition, is excluded by this single-fibre Hurwitz test. It proves no realization by a Keller source and gives no R4/R6/R7 or JC2 exclusion.

## Freeze and verification

The reviewed author packet is frozen at base `8d79d4c75b1371c08145689836c485408e20c8ab`. Its input, result, witness, verifier, and candidate-patch hashes match the author freeze. The independent review packet is based on current `main` at `090818e17faa6a71db94a3fa9403131b118d1e4e`; pre-existing staged files elsewhere in the checkout were preserved.

I ran:

```text
python3 research/jobs/COVERING_GLOBAL/r4-carrier-inertia/v-profile-hurwitz-exclusion/astra-xhigh-20260926T013522Z/verify.py
```

It returned exit code 0 and:

```text
PASS: 28 exact S_11 tuples; profile counts {0: 2, 1: 5, 2: 10, 3: 10, 4: 1}
PASS: uniform five-genus construction against its displayed products
PASS: complete pole partitions; positive, disconnected, product, inertia and pole controls
```

## Independent reconstruction

The reviewed two-output ledger gives `2g_v+k_v=9`; since `g_v>=0` and `k_v>=1`, its five possibilities are `(g,k)=(0,9),(1,7),(2,5),(3,3),(4,1)`. For each profile, the certificate enumerates all positive integer partitions of 11 with that many parts, in counts 2, 5, 10, 10, and 1. The verifier checks the partition list is complete and has no duplicate rows.

Each row specifies `A`, `C`, six distinct transpositions, and `lambda`. With `A1=A`, `A2=A^-1`, `A3=C`, and `rho` the inverse of the cycle permutation on consecutive blocks of lengths `lambda`, the ordered product is identity precisely when the verifier's rightmost-first action returns every one of the eleven letters to itself. The code checks this letter by letter, verifies all factor types, transitivity, and the Riemann–Hurwitz deficit. Fixed letters are included in the degree-11 cycle types and the orbit test.

The asserted group is exactly `S_11`: a transitive group of prime degree 11 is primitive. For any tuple transposition, the graph of its conjugates under the group has invariant connected components, hence a block system. It has an edge, so primitivity forces one connected component; edge transpositions of a connected graph generate `S_11`. This argument is valid for every certified row. For the separate uniform family, `<A,C>` has orbits `{1,2,3}`, `{4,5,6,7,8}`, `{9,10,11}`; the unchanged `(1 6)` and `(6 9)` join these orbits for all five values of `g`. The explicit products listed in the result agree with the verifier's cycle-by-cycle calculation.

## Source scope, first gap, and next falsifier

The source assumptions are conditional: one degree-11 carrier with complete support `D union D'`, missing primes `E(3,2)` and `E'(2,1)`, the reviewed coordinate degree data, and the reviewed u-profile `(0,3)`. The prior two-output review supports the conditional v-profile equation; the continuation review supports the conditional `S_11` inertia deduction. The normalizer-fibration and source-euler reviews add no joint monodromy relation or source exclusion. None of these inputs admits an actual Keller pair with this carrier.

Within the conditional fibre calculation, the first missing bridge is extension of a v-passport tuple to the complete based monodromy of the same two-dimensional carrier. No actual based braid automorphism, transport element, or relation for the marked D/D' covers is supplied. At the outer source level, admission of the carrier itself also remains open. Thus tuple existence is neither a source witness nor evidence that an actual source exists.

The next falsifier is source-derived joint compatibility: obtain the actual based braid action and transport on the complete marked carrier, retaining all eleven sheets, and test the resulting u/v relations against these certificates. A claimed exclusion must identify the source-derived relation that rejects them; the scalar ledger alone supplies no such relation.

## Reviewer provenance

Independent fresh reconstruction by a GPT-6 Codex agent on 2026-09-26. The exact minor model variant is not exposed in this session. This reviewer is not labeled Luna; this packet therefore does not represent the required independent Luna review for any promotion.
