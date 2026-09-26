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

This Q4-specific packet does **not** construct the requested Stein relative
handlebody or prove a Stein inequality. It assumes (rather than derives from
the Keller source) smooth `Y`, exactly two reduced missing `A1` divisors with
`(f_i,e_i)=(1,2)`, a common marked collar/tube with common `u,A_0`, the literal
`(4,14)` end and `C_(2,13)(T(2,7))` recognition, one transitive degree-nine
action, and simultaneous restoration to source `S^3`. Its output is a
topological boundary/cover calculation and gives no Stein structure,
relative Stein intersection form, or Chern pairing for this noncoprime case.

There is a relevant archived **AUTHOR-PROOF** for a different, narrower
two-prime contract: `research/frontier-prompts-20260921/R1-TUBE/multi-prime-stein-e7d79aad-astra/proof.md` at archived commit
`1d158120919107a036054249cea324539d4253e7`. It explicitly builds one
simultaneous actual two-component trace and uses its full linking lattice and
the original complex Chern class in Stein adjunction. Its hypotheses include
a smooth actual normalizer, exactly two smooth missing primes of residue
degree one, and a complete curve with coprime degrees `2<=r<s`. Its README
marks independent reconstruction of the new two-prime bridges as the first
open implication; it is not an independent review or a promoted exclusion.
It does not cover the noncoprime `(4,14)` end, more than two missing primes,
or the assumed Q4 contract. Thus actual multi-prime handlebody construction
is possible at an author-candidate level in that coprime scope, while the
assigned noncoprime source adapter remains blocked.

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

## Controls against over-transfer

- The exact Q4 branch-count/source-filter packet gives a `(4,14)` finite
  singularity carrier (two cusps, eight nodes, one tacnode) and scalar ledger;
  its own statement says it does not construct a Keller source. It therefore
  does not supply the smooth normalizer, two missing divisors, common collars,
  or simultaneous filling assumed above.
- The independently reviewed I=2 route-kill shows that scalar source counts
  plus separately realizable local germs do not force the one-prime
  `SP1/SP3` conclusion: the example is deliberately not glued into a global
  cover and is not an actual Keller source. It blocks that scalar inference,
  not the existence of a global source.
- The archived simultaneous two-prime Stein author proof is restricted to
  coprime complete-curve degrees and requires a fresh independent
  reconstruction. Since `gcd(4,14)=2`, its proposed Stein conclusion cannot
  be transferred to this end even if the boundary lattice formulas are
  accepted.
- The earlier Q3 two-prime filling audit found its first bad bridge at
  identifying the Q3 alpha carrier with the actual-source I=2/two-prime
  contract; the replacement finite triple-point control excluded that
  carrier. This is a warning against treating formal cable/link arithmetic
  as source admission, not a counterexample to the conditional Q4 calculation.

These controls falsify the available routes from scalar source counts or a
formal multi-component boundary to the required Stein attachments. They do
not establish a universal no-go theorem for all actual multi-prime sources.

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

The conditional packet and its review were untracked workspace evidence at
this freeze and are not part of base `89c3862`; hashes are recorded in
`freeze.json`. The two previously absent inputs were recovered exactly from
archived commit/path pairs recorded there. The simultaneous Stein packet is
an author proof, not independently reviewed; the I=2 route-kill proof has an
independent pass with scope. The Q4 source-filter proof/review and Q3 filling
review are local controls. The project mathematical contract's trace rule is
observed: an outgoing boundary or intersection determinant alone is not a
Stein filling, and no one-knot inequality is summed over this link.
