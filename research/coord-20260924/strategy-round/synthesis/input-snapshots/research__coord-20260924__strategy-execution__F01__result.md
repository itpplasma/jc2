# F01 — finite fibres in a completion of the full normalizer

24 September 2026. **MODE: DISCOVER/FALSIFY.** The source map forces the
finite fibres on the resolution to be the original affine lines, and forces
every resolution curve over `Sing(Y)` into the fibre at infinity. The stronger
claims about *every chosen completion* are false: a boundary blow-up creates
a finite vertical boundary curve and a reducible finite fibre without
changing the source or `tau`.

## Frozen source packet

Current `main` and `origin/main` were both
`de4c2a107186eeec260021c83740fa3a409a2290`. The row-8c addition at this base
is unrelated and is not used. Input hashes:

| Input | SHA-256 |
|---|---|
| Fable strategy/card | `14a31b63198099796f1c8163faeda6ab83879832f9d1bc578be91e22f6ce7184` |
| `docs/full-normalization-ruling.md` (current) | `323082eafa97b020b9c9b925abfe1af85a613449091459873466e913d05f7a7c` |
| its Luna review | `091d8053fa3ed1c49a1871c4d68d6f784247246f64f1e9a435b91252d3b0393d` |
| `docs/plane-boundary-and-fibers.md` | `4fc3e88112d05c9cdf11b7e5200691613541f8c5bbb6acf5697a91506565aa7d` |
| `docs/normalization-boundary-budget.md` | `c6d4358394230a4d23f9919827508f2a47bb49ba2f956743865994fd8a965b74` |
| `docs/proof.md` | `fcf5feab4357cb00b28821aafbe53afd58478c5a0772f464b361b65b2bcc9534` |
| S05 genus-drop proof | `6f59a9ac5f01bfb142130fbb7e36b3631a40b13a0b5e07672c8397b9a9cf7b79` |
| S05 Theorem B–E review | `0e5b0522a02c0a9b4580607ed93e0aa1d920213b2b936350af11fe0373a84fd0dd` |
| S05 Theorem A review | `f9f74db9a04fa10a0b497263d9d0d2831889ad983094cd1ed23a7b0e59153e35` |
| `docs/agent/mathematical-contract.md` | `45efb4961604999e598643a489f5a5a3975209776f2b0badb5ae7e84cf2482fe` |
| S04 `docs/control-normalization.md` | `6f1d395498899927dd7a4ebea6fa3343e53e38d31cb2f975c287bfaffd6c14e5` |
| `docs/results-registry.md` | `dc4f4c3203b7ccab6111b141d2c6799906648565a5d4eea5a425170870801022` |

The ruling review froze its proof hash as
`21ddae401fbf860874a4654ce8efd43249c154367f7a4ca1c1eed2bd2554f3fc`. A
comparison from that review base to current `main` finds only a one-line
header update recording the review; the mathematical proof is unchanged.
The review's scope is the `P1`-valued source projection, including descent
across singular points, not a fibration of the full normalizer.

S05 Theorem A is independently passed with scope; its general statement has
a noted density/irreducibility omission, irrelevant here because the actual
normalizer is the integral closure in one field and is integral. Theorem B's
degree-ramification budget is independently passed conditional on A. The
budget counts local excess; it does not classify fibres of a projective
completion.

## Exact source contract and consequences

Let `U=A2` be the original source open in the integral normal affine full
normalizer `Y`, and let `t=ax+by` be the reviewed generic source coordinate.
The reviewed ruling gives

```text
tau:Y -> P1,        tau|U=t,
tau^(-1)(A1)=U,
tau^*([infinity]) = sum_j m_j Z_j,   m_j>0,
```

where the `Z_j` are the complete disjoint missing curves; their
normalizations are `A1`. The infinity fibre may be disconnected or
nonreduced. This does not assert `t in O(Y)` when the boundary is nonempty,
or that `Y` has an `A1`-fibration.

Assume a smooth completion `V` of a resolution `r:tilde Y -> Y` is supplied,
with a proper fibration `f:V -> P1` extending `tau r` and generic fibre
`P1`. The resolution is an isomorphism over `U`, because `U` is smooth open
in `Y`, and every finite chart of `tilde Y` is exactly

```text
(tilde Y)|_(A1) = U = A1_z x A1_t,       f|U = pr_t.
```

Here “fibration with generic fibre `P1`” allows reducible special fibres, as
in the standard genus-zero surface fibration convention. If “`P1`-fibration”
is instead defined to require every fibre to be a single `P1`, then the
single-fibre claim is part of the premise; together with the source open
fibres it also rules out finite vertical boundary curves. The blow-up
countermodel below addresses the weaker, generic-fibre convention.

Several conclusions now follow without assuming `Y` smooth:

1. `Sing(Y)` is contained in `Y\\U`, hence in `tau^(-1)(infinity)`. Every
   exceptional curve of `r` over a singular point maps to that point, so the
   whole resolution tree lies in the full fibre `F_infinity=f^(-1)(infinity)`.
   This uses no rational-singularity or chain classification. Strict
   transforms of all missing curves also map to infinity.
2. The geometric generic fibre of `V -> P1` is `P1`, while the open source
   fibre is `A1`. Its complement is one point. Therefore there is exactly
   one horizontal boundary curve; its degree over the base is one, so it is
   a section `S`.
3. For each finite `c`, the fibre inside `tilde Y` is the scheme-theoretic
   affine line `U_c={t=c}`. Its closure is one irreducible component of
   `V_c`; every other component of `V_c`, if present, is wholly boundary.
   Thus the source condition determines the open part of each finite fibre,
   but does not by itself exclude vertical boundary components.

The last distinction is load-bearing. Properness closes each original
affine line in `V`; it does not imply that its closure is the whole fibre.
Affineness of `Y` concerns the open surface and is unchanged by adding
boundary curves to a completion. Generic-fibre data cannot rule out vertical
components in special finite fibres.

## Exact completion countermodel

Take the actual identity Keller pair on `U=A2_(z,t)`. Its full normalizer is
`Y=U`, `tau(z,t)=t`, `mu=1`, and the S05 missing-curve list is empty. It
satisfies the reviewed source map exactly. Start with

```text
V0 = P1_z x P1_t,       f0 = pr_t,
S0 = {z=infinity} x P1_t,
F_infinity = P1_z x {t=infinity}.
```

This is the usual clean completion: `U=V0\\(S0 union F_infinity)`. For a
finite value, say `t=0`, blow up

```text
q = S0 intersect F0,       F0=P1_z x {t=0},
sigma:V=Bl_q(V0)->V0,       f=f0 sigma.
```

The center is outside `Y`, so `V` remains a smooth completion of the same
resolution and `U`, `tau`, `tau^*([infinity])`, and all Keller data are
unchanged. Write `S0'`, `F0'` for strict transforms and `E` for the
exceptional curve. Then

```text
V\\U = S0' union F_infinity union E,
f^*(0) = F0' + E,
S0'^2=F0'^2=E^2=-1,
S0'·F0'=0,       S0'·E=F0'·E=1.
```

Thus `E` is a finite vertical boundary curve outside `S0' union F_infinity`,
and `f^(-1)(0)` is two `P1`s meeting once, not a single `P1`. The original
finite fibre is still `F0'\\E ~= A1`. The fibre intersection equations are
consistent: for `F=F0'+E`,

```text
F·F0' = (-1)+1=0,       F·E = 1+(-1)=0.
```

So relative intersection zero for vertical components does not force a
one-component fibre. The dual graph is the two-vertex tree `F0'—E`, with
multiplicity one on each vertex. This is an exact blow-up calculation, not a
numerical tree offered as an actual Keller source.

More generally, whenever a completion as in the premise exists, blowing up
the point `S intersect V_c` for any finite smooth generic fibre leaves the
full normalizer and source untouched, but creates just this extra finite
boundary component. Hence the proposed “every completion” conclusions are
not invariant under completion choice, even for a nonempty missing divisor.

## Strongest statement and first gap

**Established:** the unique horizontal section; the exact affine-line open
part of every finite fibre; every resolution curve over `Sing(Y)` lies in
`F_infinity`; all strict missing-curve transforms lie in that same fibre.
These statements tolerate arbitrary singularity-resolution trees and the
possibly disconnected or nonreduced infinity fibre.

**Refuted as stated for an arbitrary completion:** every boundary curve lies
in `S union F_infinity`, and every finite fibre is one `P1`. The boundary
blow-up above satisfies the source contract and refutes both.

**First unsupported implication:** `tau^(-1)(A1)=A2` controls the open
finite fibres, but does not select a boundary-minimal completion or prohibit
finite vertical boundary trees. The reviewed `P1`-valued projection itself
does not supply a `P1`-bundle on the full normalizer. Any claim of the
stronger structure must first specify and construct a completion that
contracts all finite vertical boundary components while leaving `tilde Y`
fixed.

**Conditional suffix:** if one additionally has a completion with no
vertical boundary curves over `A1`, then each finite fibre has just the
closure of `U_c`. It is smooth: `f` has no critical points on `U`, and at
its unique missing point the section gives `df(ds(1))=1`. Hence that fibre
is a smooth projective completion of `A1`, therefore a single `P1`. This is
conditional on the extra completion property; no implication from the
reviewed ruling to that property is claimed.

**Forbidden transfers:** do not assume `Y` smooth; do not infer connectedness
of the infinity fibre from generic `P1` fibres; do not call the
`P1`-valued map an `A1`-ruling of `Y`; do not transfer the plane finite-line
argument to S04. S04's genuine three-variable Keller control has smooth
finite free normalization but no plane-source-line complement or ruled
surface, so it is a dimension gate, not a countermodel to this surface
calculation. General `A1`-fibred surface examples likewise do not satisfy
the actual finite-normalization source contract.

**Independent check:** the finite-fibre conclusion is checked by the exact
open fibre equation `t=c`; the exceptional-curve containment follows by
mapping each entire resolution component to its center in `Y\\U`; the
countermodel's relative intersections recompute directly from one blow-up
at `S0 intersect F0`. No CAS or finite enumeration was used.

**NON-CLAIMS:** no classification of the boundary tree at infinity, no
singularity type for `Y`, no `P1`-bundle structure on a canonical completion,
no use of the budget (B) to infer fibre connectivity, and no JC2 conclusion.

**NEXT DISTINCT ACTION:** if UFC consumers need a canonical model, formulate
the relative-minimality condition on completions of the full resolved
normalizer and prove that its finite-base part is obtained by contracting
only boundary curves, without changing `tilde Y` or the infinity fibre.
