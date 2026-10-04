# Independent audit of the Euler coefficient boundary calculation

Date: 2026-10-04. Reader: the research controller assessing the bounded
coefficient-map obstruction. This review reconstructs the argument from the
original polynomial source; it does not accept a repository theorem or change
strategy, queues, or the proof graph.

VERDICT: **PASS** in the reviewed scope.

REVIEWED SCOPE: The theorem and displayed identities in `result.md`, with
`m,k>=2`, positive integer weights `r,s`, and `c=s-kr!=0`, over the complex
numbers. The generic coefficient degree, exact nonproper-value line, and all
residue limits are included. The actual Keller degree remains one throughout.

FIRST BAD BRIDGE: **none** in this theorem. The separate attempted implication
from positive finite residues to global degree-one rigidity has no proof; this
packet explicitly identifies and obstructs several insufficient versions of
that implication without claiming to resolve the remaining rigidity question.

## Frozen inputs

The checked repository HEAD and frozen base are both
`dce50504982d5a9c357e3130e1418327c9684cb2`.
The author inputs have the following SHA256 hashes:

- `result.md`: `895cef2eee807cd4d290bd2d36ace9fce73bf95b6c36bc6ef55be19fdf81dfce`.
- `verify.py`: `9147f7399204497935ef496be2b8189dd10efea65038a6c3759a1ad38a19fe85`.

Concatenating the binary `git diff --no-index` outputs from `/dev/null` to
these two paths in that order gives
`c4107911a5c71d639029e0f4e5395a18398dab73596e9ce5d5758bbd4f22094e`.
All three hashes agree with `freeze.json` and the controller's specified
freeze. This review is outside that author patch. No author file was edited.

## Original source and vector field

Let `a=x+y^m`, `P=a`, and `Q=y+a^k`. Their inverse is
`y=q-p^k`, `x=p-(q-p^k)^m`. Substitution in both directions establishes
the two inverse compositions, and composing the two elementary shears gives
Jacobian one. Thus the construction uses the entire original affine plane,
with no rational substitution, deleted source divisor, or conditional mate.

The dual Keller frame satisfies `D_P(P)=D_Q(Q)=1` and
`D_P(Q)=D_Q(P)=0`. Therefore the field is conjugate under this polynomial
automorphism to `rP partial_P+sQ partial_Q`. In `(a,y)` coordinates,
`E(a)=ra` and `E(y)=sy+ca^k`; in the original coordinates its coefficients are

    v=sy+ca^k,  u=ra-my^(m-1)v.

The coefficient map, denoted `T=(u,v)`, must not be identified with `F`.
Its zero fiber has `a=y=x=0`; because `m,k>=2`, its linearization there is
`diag(r,s)`. Direct differentiation gives divergence `r+s`. The source change
`(x,y)->(a,y)` has determinant one, so the alternative divergence calculation
in those coordinates uses the same volume form.

The flow `F^(-1)(exp(r*tau)P,exp(s*tau)Q)` is entire in complex time and
initial coordinates. Since every source polynomial is polynomial in `P,Q`,
each is a finite sum of Euler eigenmonomials, proving local finiteness on the
entire source. Positive integer weights also give the rational first integral
`Q^r/P^s`. None of these conclusions is inferred from the number of zeros.

## Elimination and generic degree

For a target `(U,V)`, substitution of
`a=(U+mVy^(m-1))/r` gives the exact fiber equation

    G=sy+c r^(-k)(U+mVy^(m-1))^k-V=0.

The substitutions in both directions identify
`C[U,V,y]/(G)` with `C[a,y]`. In particular, the defining ideal is prime and
the nonconstant polynomial `G` is irreducible in `C[U,V,y]`. Its leading
coefficient in `y` is `c(m/r)^k V^k`, with degree `N=k(m-1)>=2`. A common
coefficient factor could only contain `V`; specialization at `V=0` has linear
coefficient `s`, excluding that factor. Gauss's lemma therefore gives
irreducibility over `C(U,V)`.

There is no unproved dominance assumption in this argument: after inverting
`V`, the positive-degree polynomial can be made monic, and its quotient
contains `C[U,V,V^(-1)]` injectively. The localization is free of rank `N`
over that ring. Thus `T` is dominant of field degree `N`; characteristic zero
makes its generic fiber separable. This counts sheets rather than the total
polynomial degree of either coordinate.

## Every point on the nonproper line

Here a nonproper value means a limit of target values along source sequences
whose original Euclidean norm tends to infinity. Over `V!=0`, the monic
equation makes `y` integral, and the reconstruction formulas recover `a,x`.
Consequently the map is finite there and has no such values there.

At `(U,0)`, the equation is linear and gives exactly the source point
`a=U/r`, `y=-c(U/r)^k/s`, `x=a-y^m`. Its coefficient Jacobian is `rs`.
The inverse function theorem gives one retained analytic branch.

For an independent check that every line point also has escaping sheets,
fix any complex `U`, set `V=t^(N-1)` and `y=t^(-k)z`, and multiply the fiber
equation by `t^k`. The resulting polynomial is

    H_U(t,z)=sz+c r^(-k)(tU+m z^(m-1))^k-t^(km-1).

At `t=0` it is `sz+c(m/r)^k z^N`. Its zero root and all `N-1` nonzero
roots are simple: the derivative is `s` at zero and `-s(N-1)` at the others.
The analytic implicit function theorem gives exactly `N` branches near zero.
On every nonzero-root branch, `y` has a pole of order `k`; hence the original
source norm diverges while `T` tends to `(U,0)`. This proves nonproperness at
each point, including `U=0`, rather than merely on a dense subset of the line.

This also justifies the author's shorter bounded-root argument: the unique
simple root of the limiting linear polynomial has only one nearby branch,
so a second bounded sheet cannot converge to it. The author's explicit
Laurent arc at zero has the claimed cancellations and both original source
coordinates escape. Its Keller outputs escape, as expected for an
automorphism; the boundary belongs to `T` alone.

## Residue carrier and complete allocation

Differentiation in `(a,y)` gives

    J_T=rs+m(m-1)ck a^(k-1)y^(m-2)v.

The source coordinate change has determinant one, so this is the original
coefficient Jacobian for the residue carrier `dx wedge dy/(u-U)(v-V)`.
On a fiber, `v=V` and the reconstruction formula imply `J_T=r G_y`.
At a simple zero the local residue is therefore `1/(r G_y)`.

For a degree-`N>=2` polynomial with distinct roots, the partial-fraction
expansion of `1/G` has no `y^(-1)` coefficient at infinity. Its coefficient
is exactly the sum of `1/G_y` over all roots, proving the generic residue
sum is zero. Here a generic simple fiber has `V!=0` and all `N` roots;
the singleton simple fibers on `V=0` are not generic and are not asserted
to have zero residue sum.

At `U=0`, the preceding base change is exactly the author's equation (6).
The zero-root branch satisfies `z=t^(km-1)/s` to leading order, so
`y~V/s` and `a->0`. On each other branch the Jacobian limit is
`r(s+Nc(m/r)^k z^(N-1))=-rs(N-1)`. Thus the retained residue tends to
`1/(rs)`, and each of the `N-1` escaping residues tends to
`-1/(rs(N-1))`. The distinct limiting nonzero roots account for every
sheet after the finite base change. Monodromy may permute their labels;
it changes neither their common limit nor the total allocation.

For `s=kr`, the discarded leading coefficient really vanishes and the map
instead has `v=sy`, `u=ra-msy^m`, a triangular inverse and Jacobian `rs`.
The stated resonance exclusion is necessary for the degree and boundary
conclusions. With fixed `(r,s)=(2,3)` and `m=2`, it never occurs for integer
`k>=2`, giving every coefficient degree `N=k` at original Keller degree one.

## Computational evidence and provenance

The frozen verifier ran successfully under SymPy 1.14.0 in approximately one
second and reported 98 exact identities. It derives the field from the
original Keller frame, verifies both inverse compositions, and tests the
residue Jacobian rather than only stored expected expressions. Its resonant
control and wrong-arc mutation distinguish the relevant behaviors. The
universal quantifiers and all-sheet assertions rest on the proof above,
not those five sampled degree choices.

I additionally derived `u,v` from the original frame and formed the direct
resultant of `u-U,v-V` in `a`, independently of the supplied equation `G`.
For `(m,k,r,s,U,V)=(2,2,1,1,2,3)`, `(3,2,3,5,-2,2)`, and
`(2,3,5,2,1,-1)`, the exact elimination degrees were respectively 2, 4, 3,
and every fiber was squarefree. In each resulting rational quotient algebra,
inverting the original-coordinate Jacobian and taking its multiplication
trace gave zero. This is a behavioral residue check at nonzero `U` and
different weights; matching input hashes is only a reproducibility check.

Section 6 of the cited `euler-family/diagonal-audit-20261003/result.md`
already establishes the warning about omitted projective infinity terms.
Its source is the one-shear map and its coefficient map is triangular,
invertible, and proper. It does not contain the present arbitrary coefficient
degree, affine nonproper line, or explicit escaping-residue allocation.
The cited Hamiltonian producer already uses the two-shear source family,
but studies different deformation fields. The cited positive-node flow
control studies rational integrability without the present polynomial
eigenoutputs. These checks support the packet's bounded distinction from
its cited predecessors; no repository-wide or literature priority is proved.

REPLACEMENT ARGUMENT: none required. The fixed-`U` base-change reconstruction
above makes the existing every-point nonproperness argument explicit.

CONDITIONAL SUFFIX THAT SURVIVES: all conclusions of this bounded theorem
are unconditional under its displayed hypotheses. Further global rigidity
arguments would still need an independently justified boundary contribution
or another full-source invariant.

UNNECESSARY DEPENDENCIES: no prior theorem packet, projective residue theorem,
complete-field classification, normalization presentation, or external
literature result is needed. Algebraic degree and residue identities require
only nonzero `r,s,c`; integer positivity is used for the stated positive
spectra and rational first integral. No hypothesis was strengthened here.

NON-CLAIMS: this is no solution of unrestricted JC2, no counterexample to
multiple-positive-zero rigidity, and no exclusion of a correctly normalized
invariant with all boundary terms. It is no mathematical acceptance or
promotion and supplies no external historical priority claim.

REOPENING CONDITION: any strengthened global rigidity assertion must specify
its actual source adapter and the missing boundary law; any change to the
frozen formulas or hypotheses requires a new scoped audit.
