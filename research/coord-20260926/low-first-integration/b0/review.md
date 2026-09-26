# Independent integration audit: B0 low-first 2026-09-26

**Scope:** integration of 14 reports only; no terminal B0/JC2 proof or graph promotion. **Overall:** PASS at scoped report level, with the dispositions and limitations below. The reports generally distinguish proved identities from the still-open source-global sign. “Done-at-scope” here means the stated local algebraic computation is proved; it does not certify the broader consumer. “Blocked” means the proposed cross-consumer transfer has no exhibited common-source dictionary in the packet, not that such a theorem is impossible.

## Frozen review packet

- Base: `8d79d4c75b1371c08145689836c485408e20c8ab`.
- Exact report hashes: `report-sha256.txt` (14 listed paths).
- Synthetic `git diff --no-index --binary /dev/null <report>` patch: `reports.patch`, SHA-256 `c4a5a183272d9ecebe9dc554586025dcdc03b687c82f8ca972a754ef6c6487ed` (60,407 bytes).
- Manifest SHA-256: `da4055dab4ca6e95e4fd36d9e55a833e6ae583e588c89ef1b631738a8055e7a3`.
- Candidate worktree diff at freeze was empty, SHA-256 `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`; this does not include the untracked reports, which are frozen by the synthetic patch and file hashes.
- Immutable archive citations were checked at `c63b7036a0d3ce3ff2b20e36649fd5b22a43c7d7`, notably packets 42, 43, and 52. Packet 42 derives `H_i dz = κ β^(r−1) z^M η_i` and the divisor identity; packet 43 independently checks it and limits the contact formula to its stated generic-centred clean contacts; packet 52 explicitly leaves the source-global exclusion/balance unsupported and records positive finite ramification. No archived citation supplies that missing bridge.

## Extension reports

| Job | Disposition | Audit finding / first gap |
|---|---|---|
| `affine-poles` | **done-at-scope** | On the generic-fiber cusp, `H_i` and `dz` are units and `z` is a uniformizer, so the common-source identity gives `ord(η_i)=−(r−1)(s−1)`. At finite nonzero `z`, `ord(dz)=e−1`. Correct. First gap remains the aggregate source-boundary argument needed to eliminate/balance positive defects. |
| `coefficient-coupling` | **done-at-scope** | Both product-rule congruences are correct: `H_iJ(P,T_i)−rκQ^(r−1)=T_i(−J(P,H_i))` and `H_iJ(T_i,Q)+β^r sκP^(s−1)=T_i(−J(H_i,Q))`. Coefficient shift `u+m+n=γ+(1,1)` and quotient convolution `v+w=γ` match Jacobian exponent loss. The report correctly retracts the omitted-product-rule-term equalities. First gap: these are expansions of known identities, not a sign/aggregate bound. |
| `intersection-ring` | **done-at-scope** | In the same function field, `C[z^r]∩C[z^s]=C[z^(rs)]` follows coefficientwise from coprimality. The report correctly does not identify this output-ring intersection with `C[x_i(z),y_i(z)]`. First gap: restricted source coordinates/coefficients are absent, so source-chart membership is blocked. |
| `normalizer-finite` | **done-at-scope** | `F` finite iff `S` integral over `R` iff `x,y∈A` iff `S=A` is valid: `A⊂S` since its elements are integral over `S` and `S` is integrally closed in `L`; conversely normalization is finite over finite-type `R`. The `P=x,Q=xy` example is explicitly only a ring example. First gap for application: compute the actual RNS normalizer/source-coordinate membership; selected curve normalizations do not do this. |
| `source-normal-form` | **narrowed** | Source translation transports the complete marking by isomorphism; target recentering generally changes `T` and its factors. This rules out the proposed reuse of old marked factors, not every source normal form. First gap: compare old/new divisors on a common refinement or derive a new aggregate estimate. |
| `transition-membership` | **done-at-scope** | Same-image centers give exact full-polynomial translation and transport of factor/contact/residue data. Different-image formula has additive target constants and no supplied factor correspondence. First gap for different fibers: a divisor/normalization transition law. No sign follows from same-fiber covariance. |
| `whole-source-check` | **done-at-scope** | The 25 coefficient rows correctly encode every coefficient of `J(P,Q)` in `[0,4]×[0,4]`; the derivative index shift is right, with corner coefficients included. It defines a fixed finite family but provides neither a solution nor missing-prime membership rows. First gap: actual specialization plus complete source/factor/boundary data (and then a uniform argument for any family-wide conclusion). |

## Comparison reports

| Job | Disposition | Audit finding / first gap |
|---|---|---|
| `minimal-gate` | **narrowed** | The positive-defect control `Δ=e−1` for transverse `e>1` defeats conclusions drawn from the local identity/one-factor/fixed-jet data alone. This is a scoped no-go for that proposed mechanism, not a no-go for all possible `B0_NEW_GLOBAL_INPUT`. First gap: an actual all-factor/full-boundary relation on the literal source. |
| `normalizer-compare` | **blocked** | Accurately identifies absent common normalization, target divisor, maps, and conductor data. This is a missing-input block only; it establishes neither impossibility of an RNS analogue nor a theorem about the RNS source. First gap: construct the same-carrier data and verify the pulled-back conductor/residue. |
| `source-change-compare` | **narrowed** | Under the stated mixed-rectangle and target positive-face hypotheses, the weighted-degree computation blocks this polynomial source/target automorphism degree-reduction route. This says nothing about sign invariance under arbitrary coordinates. First gap: explicit complete marking transport for any proposed source-coordinate sign argument. |
| `topology-compare` | **blocked** | Correctly notes that topology controls require an actual marked complement, compatible cover/filling, and a checked map to RNS defects. No theorem that such data cannot exist. First gap: same-source group/action/peripheral dictionary and an integral relation to `Δ`/`R_fin`. |
| `ufc-compare` | **blocked** | The UFC volume identities bound UFC divisorial quantities but no RNS clean-point valuation/contact identification is supplied. Ambient notation is not a bridge. First gap: common-resolution prime/contact dictionary and checked defect relation. |
| `valuation-compare` | **blocked** | The report correctly requires actual factors and pullback/survival/missing-prime data; dominance alone does not pick an irreducible factor or bound the boundary ledger. First gap: calculate the complete actual-source iteration action and prove a defect relation. |
| `w16-compare` | **blocked** | No W16 equations or chart-to-membership map are in the evidence. The report appropriately claims only a missing-input block. First gap: provide both and identify all variables/primes on one fixed source. |

## Integration and non-claims

The extension calculations are mutually compatible: the cross-factor identity yields both the affine cusp pole and finite ramification defect; the corrected Jacobian congruences are consequences of the same whole-source Jacobian equations; neither creates an extra sign estimate. The fixed-family rows test the whole Jacobian once a shared coefficient vector is chosen, while the factor/missing-prime data remain uninstantiated. Same-fiber translations preserve defects, and recentering at a different target image changes the factorization, so these statements do not manufacture the absent global relation.

I found no contradiction in the reviewed scopes and no terminal proof. The central unsupported bridge remains exactly the one identified in archived packet 52: prove from the complete literal polynomial Keller source an exclusion or balance of positive finite defects across all factors and the complete source boundary. None of the comparison packets supplies a transfer around that gap. Absence of inputs in a capsule is evidence for **blocked**, never a proof that the desired theorem is impossible.

