# Fresh Luna review — all-ordinary marked braid isomorphism

VERDICT: PASS (scoped)

REVIEWED SCOPE: all-W embedded-pair local triviality, including simultaneous
finite node/cusp charts and the projective infinity chart; construction and
integration of global horizontal fields on P2; and homotopy/naturality of the
literal polynomial-root maps. The generic seed theorem C76 is treated as an
external premise under its other Luna review, not re-reviewed here.

FIRST BAD BRIDGE: none in the new all-W geometric bridge. The only external
input used to turn this propagation into an isomorphism for every c is the
separately reviewed generic seed in a nonempty open subset. The candidate's
local root-map marking and its global pair flow are sufficient once that seed
is accepted.

EVIDENCE: exact replay of the bounded checker (exit 0); direct verification
of the projective infinity formula and local cusp expansion; parameter-
holomorphic implicit-function and coordinate arguments at nodes/cusps; and
the partition-of-unity horizontal-field construction on compact P2. No
ledger-to-equisingularity inference and no Fable20 path-tree argument was
used.

## Frozen inputs and provenance

- Candidate: `/tmp/astra-all-ordinary-braid-isomorphism.md`, SHA-256
  `7fab57a8065db0b3129bbbdad901c3d3dc65a8ece27d78997dc76a69b4d59ac7`.
- Checker: `/tmp/astra-all-ordinary-braid-check.py`, SHA-256
  `48b0009810ec701b4967efd9c2768910ff15c56ced2df7726be4bd352c4c565e`.
- Research state observed by the candidate: `d00c38895b8914cdd694fb05cf11bf1ff126af50`.
  The shared checkout has unrelated edits; no authoritative state was changed.
- Generic seed packet C/76 was not used as a premise beyond the requested
  seed handoff. The visible current file has SHA-256
  `2e1083a08863374715fd8985ff3926dd79d14cf0a50c80ebfc7d0c538b9ee6fd`.
  Generic input `/tmp/sol-general-marked-braid-import.md` has SHA-256
  `0b2e5527eae1b18456bf773181758a20057b8e333d3419db43dbdaaf30c19681`,
  and its review has SHA-256
  `5cf8dd0a2f6d190852b8fa4cb07ff05349e0d90186363af1c63748b5a6761601`.

## Finite simultaneous charts

On a small coefficient ball V inside W, the simple roots of H_c label
holomorphically. A cusp parameter is a simple root of f_c''; at a node the
other parameter is the unique double root of q_(c,t), obtained from the
nonzero second z-derivative. The paired node sections and their target images
are therefore holomorphic and remain disjoint after shrinking V.

At a node, the two branch tangent vectors are proportional to
(-1,t(c)) and (-1,u(c)), hence independent. Holomorphic branch equations
g1,g2 with independent gradients give ambient coordinates (g1,g2,c), so
the family is exactly XY=0 times V. Properness of the projective
normalization lets the neighborhood be shrunk so no unselected preimage
branch enters the chart.

At a cusp, with s=t-t0(c), the stated target coordinates satisfy

    X=s^2 A(s,c),  Y=s^3 B(s,c),
    A(0,c)=f_c'''(t0)/2 != 0,  B(0,c)=f_c'''(t0)/3 != 0.

A local holomorphic square root gives u=s sqrt(A), hence X=u^2. The
holomorphic series Y(u,c) starts in degree three. Its even part is E(u^2,c)
and its odd part is u^3 C(u^2,c), with C(0,c) nonzero. Dividing
Y-E(X,c) by C(X,c) is an invertible ambient coordinate change and produces
the fixed cusp (X,Y)=(u^2,u^3), or Y^2=X^3. This is an actual
parameter-dependent analytic product chart, not a singularity-type ledger.

## Infinity chart and the embedded pair

With u=1/t, set

    F=u^n f_c(1/u),  G=u^(n-1) f_c'(1/u).

The projective normalization is

    [A:B:Z]=[-uG : G-F : u^n].

At u=0, G-F=n-1 and G=n, so the fixed chart B nonzero has

    x=A/B=-uG/(G-F),  y=Z/B=u^n/(G-F),
    partial_u x(0,c)=-n/(n-1).

The inverse-function theorem supplies u=u(x,c). The unit

    v(x,c)=(-1)^n (G-F)^(n-1)/G^n

then gives exactly y=x^n v(x,c), with
v(0,c)=(-1)^n (n-1)^(n-1)/n^n nonzero. Replacing y by y/v makes the pair

    Dbar_c: Y=X^n,    L_infinity: Y=0

uniformly over V, fixing the infinity line pointwise. Thus the unique point
at infinity is smooth on the normalization and no additional branch or
infinity collision is hidden by the finite singularity ledger. The checker
verified these identities for n=4,...,12.

## Global horizontal fields and pair flow

The finite node/cusp charts, the infinity chart, ordinary smooth-curve
charts, and ordinary line/complement charts form a finite cover of the fibre
P2 times {c0}. After shrinking V they cover the whole product. In each
chart choose lifts of the real coefficient-coordinate vectors that preserve
all local strata. On charts meeting L_infinity choose the lift with zero
ambient component on that line; the infinity coordinates make this explicit.
A smooth partition of unity preserves both properties: the projections still
sum to the corresponding base vector, and tangency to each stratum is a
linear condition. This yields global fields X_j on P2 times V projecting to
constant base vectors and fixing L_infinity pointwise.

For c near c0, the constant combination

    X_c=sum_j (xi_j(c)-xi_j(c0)) X_j

has base path c0+s(c-c0). Choose a smaller ball with compact closure in V.
Compactness of P2 gives existence through time one; reverse flow gives a
fibre diffeomorphism. Each singular section and each smooth pair stratum is
invariant. A smooth point cannot enter a singular section in finite time,
by reverse-flow uniqueness and invariance of that section. Therefore the
flow preserves the complete embedded pair, not merely its singularity types,
and fixes L_infinity pointwise.

This is sufficient for local smooth triviality throughout W. Composing such
local flows along a path handles W's possible monodromy; no global product
trivialization is asserted or needed. The preceding peripheral packet gives
that W is a nonempty Zariski-open subset of C^m, hence path connected for
m>=2.

## Literal root-map homotopy

The total affine complement

    Vtot={(a,b,c): f_c(z)+az+b is squarefree}

has one continuous literal root map to the unordered n-root configuration
space. Since each pair flow fixes L_infinity, it identifies the affine
complements at the endpoints and gives the homotopy

    x -> nu_(c(s))(Phi_s(x)).

The moving root-configuration basepoint is handled by the standard path
conjugation in pi_1. Thus endpoint root homomorphisms are intertwined by the
actual polynomial-root marking, not only by an abstract group isomorphism.
If the seed map is an isomorphism at one point, conjugating by the pair-flow
identifications shows it is an isomorphism at the endpoint. Path connectedness
of W propagates this to every c in W.

The local normal split coordinate remains degree one: varying the constant
coefficient by delta gives w=-delta/q_(c,t)(t)+O(delta^2), and q_(c,t)(t)
never vanishes on the smooth normalization locus. Hence the marked meridian
continues to be the actual polynomial-root half-twist, up to the ordinary
basepoint conjugation.

## Conditional suffix and non-claims

Conditional on the separately reviewed C76 generic seed (and its standard
Zariski--van Kampen comparison), the all-W conclusion is a marked
isomorphism pi_1(C2 minus D_c) -> B_n for every squarefree H_c. This review
does not re-review C76's generic seed or the affine van Kampen presentation.

No peripheral saturation, source Euler identity, cusp retained-set
compatibility, T2/T3 contradiction, non-squarefree family, or unrestricted
JC2 conclusion is certified here. No claim is made that a singularity ledger
alone would imply equisingularity; the actual charts and global pair flow are
what discharge that bridge.

UNNECESSARY DEPENDENCIES: path trees, a global algebraic trivialization over
all W, and a generic-plane Lefschetz theorem are not needed for the new
all-W geometric step. The bounded checker is an algebraic control, not a
proof of global topology.

REOPENING CONDITION: reopen if a claimed coefficient leaves W, if the
projective normalization has an additional infinity preimage, if the pair
flow is not constructed with strata-tangent fields fixing L_infinity, or if
the seed root-map isomorphism/van Kampen input changes. A new seed requires
its own independent review.
