# The second iterate is birational on the collision plane

9 September 2026. The complete certificate and replay passed independent
Sol-low review. Frozen proof SHA256:
`305c39a5a7acabddf86ed8126f8aa740a4a4737f1ff7e6a671370a46adce80f1`.
Input repository: `/Users/ert/proj/jc2`, clean commit
`06ebdb543ab77b4a8588f509cc9733a763b68ee3`.

For the exact three-variable map F in `docs/control-normalization.md`, let
Π be the ORIGINAL affine plane 2y+3x=0, and let T_i be the reduced closure
of F^i(Π). Then

    [C(Π):C(T_2)] = 1,
    [C(Π):C(T_3)] <= 3.

Consequently neither the second nor the third iterate on this plane can
produce a plane Keller map of generic degree greater than three by
recognizing the normalized image as A². This is a statement about this
particular plane and these two iterates. It excludes neither other source
planes/graphs nor iterates of order at least four.

## Exact small-field certificate

Write h=1+xy and

    F(x,y,z)=(h³z+y²h(4+3xy),
              y+3xh²z+3xy²(4+3xy),
              2x−3x²y−x³z).

Its Jacobian is −2 and its generic field degree is three. The following
point on Π gives small intermediate coordinates:

    p=(1,−3/2,9/2) -> r0=(0,−3/2,2) -> q=(11,−3/2,0).

The entire outer fibre F⁻¹(q) consists of r0 and the two conjugate points

    r(t)=((32t+12)/695, 3t+3/4, −9t/4−4531/16),
    4t²+3t+44=0.                                      (1)

Direct substitution verifies these three distinct points. No fibre of a
dominant étale map of generic degree three has more than three points:
four local inverse branches would give four preimages of a nearby generic
value. Thus this fibre is complete.

To exclude the two conjugate points from T_1, use the cubic inverse
equation and derivative from the original control:

    g(t)=ct³−2t²+bt−2a,   d(t)=g'(t),
    x=2/d(t),   y=t−d(t)/2.

The plane equation implies

    L(t):=d(t)(2y+3x)=2t d(t)−d(t)²+6=0.

Define the following degree-seven polynomial with integer coefficients:

    H(a,b,c)=−Res_t(g,L)/(4c³).                         (2)

Polynomial division in (2) is exact. The resultant vanishes on the dense
part of F(Π) where x and c are nonzero; therefore H vanishes on the whole
closure T_1. No assertion that H is an irreducible defining equation is
needed. In the exact quadratic algebra Q[t]/(4t²+3t+44), substitution gives

    H(r(t)) = (27/11386880)
              (94253702172812t+457718839611065).        (3)

The quadratic has discriminant −695 and is irreducible over Q. The
nonzero rational linear polynomial in (3) cannot vanish at either root.
For a shorter arithmetic check, all denominators are invertible modulo
7, and this remainder reduces to the constant 3. Thus neither conjugate
outer point belongs to T_1.

The entire inner fibre over r0 is

    (−4/3,3/4,117/32),
    (1/3,−3/2,−45/2),
    (1,−3/2,9/2).

These are direct substitutions, and their values of 2y+3x are respectively
−5/2, −2, and 0. Hence the set-theoretic fibre of F²|Π above q is exactly
{p}. This singleton alone would not establish generic degree one for a
nonproper map; the next argument rules out lost sheets.

## All nine ambient sheets are retained

The cubic discriminant of g is

    Δ(a,b,c)=4b²−4cb³−64a+72abc−108a²c².

At r0 it is 36. At the two quadratic points, the exact remainder is

    Δ(r(t))=(46067684487−57819867788t)/177920.          (4)

Both (4) and c(r(t))=−9t/4−4531/16 are nonzero at both roots of (1), again
by irreducibility of the quadratic. The remainder (4) reduces modulo 7
to 3t−1; the quadratic modulo 7 is irreducible as well.

For each of those two intermediate values, c≠0 and Δ≠0. Thus its inverse
cubic has three distinct finite roots, all with d(t)≠0. The original
rational reconstruction

    x=2/d(t), y=t−d(t)/2,
    z=(2−3xy−c/x)/x²

then gives three actual affine source points. These identities are valid
on this open set, with every denominator explicitly nonzero. Together
with the three inner points over r0, all nine points of a generic ambient
F² fibre are retained above q. Since J(F²)=4, all nine are simple.

Here is the precise local finiteness fact being used. Suppose an étale
polynomial map A^n→A^n has generic degree N and has N distinct preimages
of y. In the full finite normalization, the original source is an open
subscheme by Zariski's Main Theorem. Complete at y. Each of the N retained
étale points contributes one copy of C[[u_1,...,u_n]] to the finite algebra.
The full algebra has rank N and is torsion-free over this power-series
ring. Any further nonzero local factor would be torsion-free of positive
rank, which is impossible. Thus there are no additional normalization
points over y. Removing the finite images of the boundary and the
nonétale locus gives a Zariski neighborhood on which the original map is
finite étale.

Apply this fact to F², whose generic degree is 9 by the field tower. It
is finite étale near q. Restricting to the closed plane Π therefore gives
a finite map near q. Its fibre there is the single reduced point p:
ambient étaleness makes the ambient fibre reduced, and restriction to Π
retains that reduced point. Let B be the finite algebra of this restricted
source over the coordinate algebra R of its reduced image. At q,
B_q/m_q B_q=C is generated by 1. Nakayama's lemma makes R_q→B_q
surjective; dominance makes it injective. Hence it is an isomorphism and
the generic field degree of F²|Π is one.

Finally put K_i=C(T_i), viewed inside C(Π) through the restricted maps.
Then K_2=C(Π), and [K_2:K_3]≤3 because every fibre of the ambient étale F
has at most three points. Thus [C(Π):K_3]≤3. No expanded polynomial for
F² or F³, and no recognition of a normalized image as A², enters the proof.

## Provenance and replay

The original F, Jacobian, cubic inverse equation, and reconstruction are
from the actual control in `jc2/docs/control-normalization.md` at the
specified commit. That file attributes F to Gao, arXiv:2608.00222v1,
§3.4 and Appendix A.1. The plane, points, resultant, quadratic remainder
certificates, and the iteration argument here are recomputed from those
formulas. The existing plane degree-two/three exclusion is recorded in
`jc2/docs/uniform-small-support-monodromy.md`; it is used only to assess
the candidate after the independent restriction-degree calculation.

Exact replay: `uv run --no-project --with sympy==1.14.0 python -I
research/check_cubic_control_iterate_plane_20260909.py`. It checks the Jacobian, both intermediate images, the complete
outer quadratic fibre, the resultant polynomial, all three inner points,
and the nonvanishing discriminant certificates using rational arithmetic.
The script does not replace the no-escape proof above. No claim of novelty or terminal JC2 proof is made.
