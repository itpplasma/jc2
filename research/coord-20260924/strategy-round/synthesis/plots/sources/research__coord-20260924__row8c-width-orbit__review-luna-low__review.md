# Independent Luna review: marked split source-coordinate orbit

**Disposition:** INDEPENDENT-PASS-WITH-SCOPE for the conditional orbit conclusions in `orbit-result.md`. No invalid bridge found in the repaired packet.

## Frozen input and files checked

The packet names base `22ab5f66124dcb48d133a94acf256a33e9284522` and candidate patch SHA-256 `4e540b04ae05a0ffb7c94acc7451eb4d5fefb5e03c27f2949011de9831c42ed1`; the hash of `candidate.patch` matches `freeze.json`. I reread the final `orbit-result.md` and `freeze.json`. For the inherited shear and width claims, I also checked `research/coord-20260924/row8c-shear-width-control/proof.md` and its scoped review, `research/coord-20260924/row8c-shear-width-control/review-luna-low.md`.

## Defect and repair

The earlier audit found that incidence on unrelated compactifications is not invariant under the induced normalizer isomorphism. The repaired text explicitly compares incidence on one chosen completion transported through that isomorphism, and disclaims intrinsic comparison across unrelated compactifications. This repairs the stated defect.

## Check and scope

The source-coordinate presentations are identified over the identity on the fixed target, with marked chart data transported. The cited shear proof supplies the conditional full-source automorphisms, pointwise preservation of the two selected first exceptions, and exact unbounded-width formulas. The affine calculation follows from the marked valuations and the exact `t,B` data. Lexicographic minima exist because a nonempty subset of `N x N` has a lexicographic minimum. The profile `Pi(F)` transports all missing-prime valuations and labels; its incidence component is invariant under the packet's explicitly fixed transported-completion convention.

This review does not prove existence of a split Keller source, classify its full polynomial stabilizer, or prove or refute a minimum-width bound such as `min W(P)<=11`. The packet supplies no countermodel excluding all allowed automorphisms. No computation or Keller construction is claimed.
