# Independent Luna review: W16 loss comparison

**VERDICT: PASS WITH SCOPE.** No invalid bridge found in the claimed scoped no-go. The derivative and Jacobian identities are exact, and the packet correctly concludes only that this proposed `Xi` separator supplies no equation beyond the complete power and Jacobian rows. It does not solve or exclude a full nonzero-Jacobian pair.

## Freeze and provenance

- Frozen base `638e6689db33b17fec5a14e9947e5e32feec6b5d` exists and equals checkout HEAD.
- All nine frozen source-input SHA-256 values, the result hash, and the candidate-patch hash match current bytes; the recorded `result.md` hash is `d9620739953bbc7a74fd9f60ce1defce915c4c7a800e9ce723e6fd585f95472a`, and patch hash is `795fa7c87878054db6c28104b9c2a86138a8cca661371ab3576ddeab5c6563c8`.
- `candidate.patch` adds exactly the frozen result file. No author file or shared state was changed for this review.

## Mathematical audit

Set `R: B^h-lambda A^k=z^D G` and `Omega=k A_z B-h A B_z=z^(D-1)Xi`. Differentiating `R` in `z` gives

`h B^(h-1)B_z-lambda k A^(k-1)A_z = z^(D-1)(D G+zG_z)`.

Multiplying by `A`, using `lambda A^k=B^h-z^D G`, and rearranging yields, without division,

`B^(h-1)Xi = k z A_z G-A(DG+zG_z)`.

The displayed `z^0,z^1` rows follow by coefficient extraction: the `z^1` coefficient of the right side is `(k-D)A_1G_0-(D+1)A_0G_1`; the left side contributes `B_0^(h-1)xi_1+(h-1)B_0^(h-2)B_1xi_0`. The upper-end formula for `xi_1` agrees with the cited strict-Wronskian coefficient identity. In the selected `delta=1` case, the cited degree bound is `deg_z Xi<=N-D=1`.

For the proposed Jacobian combination, substitution of the identity above gives

`A_s B^(h-1)Xi+(pA-zA_z)(kG A_s-A G_s)`
`= A A_s((kp-D)G-zG_z)-A(pA-zA_z)G_s`.

Since `kp-D=w`, this is exactly `A F`, where `F=A_s(wG-zG_z)-(pA-zA_z)G_s`. Thus `Xi-J` is indeed the existing delayed Jacobian row multiplied by `A`; it creates no new condition. No cancellation or division is needed, including at zeros of `A` or `B`.

The endpoint formula `xi_0=-D alpha c_0 beta^{-(h-1)} S` is consistent with the cited strict-Wronskian result: substituting `A_0=alpha r^h`, `B_0=beta r^k`, `G_0=c_0r^L S` into the constant coefficient of `Xi-R` cancels the power of `r`, since `h+L-k(h-1)=0`.

## Controls and scope

The zero-J family is used only to rule out a separator based on `R`, membership, or `Xi` zeros without the nonzero forcing. Its common-variable construction gives zero Jacobian, so it is correctly excluded from the packet's `kappa!=0` premise. The arbitrary-jet control is likewise kept separate: it blocks determinant recovery from bounded boundary jets/all-target moments, and is not claimed to satisfy the strict-power system. Neither control is overextended to the full same-pair problem.

The first unresolved bridge is accurately stated: couple every coefficient of `R`, every Jacobian row including the nonzero `delta=1` forcing, and all literal membership rows for one unchanged pair, and either derive incompatibility or construct a pair. The packet establishes neither. There is no selected-chart admission, `q_chart>1` transfer, source-wide coverage, literal `C[P,Q]` integrality, or JC2 conclusion.

## Audit fields

- **FIRST BAD BRIDGE:** none within the claimed scoped no-go.
- **EVIDENCE:** direct differentiation/coefficient extraction above; exact reduction of `Xi-J` to `F`; frozen source and patch digests match.
- **REPLACEMENT ARGUMENT:** none needed.
- **CONDITIONAL SUFFIX THAT SURVIVES:** all stated identities hold for the selected carrier under the frozen hypotheses.
- **UNNECESSARY DEPENDENCIES:** none material to the identity/redundancy conclusion; control-family claims are ancillary scope checks.
- **NON-CLAIMS:** full-pair existence/nonexistence and every broader admission, transfer, integrality, and JC2 claim listed in the result.
- **REOPENING CONDITION:** a same-pair argument using the complete strict-power, nonzero-Jacobian, and membership coefficient systems, or a full pair satisfying them.
