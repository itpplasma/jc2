# Fixed endpoint Magnus modes exactly saturate original descent

11 September 2026. AUTHOR OBSERVATION/PROOF in the signed-strip chart;
independent review pending. This records a stopping boundary for a tempting
local endpoint strategy. It is not a JC2 obstruction.

## Statement

At a marked endpoint write

    H(w)=(w-kappa)^Delta J(w),                            (1)

and suppose the p,q-independent endpoint jet recursion introduces the fixed
Magnus mode

    x^(kDelta) a_(q-k) H^(q-k),                          (2)

for 1<=k<=q.

The original polynomial descent condition for the x^r slice of Bhat is

    (w-kappa)^max(qDelta-r,0) divides [x^r]Bhat.          (3)

At r=kDelta this requires precisely

    (w-kappa)^(Delta(q-k)).                              (4)

But (1)-(2) give

    H^(q-k)
      =(w-kappa)^(Delta(q-k)) J^(q-k).                   (5)

Therefore every fixed endpoint Magnus mode satisfies the original descent
lower divisibility with EQUALITY in its marked power:

    endpoint mode exponent = required descent exponent.  (6)

No genericity or coefficient choice is involved.

## Consequence

The local strategy

    classify endpoint mode -> compare only its marked (w-kappa) divisibility

cannot exclude a genuine fixed Magnus mode. The mode is designed by the
source-root scaling to saturate exactly that divisibility.

For the current p=6,q=9, Delta=7 branch, the first new mode is

    x^7 a_8 H^8.

Original descent at x^7 requires (w-kappa)^56; H^8 contains exactly that
power. Hence the x^7 local descent test is automatically compatible and gives
no contradiction.

## What remains useful locally

The preceding endpoint work is not wasted. It still proves:

* early remainder slices vanish or have very restricted shape;
* shallow root corrections lose w-degree;
* the endpoint polynomial target has no directions beyond composition tangent
  plus the fixed Magnus modes;
* the fixed coefficients of those modes are global constants, not new local
  parameters.

What it does NOT provide is a mechanism to remove the fixed modes using the
same one-end divisibility condition that generated them.

## Required next ingredient

Any continuation must use information not saturated by (6), for example:

1. relations among DIFFERENT fixed modes coming from the tail equations;
2. the post-scalar complex-constant ladder;
3. the opposite endpoint / global Laurent support of the remaining scalar
   carry;
4. the full finite-normalization boundary equations rather than only local
   marked divisibility.

This is a deliberate stopping rule: do not spend further effort trying to kill
H^(q-k) solely by reapplying the original marked power bound.