# Simultaneous translated nodal cubics: exact Nori control

20 September 2026. **PROVED-HERE (author proof; independent review pending).**
Frozen source pin: `jc2@a0d1429d37be06d1a2841bc8a28efc0485c280ab`.
This packet is a concrete control for the simultaneous family

    D = union_i C_{a_i},
    C_a : h_a(u,v)=(v-a)^2-u^2(u+1)=0,
    (u,v)=(t^2-1,t^3-t+a),

with pairwise distinct constants `a_i in C`.  It does not assert that an
arbitrary Keller nonproper divisor has this form.

## 1. Exact Nori input and result

The current Nori note imports Proposition 3.27 (Nori, *Zariski's
conjecture and related problems*, Ann. Sci. ENS 16 (1983), p. 331) in the
following exact form:

    If D and E are curves on a smooth projective surface X which intersect
    transversally, D is nodal, and C^2 > 2 r(C) for every irreducible
    curve C contained in D, then

    ker(pi_1(X minus (D union E)) -> pi_1(X minus E)) is abelian.

Here `r(C)` is the number of singular points of the irreducible curve `C`
itself (Definition 3.25; for a nodal curve Nori records
`B(C)=C^2-2r(C)`).  A transverse crossing with a *different* component of
the divisor is a smooth point of each individual component and is not added
to `r(C)`.  This distinction is load-bearing below.  The primary scan and
its exact statement are already recorded in `C/01-nori-nodal-exclusion.md`
and registry item `NORI83-P327`.

For the family above, the generic collision conditions are

    a_i != a_j,                         (distinct components),
    27(a_i-a_j)^2 != 16 for every i != j. (no affine pair tangency)

Under these conditions, a uniform six-blowup resolution at the common point
at infinity makes the reduced union nodal and makes its intersection with the
full reduced boundary transverse at smooth points.  Every component has six
smooth multiplicity-one centers, so

    C_i^2 = 9-6 = 3,       r(C_i)=1,
    C_i^2 - 2r(C_i) = 1 > 0.                         (1)

Thus the proposed positivity prediction is **correct for this generic
family**, with the Nori node convention just stated.  Since all centers are
over the line at infinity, `X minus E` is `A^2`; Nori therefore makes the
complete complement `pi_1(A^2 minus D)` abelian for every finite component
count satisfying the two displayed collision conditions.  This is a
conditional geometric input to the reviewed Keller/monodromy consumer, not
by itself a proof that a Keller map has this complete nonproper set.

For one component only, three blowups are minimal and give `C^2=6`; the
uniform six-center model is an allowed further boundary refinement and gives
the value in (1).  For two components the fifth center already leaves an
ordinary pair node, but the sixth center is retained so every component meets
the boundary at a smooth point.  For three or more components the sixth
center is necessary to remove the ordinary multiple point at the fifth
center.

## 2. The affine equations and all finite collisions

The projective closure is the cubic

    H_a(U,V,W) = W(V-aW)^2 - U^2(U+W) = 0,

with parametrization

    [U:V:W] = [(T^2-S^2)S : T^3-TS^2+aS^3 : S^3].

It is birational because, off `u=0`, `t=(v-a)/u`; hence each `C_a` is
irreducible and has projective self-intersection `3^2=9` before blowup.
The only point over `W=0` is `p_infty=[0:1:0]`.

For one component,

    h_{a,u}=-u(3u+2),       h_{a,v}=2(v-a).

The singular equations force `v=a`, and the common roots of
`u^2(u+1)` and `u(3u+2)` give only `u=0`.  At

    N_a=(0,a),

the quadratic tangent cone is `(v-a)^2-u^2`, two distinct lines.  Thus
`N_a` is one ordinary self-node, and there are no other finite
self-singularities.

For two distinct constants put `d=b-a`.  Subtracting equations gives the
exact certificate

    h_a-h_b = d(2v-a-b),

so every affine intersection has `v=(a+b)/2` and its `u`-coordinate is a
root of

    G_d(u)=u^3+u^2-d^2/4.                              (2)

The exact discriminant and tangent determinant are

    disc_u(G_d) = -d^2(27d^2-16)/16,
    det(grad h_a, grad h_b)|_{v=(a+b)/2}
        = 2d u(3u+2).                                  (3)

For `d != 0` and `27d^2 != 16`, (2) has three distinct roots; none is
`0` or `-2/3`, so (3) proves that all three pair intersections are
transverse.  They are therefore three ordinary pair nodes of the union.
If `d^2=16/27`, `u=-2/3` is a double root and the two smooth components are
tangent there (the remaining root is `u=1/3`); this is an explicit negative
control.  If `d=0`, the two components coincide and the divisor is not the
claimed reduced union.

There is no affine triple intersection for pairwise distinct constants: a
point on `C_a intersect C_b` has `2v=a+b`, while membership in `C_a
intersect C_c` gives `2v=a+c`; hence `b=c`.  In the generic case the total
number of affine nodes of the union is

    k self-nodes + 3 binomial(k,2) pair nodes,

but the latter pair nodes are not counted in `r(C_i)`, since they are smooth
points of each individual `C_i`.

Literally, the unblown projective closures do all meet at the common point
`p_infty`; the no-triple assertion is therefore an affine assertion and, at
infinity, an assertion about the final strict transform after `B6`.

## 3. Common infinity branch and the six centers

In the chart `V=1`, set `x=U/V` and `z=W/V`.  Then

    F_a(x,z)=z(1-az)^2-x^2(x+z).

At `(0,0)`, `partial F_a/partial z=1`, so the branch is a unique smooth
graph `z=f_a(x)`.  Exact implicit-series substitution gives

    f_a(x)=x^3+x^5+2a x^6+x^7+O(x^8),
    f_a-f_b=2(a-b)x^6+O(x^7).                           (4)

Thus every pair has local intersection multiplicity six at infinity, in
agreement with Bezout: three affine intersections plus six at infinity make
nine.  The following table is the simultaneous blowup ledger.  At every
listed center the current strict branch is smooth, hence its multiplicity is
one for every component passing through that center.

| center | local operation and branch graph | boundary/collision control |
|---|---|---|
| `B1` | `z=x z1`; `z1=x^2+x^4+2a x^5+x^6+...` | all branches and `L_infty` still meet |
| `B2` | `z1=x z2`; `z2=x+x^3+2a x^4+x^5+...` | `L_infty:z2=0` and old exceptional `x=0` meet the branch; its tangent is `z2=x` |
| `B3` | put `y2=z2-x`, then `y2=x y3`; `y3=x^2+2a x^3+x^4+...` | branch tangent is `y3=0`; `L_infty` is now `y3=-1`, so it is away |
| `B4` | `y3=x y4`; `y4=x+2a x^2+x^3+...` | branch tangent is `y4=x`, transverse to the current exceptional |
| `B5` | put `w4=y4-x`, then `w4=x y5`; `y5=2a x+x^2+...` | all branches are at one point, with pairwise tangent slopes `2a` |
| `B6` | `y5=x y6`; `y6=2a+x+...` | branch `C_a` meets new exceptional `x=0` at `y6=2a`, transversely |

The coefficient `2a` in the fifth row is exact, including when `a=0`; in
that case the branch has tangent `y5=0`.  At `B6`, the points `y6=2a_i`
are pairwise distinct exactly when the constants are pairwise distinct.  The
derivative in the final row is one, so the intersection with the new
exceptional is transverse and occurs away from its intersections with the
older boundary components.  This proves, without a finite enumeration, that
the six centers are multiplicity one for every `C_{a_i}` and that no triple
point remains at infinity.

The first three centers are the minimal one-branch resolution against the
line at infinity.  For a simultaneous divisor, `B4` and `B5` reduce the
pair contact from six to one; `B6` separates all distinct directions.  If
there are at least three components, omitting `B6` leaves a non-nodal
ordinary multiple point at `B5`.  The uniform six-center choice also avoids
placing a pair node on a boundary crossing when there are exactly two
components.

## 4. Nori application and scope controls

Let `X` be the surface after these six blowups and let `E` be the reduced
total transform of `L_infty`.  The strict transform `D` is nodal under the
conditions in Section 1: its only self-singularities are the `N_{a_i}`, its
finite component intersections are the transverse points from (2), and its
infinity intersections are the distinct smooth points in the last table.
Every `C_i` loses one square of self-intersection at each of the six centers,
which proves (1).  Nori's componentwise condition is therefore strict by
one for all `i`, independent of `k`.

Because every blowup center lies over `L_infty`,

    X minus E = P^2 minus L_infty = A^2,
    X minus (D union E) = A^2 minus (union_i C_{a_i}).

Nori consequently gives an abelian complete complement for every finite
`k` in this generic translated family.  This conclusion would be invalid
if one silently counted the `3(k-1)` incident pair nodes in `r(C_i)`; that
is not Nori's `r(C_i)` and would be a different, stronger inequality.

The result is universal in the symbolic constants subject to the two
displayed collision exclusions, not a finite-cover or finite-`k`
enumeration.  It does not cover a tangent pair, coincident components,
nonreduced divisors, arbitrary translates with another infinity jet, or a
Keller completeness/retained-sheet hypothesis.  A tangent pair is a genuine
negative control: at `d^2=16/27` the divisor is not nodal; resolving that
contact charges at least one additional common smooth multiplicity-one
center to each involved component, changing the generic margin from `1` to
at most `0` before any stricter boundary separation.  Nori cannot be invoked
from the generic ledger in that stratum.

The companion checker is
`research/frontier-global-20260920/C/check_translated_nodal_controls.py`.
It uses exact SymPy polynomial identities, the symbolic branch ledger, and
positive/negative collision controls.  It does not enumerate covers or claim
independent review of the imported Nori theorem.

## 5. Replay result

Executed from the research checkout:

    python3 research/frontier-global-20260920/C/check_translated_nodal_controls.py

The checker reports `PASS` with the exact self-node, pair-discriminant,
infinity-contact, six-center, positive `[0,1,2]`, duplicate-component, and
tangency controls.  It is an arithmetic replay of the displayed symbolic
certificates; review and the downstream Keller application remain separate.
