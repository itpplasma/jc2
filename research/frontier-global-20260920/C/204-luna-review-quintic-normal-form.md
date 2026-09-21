# Independent proof audit — the (3,5) cusp--A4 normal form

## VERDICT

**REPAIR (finite-affine scope; central normal-form argument sound).** If the
two named singularities are distinct finite affine points, the
derivative-factorization and local-Puiseux proof establishes the claimed
single affine/shear orbit. The statement should say “finite affine”:
the projective closure of a coprime degree-(3,5) polynomial curve already
has an A4 branch at infinity, which is not represented by a finite parameter
in the proof. I also confirm separately that the torsion/37 §8 slogan
“a zero of \`b=q'/p'\` of order \`k\` at a critical point gives A_(2k+2)”
is false; this does not invalidate the packet's normal form or its
enumerator's branch-series method.

## REVIEWED SCOPE

The packet was read from the exact scratch file, SHA-256
\`abf69b572295ce014d26ae91cce5a5bacde8bad6ea429704b893e01e89c39575\`.
No repository file was edited or promoted; the shared research checkout was
dirty, so secondary files were read only as frozen content hashes.

| input | freeze | SHA-256 |
|---|---|---|
| \`torsion/37-rigid-vertical-configurations-enumeration.md\` §8 | working-tree blob (uncommitted) | \`510d11024c508fd47484850e5a10265c244a26f6ff85003a1d160a7a058625d6\` |
| \`torsion/sage/vertical_config_enumerator.sage\` | \`f01a6737a10480066676c2731f8d440e34e78a98\` | \`f1135b77c9cacdabfe4306c63e0c66deaabc2ab507fbfc5d5f46b276ef2db815\` |

H3 marking, source-normalization paths, and Euler/group computations are
outside this review.

## FIRST BAD BRIDGE

The proof silently uses that both named singularities have finite
normalization preimages. This is correct for the intended affine stratum,
but not for an unrestricted projective reading of “plane curve.” For degrees
\`(3,5)\`, at infinity the projective normalization has local coordinates
\`X=p/q\sim const\,h^2\` and \`Z=1/q\sim const\,h^5\`; the closure therefore
has an unavoidable unibranch A4 branch at infinity. A curve with one finite
A2 and this infinity A4 would satisfy the literal projective wording while
having only one finite common zero of \`p'\` and \`q'\`, so the displayed
finite normal form would not follow.

Exact repair: state “two distinct finite affine singularities, one A2 and
one A4,” or explicitly exclude the infinity branch. Under that repair, no
invalid bridge remains in the packet's central argument.

## EVIDENCE — BIRATIONAL FINITE NORMALIZATION

For nonconstant polynomials of degrees 3 and 5,
\`[C(t):C(p)]=3\` and \`[C(t):C(q)]=5\`. Thus
\`[C(t):C(p,q)]\` divides both and is one. The map is birational onto its
irreducible affine image. After normalizing the leading coefficient, \`t\`
satisfies a monic cubic over \`C[p]\`; hence \`C[t]\` is finite over
\`C[p,q]\`, and \`A^1_t\` is the affine normalization.

A finite unibranch A2 or A4 point has one normalization preimage, and
distinct image points have distinct preimages. At either finite point the
parametrization differential vanishes, so \`p'=q'=0\`. Since \`p'\` has
degree two and the preimages are distinct, its roots are simple and exactly
these two points. An affine parameter change sends A2 to 0 and A4 to 1;
target scaling/translation then gives
\`p=t^3/3-t^2/2\`, so \`p'=t(t-1)\`.

Because \`q'\` vanishes at both simple roots, exact division gives
\`q'=p'B\`, with \`B(t)=a t^2+b t+c\` and \`a\ne0\`.

## EVIDENCE — A4 NECESSITY AND SUFFICIENCY

At \`t=1+h\`,
\`u=p(t)-p(1)=h^2/2+h^3/3\` and
\`B(1+h)=B(1)+B'(1)h+a h^2\`. Direct integration, after subtracting the
tangent term \`B(1)u\`, gives
\[
q-q(1)-B(1)u
 = B'(1)h^3/3 +(B'(1)+a)h^4/4+a h^5/5.
\]
If \`B'(1)\ne0\`, the transverse order is three, hence A2. Therefore A4
forces \`B'(1)=0\), equivalently \`b=-2a\`. Conversely, if this vanishes,
subtracting \`a u^2\` leaves
\`-2a h^5/15-a h^6/9\`; the nonzero order-five term gives characteristic
pair \`(2,5)\`, hence A4 and not a higher cusp. At 0,
\`B'(0)=-2a\ne0\`, so the other branch is ordinary A2.

Thus
\[
B=a(t^2-2t)+c,\qquad
q=a(t^5/5-3t^4/4+2t^3/3)+c p+e.
\]
The invertible triangular target map
\[
(u,v)\longmapsto (u,(5/a)(v-cu-e))
\]
gives
\`q_0=t^5-15t^4/4+10t^3/3\`. This proves the single orbit for the repaired
finite-affine hypothesis, including any additional multibranch nodes (which
are transported, not used).

## SECONDARY CORRECTION — TORSION/37 §8

The frozen §8 sentence that a zero of \`B=q'/p'\` of order \`k\` at a simple
critical point produces A_(2k+2) is false. Take
\[
p=t^3/3-t^2/2,\quad p'=t(t-1),\quad
B=t,\quad q=t^4/4-t^3/3.
\]
Here \`B\` has a simple zero at 0, but locally
\`p=-t^2/2+t^3/3\` and \`q=-t^3/3+t^4/4\`; after tangent removal this is
\`(t^2,t^3)\`, ordinary A2, not A4. A4 is controlled by the first
nondivisible branch coefficient after tangent removal; in the packet's
normalization it is \`B'(c)=0\`, while \`B(c)\` may be nonzero
(\`B(1)=-5\` for \`q_0\`).

The exact enumerator is not declared wrong on this account: its
\`branch_coeffs_linear\` routine solves the local inverse series and imposes
the first coefficients with indices not divisible by \`mu+1\`; for
\`mu=1\`, \`K=2\` imposes the next odd coefficient condition. That is
distinct from the false §8 \`B\)-zero heuristic. Its group certificates and
the separate triple-rank criterion were not audited.

## EXACT SOURCE TRANSPORT

An invertible affine triangular target map has constant nonzero Jacobian, so
it preserves the Keller condition, generic degree, and complete nonproper
set by postcomposition. An affine reparametrization only relabels the
normalization. The lemma supplies no marked meridian or Euler identification.

## CONDITIONAL SUFFIX THAT SURVIVES

With “finite affine A2 and A4” explicit, every irreducible polynomially
parametrized degree-(3,5) curve in scope is in the displayed affine/shear
orbit. No finite enumeration is needed for this classification.

## UNNECESSARY DEPENDENCIES

The enumerator, SIROCCO presentations, group fingerprints, and Alexander
computations are unnecessary for the normal-form proof; the enumerator check
was used only to distinguish exact branch-series conditions from the false
prose heuristic.

## NON-CLAIMS

This report does not audit H3 marking, local groups, retained tests,
source-Euler descent, completeness of a nonproper divisor, or a projective
infinity-A4 classification.

## REOPENING CONDITION

If the intended theorem includes an A4 at infinity, a separate
finite/infinity case analysis is required. Otherwise the finite-affine
qualification discharges the only scope repair identified here.
