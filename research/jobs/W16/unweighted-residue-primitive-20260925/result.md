# Unweighted residue primitive: local test and global gluing

**Disposition:** the principal-part criterion is necessary and sufficient. In
the regular-volume subclass specified by the Astra memo, residue vanishing is
sufficient on the complete SNC resolution of `Y` over `X = A^2`. Residues alone,
without regularity of `dx wedge dy`, do not imply even local solvability. This
is not a W16 contradiction and does not use the Keller primitive identity.

## Frozen claim and scope

Let `X = Spec C[x,y]` be the open source in a normal affine finite
normalization `Y`, and resolve it by `mu: Ytilde -> Y`, an isomorphism over
`X`, so the full complement `E=Ytilde\\X` is SNC. Include strict boundary
curves and every exceptional curve over quotient points in `E`. Put
`omega = x dy`. Test existence of one `H in C[x,y]` for which
`omega + dH` is regular along `E`.

The exact Astra memo's test includes the additional hypothesis that
`dx wedge dy = d omega` extends regularly to the resolved boundary. The
result below establishes sufficiency with that hypothesis. If the question is
read as assuming only normal residues vanish, that weaker assertion has an
unresolved (and potentially nonzero) local obstruction described below.

## Necessary-and-sufficient criterion

Let `mu: Ytilde -> Y` be the stated resolution, an isomorphism over `X`,
and let `E = Ytilde \ X` be its full SNC boundary, including exceptional
curves over every quotient point. Write
`PP^1_E = Omega^1_Ytilde(*E) / Omega^1_Ytilde` and
`PP^0_E = O_Ytilde(*E) / O_Ytilde`.
Differentiation induces
`d: PP^0_E -> PP^1_E`. Let `p(omega)` denote the full polar class, including
all negative powers and crossing data.

There is an `H in C[x,y]` with `omega+dH` regular iff:

1. At every point of `E`, the polar germ of `omega` is in the image of `d`
   on the local meromorphic-function principal parts. These local primitives
   define a compatible global section `sigma in H^0(Ytilde, PP^0_E)` with
   `d sigma = -p(omega)`.
2. The connecting class `delta(sigma)` vanishes in `H^1(Ytilde,O_Ytilde)` for
   `0 -> O_Ytilde -> O_Ytilde(*E) -> PP^0_E -> 0`.

The second condition is precisely the global gluing obstruction: if it
vanishes, `sigma` lifts to a meromorphic function with poles only on `E`,
which is regular on `X`; since `X=A^2`, that function is a polynomial. Its
differential has the prescribed polar part. Conversely, any polynomial `H`
provides such a lift and local primitives.

At a smooth boundary point with parameter `u=0`, local solvability requires
the full polar form to be a derivative. Necessarily `d omega` has no polar
part and the coefficient of `u^-1 du` (the normal residue) vanishes. For an
SNC crossing `uv=0`, these conditions are imposed for both components. In
characteristic zero they are also sufficient: termwise Laurent integration
of a closed polar form leaves only the logarithmic classes `du/u` and
`dv/v`, exactly the two normal residues. Thus the exceptional curves and
quotient points create no omitted local terms after resolution; they must,
however, be included among the tested components and crossings.

## Global sufficiency in the regular-volume carrier

Assume `d omega = dx wedge dy` is regular along the complete resolved
boundary and every normal residue vanishes on every component of `E`. The
local Laurent criterion above gives local polar primitives. On overlaps
their differences have no polar part, so their classes glue to one
`sigma in H^0(Ytilde, PP^0_E)`.

The global obstruction vanishes in this carrier. A complex quotient
singularity is rational, so for the resolution `mu`,
`R^1 mu_* O_Ytilde = 0` and `mu_* O_Ytilde = O_Y`. Since `Y` is affine,
`H^1(Y,O_Y)=0`; Leray gives `H^1(Ytilde,O_Ytilde)=0`. Thus the connecting
class vanishes, and the exact sequence lifts `sigma` to a global meromorphic
function with poles supported on `E`. It is regular on `X`, so it is a single
polynomial `H in C[x,y]`; then `x dy+dH` is regular on all of `E`.

This proof uses no source identity `P dQ-kappa*x dy=dH`. It uses only the
regularity of `d(x dy)`, the complete residue vanishing, quotient
rationality, affineness of `Y`, and the SNC boundary. Every exceptional
curve is retained in the principal-part sheaf and in the resolution argument.

## Relation to actual Keller pairs

For an actual Keller pair with `dP wedge dQ=kappa dx wedge dy`, the known
polynomial exactness of `P dQ-kappa x dy` already supplies one polynomial
primitive `H`; pulling that identity to the resolution makes
`x dy+dH = kappa^-1 P dQ` regular. It also gives all-component residue
vanishing. Thus this geometric sufficiency theorem adds no new existence
consequence for an actual Keller source and does not strengthen the existing
primitive result. Its content is the abstract converse in the weaker carrier:
independent regular-volume and complete-residue hypotheses alone suffice,
with global gluing justified by quotient rationality and affineness.

## Why residues alone are not the local criterion

In formal coordinates `(u,v)`, let `x=u^-1` and `y=v`. Then
`omega = u^-1 dv` has zero normal residue along `u=0`, but
`d omega = -u^-2 du wedge dv` has a pole. No meromorphic `h` can make
`omega+dh` regular, since `d(omega+dh)=d omega` still has that pole. This is
an exact local obstruction, not a counterexample in the full finite
normalization carrier. It identifies the missing hypothesis if the task is
read without the memo's regular-volume condition.

Therefore the milestone is positive for the memo's stated regular-volume
subclass. The broader residue-only implication is not justified by residues;
it is equivalent to adding the local polar-exactness condition, and in this
source it is enough to assume `dx wedge dy` regular. No W16 exclusion,
nontrivial source, or Keller pair is produced.

## Frozen inputs

Exact source revision and contextual input hashes are recorded in
`freeze.json`. The memo scope is from
`research/jobs/W16/strategy-astra-max-20260925/refresh-bb3bd1a3/strategy-memo.md`,
section 2. The prior volume-boundary packet is used only to identify the
stronger Keller-identity route that is explicitly excluded here.
