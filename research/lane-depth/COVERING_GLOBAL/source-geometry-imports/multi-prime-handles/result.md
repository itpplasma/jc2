# Multi-prime relative handlebody: exact conditional boundary result and block

25 September 2026. Frozen base `89c38626386f21f571971dd9279c9006487d414e`.

## Result

The available same-source calculation is the conditional two-prime packet
`research/coord-20260922/bp1-r6-multi-prime-cap/proof.md`, independently audited
with verdict PASS under its full simultaneous contract in
`review-luna-low/review.md`. It correctly avoids treating the two missing
primes as two separate Keller sources. It constructs their common peripheral
maps, simultaneous filling equations, and shared splice edge lattices from one
degree-nine action.

This does **not** construct the requested Stein relative handlebody or prove a
Stein inequality for it. The packet assumes (rather than derives from the
Keller source) smooth `Y`, exactly two reduced missing `A1` divisors with
`(f_i,e_i)=(1,2)`, a common marked collar/tube with common `u,A_0`, the literal
`(4,14)` end and `C_(2,13)(T(2,7))` recognition, one transitive degree-nine
action, and simultaneous restoration to source `S^3`. Its output is a
topological boundary/cover calculation. In particular it gives no Stein
structure on the complementary trace, no relative intersection form with a
Stein orientation, and no Chern pairing. The primitive two-prime Stein adapter
cited by that packet has a coprime-end hypothesis and does not cover
`gcd(4,14)=2`; the packet itself explicitly declines that transfer.

## What genuinely couples the primes

Under the packet's extra contract, both cap tori map in one target frame by
`m_i -> 2m_1`, `lambda_i -> -ell_1-24m_1`. The source-link longitude relation
therefore gives, for `i=1,2`,

```text
2 = -24 (nu_i + lk(K_i,K_(3-i))) + sum_a lk(K_i,R_a).
```

The mutual-linking term is forced by simultaneous filling and is absent if
one incorrectly treats each cap as a one-component source link. The same
action also gives each splice edge one common lattice `L_U` on the cable and
companion sides, with both lifted fibre slopes retained. These are real
joint relations unavailable from merely repeating a one-prime argument.

They do not yet give an exclusion. The restoration equations leave the
framing integers `nu_i` and retained/mutual linking numbers undetermined; the
review explicitly makes no contradiction claim and computes no actual action
or edge orbit list. The edge-lattice determinant formula is conditional and
contains action-dependent fibre orders. There is no derived positive or
negative definite Stein form to which an adjunction or cap inequality could
be applied. Thus the new joint information is presently a boundary ledger,
not a stronger numerical cap bound.

## Exact block and next discriminator

**Block:** no actual source-to-Stein-handlebody adapter for several missing
primes is established. The first failed transfer is applying the one-prime
cap contract separately to each missing divisor; deleting one divisor does
not produce another original-plane Keller source. The reviewed conditional
two-prime topology is valid, but its simultaneous source contract is not
admitted by the cited Q4 scalar/source-count controls. The `(4,14)` case also
falls outside the cited primitive coprime Stein adapter.

**Next discriminator:** produce one actual Keller source satisfying the
simultaneous smooth marked-collar contract (or a theorem deriving a weaker
contract from the Keller hypotheses), then construct the oriented relative
trace from its actual attachments and calculate its framing matrix and
`c_1` pairing. Evaluate the joint longitude/linking equations and shared edge
lattices on that same action. Without these data, summing single-knot cap
inequalities is invalid, while the current joint equations remain
underdetermined.

No claim is made that the conditional two-prime adapter is impossible, that
all multi-prime handles reduce to this `(4,14)` example, or that a joint
intersection form can never improve the single-prime bounds.

## Provenance

The conditional packet and independent review were present as untracked
workspace evidence at this freeze and are not part of base `89c3862`. Their
hashes are recorded in `freeze.json`. The cited primitive Stein-adapter path
and two-prime filling review are absent from the current workspace, so no
stronger statement about their proofs is inferred here. The project
mathematical contract's trace rule is observed: an outgoing boundary or
intersection determinant alone is not a Stein filling, and no one-knot
inequality is summed over this link.
