# Arbitrarily many vertical translates in every coprime nodal degree

20 September 2026. **AUTHOR PROOF; independent review pending.** Dependency
base: `a928d7c3b97836121332879c6b7629db54f3d90c`. The new proof is the present
file, not an artifact claimed to exist at that base. This extends the cubic
control C/07 to all coprime degrees and any finite number of components.
It tests the simultaneous-infinity mechanism in C/06; it does not assert that
every actual nonproper divisor is a translated family.

## Statement

Let `C` be the image of a polynomial parametrization `(p(t),q(t))` with

    deg p=r, deg q=s, 2<=r<s, gcd(r,s)=1,

and assume every affine singularity of `C` is an ordinary node. For any finite
`k>=1`, there is a nonempty Zariski-open set of tuples `(a_1,...,a_k)` for
which the distinct vertical translates

    C_i = C+(0,a_i),        D = union_i C_i

form an affine nodal divisor. For every tuple for which the union is nodal,
with distinct constants, the complement has

    pi_1(A2 minus D) = Z^k.                              (1)

Thus this **complete** divisor cannot be the nonproper set of a noninvertible
Keller map, at any covering degree, by the reviewed abelian-complement
theorem. The conclusion concerns the whole union, not its components treated
in isolation. It includes a common leading-coefficient pair and a common
point and slope at infinity, but no universal source-to-translate adapter.

## Exact contact of two translates

The normalization is proper of degree one because its degree divides both
`r` and `s`. Each projective image has degree `s` and one point at infinity.
Fix a nonzero shift `a`. In parameters `(t,u)`, form

    A(t,u)=(p(t)-p(u))/(t-u),
    B_a(t,u)=q(t)-q(u)-a.

Their degrees are `r-1` and `s`. At infinity their leading forms have no
common projective zero: a zero of the first has `t=zeta*u` for a nontrivial
`r`-th root of unity `zeta`, whereas the second would require `zeta^s=1`.
Coprimality rules this out. Neither `u=0` nor `t=0` supplies an omitted
projective zero. A common positive-dimensional component would meet the line
at infinity and is therefore impossible. Bezout gives total finite length

    length C[t,u]/(A,B_a) = (r-1)s.                       (2)

There are no diagonal solutions, since `B_a(t,t)=-a`. The local branch-pair
interpretation of intersection multiplicity identifies (2) with
`I_fin(C,C+(0,a))`: a node has two normalization points and contributes its
branch pairs separately, with their local multiplicities. Equivalently this
is the intersection pullback to the two normalization parametrizations. For
generic transverse translates the correspondence simply counts distinct
smooth intersections. Thus projective Bezout yields the constant

    I_infty(C,C+(0,a)) = s^2-(r-1)s = s(s-r+1).           (3)

This holds with intersection multiplicities for every nonzero shift, not
only the generic transverse ones. A nonzero vertical translation cannot
preserve `C`: it would preserve every finite fiber of `p`, which is
impossible for a nonzero translation on a finite nonempty subset of `C`.

## Simultaneous infinity resolution

The single-branch infinity calculation of C/01 uses orders `(s-r,s)` and
their subtractive Euclidean sequence, including its terminal separation
blowup. If the strict-curve multiplicities are `m_1,...,m_l`, then

    sum m_j^2=s(s-r),       sum m_j=2s-r-1.              (4)

After these centers each strict branch is smooth and transverse to one
smooth boundary component, away from the older boundary crossings.
Vertical translations are projective automorphisms fixing the line and the
common infinity point. Their individual marked branch/boundary resolution
types and multiplicity sequences are therefore identical.

Here is why their resolutions are genuinely simultaneous. Noether's local
intersection formula sums the products of the two strict multiplicities at
the successive common infinitely near points. Until two equisingular
branches separate, these multiplicities agree. If separation occurred by
the end of the individual resolution, the sum would be at most `s(s-r)`.
That contradicts (3). Every pair therefore shares the entire list (4).
Subtracting this shared contribution, the remaining intersection of every
pair of strict branches at their common boundary point is exactly `s`.

At that point choose a coordinate `x` transverse to the boundary and write
each smooth branch as `y=f_i(x)`. Pairwise contact `s` says

    ord_x(f_i-f_j)=s       for every i!=j.               (5)

Consequently all branches have the same coefficients through degree `s-1`,
and their degree-`s` coefficients are pairwise distinct. Successively
subtracting the common coefficients and blowing up gives exactly `s`
additional common smooth centers. At the last blowup the strict branches
meet the new exceptional divisor at pairwise distinct points. They are
transverse there, and no old boundary crossing contains such a point.
This is a uniform construction for every finite `k`, not pairwise
resolutions incorrectly assembled into one surface.

Thus one infinity-only blowup surface `X` has full boundary `E` and
strict transforms satisfying

    C_i^2 = s^2-[s(s-r)+s] = s(r-1).                    (6)

For `k=1` the additional `s` smooth boundary blowups are harmless permitted
refinements, so the same calculation is valid. All centers are at infinity;
the affine nodes and the affine complement are unchanged.

## Nori margin and genericity

The genus calculation in C/01 gives the self-node number

    2n_i=(r-1)(s-1).

Transverse intersections with other components are not self-nodes. Together
with (6), the exact componentwise Nori margin is

    C_i^2-2n_i=s(r-1)-(r-1)(s-1)=r-1>0.                (7)

Since `X minus E=A2`, Nori Proposition 3.27 implies that the full complement
group is abelian. Its abelianization is freely generated by the `k`
irreducible-component meridians, proving (1).

The required nodal-union tuples exist. One can choose the translates
inductively. Avoid the finite shift values for which the new curve passes
through an existing node or an intersection of two old components, and those
for which an old curve passes through a node of the new one. Each condition
is finite because `p` has finite fibers. Pair tangencies are also confined
to finitely many shift values: on each component of `A(t,u)=0`, the function
`q(t)-q(u)` is nonconstant (a constant fiber would contradict the
zero-dimensional Bezout argument above for a nonzero value; a zero-valued
component contradicts birationality). Its generic fibers are reduced in
characteristic zero. Away from the excluded node parameters this is exactly
transversality of the two smooth branches. The resulting inductive open
conditions are nonempty; the simultaneous bad conditions are algebraic.
This proves nonempty Zariski-open genericity without asserting that pairwise
shift exclusions alone forbid triple points in every degree.

## Controls and the remaining boundary

For `(r,s)=(2,3)`, the margin is one and the simultaneous cost is six smooth
centers, recovering the explicit cubic packet C/07. For `(3,4)`, the cost
is eight, each self-intersection is eight and there are three self-nodes,
giving margin two. These numbers are consequences of the general proof;
they are not its finite evidence.

The condition `r>=2` is essential for this argument and conclusion. With
`p=t`, the translates of the graph `q=p^s` are disjoint, and an affine
polynomial shear identifies their complement with `A1 x (A1 minus k points)`.
For `k>=2` its group is the nonabelian free group `F_k`, while (7) is zero.

Nonnodal finite singularities, nongeneric tangencies/triples, noncoprime
degrees, or components not related by vertical translation require different
resolution costs. No conclusion for those classes is implied by (7).
In particular, this theorem does not promote the unresolved universal C
incompatibility or prove unrestricted JC2. Its geometric consumer is the
target-only Nori pruning stage for an infinite multicomponent class.
