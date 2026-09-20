# Independent Luna review — retained companion Hurwitz record

20 September 2026. **PASS WITH SCOPE after one scoped wording repair.**
This review does not promote PLAN, the proof graph, or frozen status.

## Frozen inputs

Base:

    37c8c299d840eb22f8fe61f5f2cfd1937fb62ae2

Current packet hashes:

    92008c8cc578d016c21138efffc5ab2142c4528f8660ff896ee7f01d1abace4a  188-retained-companion-hurwitz.md
    6bffff70f73811f5a0fd375473a9312bd84031eab25c4db74f573b19fd1ac142  check_retained_companion_hurwitz.py
    7237c35d54d00b9f0cf6c57aa66ad9ff7b91a1aee1cfa4791996d9dfc701204c  retained-companion-hurwitz-receipt.json

## Replay

    PYTHONDONTWRITEBYTECODE=1 python3 research/r30-general-polar-rules/frontier-survivor-gluing-20260919/188-retained-companion-hurwitz/check_retained_companion_hurwitz.py

    PASS_EXACT_RETAINED_COMPANION_HURWITZ_CONTROLS

The regenerated receipt records the same note/checker hashes and the
invalid_profile_rejected=true mutation control.

## Audit

The distinction between the open companion and its finite closure is correct:
C_i -> D_i is only étale/quasi-finite in the affine source, while the
normalization after base change to A^1_{t_i} and closure in the finite
normalizer is finite. The power model s -> s^e on the punctured line is
étale, with its omitted finite point and infinity retained as separate
Hurwitz contributions.

The normalization base-change statement is valid componentwise, including a
disconnected companion: base-changing the finite normalization
A^1_{t_i} -> D_i along the étale companion gives the regular normalization
over the affine normalization. The retained closure has generic degree
mu-m_i by the finite boundary identity (B7). Its finite ramification is
supported at points where the closure meets the missing boundary; ramification
over t_i=infinity is correctly separated.

The own/cross bookkeeping is now precise. For an own selected branch,
B(z,tau)=b_j(t), but the actual Hurwitz summand is
B-beta=b_j(t)-beta. A different branch contributes its own
B(z,tau')-beta(z,tau') and is not part of the budget correction b_j(t).
The checker exercises this distinction.

The displayed Hurwitz formula is the tame characteristic-zero formula applied
componentwise to the compactified normalizations. The point-correction bound
is explicitly quoted from Suzuki/Corollary 7.5 rather than presented as a
new proof; the packet does not promote it to universal vanishing.

## Verdict and first unsupported bridge

**PASS WITH SCOPE.** The record correctly packages Proposition 7.1,
Corollary 7.2, and the quoted Corollary 7.5 at their same-source scope after
the own-branch wording repair.

The first unsupported bridge remains:

    actual arbitrary Keller source
      -> complete source-labelled companion/Hurwitz branch record
      -> incompatible global gluing or contradiction.

No source-uniform missing-divisor contradiction or JC2 conclusion follows.
