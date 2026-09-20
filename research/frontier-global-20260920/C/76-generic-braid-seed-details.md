# Algebraic seeds for the generic marked graph-dual braid theorem

21 September 2026. REPAIR packet for C/68 after the conditional PASS in
`/tmp/luna-review-general-marked-braid.md`. No authoritative edits or
promotion. Scope is `n>=4` and a nonempty Zariski-open set of higher
coefficients; no all-simple-family or peripheral assertion.

## 1. Coordinates

Put `m=n-2>=2` and

    f_c(z)=z^n+sum_(j=2)^(n-1)c_j z^j,
    g_(c,a,b)(z)=f_c(z)+az+b.

The base after forgetting `b=a_0` is

    S=A_c^m x A_a^1.

For `(c,a) in S`, the forbidden `b`-values are the negatives of the critical
values of `f_c(z)+az`. Let `Disc' subset S` be the locus where these `n-1`
values fail to be distinct. It is the union of the caustic `Cau` (a
degenerate critical point) and the Maxwell divisor `Max` (two distinct
critical points with equal value).

The second projection used in C/68 is

    p:S\Disc' -> A_c^m.

We prove that `Cau` and `Max` are distinct irreducible nonvertical divisors,
and that after deleting a proper algebraic subset of `A_c^m`, every
`a`-line meets them transversely away from their singular and mutual
intersection loci.

## 2. Caustic: irreducible and nonvertical

A degenerate critical point is a repeated root of

    f_c'(z)+a
      = n z^(n-1)+sum_(j=2)^(n-1) j c_j z^(j-1)+a.       (1)

After dividing by `n`, its coefficients are independent affine coordinates
on all monic degree-`n-1` polynomials: the coefficient of `z^(j-1)` is a
nonzero scalar multiple of `c_j`, and the constant coefficient is `a/n`.
Thus `Cau` is linearly isomorphic to the ordinary discriminant hypersurface
of monic degree-`n-1` polynomials. It is irreducible, since it is the closure
of the image

    (t,h) |-> (z-t)^2 h(z),    h monic of degree n-3.    (2)

It is nonvertical for `p`. For fixed `c`, (1) has a repeated root precisely
when

    f_c''(t)=0,       a=-f_c'(t).                        (3)

For generic `c`, `f_c''` has its full degree `m=n-2` and simple roots with
distinct values under `-f_c'`. Hence the `a`-line has `m>0` finite transverse
caustic intersections. Equivalently, the discriminant of (1), viewed as a
polynomial in `a`, has degree `m` and nonzero constant leading coefficient:
it is a nonzero scalar times the resultant of `f_c'(z)+a` and `f_c''(z)`.

## 3. Maxwell incidence and irreducibility

Let `t!=u`. The conditions that `t,u` are distinct critical points with
equal critical value become, after eliminating `a`,

    f_c'(t)=f_c'(u),                                    (4)
    f_c(t)-t f_c'(t)=f_c(u)-u f_c'(u),                  (5)
    a=-f_c'(t).                                         (6)

Equations (4)--(5) are linear in the coefficients `c_j`. Their coefficient
matrix in the two columns `(c_2,c_3)` is

    [ 2(t-u),                  3(t^2-u^2) ]
    [ -(t^2-u^2),             -2(t^3-u^3) ],

whose determinant is

    -(t-u)^4.                                            (7)

Therefore, over the irreducible open set `{(t,u):t!=u}`, equations (4)--(5)
solve uniquely for `c_2,c_3` in terms of `t,u,c_4,...,c_(n-1)`. (When
`n=4`, the list after `c_3` is empty.) The ordered incidence variety is thus
isomorphic to

    {t!=u} x A^(m-2),                                   (8)

and is irreducible of dimension `m`. Equation (6) maps it to `S`, where the
target has dimension `m+1`. Its image closure is consequently an irreducible
hypersurface once the map is generically finite.

Generic finiteness, dominance over `c`, and the relation with C/70 can be
seen uniformly. Define

    q_(c,t)(z)=
      [f_c(z)-f_c(t)-f_c'(t)(z-t)]/(z-t)^2,
    J_c(t)=disc_z(q_(c,t)).                              (9)

Under the triangular coefficient isomorphism of C/70,

    (t,c) <-> (t,q),

the hypersurface `B={J_c(t)=0}` is `A_t^1` times the irreducible
discriminant of monic degree-`m` polynomials `q`; hence `B` is irreducible.
C/70 computes

    deg_t J_c=m(m-1),
    lc_t J_c=disc(Q_n)!=0                               (10)

independently of `c`. Thus `B->A_c^m` is finite and dominant. At its generic
point `q_(c,t)` has one double root `u!=t`; the ordered pair `(t,u)` satisfies
(4)--(5), and conversely those equations say exactly that `u` is a repeated
root of (9). The map

    B -> S,       (c,t) |-> (c,-f_c'(t))                (11)

therefore has image `Max`. Generically a bitangent has exactly its two
ordered parameters, so (11) is generically finite (of degree two before
quotienting by `t<->u`). This proves that `Max` is an irreducible divisor and
that its projection to `A_c^m` is dominant, hence nonvertical.

The caustic and Maxwell divisors are distinct. A generic point of `Cau` has
one double critical point and no pair of distinct equal critical values; a
generic point of `Max` has only simple critical points. These are disjoint
open conditions in their respective irreducible incidences.

## 4. The actual generic line open set

Let `Z subset Disc'` be the union of:

* the singular loci of `Cau` and `Max`;
* `Cau intersect Max`;
* critical points of the restrictions `p|Cau` and `p|Max`;
* any locus where the finite maps in (3) or (11) lose their generic degree.

In characteristic zero, generic smoothness applied to the two irreducible
dominant divisors shows that the closure of `p(Z)` is a proper algebraic
subset of `A_c^m`. Delete it, and also delete the discriminants in `c` of
the fixed-degree polynomials governing the finite `a`-intersections. Call
the remaining nonempty open set `U`.

For every `c in U`, the affine line `L_c={c}x A_a^1` meets `Cau` and `Max`
in finitely many smooth points, transversely, and avoids their intersection.
It therefore contains honest positive meridians of both irreducible
components. This supplies exactly the nonverticality/transversality premise
used in C/68's normal-generation argument; it is not inferred merely from
the names “simple flex” and “simple bitangent.”

There is no hidden component over `a=infinity`. The caustic intersection
polynomial has fixed positive degree `m` and nonzero constant leading
coefficient as above. The Maxwell intersections are the images (11) of the
finite degree-`m(m-1)` cover (10); after shrinking `U`, their number and
multiplicity are constant and all `a=-f_c'(t)` are finite. Homogenizing the
resulting fixed-degree squarefree intersection polynomials in `[a:A]`, their
nonzero leading coefficients show that the closures avoid `[1:0]`.

Consequently the pair

    (P_a^1 x U,
     closure(Disc') union ({a=infinity}xU))             (12)

has disjoint smooth finite puncture sections and the constant infinity
section. Moving the finite punctures in disjoint discs gives explicit local
trivializations of the complement. This is the compactified-pair fibration
required by the C/68 review; bare nonproper Ehresmann is not being used.

## 5. First polynomial-discriminant fibration and affine ZVK

Let `Delta subset Poly_n` be the repeated-root discriminant and forget the
constant coefficient:

    Q:Poly_n\Delta -> S,       (c,a,b) |-> (c,a).       (13)

Over `T=S\Disc'`, the fibre is

    A_b^1 \ {-critical values of f_c+az},               (14)

an affine line minus `n-1` distinct points. This is locally trivial because
the unordered critical-value configuration varies continuously without
collision; (13) is the pullback of the universal punctured-line bundle over
the configuration space. Its fibre group is the free group `F_(n-1)` on
small loops around those finite critical values.

Filling the divisor `Disc'` in the base imposes precisely the monodromy
relations

    x = gamma.x,     x in F_(n-1), gamma in pi_1(T).    (15)

Indeed this is affine Zariski--van Kampen for the monic discriminant. The
total space after filling is `Poly_n\Delta`, the unordered configuration
space of `n` points, with fundamental group `B_n`.

There is no additional `b=infinity` relation. The fibre in (14) is `A^1`,
not `P^1`; hence its fundamental group is free and the product of the
finite meridians is the loop about infinity, not the identity. Projective
ZVK would kill that product, but it is not the space in (13). Moreover the
discriminant of `f_c(z)+az+b` as a polynomial in `b` has fixed degree `n-1`
and nonzero leading coefficient (the resultant with the monic derivative),
so no finite critical value disappears through infinity over `T`.

For `c in U`, the restricted two-plane complement has the identical quotient
of `F_(n-1)` using the image of `pi_1(L_c\Disc')`. Sections 2--4 give a
normal fibre image containing meridians of both irreducible components;
since the complement of a divisor in affine space is normally generated by
its component meridians, that image is all `pi_1(T)`. Thus the two normal
closures in (15) coincide and

    pi_1(A^2_(a,b) \ D_c) ~= B_n.                       (16)

A smooth discriminant meridian maps to a half twist by the local two-root
model. This proves the generic marked theorem, not just a surjection.

## Frontier record

MODE / RESULT: REPAIR / the three generic-seed hypotheses left conditional
in the review of C/68 are supplied algebraically.

FIRST GAP: none for the Zariski-generic open `U`. Extension to every
simple-flex/simple-bitangent coefficient vector remains the separate
equisingular-family problem identified in C/68.

NON-CLAIMS: no all-`W` theorem, no peripheral saturation, no assertion that
a vanishing tree is literally a path-shaped Artin chain, and no JC2 closure.
