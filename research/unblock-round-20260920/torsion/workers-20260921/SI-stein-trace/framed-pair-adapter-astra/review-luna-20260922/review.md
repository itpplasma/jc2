# Independent audit: framed-pair adapter for the SI chart trace

22 September 2026.  Fresh Luna proof audit of the frozen Astra repair
packet.  I did not edit the author packet, `PLAN.md`, the proof graph, the
route ledger, or any status file.  This report is the only review artifact
created by this audit.

## Freeze and scope

The audited candidate is the exact `proof.md` named by `freeze.md`:

```text
base:       b5fa1b0a858a4ee63ffeeafbbfd7fbed67a96b32
proof SHA:  eaa0cdc36daca28bc60d5849ace6a368e432c19ae87fe3aba66395050a3f5ca3
patch SHA:  a96b8fa58605155f58d1379ec9e2449eafb38cae0192ef62ecb9246c15fda4c5
```

The local SHA-256 replay agrees with both recorded digests.  I read the
current `AGENTS.md`, `PLAN.md` P1-SI entry, the SI chart packet and all five
files in `SI-stein-trace/review-luna-20260922/`, the reviewed BGV chart
normal-form packet and review, the marked-cap source, and the repaired
marked-collar source.  The audit concerns only Claim F and its transfer of
the round-chart ordered pair to the actual source/plumbing boundary.  It
does not audit the round-chart linking identity, the contact adapter, or
Bridge B except for their stated dependency direction.

## Verdict

```text
VERDICT: REPAIR
```

The common-exhaustion/level-flow mechanism is sound after one relative
framing repair and one explicit resolution lemma.  The present text contains
an incorrect assertion in Section 1: a transition function between a local
finite-disk frame and a frame fixed on an infinity collar lives on an annulus
and need not have a logarithm.  Its winding is precisely the sort of relative
normal-framing information that cannot be discarded.  This is a repairable
gap, not a refutation of the level-flow construction, because the proof only
needs a relative Hermitian metric and the local `u` frame on `J`, not a global
frame simultaneously equal to both prescribed frames.

The other prerequisite that must be stated explicitly is the positivity of
the pulled-back round section: the common resolution must be chosen over the
source line at infinity, or the proof must include the divisorial-valuation
argument that every component of `E=Z\\X` maps into that line.  With that
lemma, both exhaustion coefficient lists are strictly positive.

## First bad bridge: relative frame extension in Section 1

The problematic passage is the claim that the normal trivialization fixed on
the infinity collar can be retained while imposing the finite chart `u` on
a smaller disk because “a transition unit on that disk has a logarithm” and
there is no winding obstruction on a disk.

The transition between the two prescribed frames is defined on the annulus
between the finite chart patch and the infinity collar.  A map

```text
annulus -> C^*
```

can have nonzero degree.  For example, the transition `z |-> z^k` on an
annulus has no single-valued logarithm for `k != 0`.  The degree is relative
Euler/self-intersection data of the normal line and is exactly what controls
the attaching slope.  Thus the printed frame interpolation cannot be used
to conclude that no cap slope changes.

This does not invalidate the intended construction.  Replace that passage
by the following relative metric lemma.

> **Relative metric lemma.**  Let `L -> Delta` be the actual complex normal
> line bundle of the cap disk, with its prescribed collar data near
> `partial Delta`, and let `J` be a smaller disk in the interior on which
> `u` is a complex normal coordinate.  There is a Hermitian metric on `L`
> which agrees with the prescribed metric on a boundary collar and for
> which the canonical divisor section has norm `const*|u|` on a smaller
> patch over `J`.

To prove it, start with the prescribed metric and multiply it by a positive
smooth function.  On the finite patch choose that function to be the
positive ratio which makes the local section norm `const*|u|`; near the
boundary set it equal to one, and interpolate using a partition of unity
(or interpolate its real logarithm).  Positive functions have no phase or
winding.  This changes the radius function only; it changes neither the
complex normal line, the fixed boundary collar, nor the cap attaching
slope.  The product strip over `J` is then defined directly by the local
frame `u`.  Its transition to the infinity frame is retained rather than
erased.  Tubular-neighborhood isotopy extension can be applied relative to
the boundary collar after this metric choice.

With this replacement, the later use of
`H_pl=-2 log|u|+constant` on `J` is legitimate, and the proof does not need a
global frame matching both regions.

## Dependency audit

### 1. Common resolution and full-boundary support

The rational identity map `V --> P2_source` is regular on `X`; its base
points are in `D=V\\X`.  Resolving it by blowups with centers in the full
boundary, and then resolving the finitely many curve ends, gives a smooth
`Z` with `p:Z->V`, `j:Z->P2_source`, and `E=Z\\X`.  The additional curve-end
blowups remain over the source line at infinity.  The proof's conclusion
that the maps are the identity on `X` and that no finite source point is
modified is correct at this scope.

One sentence is missing before the positivity assertion.  It should state
one of the following equivalent controls:

* choose the common resolution by a weak factorization relative to `X`, so
  every center and every exceptional component lies over
  `P2_source\\A2_source`; or
* for every divisorial component `E_0` of `Z\\X`, its valuation has a pole
  on at least one of `x,y`.  If both had nonnegative valuation, the
  valuation would have a center in `Spec C[x,y]=X`, contradicting that the
  center on `Z` is in `E`.  Hence `j(E_0)` is contained in the line at
  infinity.

This proves `j^{-1}(A2_source)=X` and therefore that `j^*Z_0` has strictly
positive order on every component of `E`.  The current assertion is true,
but the proof should include this short argument rather than use it as an
unproved property of an arbitrary resolution.

For `p`, since all centers are outside `X`, `p^{-1}(D)=E`; the pullback of
the canonical section of the effective full divisor `D` has positive order
on every component, including every exceptional component.  Thus in an SNC
chart the two functions have the claimed forms

```text
H_pl = -2 sum b_j log|z_j| + smooth,
H_rd = -2 sum a_j log|z_j| + smooth,
a_j,b_j > 0.
```

The finite `J` patch is not blown up: with
`h=max({q} union {k-N:b_k!=0})`, multiplying `[x:y:1]` by `u^h` gives a
nonzero homogeneous triple at `u=0` (the first coordinate is nonzero when
`h=q`, and the highest `y` term is nonzero when `h>q`).  This part of the
author argument is correct.

### 2. Simultaneous positive field and all marked ends

At an SNC crossing, the field
`-sum r_j partial_(r_j)` has positive derivative on both logarithmic
exhaustions once the chart is small.  At a smooth component the analogous
single radial field works.  At a resolved marked end with
`E={z=0}` and curve `{w=0}`, taking `- |z| partial_|z|` while fixing `w`
is tangent to the strict transform and has the same positivity.  The
resolved ends are finite and distinct, so the neighborhoods can be chosen
disjoint.  Cover them by tangent local fields and cover the remainder by
radial fields; a partition of unity preserves both positivity inequalities
and tangency.  On the smaller tube over `J`, use exactly
`V_*=-|u| partial_(|u|)`, fixing `c` and `arg u`.

For the round exhaustion, the highest radial exponent
`h=max({q} union {k-N})` gives a strictly positive leading term in
`1+|x|^2+|y|^2`, uniformly for `c` in compact `J`; the `x` term handles
the tied case `h=q`.  Therefore `dH_rd(V_*)>0`, while the selected metric
gives `dH_pl(V_*)=2` after normalization.  This part is valid once the
metric replacement above is made.

The phrase “tangency is linear” needs the stated cover choice: arbitrary
local fields not tangent to a marked end cannot be given positive weight on
that end.  The disjoint-end cover described above supplies the needed
condition.

### 3. Convex levels and the whole boundary

Let

```text
G_s=(1-s)(H_pl-L_pl)+s(H_rd-L_rd).
```

Because both functions tend uniformly to `+infinity` on the compact `E`,
and are bounded above on the complement of a sufficiently small boundary
neighborhood, the zero sets for all `s` lie in one compact annulus in `X`.
They are nonempty on each required radial ray after taking the levels
large.  The common field gives

```text
dG_s(V)=(1-s)dH_pl(V)+s dH_rd(V)>0.
```

Hence every zero set is a regular compact hypersurface.  On a neighborhood
of their compact union the vector field

```text
Z_s = -(partial_s G_s) V / dG_s(V)
```

is smooth.  A cutoff equal to one on that union and supported inside the
positivity neighborhood makes the field complete on `X`.  Along a point on
a moving zero set, the cutoff is one and
`partial_s G_s+dG_s(Z_s)=0`; uniqueness gives
`Phi_s({G_0=0})={G_s=0}` for the *entire* level set, including any
additional components.  The compact support fixes the unbounded side, so
the boundary orientation and compact side are preserved.

No connectedness assumption on an abstract boundary graph is being used.
This is a valid source-level isotopy argument.

### 4. Marked pair, strip, and framing

On the `J` tube, `Z_s` is a scalar multiple of the radial field.  Thus it
fixes `c` and `arg u` and maps each fibre circle at `c_i` to the corresponding
circle on the other level.  It also maps the entire strip over the path from
`c_0` to `c_1`, not merely its endpoints.  Since the angular normal
coordinate is fixed, no additional `u`-phase twist is introduced in this
local strip.  The framing statement therefore follows after the relative
metric repair: the cap's fixed boundary transition is left untouched, and
the local pair/strip is transported by one ambient flow.

All other ends of `C_0 union C_1` have been included before the flow.  After
embedded resolution they are distinct transverse axes, and tangent local
fields carry their labelled intersections from one level to the other.
The explicit four-component control in the author packet is correctly
respected: the proof never identifies the full link with only the two
marked components.

The flow is an isotopy from the identity in the original complex-oriented
source.  It preserves orientation.  Positive `arg u` orientations at both
endpoints are transported together; replacing `u` by `t=1/u` reverses both
component orientations, which leaves their linking number unchanged.  No
ambient mirror is introduced.  Thus, conditionally on the marked cap
convention, the round-chart linking integer equals the actual pair linking
integer.

## Actual source/cap applicability

The adapter is not a theorem for an arbitrary affine surface or an abstract
sphere boundary.  It applies when all of the following are supplied by the
actual source/cap contract:

1. `X=Spec C[x,y]` is the literal open source in a smooth finite
   normalization `Y`, with the single smooth missing prime `M=A1` and its
   one-ended compactification `Mbar=P1`;
2. the marked compactification `V`, full SNC boundary `D=B union Mbar`, and
   actual cap disk `Delta` are available, with the prescribed source
   orientation;
3. the reviewed BGV local chart is on a neighborhood of the selected
   component over the compact disk `J`, and the cyclic-cover map is actually
   biholomorphic there, so `u` is an honest normal coordinate in `Y`;
4. the chart trace packet's `e`, Chern class, and cap generator refer to
   this same `Y`, same `M`, and same fibre circles.

Under these hypotheses, Claim F supplies the missing source-to-plumbing
framed-pair map, after the two repairs above.  The one-prime smooth
residue-one marked-cap contract is therefore a valid conditional consumer
of the chart identity.

The applicability is not automatic for the special/nonprimitive infinity
frontier.  In particular, the proof does not construct the marked cap,
prove smoothness of `Y`, prove residue degree one, or supply the single
missing-prime source entrance for an arbitrary `m'>1` special-infinity
source.  Those are separate source hypotheses/Bridge-B obligations.  It
also does not cover singular normalizers, higher residue degree, several
missing primes, or a merely unlabelled link-at-infinity diffeomorphism.

## Conditional suffix and exact reopening

After the relative metric/frame repair and the explicit
`j^{-1}(A2)=X` lemma, the following suffix survives:

```text
round chart ordered pair and local u-strip
    -> actual S_R ordered pair
    -> Theorem-S plumbing boundary ordered pair
    -> n_actual = w(beta_M)-q-e
    -> n_actual + |<c1(TY),Sigma>| = sl(beta_M)-1,
```

The separately reviewed Legendrian-to-transverse adapter can then be used at
its own scope.  Claim F still does not compute the special-infinity
branched-cover value `n+e` and does not give universal JC2 coverage.

```text
REVIEWED SCOPE:
  exact smooth one-prime residue-one marked source/cap contract, conditional
  on the corrected relative metric lemma and source-resolution positivity
  lemma

FIRST BAD BRIDGE:
  Section 1's claimed logarithm/frame interpolation between the finite `u`
  patch and the fixed infinity collar; annular winding can be nonzero

REPLACEMENT:
  interpolate positive Hermitian metrics, never the relative phase/frame;
  retain the boundary transition and use the local `u` frame only on `J`.
  Add the divisorial-valuation proof that every common-resolution boundary
  component maps to the source line at infinity.

CONDITIONAL SUFFIX:
  the common positive-field level flow, whole-level-set equality, labelled
  end transport, local strip preservation, and orientation/linking transfer
  are valid after those repairs.

NON-CLAIMS:
  no automatic special-infinity cap entrance, no Bridge-B computation, no
  multiple-prime/higher-residue/singular extension, and no universal JC2
  conclusion.

REOPENING CONDITION:
  an author revision with the relative metric lemma and the explicit common
  resolution/positive-coefficient lemma, followed by fresh review of the
  exact revised bytes.
```
