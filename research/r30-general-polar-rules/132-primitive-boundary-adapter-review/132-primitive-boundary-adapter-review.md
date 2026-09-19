# Independent review: finite-target boundary and primitive adapter impossibility

19 September 2026. This is a bounded PB-1/PB-2 audit of
`frontier-survivor-gluing-20260919/03-primitive-boundary-adapter-impossibility.md`.
It checks the valuation/properness obstruction, the claimed multi-boundary
replacement, the exact adapter scope, and the named countercontrols. It does
not audit the Mondal literature theorems, prove a multi-boundary key-form
criterion, or advance the unrestricted JC2 claim.

## Frozen inputs and verdict

The packet was read at
`HEAD=f89ed356a9dffd053dde38307a305582271547e6`.

| input | SHA-256 |
|---|---|
| `frontier-survivor-gluing-20260919/03-primitive-boundary-adapter-impossibility.md` | `ec9f2d42d248bf7cea284e46d6c95fff80c9625db008ac933f88921525fb9432` |
| `frontier-native-fiber-trace-20260919/02-finite-normalizer-and-surface-control.md` | `8cd6b36d00cd0401b7d520f3661cac2bd99966912e0a0fc9bfc98796b3ee3faa` |
| `frontier-survivor-gluing-20260919/01-retained-ideal-localization.md` | `54a292126be86bd6c8a9c747c9d20ba9581517048f005c543937a71124b9b985` |
| `frontier-survivor-gluing-20260919/02-node-normal-form-and-cusp-obstruction-boundary.md` | `54a4877d2dd7150fcbf1ecf0b2c063646c74175d5de7f0bc66cbac3f411b09b6` |
| `124-retained-sheet-review/124-retained-sheet-review.md` | `9be4bb5c7ae4ca21f6e3393fe90703929c33ba1a7d9de59147c46c14d4e6952e` |
| `126-trace-ideal-review/126-trace-ideal-review.md` | `2976ca0dbeb260fbfac76104f7b65d075021202a3838226586ea5d0fc418a68d` |
| `128-key-form-adapter-review/128-key-form-adapter-review.md` | `da72c86725befe6571ca5bde6d5039a4287177c7534615bffd92f8fc775c6806` |

`PLAN.md`, `docs/proof-graph.yaml`, `docs/route-ledger.md`, and
`scripts/frozen-checks.yaml` had concurrent worktree changes; this review did
not edit them.

VERDICT: PASS WITH SCOPE

The sole-boundary obstruction is valid under the packet's standard meaning of
a normal finite-type proper algebraic surface containing the *same* source
plane as an open subset. The canonical completion of the finite normalization
over target `P^2` is also correctly multi-boundary. The result does not rule
out a different pole valuation, a source-changing polynomial-curve adapter, or
a future key-form theorem designed for all boundary components.

## Reviewed claim and inputs

For an actual Keller pair set

~~~text
A = C[P,Q] subset B = C[x,y],  L = Frac(B),
S = integral closure of A in L,  Y = Spec(S),
X = Spec(B) = A2 open in Y.
~~~

The finite-normalizer input supplies `Y -> Spec(A)=A2` finite and normal, and
the missing prime divisor `E` is a height-one boundary divisor of `Y` not
contained in `X`. Since `P,Q` belong to `A`, they are regular on `Y`; hence

~~~text
v_E(P) >= 0 and v_E(Q) >= 0.
~~~

The generic image of `E` is a finite-target affine curve. This is the relevant
valuation category: it is not a divisor over the target line at infinity.

## Valuation/properness theorem

The proof of the packet's theorem is sound. Suppose a normal proper integral
surface `Z` contains the same `X` as an open subset, `Z-X` has only the one
height-one component `E'` (isolated codimension-two boundary points are
allowed), and `v_E'` is `v_E` up to a positive normalization. The nonconstant
regular function `P` on `X` has no pole at the generic point of `E'`, by the
nonnegative valuation above. It has no pole at any height-one point of `X`,
because it is polynomial there, and there is no other boundary height-one
point.

For a normal noetherian integral surface, the height-one intersection
description of the structure sheaf therefore puts `P` in `Gamma(Z,O_Z)`.
Properness over `C` makes the global regular functions on the proper integral
surface equal to `C`, contradicting the nonconstancy of `P`. A pole hidden at
a codimension-two singular point cannot evade this argument on a normal
surface. The proof does not need smoothness, Q-factoriality, a projective
embedding, or an intersection-number estimate.

The same argument gives the stated necessary test for any divisorial
valuation `v` of a proper normal one-boundary compactification of the same
source plane:

~~~text
v(b) < 0 for every nonconstant b in C[x,y].
~~~

The strict sign is necessary, not merely positivity on `x` and `y`: a single
nonconstant polynomial with nonnegative value would extend to a global regular
function. A polynomial source automorphism preserves the set of nonconstant
source polynomials, so it cannot remove this obstruction. A target polynomial
change also leaves the target components regular in `A` and does not alter the
finite-target sign test.

## Multi-boundary replacement

The proposed replacement is also valid. Keller algebraic independence makes
`L/C(P,Q)` finite. Normalizing the target `P^2` in `L` gives a proper normal
surface `Ybar` and a finite map

~~~text
Ybar -> P2,       preimage(A2) = Y.
~~~

The second equality is localization of the integral closure, so it is the
same finite normalization used above. The closure of `E` is distinct from the
divisors over the target line at infinity: its generic point maps into the
finite target plane. A common algebraic resolution of `Ybar` and the source
`P2` exists in characteristic zero and retains their common function field;
this is an algebraic birational-resolution statement, not an assumed
analytic contraction.

The pullback of the target line at infinity is ample on `Ybar`, since the map
is finite. Its pullback to a smooth common resolution is nef, big, and
semiample. The section ring is genuinely finitely generated: after a
birational resolution of the normal `Ybar`, the pushforward of the structure
sheaf is the structure sheaf, so the section ring agrees with the ample
section ring downstairs. Finally, `P` is nonconstant as a rational function
on the proper model. Since it is regular on `Y`, its polar divisor must have a
component over target infinity, and therefore at least one boundary divisor
other than the finite-target `E` is forced.

This proves a genuine algebraic common model with multiple relevant boundary
types. It does not make the discarded components contractible while keeping
the same source and finite-target valuation.

## Exact scope and first open bridge

FIRST BAD BRIDGE: none inside the PB-1 valuation/properness theorem or the
PB-2 multi-boundary replacement. The first downstream open implication is
using this negative result as if it excluded *all* primitive key-form or
polynomial-curve adapters, or applying a one-boundary key-form criterion to
`Ybar` after suppressing the other boundary divisors.

The theorem rules out exactly this adapter class:

~~~text
same X=A2 as an open subset
 + one proper normal boundary curve
 + boundary valuation equal (up to scale) to a finite-target missing divisor.
~~~

It does not rule out:

* a different divisorial valuation for which every nonconstant source
  polynomial has negative value;
* a source-changing or separately certified polynomial-curve adapter whose
  valuation is not the finite-target valuation `v_E`; or
* a key-form/algebraicity theorem formulated for the complete multi-boundary
  model.

Conversely, if a proposed alternative adapter is source-faithfully reduced to
the displayed sole-boundary class, the nonnegative value of `P` is already an
exact adapter-failure certificate. A future use of the primitive key-form
criterion must therefore supply either the strict valuation test for its new
pole or a complete source/curve bridge; passing coordinate-weight checks is
not enough.

## Countercontrols and surviving suffix

The controls are correctly kept outside the theorem's hypotheses:

* The `Y_a` affine plane-open surface has an explicit one-line complement and
  useful canonical-boundary data, but no finite map to `A2` that is etale on
  the embedded source plane has been supplied. It is not an actual finite
  Keller normalization and cannot refute the obstruction.
* The cubic cusp cover in the survivor-gluing packet has source
  `A2` minus a ramification curve and a nonconstant Jacobian. It is a control
  for local cusp/monodromy behavior, not the same source `X=A2` and not a
  Keller counterexample to the properness argument.
* The cyclic ordinary-node models and the retained/missing local intersections
  are compatible controls. The theorem excludes a sole proper boundary, not
  every local node, cusp, or retained-divisor configuration.
* Reviews 124 and 126 support the finite-normalizer, retained-divisor, and
  trace interfaces at their stated scopes. They do not supply the missing
  primitive adapter. Review 128's alternative all-branch polynomial-curve
  route remains open exactly as stated.

The conditional suffix that survives is the multi-boundary programme: work on
the algebraic common resolution while retaining all finite-target and
target-infinity divisors, or prove a separately source-faithful alternative
adapter. No coefficient-sensitive contradiction follows merely from the
nonexistence of the optional sole-boundary finite-target model.

## Non-claims and reopening condition

This review does not audit the cited Mondal theorems, classify all proper
compactifications of `A2`, prove nonexistence of all polynomial-curve
realizations, or close the multi-boundary key-form route. It does not promote
the packet to a JC2 proof.

REOPENING CONDITION: provide a proposed adapter's exact boundary valuation,
source embedding, all branches, and coefficient-preserving map. If it is the
finite-target valuation on the same source with one proper boundary, apply the
short nonnegative-polynomial certificate above. If it uses another valuation
or multiple boundaries, supply the corresponding theorem/bridge before any
key-form obstruction is consumed.
