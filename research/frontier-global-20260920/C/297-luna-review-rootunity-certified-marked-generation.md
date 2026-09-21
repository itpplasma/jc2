# Independent hostile review: certified root-of-unity marked generation

Date: 2026-09-21.  Reviewer: Luna.  Scratch only; no repository state was
changed or promoted.

## VERDICT

**PASS, scoped to the literal primitive-cube-root (3,5) pair and the stated
complete-source consumer.**  I found no invalid load-bearing bridge in the
Rouché-to-braid certificate, the positive-crossing/right-Artin convention,
the inverse-monodromy word reduction, or the C/273 source composition.

This is not a result about arbitrary unions, all quartics, or JC2.

## Frozen inputs and hashes

The review is frozen at `fbdcb74d15f3780740f0aebf6ee37d92ff2d46cf` (which
contains `aa89ceff2ecbc72a733a1150f559880c31f4b004`).  The relevant file
SHA-256 hashes are:

* `02-certified-marked-generation-and-source.md`:
  `082ef128988c1f54fd49920915c58b49dbfba4a2bf6209d7765a01ef7675b82f0`.
* `certify_paths.py`:
  `fb9a318446bbabe372b3173c49f698c57adfd5db25804c49950308080fea1bc0`.
* `check_marked_generation.py`:
  `ee47d46ca4ec70ffefa11075fde7c841e2c9386c30be8b8e1a84f3c53e2fa4ce`.
* `check_certificate_controls.py`:
  `2cf741e02975c7df6a44d447a5e0fbc0e6272af635ab2db32674a12d25c8c55b`.
* generated table (regenerated, not trusted as an input):
  `8f22ebea810d1a8953c1c7719ea92c9b97f45bde0a26e3b32a622ca8e48a35e7`.

Consumed source-review objects were checked at the same immutable tree:
C/273 Git blob `e32ce42fd787fe9ba36470e7dba5d45e4d660ea0`, content SHA
`71726712defcafb938db166ea43ff788dcfccba7cfad8485ce40ba398cd7641f`;
C/274 Git blob `7871c62607bd70df74821a8112b975f3a5f467fc`, content SHA
`1768641db15718a1bc10c0b4915959afb4e788a3794d599a22e93b3aa7a155d2`;
C/190 Git blob `618f3f0c6331c9961308dee474ffba99684a9a94`, content SHA
`cccecfd682a83acd98513594136f3f823e4f36c00018d96155ac56cc1ce490dd`.
The last object is specifically the C/190 nodal-contact review file; its
label should be understood as a reviewed geometry calculation, not as the
raw original C/190 packet.

## Geometry and exact certificate

The target change is correct.  From

`F_a=5a^6x-9a^5y+135a^3x^3+729x^5-729y^3`,

with `X=-cx`, `Y=3cy`, `c^2=-27/4`, one gets

`c F_a(-X/c,Y/(3c)) = 4Y^3-3a^5Y-T_5(X)`,

where `T_5=16X^5-20X^3+5X`; the target linear Jacobian is `81/4`, hence
nonzero.  For `a=1,zeta`, the two factors have coefficients
`alpha=1,zeta^2`.  Their finite discriminants are `432(1-T_5^2)` and
their common finite roots occur exactly at `T_5=0`.  The identity
`T_5^2-1=(X^2-1)(16X^4-12X^2+1)^2` gives the stated four intrinsic-node
values per component, five transverse mutual values, and smooth endpoint
vertical tangencies.  The C/190 calculation independently verifies no
additional affine singularity or triple point.

I replayed the frozen generator from an archive of fbd, then the verifier,
the word checker, and the mutation controls.  All exited zero: 222, 257,
319, and 457 certified segment counts (1255 total), certificate hash above,
91 exact action/word assertions, and 39 boundary/mutation controls.  The
replay is evidence for the exact implementation; the mathematical check is
the following.

For each segment, `variation_bound` is the exact Taylor majorant for `T_5`,
the l1 norm is an upper bound, the max-coordinate norm is a lower bound,
and the displayed Rouché margin dominates residual, coefficient uncertainty,
variation, and cubic nonlinear terms.  The endpoint R/4 disk is nested in
the preceding disjoint disk.  Thus each disk carries exactly one root for
the whole segment.  Straight interpolation inside these disjoint disks gives
a configuration-space homotopy from actual roots to the rational centre
motion.  A sufficiently large outer fibre disk, fixed boundary, and one
common basepoint then give the same based braid, not just a numerical word.

The initial colour order is `B,A,A,B,B,A`; x4 and x6 are therefore positive
smooth meridians of opposite components.  A standard fixed outer fibre
basepoint (for example `Y=5`) and disjoint access arcs can be chosen outside
the certified root disks.  This is the standard disk-frame construction
implicit in the packet's “usual geometric meridian basis”; no arbitrary
unrelated whiskers are needed.

## Sign, action order, and inverse guard

The sign bridge passes an independent primary-convention check.  In the
installed Sage `braid_from_piecewise`, a two-strand path in which the
left-to-right strand passes below its neighbour returns `s`; swapping upper
and lower returns `s^-1`.  Sage's `MappingClassGroupAction` independently
prints

`x1.s=x1*x2*x1^-1`, `x2.s=x1`,

which is exactly the packet's right Artin action.  Multiplication by
`1+i/4` is orientation-preserving, so the packet's projected crossing sign
has the same positive convention.  This rules out the principal possible
inverse/mirror failure.

The checker composes chronological substitutions in the right order, checks
both inverse compositions, and checks equality with the reversed-negated
word action.  Using inverse relations is legitimate: in the quotient by
`phi(x_i)x_i^-1`, the quotient map satisfies `q phi=q`, hence also
`q phi^-1=q`; the converse is identical.  This is an algebraic normal-
closure equality, not an assumed reflection.

## Independent finite word reduction

A separate tuple-based free-group implementation reproduced the exact first
bridges:

`E+ : x5=x4, x3=x2`;

`M` at index 3 gives `x4^-1 x2^-1 x4 x2`, and `S` at index 1 gives
`x4^-1 x1^-1 x4 x1`.  After deriving those commutations, the E- relations
have one occurrence of x1 and x2 respectively and only x4,x6 otherwise.
With `d=x4`, `f=x6`, solving gives exactly

`U=f d f^-1 d^-1 f^-1 d^-1 f d f^-1 d^-1 f^-1`,

`V=U d^-1 f d`, `x1=U d U^-1`, and `x2=V f V^-1`.

Thus x3 and x5 also lie in `<x4,x6>`.  Cancellations are only across the
two explicitly derived commutations; no unknown conjugacy or abstract label
identification is used.  These are original positive slice meridians, not
new abstract Tietze generators.

## Affine van Kampen and C/273 source composition

The product is monic in Y with constant leading coefficient.  Hence the
fixed-polynomial affine Zariski--van Kampen presentation has a generic
six-puncture fibre and finite discriminant relations, with no finite-base
escape or projective-infinity relation.  The four displayed based polygon
loops need not generate the base puncture group: their valid relations already
express every six fibre meridian in `<x4,x6>`, and adding the remaining
actual relations only takes a quotient, preserving generation.

For the four loops, `|X|<3/2` and `|T_5(X)|<=393/2`; every root has
`|Y|<4`.  A constant section at `Y=5` therefore extends over the disk
containing each loop and its contraction, making these actual affine
van-Kampen relations in one frame.

C/190 supplies a connected complete nodal pair with two A1-normalized
components, four intrinsic nodes on each, five transverse mutual nodes, and
no triple point.  C/273's original-source Euler ledger gives, for any
complete Keller source of degree `mu>1`,

`d_A+d_B=mu+1`, `R_A subset Fix(rho(x6))`,
`R_B subset Fix(rho(x4))`, and `|R_A intersect R_B|>=1`.

The retained sets are in the same actual frame as the two marked meridians.
The pinned C31/C126/C201/C262 interfaces (including the actual source,
no-isolated-omission and retained-label conditions) are the only source
inputs here; no abstract source is reconstructed.  A sheet in the
intersection is fixed by x4 and x6, hence by the whole actual complement
action because those meridians generate it.  Connectedness makes that action
transitive, contradicting `mu>1`.  This composition is faithful to C/273--
C/274 and does not infer completion from a leaf PASS.

## FIRST BAD BRIDGE

None in the reviewed scope.  Minor exposition repair recommended for any
promotion: state explicitly that the common fibre basepoint is chosen at a
constant outer Y-value and that its access arcs are fixed under the enclosing
disk isotopy.  The packet already supplies the standard construction, so this
is not a new mathematical hypothesis or a failed implication.

## CONDITIONAL SUFFIX THAT SURVIVES

The exclusion is valid only for the literal transformed primitive-cube-root
pair when it is the **complete** reduced nonproper divisor of an actual
polynomial Keller source, and only for `mu>1`.  It does not exclude arbitrary
root-of-unity or nodal unions, and it does not use or prove any projective
infinity-contact theorem.

## NON-CLAIMS / REOPENING CONDITION

No all-quartic, higher-degree, unrestricted-JC2, abstract group-fingerprint,
or Keller-source construction claim follows.  Reopen only if the pair,
common based fibre frame, braid sign/action convention, or actual-source
C31/C126/C201/C262 interface changes; otherwise the scoped packet is ready
for coordinator integration.
