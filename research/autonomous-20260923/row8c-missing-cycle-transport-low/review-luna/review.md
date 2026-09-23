# Independent Luna review — same missing cycle from cusp to infinity

23 September 2026. Fresh independent review; author proof, checker and authority
files were not changed.

## Frozen inputs

* Frozen base: `616c3f5845b28492067a7131d5a6bee8bb490463` (present in Git and an
  ancestor of the checkout inspected).
* Candidate proof SHA-256:
  `ba92f15ea93692f3bab81747bc67320f7944a055b85c22fbf7d299a31af83eb0`.
* Checker SHA-256:
  `90784a0b4bd81754d15141272ae3cb1bcccba6c0ee3032904f1d43204d0f6a42`.
* Candidate patch SHA-256:
  `bb506d47eab72b2aa71803994d58aea2ab637959ef036a0b3157286ce6c79eaf`.
* Every listed dependency hash in `freeze.json` matches the inspected bytes.
  The proof and checker hashes match `freeze.json`; the current checkout
  contains later commits, but the frozen base remains an ancestor and the
  listed dependencies are unchanged.
* Additional target-marking source checked for the specific leaf:
  `research/coord-20260922/w10r3-row8c-source-linking-transfer/proof.md`
  SHA-256 `756caa97341fde12d28e8d973010c39bff65300542d25f2e8c0426b1ba0f92e9`;
  its `review-opus/review.md` SHA-256
  `d675cb2237b10983b7844d05ecfcc0e02d49739ad75f24ea22e85b3b87dfb30e`.

## Verdict

**PASS-WITH-SCOPE** for the restricted-monodromy transport theorem and the
cuspidal e=3 local-centre application. The target-side consequence for a
lifted piece is valid **when the fibre on the target peripheral torus is the
specified positive weighted (2,3) class**. In the specific separated
w9r3 (N)/(1,9) leaf, that marking is supplied by w10r3 §2 and its independent
review: the positive weight action gives `[h_1]=(6,9)=2[l_x]+3[l_y]` under
the leaf's orientation. Thus the stated leaf cannot attach along this cusp
with `o=3`. This does not establish the marking for an arbitrary full link
from the isolated component hypotheses alone, and it does not prove row 8c
or JC2.

I found no invalid bridge in the claimed same-`S_M` crossing transport.

## Reconstruction of the transport

The global degree-(2,3) presentation gives, after affine target changes,
`C=(t^2,t^3)` with its sole finite singularity at `t=0`. On every compact
annulus away from zero the explicit map

```text
Phi(t,z)=(t^2,t^3+z)
```
is a one-to-one normal tube for sufficiently small relative radius: its
Jacobian is `2t`, and the only possible duplicate has labels `t,-t` with
normal-coordinate difference `2t^3`. Shrinking separately on the finite
compact paths avoids any unsupported uniform-tube assertion.

Because `M -> C^nu` is an isomorphism, it selects one point over each smooth
parameter value. The nearby e sheets form the meridian orbit belonging to
this same prime. Along a compact path the finite map separates this orbit
from the other points over the core and from other missing primes. Thus the
chosen tube transports the set `S_M`; it does not transport the entire
retained sheet set through arbitrary crossings.

At a cross-component puncture, take a neighborhood of its point `q` on `M`
that avoids the other missing primes. The selected local component is finite
and connected. Off `C`, all its points lie in the original etale source, so
it is an unramified cover of the bidisc complement of the smooth disc `C`.
That complement has fundamental group `Z`; the selected component has degree
e, as seen at the generic point of `M`. Its covering is the subgroup `eZ`,
and its unique normal completion is `(s,w) -> (s,w^e)`. The other target
component has no branching on this selected cover and can be filled, even
when it is tangent at the crossing. Hence the crossing loop acts trivially
on `S_M`. This is compatible with the Fable retained-sheet crossing control:
that control follows sheets near a different missing prime and does not
supply the selected M-local component used here.

Using a single tube and its connectors, the annulus relation therefore
identifies the outer and inner section-loop actions after restriction to
`S_M`; it makes no claim about the ambient permutation action. In the same
normal frame the positively oriented weighted loop has class
`lambda_a m^3` at both ends. The inner weighted loop is the trefoil centre.
The `+3` correction is present at both ends, so it cancels in the restricted
comparison. The winding check from `f(Phi(t,z))=z(2t^3+z)` is consistent with
this framing. I checked the local sign convention against the reviewed
w10r3 leaf marking, where the positive weighted orbit is the positive
`(2,3)` fibre.

## Local cusp and consumer

The unchanged LC-normal/lens review applies: the actual cusp point has
meridian type `(3,1^a)` and a lens link because the actual normalizer germ is
in the reviewed cyclic-quotient scope. The centre constraint gives `c=1`
when `a>0` and excludes `a=0` under the lens cone-count bound. Thus `a=1,
c=1`; the cusp centre fixes the entire selected three-letter cycle. The
transport above then makes the weighted infinity fibre act trivially on
that cycle.

For a connected cover of the marked Seifert piece, the fibre is central, so
its permutation has constant orbit length on the connected piece. The orbit
length on the M-boundary component is one, hence that piece has `o=1`. The
specific (N) leaf has `e=3,o=3`, so it is excluded when attached to the
cuspidal component with the checked positive weighted-fibre marking.

## Controls and computation

* **C/285:** the construction uses an explicit normal tube, one frame, and
  one connector system; it does not use arbitrary independently chosen
  conjugations.
* **Fable retained-sheet crossing control:** respected as above; no global
  component-curve cover or omitted crossing factor is asserted.
* **C3 dimension control:** the argument uses a plane curve tube and its
  trefoil link in a 3-sphere. The cited three-dimensional normalization
  control has a surface branch set and a 5-sphere link at infinity, with no
  corresponding plane-curve peripheral JSJ fibre. It does not realize the
  hypotheses.

I reran the exact finite oracle with `timeout 120`; it reports 24 transitive
four-letter B3 actions of meridian type `(3,1)`, all with identity centre.
This supports the local combinatorial calculation only; it is not a proof of
the geometric cover or the global transport. The script's
`extra_meridian_mutation_nontrivial` flag is only backed by the assertion that
the meridian is nonidentity, so I do not count that field as an independent
mutation test. The analytic `+3` framing computation is elementary and does
not depend on the enumeration.

## Scope boundary

The restricted-action identity is established for the actual selected prime
under the stated global normal form, residue-one, `e=3`, and isolated-cusp
hypotheses, including cross-component punctures away from the cusp. A full
link can have other JSJ geometry; therefore the component hypotheses alone
do not identify every target JSJ fibre with this weighted class. The
w9r3 (N)/(1,9) leaf does have the required marking in the reviewed
w10r3 target model. No uniform `o=1` statement, nodal case, general row-8c
exclusion, or inverse identity follows.
