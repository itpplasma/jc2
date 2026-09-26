# T04 supplementary braid replay

**MODE/RESULT:** DISCOVER / supplementary exact computation. This addendum leaves the frozen `result.md` and its cited files untouched.

**Scope:** the exact rational pair
\[
C:y^3=x^4,\qquad E_{\epsilon}:y^4=\epsilon(x-1)^5,
\qquad \epsilon=10^{-10}.
This is one member of the generic marked class in `result.md`; it is not a Keller carrier.

## Evidence

Sage 10.9 / Sirocco computed 18 braid events on seven meridians from the exact rational input. Its discriminant check reports a squarefree degree-16 resultant and the factorization
\[
\operatorname{disc}_y((y^3-x^4)(y^4-\epsilon(x-1)^5))
=c\,x^8(x-1)^{15}P_{16}(x)^2,
\]
with the displayed degree-16 factor in `braid.log`. The event count is two cusp events plus 16 node events. The simplified Sage presentation has seven generators and 17 relators. Its generator strand orbits are `{1,6,7}` and `{2,3,4,5}`; all twelve cross-component generator commutators occur among the relators up to cyclic conjugacy or inversion. The last relator sorts, using these commutators, into
\[
A=(7,1,6,-1,-7,-6,-1,6),\qquad
B=(2,-5,-4,-3,-2,-3,2,3,4,5).
\]
`B` is a cyclic conjugate of relator 16. Thus that mixed relator contributes an additional A-only relation once the listed B-only relation is imposed. The exact checks and words are retained in `cross-certificate.log` and `inspect-braid.log`.

I added a separate GAP replay that reads all 18 saved braid words and applies the Artin action directly, with positive generator convention
\(m_i\mapsto m_i m_{i+1}m_i^{-1},\ m_{i+1}\mapsto m_i\).
It constructs the 126 fixed-meridian relators \(\beta(m_i)m_i^{-1}\), independently of Sage's braid-to-presentation routine. GAP computes strand permutation orbits `{1,6,7}` and `{2,3,4,5}`, and abelian invariants `[0,0]`, i.e. free rank two. The saved input and replay output are `braid_words.g` and `gap-replay-braids.log`.

Reproduce from the repository root with:

```sh
timeout 120 sage -q research/coord-20260924/strategy-execution/T04/braid_pair.sage
timeout 120 sage -q research/coord-20260924/strategy-execution/T04/braid_gap_export.sage
timeout 120 gap -q research/coord-20260924/strategy-execution/T04/gap_replay_braids.g
```

The GAP package-manager notice in the retained log is nonfatal. The older `gap_reconstruct.g` is still only the separately hand-encoded factor-product check; it is not cited as the replay of this pair.

## Boundary and next action

**First remaining computational gap:** the Artin replay takes the Sirocco braid words as input; it does not independently certify their geometric extraction. It also does not itself derive the marked deletion maps or compute group \(H_2\). The geometric braid certification, labelled deletion maps, and homology arguments remain those in the frozen proof. No finite-quotient search was run.

**Conditional suffix:** if the independent review accepts the disk-isotopy and van Kampen maps in `result.md`, this replay supplies a second algebraic check of its braid presentation and H1.

**Non-claims:** no universal unequal-r theorem beyond this marked cone pair, no Keller realization, no JC2 conclusion, and no standalone proof from the computation alone.

**Next action:** parent to decide whether this supplement should enter a new review freeze. No authoritative status or registry was changed.

## Provenance

Checkout base: `de4c2a107186eeec260021c83740fa3a409a2290`.

| Artifact | SHA-256 |
|---|---|
| `braid_pair.sage` | `69c9b9c63db8f841122620aab2be3da840d28ee6703a6a4592e38da6100de2d6` |
| `braids.sobj` | `b010ff619cd4057c9007ae9837c5f14dd9817092c43b5b8e903a322ad831f641` |
| `group.sobj` | `8ae61000dfc138d0423ab89e5b1756e1ae7296b408e1acf01eb64de265581c3e` |
| `cross_certificate.sage` | `0447f824b8da275ef860b61baaab40f8caba78e1c61c1b2f345a3f5b0e617c2b` |
| `cross-certificate.log` | `42265b07292885a9e4983871ed901e30c692f8d49135e44a7a59a38035ecfbf3` |
| `braid_gap_export.sage` | `d001aabd508cc1e16bff1d0b62d39b4b3e7eca6b333efbd62975d2fbc5cb22fb` |
| `braid_words.g` | `23af38e7a4aa5edc79d8301f9a6acc7c44a44beddb1decee28ef44a0cd34ffe5` |
| `gap_replay_braids.g` | `b76abb1526115e0b380b270456be303efbffb8f025e9ef2df1386db8c0f9febf` |
| `gap-replay-braids.log` | `c77000ea760e690accc14ee1258fa18dd2a7cc3a4b8f9657e4391e92e4d37de2` |
