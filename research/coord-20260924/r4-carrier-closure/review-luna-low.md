# Independent composition audit: exact R4 three-polar carrier

24 September 2026. Fresh composition review. **PASS-WITH-SCOPE.**

## Frozen source and dependency identity

The audited checkout base is `c76bcfdf61768dd3c3949064718015ee6571f37d`
(HEAD during this review). The four exclusion packets have separate frozen
bases because they were authored and reviewed in the shared checkout at
different times. Their exact proof/review hashes are:

| Result | Proof SHA-256 | Scoped review SHA-256 |
|---|---|---|
| Six-passport incidence | `3076c64944dabcbe2c680e8dcf4e8fb4f7a60d0ef57bd5e3c009836cbda6bbf4` | `ceebda2e31e52867eab27a4abf22f9dfd74e3632dd7755bfc5420a74f28e1ecb` |
| Smoothness; exclude `s>0` | `2a9cfd1c439b06c67c656b6190f9574baf72ce97c1eff9b3dff04daba9e97b82` | `5f00578b39686dd549ce904686831d6aa47214f2f6eea09ff62f0837f99bc191` |
| Two-chain `(0,2,0,4)` | `f201afd10efd0281344a04e3530f5f67475d595d827cb6d04c8fc3173325b921` | `2bf1039b8538d8f0f3891df1e43b80e76e4874b38cf7d92c7939aa42443d4dee` |
| Double-plus-chain `(2,1,0,4)` | `7e2f65811949e1d6671b1aabcf9d414f771d6b6e67be2c225c7f2dac5fdc0e40` | `40fa9442ca412d510fc20bd50f5715ce82632047404b47c0e2b4a496bd5b4c3e` |
| Four-double `(4,0,0,4)` | `f7dfd1d27ad46f647dba1606209863a847383023574e98dc9f5339b264277692` | `c9f972decab3b76e16f00eb53a86849a47fa8ed72cc05ba0b4db7c8f61ad6c7b` |

Paths, in table order: `research/coord-20260924/r4-joint-triad-incidence/{proof.md,review-luna-low/review.md}`;
`research/coord-20260924/r4-joint-global-mate/{proof-v2.md,review-v2-luna-low/review.md}`;
`research/coord-20260924/r4-node-only-mate/{proof.md,review-luna-low/review.md}`;
`research/coord-20260924/r4-last-two-passports/{proof.md,review-luna-low.md}`;
`research/coord-20260924/r4-four-double/{proof.md,review-luna-low/review.md}`.
Hashes were recomputed at audit time and match the cited freezes/reviews.

## Composition proof

Every item is explicitly scoped to the same actual original-plane
`(mu,f,r)=(11,2,4)` carrier: the same polynomial mate `(u,v)`, complete
disjoint missing primes `E,E'`, and finite normalizer `Z`. They retain the
actual maps `u|E=w^4`, `v|E=w^6`, and `u|E'=U(z)` with `deg U=4`, the same
three exhaustive polar sections and pole orders totaling 11, and the same
marked stabilization to `A1_u x P1_t`. In particular, the last two
node-only exclusions use the actual two residue maps and the same mate;
the four-double proof independently restates its complete scalar and
intersection census on this carrier. No proof substitutes a generic mate
or an independently chosen rational function.

The incidence review proves the complete count equation
`a+2b+2s=4`, with `s` exactly the number of whole-fibre omissions and
`n=4+s`. Its six and only six nonnegative solutions are
`(4,0,0,4)`, `(2,1,0,4)`, `(0,2,0,4)`, `(2,0,1,5)`,
`(0,1,1,5)`, `(0,0,2,6)`. Thus no multiplicity, labelled incidence, or
`s>0` count class is hidden outside the list. The same-source smoothness
review applies to the whole finite normalizer and shows each fibre is a
Cartier curve in a smooth surface. Its embedding dimension is at most two;
the classified seminormal triple point has embedding dimension three.
Therefore every `s>0` solution is excluded, leaving exactly the first
three node-only passports.

The reviewed two-chain proof excludes `(0,2,0,4)`. The reviewed
double-plus-chain proof excludes `(2,1,0,4)`. The fresh four-double
review excludes `(4,0,0,4)` by exhaustive positive pole-partition,
label and multiplicity enumeration plus the two exceptional row
contradictions. The scope notes in each input agree with this composition;
there is no status mismatch or inference from a conditional/generic-mate
control.

**Conclusion:** No passport survives in this exact three-polar carrier.
The result is conditional on the reviewed actual-source carrier adapters;
it establishes neither that an R4 source exists nor any broader R4 or JC2
claim. First composition gap: none found.
