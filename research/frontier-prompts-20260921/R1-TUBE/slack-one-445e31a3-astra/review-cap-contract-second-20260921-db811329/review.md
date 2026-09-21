# Second independent audit: source-to-cap contract adapter

21 September 2026. Fresh bounded proof audit. This directory is review
evidence only; it does not edit PLAN, the proof graph, route ledgers, or the
author packets.

## Frozen input

The audit is frozen at

```text
HEAD = db811329c67955a1e47393bc550149d00073836d
origin/main = db811329c67955a1e47393bc550149d00073836d
```

The worktree also contains the unrelated dirty paths
`scripts/README.md`, `scripts/gate.py`, and
`research/r24-common-prefix/global-prefix-verification.json`. They were not
used or modified.

The candidate being reconstructed is
`review-cap-contract-694ae756/review.md`, blob
`958805420e02920c67cf449e3c2fe10454084553`, SHA-256
`e1efc7967e03f3ad42648f7eafd43804277b5f5b4438ac549a68207749d89af7`.

The directly used source files are frozen by these SHA-256 digests:

| input | Git blob | SHA-256 |
|---|---|---|
| contact-unrestricted source extension `01-source-extension.md` | `529ff685c31791fc422416e1b77c0643c2bcca6f` | `50f7eaac9a864824dd018b9a301e64c2cf08122ec590de9ba8529f92d1e04d0e` |
| contact-unrestricted review | `2ece5022abf3eec6fd01d6fb119874c88eedbbbe` | `4a75a08f183606c093c358a87f1317ac4f3b9a496fca775f40dc1862a80f62cf` |
| marked collar repair `03-marked-collar-repair.md` | `4f3d8b9abbc09422841352518a76fb8d767dc6fa` | `90bee388ce6c7a95a3ffcd58817a8684f3647855c33e4059068765d9bc1b48aa` |
| marked-cap review | `85a88990c735966c2bc6f7b3afc312080229e74a` | `a8eed3eff2939112e0d6cb0346e8c066caa0a27e119e58001dcd73140689278a` |
| parent cap Section 0 `one-smooth-prime-cap.md` | `d0e458e2b18374ae5333b21acf825d74c21951d4` | `682b653b8dc8e793ce60ec3dcfae37f0582b6d7aa9be573c5fb49ef85058197a` |
| source equality `global-line-reduction.md` | `f45135d96a8eb8c921cbe779a37d6ff9f3c587cf` | `f0e220e640a72a384d3e4cd0aa27bb039020efd0be15866141af447f6768cf45` |
| source-line/global-line review | `9137717cd8ff428bff3d9de1b8a032a1e022c0e5` | `5ad0bfccf2dc5c00e7fa37e538b6e37c97e4a4c540abe749a2bec6487ca1d0cc` |
| C/126 branch separation | `ee7313cd1d7a4da094d91d0278128519ec0edad7` | `6bfe38cca99e767a51f7e40a375e3cc380ac8a3215eed668cca2c63748389065` |
| C/201 actual-source interface | `6b172e8fac3217a752b022708681d8a88e5a352f` | `1894446186b2eb2de07599a12f03140c36812f53e221f84ab314a8a125e409be` |
| C/202 actual-source review | `e6c763738a67c59bb47d75887cf32fa24b9e2dea` | `ae6dd997fc7d5bbb31089c180ebe8ea44fa075c15ccb6de70f799d93dafb7236` |
| C/31 source Euler interface | `63a86c532c783ea0722164d5e3111b27cf0403f5` | `426f1de9af3536a9cdb5ea81b90515ef72b4646d1503dcea19cd3b425bc6e5f0` |

I read the candidate and rebuilt its six requested implications in dependency
order. The earlier cap review is evidence for the marked-collar lemma only;
its verdict was not used as a vote for this adapter. The contact-extension and
source-line reviews are retained as conditional inputs at exactly their
recorded scopes.

## Verdict

**VERDICT: PASS, with scope.** In the project's status terminology this is
`PASS-WITH-SCOPE` for the one-prime, irreducible, smooth-normalizer,
residue-one `I=1` multibranch sector. The adapter does close the missing
source-to-cap contract dependency of
`C_20260921_R1_I_LE_ONE_COMPOSITION` once its explicitly listed source and
marked-cap dependencies are carried along.

There is no unsupported load-bearing bridge in the adapter itself. The result
does not promote the full `I<=1` node beyond those conditional source
interfaces, and it says nothing about higher intrinsic excess, reducible
support, singular `Y`, several missing primes, special infinity, or JC2.

## Reviewed scope and hypotheses

The input scope is the `I=1` multibranch output of the contact-unrestricted
source extension, together with the reviewed source interfaces. Thus the
following are hypotheses or already reviewed conditional conclusions, not
reproved here:

* the original finite normalization `pi:Y -> A2` is smooth and contains the
  literal source `X=A2` as an open subset;
* `Y-X` is one reduced prime `M`, with normalized residue degree one and
  generic normal index `e>=2`;
* the source-line/global-line argument gives `M=A1` and the one finite cusp
  exponent used by the contact packet;
* the complete divisor has a coprime finite birational normalization with
  degrees `2<=r<s`, and the actual action has the one common fixed sheet
  required by SP4;
* C/126, C/201--202 and the source Euler package are used only at their
  actual-source, full-SNC scopes.

The assertion audited here is only that these inputs imply every additional
Section-0 cap hypothesis on the same carrier and in the same marked frame.

## 1. Projective normalization and the unchanged affine (Y)

Let `T` be the normalization of `P2_target` in the finite field
`C(x,y)`. Normalization commutes with restriction to the target affine open,
so

```text
T|_{A2_target} = Y.
```

The finite part is smooth by the source-extension hypothesis. Therefore every
singular point of `T`, and every boundary point needing resolution, lies over
the target line at infinity. Resolve the normal projective surface `T` by
point blowups with centers over that line, and then resolve the reduced
boundary and the closure of `M` there. Calling the result `S0`, the composite

```text
S0 -> T -> P2_target
```

is a morphism, `S0` is smooth and projective, and all modifications are the
identity on `Y`. Consequently

```text
pi_bar^{-1}(A2_target)=Y
```

literally, not merely up to birational identification. Every exceptional
curve introduced in this process maps into target infinity, so no finite
point or finite contact is changed.

This is valid because the normalization of a projective surface in a finite
function-field extension is finite, and a resolution of a smooth open surface
does not require centers in that open. It is important that the hypothesis is
the smoothness of the *actual* `Y`; a resolution of an arbitrary source model
would not establish this statement. The adapter keeps that distinction.

## 2. One transverse (Mbar) end on the same compactification

Let `E0=S0-X` after full boundary resolution. C/201--202 gives, for the
actual source carrier and the full reduced boundary, a connected plumbing
boundary with rational first homology, in fact the source `S3`. The same
conclusion applies to `S0`: its birational map to the source `P2` is the
identity on `X`, so a common smooth resolution has all centers outside `X`.
Full-boundary point blowups are the standard plumbing leaf/subdivision moves
and preserve the outer oriented three-manifold.

For `A=pi_bar^*(L_infinity)`, the support is contained in `E0`. It is
connected: `A` is nef and big, and two disjoint nonzero effective support
pieces would be orthogonal. Their self-intersections are nonnegative because
`A` is nef; the Hodge index theorem rules out two positive orthogonal classes,
and a square-zero piece orthogonal to a big class would be numerically zero,
which an effective nonzero divisor cannot be. Hence the support is a connected
subtree of the rational-tree dual graph of `E0`.

The generic point of `M` maps to the finite divisor `C`, not to target
infinity. Since `M -> C` has normalized residue degree one, the projective
closure `Mbar` meets the connected infinity subtree by the projection formula,
with positive intersection. A vertex outside a connected subtree of a tree has
at most one edge into it. Thus `Mbar` has exactly one boundary edge into
infinity. The full-SNC resolution makes that edge a single transverse point.

The same tree/H1 argument makes every boundary component rational, so
`Mbar=P1`. Equivalently, the degree-one map from the normal `Mbar` to the
normalization of `Cbar` extends across the unique end and is an isomorphism;
the pole orders of `p,q` at that end are therefore exactly `r,s`, not a
ramified multiple. The latter observation is used below and is not inferred
from a mere generic degree statement.

This checks the same-compactification issue: the one-edge conclusion is not
borrowed from a different source resolution. It is applied to the final full
boundary of the very `S` used by the cap.

## 3. Boundary-only separation of retained ends

There are finitely many retained components over the complete curve `C` and
finitely many branches of their closures at infinity. Take their finite union
with `E0`. Embedded resolution of this union is a finite sequence of point
blowups. Whenever a center is needed, it is on `S0-Y`, hence over target
infinity. Thus the sequence leaves `Y`, all finite contacts, and the equality
`pi_bar^{-1}(A2)=Y` unchanged.

At a common point of `Mbar`, `E0`, and a retained end, the first blowup
separates tangent directions; repeated blowups resolve any finite contact
order. The same process resolves retained-end singularities and intersections
at infinity, makes their intersections with the boundary transverse, and
separates them from one another and from crossings of the boundary. Distinct
algebraic branches have finite intersection multiplicity, so the process
terminates. It does not touch a retained/M finite intersection in `Y`.

Call the final surface `S`. The strict transform of `Mbar` still has one end:
blowing up its unique boundary attachment replaces one edge by a chain and
does not create a second attachment. The final `B=S-Y` is SNC, and the
marked-end separation required by `03-marked-collar-repair.md` is now an
actual consequence rather than a silently assumed model.

## 4. The full reduced source boundary remains (S^3)

After the preceding blowups,

```text
S-X = (S-Y) union Mbar = B union Mbar
```

as a reduced divisor. Retained pullback curves are inside `Y` at their finite
points and are not boundary components of the original source `X`; they are
not accidentally added to this plumbing divisor. Finite intersections with
`M` therefore remain in the source and are not deleted by the compactification
argument.

The birational map between `S` and the source `P2` is the identity on `X`.
Resolve it by a common smooth surface. Since it is already an isomorphism on
`X`, all common-resolution centers lie outside `X`. Keeping the full reduced
boundary at each point blowup preserves the oriented outer plumbing boundary.
Starting from the source line at infinity, whose boundary is `S3`, gives

```text
partial N(B union Mbar) ~= S3.
```

This is an actual source-end comparison. No determinant, guessed longitude,
or abstract Seifert filling is used to identify `S3`.

## 5. Local (Q/P) calculation and projective regularity

Let `E1` be the unique boundary component meeting `Mbar`. Choose SNC
coordinates `u,w` with `E1={u=0}` and `Mbar={w=0}`. The restriction of `Q`
to `Mbar` is the degree-one normalized coordinate of `C`; hence its pole order
at the end is `s`. Since `Q` has no pole at the generic point of `Mbar`, its
pole divisor in this chart is `s E1`. Absorbing a holomorphic unit root in
`u` gives

```text
Q=u^(-s),       P(u,0)=u^(-r) A0(u),       A0(0)!=0.
```

The meromorphic form

```text
omega = pi_bar^*(dP wedge dQ)
```

is nowhere zero on `X`, and its only divisorial factor near this corner is
the boundary `E1` together with `Mbar`. The generic normal index along `Mbar`
is `e`, so the `Mbar` coefficient is `e-1`. Therefore, for an integer `A`,

```text
omega = u^A w^(e-1) V(u,w) du wedge dw,
```

where `V` is a holomorphic unit. There is no hidden retained-curve factor:
such a curve lies in `X` at its generic point, where the Keller Jacobian is a
unit; any remaining divisor is already one of the two displayed axes.

Because `dQ=-s u^(-s-1)du`, integration in `w` gives

```text
P=P(u,0)+u^(A+s+1) w^e G(u,w),
```

with `G` a unit. A holomorphic `e`th root of `G` exists on a sufficiently
small polydisk and the coordinate change `w -> w G^(1/e)` preserves both
boundary axes. Hence

```text
P=u^(-r)(A0(u)+u^k w^e),
k=A+r+s+1.
```

In the target chart at `[0:1:0]`, projective regularity requires the coordinate
`P/Q` to be holomorphic. It is

```text
P/Q = u^(s-r) A0(u) + u^(k+s-r) w^e.
```

The first term is regular because `s>r`; the second has a unit coefficient in
`w^e`, so it cannot be cancelled by the first term if `k+s-r<0`. Thus

```text
k+s-r >= 0.
```

This is exactly the whole-corner condition needed by the marked collar. It
also ensures that a sufficiently small product corner lies in the region of
the target exhaustion where `f=|Q|^2`.

## 6. Literal marked torus and cap attachment

The local coordinate `u` is simultaneously the normalized parameter at the
degree-one end of `Mbar` and the target tube parameter, because `Q=u^-s` and
`P|_{Mbar}=u^-r A0(u)`. Define

```text
eta = P u^r - A0(u) = u^k w^e.
```

The marked collar repair independently constructs a target isotopy that fixes
both the complex `Q` coordinate and the labelled `eta` coordinate, and a
source logarithmic level isotopy that is identically the identity in the full
`Mbar` corner. Its marked-cap review accepts the resulting relative normal
disk attachment at SP1--SP4 scope. The hypotheses supplied by Sections 1--5
are exactly the additional compactification/end hypotheses retained by that
review: smooth `Y`, one `M=A1` end, one residue-one missing prime, a coprime
`(r,s)` frame, a morphism compactification, one transverse end, separated
marked ends, and the full reduced source boundary.

On the actual torus `|u|=epsilon, |w|=rho`, the equation above is literal,
not up to a unit or a rewhiskering. Hence the target regular fibre and the
positive eta circle attach to the same source torus with the same framing.
The normal disk bundle of `Mbar` minus its infinity disk inserts the cap on
that torus; retained finite intersections remain in the interior of the cap.
The cap's source boundary is the `S3` from Section 4. The parent marked-cap
review's slope calculation may therefore be consumed without an abstract
slope substitution.

## Dependency conclusion

The adapter closes the exact prior gap in
`C_20260921_R1_I_LE_ONE_COMPOSITION`: the source-extension output now supplies
the full Section-0 cap contract on the same original source and in the same
marked frame. Together with the independently passed node-free branch and the
scoped filling arithmetic, the `I<=1` multibranch composition can be recorded
at this same conditional source scope.

This is not a universal R1 producer. The source-extension review remains
scoped to the contact-unrestricted `I=1` multibranch sector, and the parent
source/local-normalizer interfaces remain dependencies. No conclusion follows
for `I>=2`, reducible support, singular `Y`, multiple missing primes,
nonprimitive or special infinity, or JC2.

## Required output fields

VERDICT: `PASS` (project status: `PASS-WITH-SCOPE`).

REVIEWED SCOPE: the source-to-cap adapter from the contact-unrestricted `I=1`
multibranch actual-source package to the marked SP1--SP4 cap contract,
including projective compactification, one-end boundary, retained-end
separation, source `S3`, local Jacobian integration, projective regularity,
and literal `Q/eta` torus marking.

FIRST BAD BRIDGE: none in this scoped adapter.

EVIDENCE: the frozen hashes above; the tree/Hodge-index one-end argument; the
common-resolution source-boundary comparison; the explicit local differential
integration and projective-chart test; and the literal torus equation
`eta=u^k w^e`.

REPLACEMENT ARGUMENT: not applicable; the requested adapter is established at
its stated hypotheses.

CONDITIONAL SUFFIX THAT SURVIVES: the marked-cap and filling consumers, and
the `I<=1` multibranch suffix, survive with the exact source-extension,
source-line, local-normalizer and C/126/C201--202 hypotheses carried
explicitly.

UNNECESSARY DEPENDENCIES: no abstract filling determinant, reconstructed
source, independent rewhiskering, or finite action enumeration is used.

NON-CLAIMS: no unrestricted R1, no higher-excess or reducible coverage, no
singular-normalizer result, and no JC2 conclusion.

REOPENING CONDITION: reopen if a consumer drops smoothness of the actual `Y`,
the one reduced residue-one prime, the one-ended `M=A1` hypothesis, the full
reduced SNC source boundary, the coprime degree frame, or the marked-cap
SP1--SP4 contract; also reopen if retained-end separation is required at
finite points rather than only at the boundary.
