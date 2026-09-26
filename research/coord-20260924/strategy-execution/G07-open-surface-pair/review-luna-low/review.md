# Independent Luna Low review: G07 finite-etale log-Kodaira no-go

24 September 2026. Review of the frozen candidate `result.md`; no authoritative
status or proof graph changes are made here.

## Freeze and evidence

- Base commit exists: `de4c2a107186eeec260021c83740fa3a409a2290`.
- Candidate SHA-256 matches `input-freeze.json`:
  `f8efc0ac675f9684f49f044104e8982f49077f2ce085079240389cbbac0b27ca`.
- The worktree patch digest also matches: hashing
  `git diff --no-index --binary /dev/null result.md` gives
  `3ed451247e06fb8bc6afa9c712cd2acb46e1f97e144b545ac40fd73c70f915c6`.
- All seven frozen input file hashes match. The rerun
  `python3 scripts/proof_context.py --frontier --tree` has the frozen stdout
  digest `245f74174f5b37df4118ef8fd28b3b44901e60fac055ecdce92ef502c172d1d7`.
- `computation_inputs` is empty. No computation is claimed. The DP source is
  pinned to arXiv:1701.01425v2 and its exact statements were already read and
  recorded in the repository literature audit; this packet imports no new
  literature claim.

## VERDICT: PASS WITH SCOPE

### REVIEWED SCOPE

For a plane Keller map over `C`, with `S_F` its nonproper-value set, the
restriction
`V_F=A^2\\F^{-1}(S_F) -> U_F=A^2\\S_F` is finite etale, and every such
finite-etale cover of smooth quasi-projective surfaces has equal logarithmic
Kodaira dimensions on source and target. The Dubouloz–Palka control is a
nontrivial nonproper etale self-map of `S(n,n,1)`; after removing its
nonproper values, it gives the same finite-etale open-cover equality. The
control is not a Keller map and does not have plane source.

### RECONSTRUCTION AND CHECKS

1. **Keller restriction.** A nonzero constant Jacobian makes `F` etale and
   quasi-finite. By the definition of `S_F`, restriction over its complement
   is proper; proper plus quasi-finite is finite. It is surjective onto `U_F`
   because its finite image is closed and contains the dense dominant image.
   Etaleness is inherited. Its degree is the function-field degree `mu`.
   Thus `V_F` is indeed the stated smooth open surface.

2. **Compatible compactification.** Resolve the target boundary to SNC and
   normalize in the *same* finite extension `C(x,y)/C(P,Q)`. Normalization
   is finite; over `U_F`, it agrees with `V_F`, since `V_F` is already finite
   and normal over `U_F`. Consequently the source boundary is the full
   reduced inverse image of the target boundary. The same construction works
   for the pseudo-plane self-map, using its own function-field extension.

3. **Log canonical divisor in codimension one.** At a generic boundary
   valuation of index `e`, canonical ramification contributes `e-1`, the
   pulled-back target boundary contributes `-e` in the comparison, and the
   reduced source boundary contributes `+1`. Their sum is zero. There is no
   other codimension-one branch divisor, because the open map is etale.
   Thus `K_source + D_source = pi^*(K_target + D_target)` as Weil divisors;
   the right side is Cartier. This is a log-pair identity, not an assertion
   that ordinary canonical divisors have no ramification.

4. **Singularities and resolution.** The normalized compactification is
   smooth on the open set because that open is `V_F` (or `V_X`), which is
   smooth. Any singularities are on the boundary. The finite crepant map of
   log pairs from the smooth SNC target makes the normalized source pair
   log canonical; its boundary resolution has only effective exceptional
   contribution to the reduced-boundary log divisor. Pushing forward
   multiples of effective exceptional divisors leaves the log-plurigenus
   unchanged. Independently, for boundary blowups of a smooth SNC pair,
   `K'+D'=pi^*(K+D)+(2-r)E`; the `r=1` added exceptional term and the `r=2`
   zero term preserve every log-plurigenus. This verifies that resolution
   choices do not alter the asserted log Kodaira dimension.

5. **Dimension equality.** A finite surjective pullback preserves Iitaka
   dimension. Applying this to the log-pair identity and then using
   birational invariance of log Kodaira dimension on smooth completions gives
   `bar-kappa(V_F)=bar-kappa(U_F)`. The same argument applies to the control.

6. **Adverse control.** The cited DP construction supplies nontrivial etale
   endomorphisms of `S(n,n,1)` for the chosen parameters. Such a map is
   quasi-finite. Removing its nonproper-value set makes the restriction
   proper and hence finite; it remains etale and has the same generic degree
   greater than one. Its restriction is therefore a nontrivial finite-etale
   cover on the stated open loci. The source remains the pseudo-plane. The
   local D0 handoff and independent review correctly distinguish these
   self-maps from a map `S(n,n,1)->A^2` or a polynomial Keller pair.

The blowup formula and the full-boundary requirement are used correctly. No
individual value of either log Kodaira dimension is computed or needed.

### FIRST BAD BRIDGE

None in the claimed bounded no-go. The open-cover equality follows from
finite-etaleness and is shared by the pseudo-plane control, so it cannot
distinguish an original plane source or remove a covering hypothesis.

### CONDITIONAL SUFFIX THAT SURVIVES

An independent theorem constraining the actual plane source's labeled
boundary valuations could still feed a covering obstruction. The present
log-pair invariant neither supplies nor contradicts such a theorem.

### EXACT RETIRED SCOPE AND MISSING DATA

Retire only the proposed use of finite-etale log-Kodaira equality as a
plane-source discriminator, and the inference that this equality alone
deletes a universal covering hypothesis. The missing data are the joint,
ordered pole vectors `(v_E(P),v_E(Q))` for the same two polynomial
coordinates, their common origin in `C[x,y]`, and their incidence with the
line at infinity and each component above `S_F`. No condition on this labeled
plane-boundary data, or separation from the DP control, is proved here.

### NON-CLAIMS

No log Kodaira dimensions are individually evaluated; no degree-one
conclusion, Keller-source exclusion, JC2 result, or proof-graph promotion is
claimed.
