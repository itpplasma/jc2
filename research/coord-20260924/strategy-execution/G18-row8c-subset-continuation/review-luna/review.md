# Independent Luna review: G18 row-8c transitive-subset affordability

**VERDICT: PASS (`INDEPENDENT-PASS-WITH-SCOPE`).** No first bad bridge found in the stated no-go.

## Frozen inputs

- Base and `origin/main` at freeze: `baabf6758a012b6841e4b931ce729b1131c8a92f`.
- Candidate patch SHA-256: `7f8c76c83abbcea9c9c8331723072fdb1f0bce8504787f111c81d96bbe521010`.
- Source manifest SHA-256: `f933c398b4dd2b78e8589421af6a830649f210d3312db25625900f890e233ada`.
- Result SHA-256: `f022bbda26ca9dd490e411b996eb7bfbbd7802bc6407543bce90f806d9e2d2b4`.

I checked the candidate patch and all review-input hashes in `freeze.json`; all match. I also checked every source and child-artifact hash in `source-manifest.json`; all match the frozen bytes. The working `HEAD` and `origin/main` equal the pinned base. The two child audits have their own stated `e6fb098a...` authoring provenance, and are correctly treated as frozen evidence inputs at this packet's `baabf675...` base, not as files from that base commit.

## Reviewed claim and reconstruction

On the literal split-first-free actual-source carrier, let `B_i` range over the distinct active image components, `w_i` be the support of a generic positive meridian on `B_i`, and let `S` be any subset of the active generic `P`-fibre meridians. With `c_i` selected punctures on `B_i`, `u` all index-one missing primes in the same normalizer, and `Delta=sum_y Delta_y` over finite singular points of the complete active support, the claim is:

```text
rho(S) transitive  =>  sum_i (c_i-1) w_i >= u + Delta + K_S,
K_S = sum_(gamma in S) kappa(rho(gamma)) >= 2.
```

The reviewed same-normalizer budget gives `sum_i w_i + Delta = mu-1-u`. For each selected meridian, `support(g)=ind(g)+kappa(g)` exactly. Its support is `w_i`, unchanged by its own based conjugation, so `sum_i c_i w_i=sum_S support(rho(gamma))`. Decomposing each selected permutation into `ind(gamma)` transpositions produces a graph on the `mu` labels whose generated-orbit components are exactly the orbits of `rho(S)`. Transitivity makes that graph connected, hence `sum_S ind(gamma)>=mu-1`. Subtracting the full `sum_i w_i` from the support bound and applying the same-normalizer identity yields the displayed inequality.

This subtraction is over every distinct active component, independently of whether `S` meets it. Thus `c_i=0` contributes `-w_i` and is handled correctly. No cross-puncture identification of transported cycles is used. Each selected generic point is smooth and has defect zero, so the reviewed fixed-core consumer requires `sum_i(c_i-1)w_i<=Delta` for affordability. The inequality contradicts this by at least `u+2`.

For completeness, `K_S>=2` follows from the same budget: `w_i<=mu-1`, so one selected meridian cannot act transitively on `mu>1` sheets. A transitive family therefore contains at least two nonidentity permutations, each contributing at least one nontrivial cycle. The two marked `(e,f)=(3,1)` primes strengthen the count only when selected punctures meet their image components; the complete-family bounds `K>=6` (distinct images, with the reviewed third active component) and `K>=4` (same image) are not incorrectly applied to arbitrary subsets.

## Source and consumer checks

The imported G18 full-fibre proof and its independent review establish the source presentation needed here: all nonvertical component meridians are retained, as are based lassos for every vertical line. Monicity and the projection argument kill only the nonvertical branch-value base lassos; vertical lassos remain in the full-complement generating family. Only after applying the actual representation are inactive nonvertical meridians and vertical lassos evaluated as identity, by the complete active-projection gate. The active fibre meridians then have the same transitive image. The subset inequality itself needs only its explicit transitivity hypothesis.

The reviewed saturation identity counts index-one omissions once in `u`, including omissions with residue degree greater than one; their local action consists of fixed labels. At generic active points the ramified primes contribute disjoint cycles, with support summed inside each distinct image component. This agrees with the reviewed multi-active saturation budget and its fixed-core affordability condition. The split-face application supplies two distinct actual index-three primes in the same source. The distinct-image adapter is used only to supply a third active component when their images differ; the conditional G16 four-orbit assertion is explicitly unused.

The connector identity `gamma=c(tau m tau^{-1})c^{-1}` is algebraically correct for the stated connectors. A conjugated factor fixes a selected transported cluster only if its meridian fixes the inverse-transported cluster pointwise. The six-sheet control confirms that normal generation or matching linking data do not establish those certificates. The isolated smooth-fold half-twist can identify the local fibre meridians conditionally when the fold is isolated from the complete divisor. The source hypotheses do not provide that isolation, the complete marked braid over all critical values, or factorwise action checks. Cuspidal folds instead give the local braid relation, not the asserted meridian equality. These observations delimit the proposed connector route without being needed for the cycle-cost theorem.

## Scope boundary

The result proves precisely that no subset consisting of these generic active `P`-fibre meridians is both (a) a transitive generating family for the actual source image and (b) affordable for this reviewed fixed-core consumer. It does **not** rule out a nontransitive selected subset supplemented by actual source-derived connector words, other based frames or consumers, the split carrier itself, Q54, or unrestricted JC2. No conclusion about those routes follows from this review.

**FIRST BAD BRIDGE:** none at the stated scope. The source-presentation and connector discussion retains the missing global premise instead of treating local braid data as a global based relation.
