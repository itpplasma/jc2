# Independent review: degree-eleven R4 inertia

**Verdict: PASS WITH SCOPE** for the conditional monodromy deduction from the stated R4 carrier. The first missing bridge to an unconditional source conclusion is source admission: no actual Keller pair realizing this complete carrier is supplied. There is no failed bridge inside the conditional inertia or group argument.

## Freeze check

- Base commit `80932048f0b64c9ab831334902cac7f1c68e458f` exists.
- `candidate.patch` SHA-256 is `087f9b968944e8f5adc6e8b70f9c2c73efb48f5ee95beab8267d8291c2b5ced8`, matching `freeze.json`; regenerating the recorded `git diff --no-index --binary /dev/null result.md` recipe gives the same digest.
- `result.md` SHA-256 is `25db3646ca6a3e244c1e90dc0cb4ca5adb6f3534a5aea1f103d019f3edbf207d`, matching the manifest.
- The freeze names no executable exact checker, and none is present beside the artifact. The claims here are elementary exact degree and permutation calculations, not computationally certified results.

## Independent reconstruction

At the generic point of (D'), the finite normalizer extension has degree 11, so the complete prime decomposition satisfies \(\sum_{q\mid D'} e_q f_q=11\). The stipulated ramified prime (E') contributes \(2\cdot1=2\). Every other prime over (D') has (e_q=1), so their residue degrees sum to 9. In characteristic zero the divisorial inertia is tame and cyclic. On the eleven embeddings, a generator has one (e_q)-cycle for each of the (f_q) residue embeddings of each prime (q). Thus (E') gives one 2-cycle and the other primes give nine 1-cycles: exactly \((2,1^9)\). This uses completeness of the prime sum; deleting or omitting retained/unramified primes would invalidate the count.

The degree-11 field extension is separable and transitive. A transitive action of prime degree is primitive, since block sizes divide 11. For a transposition in a primitive group, form the graph on eleven letters whose edges are all conjugates of that transposition. The connected components are invariant under the group and hence form blocks. The graph has an edge; primitivity forces it to be connected. Edge transpositions of a connected graph generate the full symmetric group, so the group contains (S_{11}), and therefore equals (S_{11}).

The optional (D)-side check is also supported by complete data: (E) accounts for (e f=3\cdot2=6), producing two 3-cycles. The remaining five sheets have index one, hence are fixed. Its type is \((3,3,1^5)\).

## Scope and first gap

The deductions are valid conditional on the exact finite-normalizer carrier and its complete prime/ramification data. They do not construct an actual Keller source with those data. The first gap is therefore admission of this carrier by an actual source, not a missing step from the degree sum to the cycle type or from primitivity plus a transposition to (S_{11}). The result is a source-side conditional restriction and discriminator; it is not an unconditional source theorem, a contradiction, or closure of a covering consumer. The D-side cycle type is likewise conditional.
