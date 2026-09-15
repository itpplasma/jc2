# Geometric-degree lower bound from the complete terminal defect

Status: AUTHOR PROOF, unreviewed. This is a quantitative consequence of
016--018, not a universal H9 exclusion.

Let

    mu_geo=[C(x,y):C(P,Q)]                               (1)

be the geometric degree of the original Keller map. At a terminal contact use

    I=deg B=(mn-m-n)E+1.                                 (2)

## Theorem 19.1

Every actual terminal radial contact satisfies

    mu_geo >= D*((mn-m-n)E+1)=D*I.                      (3)

In particular a contact with D=1 already forces `mu_geo>=I>=2`.

## Proof

Use the normalized cusp pullback `X=C_tilde` of note 016. Its connected
components `X_j` carry étale maps

    pi_j:X_j -> A^1_s.                                  (4)

Let `d_j=[C(X_j):C(s)]` be the degree of the induced function-field extension,
and put `d_cusp=sum_j d_j` over the components dominating A^1. For generic s,
`d_cusp` is exactly the number of source points in the fibre

    P=s^m, Q=mu*s^n                                      (5)

counted with residue degrees.

Because the original map is étale it is quasi-finite. By Zariski Main it is
an open submorphism of the normalization of the target in `C(x,y)`, a finite
map of degree `mu_geo`. Therefore every fibre of the source is a subset of
the corresponding finite-cover fibre, and

    d_cusp <= mu_geo.                                   (6)

No properness of the original map is assumed; missing sheets can only make
the left side smaller.

Now compactify every X_j. For a nonconstant rational function s on a smooth
projective curve, its map degree equals the sum of pole orders of s over the
points above infinity. By note 017, every one of the I distinct roots alpha
of the squarefree terminal B gives a DISTINCT boundary point of the global
defect normalization and

    ord_alpha(s)=-D.                                    (7)

These points may lie on different connected components, but all contribute to
the total pole-degree. Hence

    d_cusp = sum_(all p over infinity) -ord_p(s)
            >= I*D.                                     (8)

Combining (6) and (8) proves (3). QED.

## Scope and use

This is a global numerical obstruction attached to the SAME pair and defect.
It survives both opposite-face beta strata and does not identify geometric
degree with ordinary polynomial degree.

To turn (3) into an exclusion one needs an independently proved upper bound on
`mu_geo` from the retained minimal-corner/source data that is strictly smaller
than `D*I`, or a divisibility/inertia statement incompatible with it. No such
universal upper bound is asserted here. In particular `deg P`, `deg Q`, their
gcd, the H6 chart cover degree and `mu_geo` remain distinct quantities.
