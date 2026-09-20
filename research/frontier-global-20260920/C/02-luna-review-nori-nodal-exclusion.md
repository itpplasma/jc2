# Luna review: coprime nodal Nori exclusion

20 September 2026. **INDEPENDENT-PASS-WITH-SCOPE.**

Reviewed at `origin/main=d795a836`; independent of the author note
`C/01-nori-nodal-exclusion.md`.

## Valid scoped statement

Let `D` be the reduced image of a **birational** polynomial parametrization

    t |-> (p(t),q(t)),   1 < r=deg(p) < s=deg(q),   gcd(r,s)=1,

with one place at infinity and only ordinary affine nodes. After resolving the
branch at infinity and choosing an embedded resolution whose reduced boundary
is SNC and meets the strict transform transversely,

    C^2 = r*s,
    2*#nodes = (r-1)*(s-1),
    C^2 - 2*#nodes = r+s-1 > 0.

Nori, Proposition 3.27, therefore makes the affine complement group
abelian. The standard meridian computation gives `pi_1(A^2 \\ D) = Z`.
The reviewed abelian-complement Keller corollary then excludes `D` as the
**complete** nonproper divisor of a degree-`mu>1` polynomial Keller source.

The resolution identities used here are exact:

    sum(m_i^2) = s*(s-r),
    sum(m_i) = 2*s-r-1,

and the companion checker replayed 349 coprime pairs with `s<=35`, four
implicit blowup cases, and nodal/cusp controls.

## Finite-cost extension

After resolving non-nodal affine singularities while leaving ordinary nodes,
let `E_fin` be the sum of the current strict-curve multiplicities, including
the final multiplicity-one separations needed for SNC transversality. Then

    C^2 - 2*#nodes = r+s-1-E_fin.

Hence `E_fin < r+s-1` still implies an abelian affine complement. An ordinary
cusp contributes `2+1+1=4`, so a complete irreducible `m'=1` divisor with only
nodes and `c` ordinary cusps must satisfy `4c >= r+s-1`.

## Scope and first unsupported implication

The proof does not cover multiple components, `m'>1`, non-coprime degrees,
non-nodal singularities whose resolution cost reaches the threshold, or an
arbitrary nonproper divisor. It also requires the complete divisor to be the
displayed irreducible curve, not merely one component.

**First unsupported implication:**

    every actual polynomial Keller nonproper divisor is irreducible,
    m'=1, coprime-degree, and below the finite resolution-cost threshold.

No universal C gluing theorem or JC2 closure follows.
