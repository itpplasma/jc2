# Independent Luna review: v-profile Hurwitz exclusion

VERDICT: PASS WITH SCOPE

REVIEWED SCOPE: The frozen author claim that the five profiles
`(g,k)=(0,9),(1,7),(2,5),(3,3),(4,1)` and all 28 positive pole partitions
compatible with `2g+k=9` admit product-one transitive tuples in `S_11` with
three `(3,3,1^5)` factors, six transpositions, and one pole permutation.

FIRST BAD BRIDGE: None inside the finite Hurwitz certificate. The first
unsupported implication at source level is

    single-fibre passport exists => it extends to the actual based monodromy
    of the same marked two-dimensional carrier.

EVIDENCE: I read the frozen `result.md`, `witnesses.json`, `verify.py`, and
author `freeze.json`; the three packet hashes agree with the freeze at base
`8d79d4c75b1371c08145689836c485408e20c8ab`. The supplied verifier exits 0.
As an independent recomputation, I decoded each row directly, using inverse
consecutive-block cycles for `rho`, and checked all 28 products letter by
letter, all factor types, transitivity, and Riemann--Hurwitz. The partition
inventory is complete by direct multiset enumeration, with counts
`2,5,10,10,1` for `g=0,1,2,3,4`. I also recomputed the displayed uniform
family: its pole types are respectively `(3,1^8)`, `(3,3,1^5)`, `(7,1^4)`,
`(7,3,1)`, and `(11)`, and every action is transitive.

For the exact group assertion, conjugating one listed transposition by the
generators and their inverses gives a connected edge graph for every row.
The conjugate-edge graph argument therefore yields `S_11`: the degree-11
transitive action is primitive, its conjugate transpositions have connected
support, and connected-graph edge transpositions generate the full symmetric
group. Fixed letters and length-one pole cycles remain in the degree-11
action throughout.

The arithmetic is also sound: the deficit is `12+6+(11-k)=29-k`, equal to
`20+2g` when `2g+k=9`. The 28 rows thus establish a genuine abstract
Hurwitz no-go for this passport test. They do not construct a polynomial
source, a rational Keller pair, missing/retained-prime markings, endpoints,
or a complete based complement action. The inverse D factors in the uniform
family are an allowed tuple choice, not source meridians.

REPLACEMENT ARGUMENT: none.

CONDITIONAL SUFFIX THAT SURVIVES: If a Keller source realizes the frozen
degree-11 carrier, its v-fibre must satisfy one of the five profiles, but an
additional source-derived relation may still reject every tuple that extends
to that carrier. The current certificate proves no R4/R6/R7 or JC2
exclusion.

UNNECESSARY DEPENDENCIES: The exhaustive row certificate needs only the finite
permutation data, the profile equation, and the transitivity/group argument.
No coefficient field, numerical search, source realization, or exploratory
search strategy is used by the proof.

NON-CLAIMS: Abstract tuples are not source witnesses. Existence of a tuple is
not admission of the conditional carrier and does not identify its actual
braid transport, infinity germ, or marked residue covers.

REOPENING CONDITION: Derive, on the same source with all eleven sheets and
all D/D' marks retained, the actual based braid action as `v` varies and its
transport relation on the punctured u-line. Test that joint relation against
the 28 certificates (including exceptional-fibre and infinity constraints).
This is the strongest next discriminator; a scalar genus/pole passport alone
cannot provide the missing exclusion.

